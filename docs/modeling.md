# Modeling buildings from reference images

**Make dimensions and camera matches the editable inputs.** For a hangar, a measured footprint, a roof profile and a list of openings are more useful than a dense mesh inferred from one photo. Codex can propose edits to those inputs, regenerate the shell in Blender and compare the result with independent views. An artist can keep hand-modeled details through every rebuild.

See [portable setup](setup.md), [survey checks](toolbox.md#survey-and-views) and [pilot observations](pilot-lessons.md).

## Choose the method by the available evidence

| Evidence cleared for modeling | Method | What to keep |
|---|---|---|
| Footprint or plan plus an elevation | Build a dimensioned shell and add door bays, roof overhangs and service annexes as separate parts. | Footprint, eave and ridge heights, façade coordinates, evidence per value. |
| One perspective photo | Find two orthogonal families of parallel lines along the building. Fit vanishing points, a ground origin and a known length. Rectify each planar wall separately. | Camera estimate, wall proportions and observations. Leave hidden depth and rear openings unknown unless constrained elsewhere. |
| Several unrelated photos | Match each camera independently against shared measured corners. Separate capture dates if the building changed. | Per-image camera, confidence and residuals. Avoid combining renovations into one building. |
| A coherent series of overlapping photos | Recover cameras and sparse points with COLMAP. Scale and orient them against surveyed controls. Fit planes and lines to guide clean topology. | Camera poses, control distances, residuals and a separate reference cloud. |
| Classified LiDAR and footprints | Clip to the roof, reject trees, fit roof planes and subtract a local ground plane. Check datum and acquisition date. | Heights and pitch with sample counts and fit error. Keep roof outlines distinct from wall footprints. |

Follow the [imagery guide](imagery.md) first. Viewing access alone does not establish permission for tracing, automated analysis, model derivation or texture projection.

## Build and review

1. Select references from the airport project’s catalog. Record each supported dimension in the existing asset notes with its value in metres, uncertainty, evidence IDs such as `commons-123`, and basis (measured, inferred or invented). Store image landmarks in pixels against an identified image size and orientation. Keep guesses explicit.
2. Use a local east, north, up frame. Store the geographic anchor and vertical datum outside mesh coordinates. Set one Blender unit to one metre. Define each building origin on the ground and store placement and heading separately. Preserve a stable origin across levels of detail.
3. Have Codex propose a small spec diff. Validate that openings fit within façades, bay widths sum correctly and ridge height agrees with pitch. Regenerate only a dedicated generated collection. Maintain separate artist overrides, camera references and export copies.
4. Use reusable [Geometry Nodes instances](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/instances.html) for repetitive bays, frames and vents. Model silhouette changes first. Put panel ridges and screws into tileable normals or trim sheets where resolution permits. Preserve consistent physical UV scale at the [ground interface](materials.md).
5. Render matched cameras, elevations and an overhead silhouette. Overlay projected roof corners and opening edges on the original images where permitted. Record median and worst held-out error in pixels and as a fraction of image width. Diagnose systematic shifts as camera or scale issues before editing geometry. Without an independent check, flag the result as provisional.
6. On an export copy, evaluate modifiers, check normals, UVs, texture paths, degenerate triangles and duplicate faces. Report triangle, vertex and material counts by LOD. Simplify small hardware first, then collapse recesses and preserve the roof silhouette. Validate screen-size transitions later using [MSFS modeling guidance](https://docs.flightsimulator.com/msfs2024/retail/models-and-textures/modeling/modeling-technical-information/). A local Blender preview establishes appearance only.
