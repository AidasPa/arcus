"""Blender background worker for an Arcus ground build and a saved camera list."""
import hashlib
import json
import math
from pathlib import Path
import sys
import tempfile

import bpy
from mathutils import Vector


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def material(row, build, root):
    mat = bpy.data.materials.new(row["material"])
    if not mat.node_tree:
        mat.use_nodes = True
    tree = mat.node_tree
    bs = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    bs.inputs["Roughness"].default_value = .84

    def node(kind, x, y):
        n = tree.nodes.new("ShaderNode"+kind)
        n.location = (x, y)
        return n

    link = tree.links.new
    def texture(path, layer, x, y):
        uv = node("UVMap", x-220, y)
        uv.uv_map = layer
        tex = node("TexImage", x, y)
        tex.image = bpy.data.images.load(str(path), check_existing=True)
        if layer == "Detail":
            tex.image.colorspace_settings.name = "Non-Color"
        else:
            tex.extension = "EXTEND"
        link(uv.outputs["UV"], tex.inputs["Vector"])
        return tex.outputs["Color"]

    if "rgba" in row:
        bs.inputs["Base Color"].default_value = row["rgba"]
        bs.inputs["Alpha"].default_value = row["rgba"][3]
        if "mask" in row:
            path = root/row["mask"]
            if sha(path) != row["mask_sha256"]:
                raise ValueError("Decal mask changed since build")
            mask = texture(path, "Survey", -900, 200)
            mask.node.image.colorspace_settings.name = "Non-Color"
            opacity = node("Math", -480, 200)
            opacity.operation = "MULTIPLY"
            opacity.inputs[1].default_value = row["rgba"][3]
            link(mask, opacity.inputs[0])
            link(opacity.outputs[0], bs.inputs["Alpha"])
        return mat

    color = texture(root/"base.png", "Survey", -1160, 620)
    info = build["detail_sets"].get(row["material"])
    if info:
        folder = root/info["folder"]
        chip = texture(folder/"color.png", "Detail", -1160, 260)
        gain = node("VectorMath", -800, 220)
        gain.operation = "SCALE"
        gain.inputs["Scale"].default_value = 255/128
        link(chip, gain.inputs[0])
        product = node("VectorMath", -430, 420)
        product.operation = "MULTIPLY"
        link(color, product.inputs[0])
        link(gain.outputs[0], product.inputs[1])
        color = product.outputs[0]

        rough = texture(folder/"roughness.png", "Detail", -1160, -120)
        bias = node("Math", -460, -120)
        bias.operation = "ADD"
        bias.use_clamp = True
        bias.inputs[1].default_value = .84-128/255
        link(rough, bias.inputs[0])
        link(bias.outputs[0], bs.inputs["Roughness"])

        normal = texture(folder/"normal.png", "Detail", -1160, -500)
        flip = node("VectorMath", -800, -500)
        flip.operation = "MULTIPLY_ADD"
        flip.inputs[1].default_value = (1,-1,1)
        flip.inputs[2].default_value = (0,1,0)
        link(normal, flip.inputs[0])
        tangent = node("NormalMap", -460, -500)
        tangent.uv_map = "Detail"
        link(flip.outputs[0], tangent.inputs["Color"])
        link(tangent.outputs["Normal"], bs.inputs["Normal"])
    link(color, bs.inputs["Base Color"])
    return mat


def ground(build, root, scene):
    collection = bpy.data.collections.new("Arcus ground")
    scene.collection.children.link(collection)
    materials = {}
    for layer in ("courses", "decals"):
        for order, row in enumerate(build[layer]):
            # Preview draw order only. Leave survey geometry at its original height.
            z = 0 if layer == "courses" else .0005*(order+1)
            mesh = bpy.data.meshes.new(row["id"])
            mesh.from_pydata([(x,y,z) for x,y in row["xy"]], [], row["triangles"])
            mesh.update()
            for name in ("Survey", "Detail"):
                uv = mesh.uv_layers.new(name=name)
                coords = row[name.lower()+"_uv"]
                for loop in mesh.loops:
                    uv.data[loop.index].uv = coords[loop.vertex_index]
            key = (row["material"], tuple(row.get("rgba", [])), row.get("mask"))
            if key not in materials:
                materials[key] = material(row, build, root)
            mesh.materials.append(materials[key])
            obj = bpy.data.objects.new(layer+" "+row["id"], mesh)
            obj["role"] = layer
            obj["evidence"] = row["evidence"]
            collection.objects.link(obj)


