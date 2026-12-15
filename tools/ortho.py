"""Blender helpers for metric, north-up reference imagery in a local XY frame."""
from pathlib import Path
import bpy


def place_tile(folder, tile, origin, collection, z, visible=True):
    """Add a locked image plane from projected outer bounds, using external files."""
    path = (Path(folder) / tile["file"]).resolve()
    if not path.is_file():
        raise FileNotFoundError(path)
    w, h = tile["width"], tile["height"]
    x, y = tile["west"] - origin[0], tile["south"] - origin[1]
    label = f"{tile['name']}  |  {tile['res']*100:g} cm"
    plane = bpy.data.meshes.new(label)
    plane.from_pydata([(0, 0, 0), (w, 0, 0), (w, h, 0), (0, h, 0)], [], [(0, 1, 2, 3)])
    uv = plane.uv_layers.new(name="Orthophoto")
    for corner, coord in zip(uv.data, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        corner.uv = coord
    ob = bpy.data.objects.new(label, plane)
    collection.objects.link(ob)
    ob.location = (x, y, z)
    ob.hide_select = True
    ob.hide_render = True
    ob.hide_set(not visible)
    ob["role"] = "reference only"
    ob["metres_per_pixel"] = tile["res"]
    # Delay decoding high-resolution tiles until the viewport needs them.
    im = bpy.data.images.new(label, width=1, height=1)
    im.source = "FILE"
    im.filepath = str(path)
    mat = bpy.data.materials.new(label)
    if mat.node_tree is None:
        mat.use_nodes = True
    tree = mat.node_tree
    tree.nodes.clear()
    tex = tree.nodes.new("ShaderNodeTexImage")
    tex.image = im
    tex.extension = 'EXTEND'
    emission = tree.nodes.new("ShaderNodeEmission")
    emission.location.x = 340
    output = tree.nodes.new("ShaderNodeOutputMaterial")
    output.location.x = 560
    tree.links.new(tex.outputs["Color"], emission.inputs["Color"])
    tree.links.new(emission.outputs[0], output.inputs["Surface"])
    tree.nodes.active = tex
    plane.materials.append(mat)
    return ob


def top_view(center, distance):
    """Show unlit texture colours without grid clutter at real-world scale."""
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type != "VIEW_3D":
                continue
            space = a.spaces.active
            space.clip_start = .05
            space.clip_end = 5500
            view = space.region_3d
            view.view_rotation = (1, 0, 0, 0)
            view.view_location = (*center, 0)
            view.view_distance = distance
            view.view_perspective = 'ORTHO'
            space.shading.type = 'SOLID'
            space.shading.light = 'FLAT'
            space.shading.color_type = 'TEXTURE'
            space.overlay.show_floor = False
            space.overlay.show_ortho_grid = False
            space.overlay.show_axis_x = space.overlay.show_axis_y = False
            space.overlay.show_extras = False
