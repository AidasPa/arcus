---
name: arcus-review
description: Review airport scenery changes, reproduce saved Blender cameras, make cinematic or diagnostic views, compare revisions and compress proof images under a size limit.
---

## Preserve the comparison

Match the views to the requested scope. For an airport review cover arrivals, runway exits, taxi routes, aprons, airside and landside elevations and surroundings. Use [lighting checks](../arcus-lighting/SKILL.md) for day and night pairs and [asset counts and fixed views](../../../docs/production.md#performance-and-delivery) for performance comparisons.

1. Find the approved camera list and last accepted revision in the airport project. Record names, order, transforms, lens, framing, render size, light, exposure and colour transform. Treat incoming screenshots as defect references. Keep new angles in a separate list unless the user changes the approved set.
2. For a new set, include context, a normal operating viewpoint and a close detail. Pick views that reveal the actual feature, such as an oblique showing both sides of a repair. For presentation, vary subjects and viewpoints while keeping the subject readable. Keep diagnostic overlays separate.
3. Render from a reopened copy of the saved scene. Check packed images or relative links and enabled collections. For batch scripts run Blender with `--background --factory-startup --disable-autoexec --python-exit-code 1` before `--python`. Write to a new revision folder. For material revisions reproduce the entire approved set.
4. Match output names and dimensions to the expected views. Inspect the images at full size and as a set. Compare with the same camera from the previous revision and the source evidence. Check silhouette and contacts, survey colour, texture scale, seam placement, marking contrast and visibility at distance. Recheck adjacent areas after a fix.
5. Keep lossless masters. For a size cap, compress copies in parallel to a separate directory, preserving names and dimensions. Confirm every file decodes and is strictly below the requested byte limit. Report any exceptions. The [proof helper](../../../docs/paving.md#preserve-the-camera-set) accepts a renders-only folder of opaque RGB PNGs.

Return links to the views, the revision and Blender version, the expected and actual frame counts, and remaining issues by camera. Distinguish a local render from a [simulator check](../arcus-delivery/SKILL.md).
