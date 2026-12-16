---
name: arcus-architecture
description: Reconstruct or correct airport buildings in Blender from footprints, photos, plans and height data. Use for reference matching, roof profiles, hangar bays, terminal façades, tower stairs and architectural detail.
---

## Read the building

Inventory all structures in scope, including annexes and service buildings. Match footprint IDs to scene objects and track roof and elevation coverage independently. Use the [height workflow](../../../docs/modeling.md#verify-building-heights) to verify the blockout, then inspect the assembled model against independent views.

Start with the local frame, target date, artist file and coverage by face. Use [reference research](../arcus-references/SKILL.md) for missing views. Ask for a specific angle or known length if it would settle a disputed dimension. Use the [modeling guide](../../../docs/modeling.md) for the available evidence.

Draw a quick plan with a fixed corner, axes and named elevations. For each wall, record distance along it from a named corner and height above grade. List bays, recesses, canopies, sill and head heights, roof breaks and the evidence for each. Record measured, inferred and invented values separately. A solid placeholder can close an unseen wall. Keep its openings unknown.

## Match the large shapes first

Use the [worked hangar](../../../docs/first-scene.md#from-a-footprint-to-a-finished-shape) for a concrete example of local coordinates, roof sections, recessed bays, threshold slopes and saved cameras. Source the actual dimensions from this airport.

1. Work on a copy. Keep the artist's work separate from a replaceable generated collection. Use one stable local origin and editable inputs for footprint, roof levels, overhangs and openings.
2. Match each photo independently. Fit verticals and receding roof or pavement lines, then use surveyed corners and a known length to solve framing and scale. Rectify one planar wall at a time. Set back a recessed door using a return view. Reserve a landmark or second view for checking.
3. Compare a plain shaded shell with the plan, roof silhouette and reference cameras. A mismatch across the whole frame calls for checking the camera and scale. A single projecting corner suggests an annex, setback or overhang. Correct the shell before adding trim.
4. Lay out each elevation independently. Check that bays plus margins span the wall. Instance confirmed repeats and keep exceptions editable. For a hangar, check the clear opening and door tracks against the office wing. For a tower, align landing heights to doors, preserve open space under stairs and check the cab overhang. For a terminal, trace the public entrance and apron façade separately.
5. Add depth where it casts a visible shadow or changes the outline. Check roof finishes, flashing, downspouts, soffits, glazing divisions and threshold contact. Use [materials](../arcus-materials/SKILL.md) for rib spacing, signs and shallow relief. If interiors are unseen, use restrained glazing and flag the omission.

## Check the result

Overlay the roof and opening edges on permitted references. Report the worst held-out discrepancy and image size, including which camera was used. Check from the apron and road at eye level for floating steps, paths ending short and mirrored details. Return the editable model, matched views and remaining assumptions per face. A single fitted view leaves the depth provisional.
