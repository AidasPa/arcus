---
name: arcus-delivery
description: Prepare airport scenery for MSFS, unwrap or atlas export copies, check LODs and package contents, or diagnose differences between Blender and the running simulator.
---

## Follow one asset end to end

Identify the target, project revision, build tools and exact package being tested. Start with a distinctive building, an open fence and a marked paved junction if the change spans the whole field. Trace each from its scene object to its exported asset, placement, referenced textures, compiled files and installed view. Find the first stage where the feature differs.

1. Work on an export copy. Omit tracing planes, placeholders and evidence. Check transforms, evaluated modifiers, winding, smooth and hard edges, UVs, duplicate surfaces, material assignments and external image paths. Round-trip a corner away from the origin to catch a wrong heading.
2. Separate unique artwork and survey colour from repeating detail. Set texel density by viewing distance. Pack compatible charts with padding, preserve physical repeats and test reduced mip levels for bleeding. Bake unsupported procedural effects and inspect the baked result. Keep source maps separate. Check [material conventions](../../../docs/materials.md) before target packing.
3. Compare exported asset and material counts with the scene inventory. Inspect an export independently. Check each level of detail for retained silhouette, position, normals and texture bindings. Trace ground layers and decals separately from building meshes.
4. Identify SDK source, compiled package and installed revision separately. Check build logs, layout, version, references, texture sizes and missing files. Use [package checks](../../../docs/toolbox.md#check-delivery) when appropriate. A source archive still needs a target build.
5. In the simulator, revisit the same feature close up, from the cockpit and on approach. Inspect both sides of fences, distant disappearance, duplicated stock buildings, underlying pavement, vegetation intrusion, lighting and terrain contact. Verify the active package and any exclusions before expanding their area. Check neighbouring scenery after changes.

Report the highest verified stage for each affected asset, the first mismatch, supporting file or view and outstanding checks. If simulator access is unavailable, state exactly which checks remain. Link any requested deliverable to its tested revision.
