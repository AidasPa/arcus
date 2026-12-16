"""Worked example only. Replace the synthetic hangar block with editable parts in a new file."""
from math import atan, hypot
from pathlib import Path
import sys

import bpy
from mathutils import Vector

output = Path(sys.argv[sys.argv.index("--")+1]).resolve()
scene = bpy.context.scene
if (scene.get("epoch") != "synthetic" or output.exists() or output.suffix != ".blend"
        or bpy.data.collections["10 Buildings"].objects):
    raise ValueError("Open the untouched example scene and choose a fresh .blend path")
block = scene.objects["hangar"]
width, depth, eave = block.dimensions
ridge = 7.55 - block.location.z
rise = ridge - eave
assert (width, depth, eave) == (24, 14, 6)
for collection in scene.collection.children:
    if collection.get("role") == "reference only":
        collection.hide_viewport = True


def finish(name, rgb, rough=.65):
    mat = bpy.data.materials.new(name)
    if mat.node_tree is None:
        mat.use_nodes = True
    mat.diffuse_color = (*rgb, 1)
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Roughness"].default_value = rough
    return mat


wall = finish("Cladding", (.66, .69, .67))
roof = finish("Standing seam", (.16, .23, .29))
trim = finish("Blue fascia", (.025, .13, .21))
glass = finish("Dark glazing", (.045, .09, .12), .2)
metal = finish("Door panels", (.42, .51, .56))
ground = finish("Apron concrete", (.31, .30, .28))


def part(name, center, dimensions, mat, angle=0, group="10 Buildings"):
    # Coordinates relative to the southwest slab corner. Bake sizes before UV mapping.
    bpy.ops.mesh.primitive_cube_add(size=1)
    obj = bpy.context.object
    obj.name = name
    for collection in list(obj.users_collection):
        collection.objects.unlink(obj)
    bpy.data.collections[group].objects.link(obj)
    obj.location = block.location + Vector(center)
    obj.rotation_euler.x = angle
    for vertex in obj.data.vertices:
        vertex.co = Vector(tuple(a*b for a, b in zip(vertex.co, dimensions)))
    mesh = obj.data
    mesh.update()
    uv = mesh.uv_layers.active
    uv.name = "Metres"
    for face in mesh.polygons:
        axis = max(range(3), key=lambda i: abs(face.normal[i]))
        for i in face.loop_indices:
            x, y, z = mesh.vertices[mesh.loops[i].vertex_index].co
            uv.data[i].uv = [(y, z), (x, z), (x, y)][axis]
    mesh.materials.append(mat)
    return obj


part("Apron", (12, 3, -.25), (95, 80, .2), ground, group="20 Ground")
part("Slab", (12, 7, -.075), (24, 14, .15), ground)
part("Rear", (12, 13.92, 3), (24, .16, 6), wall)
# A five-sided wall closes each gable. Winding faces out on both ends.
for x in (0, width):
    mesh = bpy.data.meshes.new("Gable")
    profile = [(0, 0), (depth, 0), (depth, eave), (depth/2, ridge), (0, eave)]
    winding = (4, 3, 2, 1, 0) if x == 0 else (0, 1, 2, 3, 4)
    mesh.from_pydata([(0, y, z) for y, z in profile], [], [winding])
    mesh.update()
    uv = mesh.uv_layers.new(name="Metres")
    for loop in mesh.loops:
        uv.data[loop.index].uv = profile[loop.vertex_index]
    obj = bpy.data.objects.new("Gable", mesh)
    obj.location = block.location + Vector((x, 0, 0))
    bpy.data.collections["10 Buildings"].objects.link(obj)
    mesh.materials.append(wall)
    for y in (0, depth):
        part("Corner trim", (x, y, 3), (.12, .12, 6), trim)

pitch = atan(rise/(depth/2))
run = depth/2 + .4
length = hypot(run, run*rise/(depth/2))
for side in (-1, 1):
    y = depth/2 + side*run/2
    z = ridge - run*rise/depth
    part("Roof", (12, y, z+.04), (24.6, length, .08), roof, -side*pitch)
    for x in (-.3, 24.3):
        part("Bargeboard", (x, y, z), (.08, length, .24), trim, -side*pitch)
    part("Eave", (12, depth/2+side*run, eave-.08), (24.6, .12, .24), trim)
part("Ridge cap", (12, 7, ridge+.09), (24.6, .22, .08), roof)

# Two ten-metre openings. All bay details below are fictional.
for x in (.75, 12, 23.25):
    part("Pier", (x, .12, 2.5), (1 if x == 12 else 1.5, .24, 5), wall)
part("Header", (12, .12, 5.5), (24, .24, 1), wall)
for x in (6.5, 17.5):
    # A three metre transition meets the raised threshold at the door.
    ramp = part("Threshold ramp", (x, -1.5, -.08), (10, 3, .16), ground, group="20 Ground")
    for v in ramp.data.vertices:
        if v.co.y < 0 and v.co.z > 0:
            v.co.z -= .15
    ramp.data.update()
    part("Recessed door", (x, .22, 2.5), (10, .08, 5), metal)
    part("Track", (x, -.09, 5.04), (10.25, .22, .16), trim)
    for i in range(8):
        cx = x-5+(i+.5)*1.25
        part("Window", (cx, .16, 3.45), (1.13, .045, .65), glass)
        if i:
            part("Stile", (cx-.625, .12, 2.5), (.045, .12, 5), wall)
    for z in (1, 2, 3, 3.9):
        part("Rail", (x, .15, z), (10, .05, .045), wall)

scene.world = bpy.data.worlds.new("Overcast")
if scene.world.node_tree is None:
    scene.world.use_nodes = True
scene.world.node_tree.nodes.get("Background").inputs["Color"].default_value = (.65, .77, .92, 1)
sun = bpy.data.lights.new("Sun", "SUN")
sun.energy = 2.5
light = bpy.data.objects.new("Sun", sun)
bpy.data.collections["50 Lights"].objects.link(light)
light.rotation_euler = (.7, .4, -.25)
for label, position in [("Apron eye", (19, -34, 1.7)), ("Roof check", (-22, -31, 23))]:
    camera = bpy.data.objects.new(label, bpy.data.cameras.new(label))
    bpy.data.collections["90 Cameras"].objects.link(camera)
    camera.location = position
    camera.rotation_euler = (Vector((0, 3, 3.6))-camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.lens = 39
    scene.camera = camera
scene.render.engine = "CYCLES"
scene.cycles.samples = 4
scene.render.resolution_x, scene.render.resolution_y = 960, 540
scene.render.resolution_percentage = 100
bpy.ops.wm.save_as_mainfile(filepath=str(output))
