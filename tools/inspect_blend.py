"""Print a read-only, evaluated mesh inventory in Blender background mode."""
import json
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector


def inspect(obj, graph, scale):
    evaluated = obj.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    try:
        points = [evaluated.matrix_world @ Vector(v) for v in evaluated.bound_box]
        extent = [(max(axis) - min(axis)) * scale for axis in zip(*points)]
        smooth = np.empty(len(mesh.polygons), dtype=bool)
        mesh.polygons.foreach_get("use_smooth", smooth)
        return dict(name=obj.name, polygons=len(smooth), smooth_polygons=int(smooth.sum()),
                    role=obj.get("role") if isinstance(obj.get("role"), str) else None,
                    hidden_in_render=obj.hide_render, world_bbox_m=[round(n, 5) for n in extent],
                    triangles=len(mesh.loop_triangles), uv_layers=list(mesh.uv_layers.keys()),
                    materials=[m.name if m else None for m in mesh.materials],
                    mirrored=evaluated.matrix_world.to_3x3().determinant() < 0)
    finally:
        evaluated.to_mesh_clear()


scene = bpy.context.scene
graph = bpy.context.evaluated_depsgraph_get()
scale = scene.unit_settings.scale_length if scene.unit_settings.system != "NONE" else 1.0
report = dict(blender=bpy.app.version_string, scene=scene.name, metres_per_unit=scale,
              cameras=sorted(o.name for o in scene.objects if o.type == "CAMERA"),
              meshes=[inspect(obj, graph, scale) for obj in bpy.context.view_layer.objects
                      if obj.type == "MESH"],
              missing_images=[img.name for img in bpy.data.images
                              if img.source == "FILE" and not img.packed_file and img.filepath
                              and not Path(bpy.path.abspath(img.filepath, library=img.library)).is_file()])
print("ARCUS_JSON " + json.dumps(report, sort_keys=True))
