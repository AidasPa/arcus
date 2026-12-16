"""Open an Arcus plate index as a fresh, editable Blender survey scene."""
import json
from pathlib import Path
import sys

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ortho import place_tile, top_view


def layer(name, reference=False):
    group = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(group)
    if reference:
        group.hide_render = True
        group["role"] = "reference only"
    return group


def footprint(row, guides, massing):
    ring = row["ring"]
    n = len(ring)
    x0, y0 = ring[0]
    base = row.get("base_m", 0)
    points = [(x-x0, y-y0, 0) for x, y in ring]
    edges = [(i, (i+1) % n) for i in range(n)]

    def mesh(group, label, vertices, lines, faces):
        data = bpy.data.meshes.new(label)
        data.from_pydata(vertices, lines, faces)
        if data.validate():
            raise ValueError(f"Check the ring of {label}")
        data.update()
        obj = bpy.data.objects.new(label, data)
        group.objects.link(obj)
        obj.location = (x0, y0, base)
        obj["asset_id"] = row["id"]
        obj["role"] = "reference only"
        obj["evidence"] = json.dumps(row.get("evidence", []))
        obj.hide_render = True
        return obj

    guide = mesh(guides, row["id"]+" outline", points, edges, [])
    guide.show_in_front = True
    guide.hide_select = True
    height = row.get("height_m")
    if height is not None:
        faces = [tuple(reversed(range(n))), tuple(range(n, 2*n))]
        faces.extend((i, j, j+n, i+n) for i, j in edges)
        block = mesh(massing, row["id"], points+[(x, y, height) for x, y, _ in points], [], faces)
        block["height_m"] = height


def height_guides(site, folder, group):
    def guide(label, points, faces):
        data = bpy.data.meshes.new(label)
        data.from_pydata(points.tolist(), [], faces)
        data.update()
        obj = bpy.data.objects.new(label, data)
        group.objects.link(obj)
        obj["role"] = "reference only"
        obj.hide_render = True
        obj.hide_set(True)

    if site.get("terrain"):
        with np.load(folder/"terrain.npz") as grid:
            x, y = np.meshgrid(grid["x"], grid["y"])
            z = grid["z"]
        valid = np.isfinite(z)
        ids = np.full(z.shape, -1, dtype=int)
        ids[valid] = np.arange(valid.sum())
        # Rows run south, so walk down the west edge first for upward normals.
        quads = np.stack((ids[:-1, :-1], ids[1:, :-1], ids[1:, 1:], ids[:-1, 1:]), axis=-1)
        guide("Terrain samples", np.column_stack((x[valid], y[valid], z[valid])),
              quads[(quads >= 0).all(axis=-1)].tolist())
    if site.get("lidar"):
        guide("LiDAR returns", np.load(folder/"lidar.npy"), [])


def main(index, output):
    if output.exists() or output.suffix.lower() != ".blend" or bpy.data.filepath:
        raise ValueError("Use factory startup and a new .blend path")
    site = json.loads(index.read_bytes())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene["crs"] = site["crs"]
    scene["origin_E_N"] = site["origin_m"]
    scene["datum"] = site["datum"]
    scene["epoch"] = site["epoch"]
    scene["plate_index"] = str(index)
    plates = layer("00 Survey plates", True)
    guides = layer("01 Footprints", True)
    massing = layer("02 Massing", True)
    height_guides(site, index.parent, layer("03 Terrain and scan guides", True))
    for name in ("10 Buildings", "20 Ground", "21 Markings", "30 Equipment",
                 "40 Site", "50 Lights", "80 Artist edits", "90 Cameras"):
        layer(name)
    for tile in site["tiles"]:
        place_tile(index.parent, tile, site["origin_m"], plates, -0.05)
    for row in site["buildings"]:
        footprint(row, guides, massing)
    w, s, e, n = site["bounds_m"]
    x, y = site["origin_m"]
    top_view(((w+e)/2-x, (s+n)/2-y), max(e-w, n-s))
    output.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), relative_remap=True)
    print("ARCUS_JSON " + json.dumps(dict(blender=bpy.app.version_string, scene=str(output),
                                          tiles=len(plates.objects), blocks=len(massing.objects))))


if __name__ == "__main__":
    main(*(Path(p).resolve() for p in sys.argv[sys.argv.index("--")+1:]))
