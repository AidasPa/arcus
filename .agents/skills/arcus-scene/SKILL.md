---
name: arcus-scene
description: Start a scenery project from georeferenced imagery or extend a Blender airport scene. Mosaic and tile orthophotos, align terrain and LiDAR, build footprint guides and massing, then develop the requested geometry and check its export.
---

## Choose the starting point

Read the airport brief, latest scene and survey first. Use the [worked example](../../../docs/first-scene.md) for a new site. For an existing scene reuse its anchor, units, grade convention and named cameras. Bring new references into a separate collection on a copy. Choose the steps that advance the requested work. A research pass can end with a coverage map. A modeling request continues past reference blocks into authored geometry.

## Establish the site

1. Use [references](../arcus-references/SKILL.md) to identify the target date, personal photos, plans and permitted survey sources. Ask about gaps that affect a decision. Retrieve original tiles with georeferencing and retain provenance. Check coverage beyond the requested edge.
2. Follow [survey](../arcus-survey/SKILL.md) for local metres, datum, residuals and independent controls. Prepare [tracing plates](../../../docs/first-scene.md#prepare-the-survey). Check a feature across a source boundary and across a new tile cut. Keep an overview and detailed crops as separate layers when memory is tight.
3. Place terrain and filtered returns in their own guides. Register footprints and check slab, eave and ridge levels. Carry uncertainties forward. In a new scene the optional `plates` and `scene` commands establish this frame. Reopen and inspect the saved file.

## Develop and verify

Turn each requested feature into editable geometry in its working collection. Follow the [hangar example](../../../docs/first-scene.md#from-a-footprint-to-a-finished-shape), [architecture](../arcus-architecture/SKILL.md) and [production inventory](../../../docs/production.md) for the relevant parts. Coordinate openings, terrain, pavement, equipment and light anchors at the same world positions. Preserve intentional empty areas. Compare the assembled result at the original camera positions.

For delivery, retain expected maps by asset and material before baking. [Trace them through export](../../../docs/first-scene.md#catch-lost-textures) and investigate unexpected flat materials even if the package compiles. Return the editable scene, survey index, transformed controls, named comparisons, remaining gaps and highest stage checked.