def cameras(scene, views):
    result = []
    for i, view in enumerate(views):
        name = view["name"]
        width, lens = view["width_m"], view["lens_mm"]
        yaw, tilt = map(math.radians, (view["azimuth_deg"],view["off_nadir_deg"]))
        x, y = view["target_m"]
        if not (name.strip() and 0 <= tilt < math.pi/2 and min(width,lens) > 0
                and all(map(math.isfinite,(width,lens,yaw,x,y)))):
            raise ValueError(f"Invalid camera {name}")
        data = bpy.data.cameras.new(name)
        data.lens, data.sensor_width, data.sensor_fit = lens, 36, "HORIZONTAL"
        data.clip_start, data.clip_end = .01, max(500., 10*width*lens/36)
        obj = bpy.data.objects.new(name, data)
        scene.collection.objects.link(obj)
        if obj.name != name or not math.isclose(data.lens, lens, rel_tol=1e-6):
            raise ValueError(f"Duplicate, truncated or unsupported camera {name}")
        ray = Vector((math.sin(yaw)*math.sin(tilt),math.cos(yaw)*math.sin(tilt),-math.cos(tilt)))
        obj.location = Vector((x,y,0)) - ray*(width*lens/36)
        obj.rotation_euler = (tilt,0,-yaw)
        result.append((obj, f"{i+1:02}.png", view))
    if not result:
        raise ValueError("Supply at least one view")
    return result


def main(root, views, destination):
    if destination.exists():
        raise ValueError("Choose a new preview folder")
    build = json.loads((root/"ground.json").read_bytes())
    if sha(root/"base.png") != build["hashes"]["base.png"]:
        raise ValueError("Base changed since build")
    for info in build["detail_sets"].values():
        folder = root/info["folder"]
        recipe = folder/"recipe.json"
        if sha(recipe) != info["recipe_sha256"]:
            raise ValueError("Detail recipe changed since build")
        for filename, expected in json.loads(recipe.read_bytes())["outputs"].items():
            if sha(folder/filename) != expected:
                raise ValueError(f"Detail changed since build: {filename}")
    spec = json.loads(views.read_bytes())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = spec.get("samples",20)
    scene.cycles.use_denoising = False
    scene.cycles.use_adaptive_sampling = False
    scene.cycles.max_bounces = 1
    scene.cycles.transparent_max_bounces = 24
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.view_settings.view_transform = "Standard"
    if "look" in spec:
        scene.view_settings.look = spec["look"]
    scene.world = bpy.data.worlds.new("Daylight")
    scene.world.color = (.145,.21,.335)
    bpy.ops.object.light_add(type="SUN")
    sun = bpy.context.object
    sun.data.energy = 6.05
    sun.data.angle = .03
    sun.data.color = (.85,.94,1.)

    def configure(camera, view):
        scene.camera = camera
        sun_ray = Vector(view.get("sun_ray", spec.get("sun_ray",[1,-.25,-.58])))
        if len(sun_ray) != 3 or not all(map(math.isfinite, sun_ray)) or sun_ray.z >= 0:
            raise ValueError("Use a finite downward sun ray")
        sun.rotation_euler = sun_ray.to_track_quat("-Z","Y").to_euler()
        pixels = view.get("pixels", spec.get("pixels",[3200,2304]))
        scene.render.resolution_x, scene.render.resolution_y = pixels
        if list(pixels) != [scene.render.resolution_x, scene.render.resolution_y]:
            raise ValueError("Unsupported render resolution")

    ground(build, root, scene)
    shots = cameras(scene, spec["views"])
    configure(shots[0][0], shots[0][2])
    destination.parent.mkdir(exist_ok=True, parents=True)
    report = dict(blender=bpy.app.version_string, build_sha256=sha(root/"ground.json"),
                  settings=spec, frames=[])
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        stage = Path(tmp)/"review"
        stage.mkdir()
        bpy.ops.file.pack_all()
        bpy.ops.wm.save_as_mainfile(filepath=str(stage/"ground.blend"))
        for camera, filename, view in shots:
            configure(camera, view)
            scene.render.filepath = str(stage/filename)
            bpy.ops.render.render(write_still=True)
            report["frames"].append(dict(camera=camera.name, file=filename, sha256=sha(stage/filename)))
        (stage/"views.json").write_text(json.dumps(report, indent=2), encoding="utf8")
        stage.rename(destination)
    print("ARCUS_JSON "+json.dumps(report))


if __name__ == "__main__":
    main(*map(Path, sys.argv[sys.argv.index("--")+1:]))
