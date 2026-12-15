---
name: arcus-exclusions
description: Diagnose and remove unwanted MSFS scenery in a selected area. Use for vegetation exclusions, trees in clearings, grass on concrete, duplicate buildings, TIN, stock pavement, decals, windsocks or overlapping lights.
---

## Identify what is drawing

Start with the reported position, reference date and a view outside the affected area. Check the [mounted revision](../arcus-msfs/SKILL.md) and allow scenery to load. Compare the authored placement list, vegetation instances, underlying imagery and other active packages. A tree can be a spawned instance, a placed object, a custom mesh or a shadow in the photograph.

| Source | Edit to test |
| --- | --- |
| Spawned trees or shrubs | Trace the cleared area with a dedicated [Polygon](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/polygon-objects/). Under Vegetation Override, enable the mask override and select Exclude. Keep pavement materials on their own geometry. |
| Placed Tree Objects from an earlier package | Use an [ExclusionRectangle](https://docs.flightsimulator.com/msfs2024/retail/devmode/editors/scenery-editor/objects/exclusionrectangle-objects/) with `excludeTreeObjects`. Rectangles follow latitude and longitude. Check the corners for spill and split irregular areas if necessary. |
| Custom vegetation or grass | Inspect the project's instancer, painted masks and grass cards. Clip at paving, pads, paths and light bases. Check simulator grass separately. |
| Generated building or photogrammetry | Check the polygon's building categories and TIN separately. Compare adjacent roofs and terrain with the [airport replacement guide](https://docs.flightsimulator.com/msfs2024/retail/samples-tutorials/tutorials/creating-or-replacing-an-airport/). |
| Stock objects, projected surfaces or decals | Select the matching rectangle category, such as `excludeLibraryObjects`, `excludeProjectedMesh` or `excludeDecal`. These rectangles affect earlier packages. Resolve same-package duplicates at their source. Inspect later packages separately. |
| Repeated airport paint, lights or windsocks | Compare native airport visuals, custom placements and automatic wear. Check for a second emitter inside a custom housing. Preserve routing, parking, starts and threshold data when editing the visual layer. |

## Test the boundary

1. Draw the requested cleared footprint in project metres. Include gaps between fields and outlying equipment if the references show them clear. At CYPK the VOR centre lay outside the airport boundary. A set of individual crop masks left a gap there.
2. Overlay the exported exclusion coordinates back on the survey. Check the centre, corners, narrow corridors and control points just outside the edge. For a large authored area with confirmed continuous coverage, use a continuous vegetation mask and keep building exclusions independent.
3. Change one source at a time. Rebuild and inspect compiler messages for rejected flags. Check the same view on the ground and on approach after reload. Confirm the intended trees, grass, lights and neighbouring scenery remain.

Return the affected layer, mask extent, inside and outside comparison and remaining uncertainty. If only the geometry was checked, describe its coverage and leave visibility open.
