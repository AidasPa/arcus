---
name: arcus-ground
description: Build and repair surveyed ground polygons for runways, taxiways, aprons and roads. Use for blurry or flat asphalt, visible tile squares, pavement seams, painted markings, rubber, dust and cracks.
---

First use [reference research](../arcus-references/SKILL.md) to find **this airport's** JetPhotos images and timestamped taxi, rollout and apron footage. Do this even with a complete orthophoto. Match each surface and transition to a location and date. Follow the [1:1 close-up workflow](../../../docs/paving.md#match-the-real-surface-up-close) to establish physical scale and ground-level appearance. Ask for specific remaining gaps. Keep the original survey untouched.

## Build by physical feature

1. Trace distinct pours, repairs, shoulders, holes and changes in paving direction. Resolve overlap so the exposed surface has a single owner. Give each material change an evidence ID. Preserve elevation breaks such as a raised concrete lip, including its side, ramp and terrain contact.
2. Keep the cleaned survey as opaque site colour. Retain local hue, streaks, staining and patch contrast. Remove only documented transient objects and duplicate paint in a separate cleanup pass. Save the cleanup mask. Preserve every cleaned RGB pixel outside selected joint masks.
3. Give each course a separate metric detail UV. Orient a measured seamless scan with the paving direction. Carry the origin through cuts. Use centred colour variation for stone detail with corresponding normals and roughness. Compare dark and light courses under the same light. A larger image alone cannot fix a wrong repeat scale.
4. Trace physical joints at the witnessed width, including visible ends and returns. A construction joint may need only a narrow recess and slight edge wear. Use a separate sealant texture for documented tar. Keep atlas cuts, raster edges and artificial crop boundaries invisible.
5. Reconstruct paint from measured paths, widths, gaps and endpoints. Count every stand marking, threshold group and helipad symbol. Trace wear from the source and apply opacity once. Keep rubber, oil, dust and crack repairs independently editable. Clip to supporting surfaces and check for duplicate shadows or ghost lines.

## Check a specific area

- **Runway or taxiway** — compare widths and gaps across a straight and a turn. Check dashed starts, short ends, hold bars, arrows and touchdown scuffs. Keep rubber in the observed wheel paths. Look for native paint and automatic wear under the custom layer.
- **Apron or car park** — trace each bay individually, including accessible symbols, lettering, stand identifiers, tie-downs and service paths. Check edge crossings and line overlaps against the photo. Keep paint clear of raised objects.
- **Shoulder or grass** — form the union of paving before finding the outer edge. Distinguish internal material joints from the turf transition. Clip grass at concrete, steel covers and fixtures. For stock scenery bleed use [exclusions](../arcus-exclusions/SKILL.md).

## Diagnose before changing the material

| Symptom | Isolate and inspect |
| --- | --- |
| Uniform grey | Compare the base alone with the cleaned survey. Look for colour averaging, an opaque grey detail layer or lost UVs. |
| Grain on dark asphalt | Disable detail channels one at a time. Compare real stone size, normal contrast and texture filtering with a known good course. |
| Squares or soft repeats | Follow the same world point across a tile cut. Check gutters, UV origin, mip levels and any duplicate underlying imagery. |
| Paint disappears at a low angle | Compare the colour pass with the lit pass. Check gloss, surface overlap and worn alpha before changing paint colour. |

Return the evidence IDs, timecodes and matched close-up comparisons by finish, an overhead trace comparison, a pixel check outside the seam mask and [matched views](../arcus-review/SKILL.md) at detail, taxi and wider distances. Check the full approved set for material revisions. Report which lines and finishes remain estimates.
