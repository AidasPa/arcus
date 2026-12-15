---
name: arcus-lighting
description: Build and audit day and night lighting in Blender and MSFS. Use for misplaced building or pole emitters, apron floods, illuminated signs, taxi lights, runway lights, duplicate PAPIs and missing or floating night effects.
---

## Match lights to fixtures

Work across the requested extent. Inventory wall packs, door and canopy lights, lit windows and signs, poles, apron floods, beacons, obstruction lights and [airside systems](../arcus-airside/SKILL.md). For runway systems, first verify the [published configuration for each end](../arcus-airside/SKILL.md#identify-the-system-at-each-runway-end). Check daylight photos for mounts and night evidence for which lamps operate, where they aim and what remains dark.

Give each fixture and each head a stable ID. Match the physical housing, luminous lens, light cast onto nearby surfaces and native simulator source separately. Record intentionally unlit housings and emissive-only surfaces. For native systems check the [MSFS light objects](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/light-objects/) and [light rows](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/lightrow-objects/) already in the airport. Assign a single owner for each intended effect.

## Attach and aim

1. In the source model, place a named attachment point at the optical centre of each lens. Align its forward axis with the lamp's aim. Parent it to the actual head or its moving assembly. Preserve each head on twin poles, tilted floods, recessed soffits and rotated or mirrored buildings. A pole base, object origin, cell centre or shared material is insufficient to locate a lamp.
2. For an existing mesh without anchors, isolate the individual lens faces in the evaluated instance. Check the centre and outward direction in front and side views. Flag ambiguous grouping for inspection. Avoid grouping heads by positive or negative coordinates, which breaks when the pivot changes.
3. Derive the emitter from the evaluated attachment transform. Store any deliberate clearance along the lens axis in local metres. Keep visible emission on the glass. A light source slightly forward of its housing may prevent self-occlusion. Check for light leaking through the wall or canopy.
4. At export carry each instance's complete parent transform. In one coordinate system, compute `world_head = world_fixture × local_head`, then `cell_head = inverse(world_cell) × world_head`. Apply the target coordinate conversion once. Transform positions as points and directions without translation. Normalize directions and verify the exporter's light axis. Check negative scales and any terrain offset applied after placement.

## Prove alignment before tuning brightness

- Draw a marker at every lens and a ray along its aim. Solo lamps by building, pole and fixture ID. Compare front, side and overhead views with glare reduced. A pool of light on the ground cannot establish where the emitter sits.
- Read the actual exported nodes and placements back into the survey frame. Compare the emitted centre against the intended lens plus documented offset. Record horizontal and vertical error, angular difference and unmatched, duplicate or orphan IDs. Use tolerances justified by lens size and source precision. Review every outlier. Include a rotated building, a twin head and a cell boundary when present.
- A common displacement suggests a parent or cell transform. An error that rotates with a building suggests a local pivot or axis. A vertical error that changes with terrain suggests duplicated elevation or a wrong grade reference. If only distant lights move, compare LOD anchors and bounds.
- Repeat the same cameras in daylight, dusk and darkness after [building and mounting](../arcus-msfs/SKILL.md). Check lamps against housings from two directions. Inspect spill on pavement and walls, glare, colour, switching, duplicate native emitters and distance transitions. Verify both runway approaches and taxi directions where applicable.
- Tune intensity, spread and range after alignment. Use emissive materials for distant visible faces when they require no local spill. Preserve the verified placement of every retained source.

Deliver the fixture-to-emitter comparison, unresolved IDs and matched views. State which checks ran in Blender, on the export and in the mounted simulator. Daytime geometry alone leaves night lighting unverified.
