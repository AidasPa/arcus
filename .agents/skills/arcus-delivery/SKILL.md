---
name: arcus-delivery
description: Prepare airport scenery for MSFS, unwrap or atlas export copies, check LODs and package contents, or diagnose differences between Blender and the running simulator.
---

## Choose the output

For an editable SDK project, return the project XML, package definitions, referenced sources and build notes. For a shareable Community ZIP, locate the requested successful build, verify its package folder, manifest, layout and texture files, then archive that folder and check the ZIP and checksum. Label any difference between the latest source and the packaged revision. Use [live iteration](../arcus-msfs/SKILL.md) for an active DevMode session.

## Follow one asset end to end

Record expected textures and UV sets from the artist scene. Follow [the lost texture check](../../../docs/first-scene.md#catch-lost-textures) on the actual glTF. Inspect `review` or `source_review` for flat models and missing UV sets. An export that silently discarded all bindings can still pass every referenced-file check.

Identify the target, project revision, build tools and exact package being tested. Start with a distinctive building, an open fence and a marked paved junction if the change spans the whole field. Trace each from its scene object to its exported asset, placement, referenced textures, compiled files and installed view. Find the first stage where the feature differs.

1. Work on an export copy. Omit tracing planes, placeholders and evidence. Check transforms, evaluated modifiers, winding, smooth and hard edges, UVs, duplicate surfaces, material assignments and external image paths. Round-trip a corner away from the origin to catch a wrong heading.
2. Separate unique artwork and survey colour from repeating detail. Set texel density by viewing distance. Pack compatible charts with padding, preserve physical repeats and test reduced mip levels for bleeding. Bake unsupported procedural effects and inspect the baked result. Keep source maps separate. Check [material conventions](../../../docs/materials.md) before target packing.
3. Compare exported asset and material counts with the scene inventory. Inspect an export independently. Check each level of detail for retained silhouette, position, normals and texture bindings. Trace ground layers and decals separately from building meshes.
4. Identify SDK source, compiled package and installed revision separately. Check build logs, layout, version, references, texture sizes and missing files. Use [package checks](../../../docs/toolbox.md#check-delivery) when appropriate. A source archive still needs a target build.
5. In the simulator, revisit the same feature close up, from the cockpit and on approach. Inspect both sides of fences, distant disappearance, duplicated stock buildings, underlying pavement, vegetation intrusion, lighting and terrain contact. Verify the active package and any exclusions before expanding their area. Check neighbouring scenery after changes.

Report the highest verified stage for each affected asset, the first mismatch, supporting file or view and outstanding checks. If simulator access is unavailable, state exactly which checks remain. Link any requested deliverable to its tested revision.

## Distance and package size

Use the [performance comparison](../../../docs/production.md#performance-and-delivery) to compare asset costs offline. Use stationary views only for requested live measurements. Check [airside placements](../arcus-airside/SKILL.md) and [light anchors](../arcus-lighting/SKILL.md) after regrouping objects or simplifying geometry.

- Compare fixed views on either side of each LOD switch. Identify the first distance or screen size where a visible part vanishes. Compare the exported model definition, placement, bounds and actual geometry at each LOD. Check a distant windsock, tower cab, fence and small lights individually when relevant. Keep their origins stable. Check both sides of thin geometry.
- Group the largest files by material and use. Share measured repeat maps, instance matching fixtures and deduplicate identical assets before reducing detail. Preserve different normals, UVs, emission, lettering and finishes. Give high resolution to intersecting paved areas and thin decals. Compare a representative reduced turf page at distance before changing all the pages.
- Recheck the same compiled view and log the size, file count and visible change. Keep compressed download, installed footprint and runtime performance as separate observations.
