"""Render one still from a named camera without writing the source scene."""
import json
from pathlib import Path
import sys
import bpy

camera, destination = sys.argv[sys.argv.index("--")+1:]
path = Path(destination)
if path.exists() or path.suffix.lower() != ".png":
    raise ValueError("Expected an unused PNG path")
scene = bpy.context.scene
obj = scene.objects.get(camera)
if obj is None or obj.type != "CAMERA":
    raise ValueError(f"Camera {camera!r} unavailable. Choices: " +
                     ", ".join(sorted(o.name for o in scene.objects if o.type == "CAMERA")))
for marker in scene.timeline_markers:
    marker.camera = None
scene.camera = obj
scene.render.image_settings.file_format = "PNG"
scene.render.use_multiview = False
scene.render.use_sequencer = False
# File Output nodes can otherwise write unrelated files into the artist's directory.
scene.render.use_compositing = False
path.parent.mkdir(parents=True, exist_ok=True)
scene.render.filepath = str(path)
bpy.ops.render.render(write_still=True)
if not path.is_file():
    raise RuntimeError("Missing render output")
print("ARCUS_JSON " + json.dumps(dict(blender=bpy.app.version_string, camera=camera,
      frame=scene.frame_current, output=str(path), engine=scene.render.engine)))
