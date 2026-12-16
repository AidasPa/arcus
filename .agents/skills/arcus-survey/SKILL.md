---
name: arcus-survey
description: Register orthophotos, site plans, terrain, roof heights and footprints in local metres. Use for a new airport base, scale checks, displaced features or heading errors.
---

## Establish the frame

For a mosaic, elevation guides or a fresh Blender file, use [arcus-scene](../arcus-scene/SKILL.md) and the [tile recipe](../../../docs/first-scene.md#prepare-the-survey).

Read the project's survey notes. Record source IDs, capture dates, projection, units, vertical datum, resolution and the chosen epoch. Separate later works and temporary objects. If a missing measurement matters, use [reference research](../arcus-references/SKILL.md) to request a plan or a known length.

1. Pick a stable site origin. Preserve the source coordinates and forward and inverse transforms. Use local east, north and up in metres in Blender. Record the heading convention and distinguish grid north from true north.
2. For a north-up raster, place its outside edges at the surveyed bounds. The centre of pixel (column, row) is (west + (column + 0.5) × pixel width, north − (row + 0.5) × pixel height), using positive pixel sizes. Use the source affine transform for a rotated image. Keep the tracing plane, terrain and raw points independently switchable.
3. Check two distant controls and a third off-axis feature. Hold back another point when available. Overlay the traces and report offsets in metres and source pixels. A uniform shift suggests an origin or pixel-centre error. A growing sideways shift suggests heading. Check transform and date before nudging individual assets.
4. Estimate roof levels from interior returns relative to nearby ground. Exclude trees, vents and edge spill. Split distinct roof planes. Record sample counts, spread and obscured areas. Eaves can overhang the wall footprint. Preserve independent grade samples at ramps, raised pads and doors.
5. Round-trip an asymmetric feature such as a side entrance through the placement transform. Check the side it lands on as well as its distance from the anchor.

For structures, follow the [height checks](../../../docs/modeling.md#verify-building-heights). Compare grade, slab, eaves and ridges per roof plane across the requested area.

Return the reusable frame, control overlay, residuals, dated layers and unresolved discrepancies in the airport project. Mark dimensions measured, inferred or invented with evidence and uncertainty. See [survey checks](../../../docs/toolbox.md#survey-and-views) for the optional helpers.
