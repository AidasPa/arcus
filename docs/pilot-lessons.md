# Scenery field guide from the CYPK pilot

Use the symptom closest to the current task. For a whole-field rollout, a useful trial area is a paved junction with paint, turf, a light and a nearby asymmetric building. At CYPK, a successful building preview concealed missing ground, incorrect headings and lost materials.

The figures below describe the pilot. Choose tolerances, dimensions and budgets for the new site. Keep its evidence, geometry and outputs in a separate project. Arcus needs no airport-specific files.

## Find a problem by symptom

| What you see | First comparison | Where to work |
| --- | --- | --- |
| A building fits the map but looks wrong from the apron | Check the capture date, face direction, wall setback and roof overhang. Look in the background of photos of neighbouring aircraft and buildings. | [Reference research](../.agents/skills/arcus-references/SKILL.md) and [architecture](../.agents/skills/arcus-architecture/SKILL.md) |
| A placement has the right centre but faces the wrong way | Project a doorway and an off-axis corner through export. Check local axes, north reference and rotation sign. | [Survey](../.agents/skills/arcus-survey/SKILL.md) |
| The entrance, ramp or stand floats | Section the terrain through the contact. Compare the modeled slab thickness, side faces, path and actual grade. At a slipway check the shoreline end and surface material independently. | [Site](../.agents/skills/arcus-site/SKILL.md) |
| A logo vanishes or a fence looks empty | Inspect the exported image binding, alpha mask, UVs, back face and smaller mip levels. Keep flat symbols in the artwork. | [Materials](../.agents/skills/arcus-materials/SKILL.md) |
| A marking is doubled or one stand is bare | Inventory every stand, parking symbol, helipad and hold. Check original imagery, native drawing, custom paint and overlaps independently. | [Ground](../.agents/skills/arcus-ground/SKILL.md) |
| The pavement looks flat, striped or grainy | Compare survey RGB outside joint masks. Toggle detail colour and normals separately. Compare the band spacing to the scan repeat. | [Paving](paving.md) |
| The review shows different angles or old art | Reopen the saved revision with its linked plates and maps. Compare camera names, settings and input hashes with the accepted set. | [Review](../.agents/skills/arcus-review/SKILL.md) |
| Trees remain around a clearing | Plot the actual clearing against the exported mask. At CYPK the VOR centre was about 141 m outside the airport exclusion. Check the settled view before enlarging it. | [Exclusions](../.agents/skills/arcus-exclusions/SKILL.md) |
| Reload shows the old layout | Compare the source and open project paths on the simulator PC. One CYPK placement correction reached the host while the editor still referenced its predecessor. | [Live iteration](../.agents/skills/arcus-msfs/SKILL.md) |
| Buildings load but all ground detail is missing | Compare compiled texture files with the layout. One build produced both BGLs and omitted all 34 ground textures from the layout. | [Delivery](../.agents/skills/arcus-delivery/SKILL.md) |
| A windsock or building vanishes on approach | Follow its placement ID to the model, each LOD, bounds, origin and final silhouette. Compare saved near and far views on both sides of the LOD switch. | [Distance checks](../.agents/skills/arcus-delivery/SKILL.md#distance-and-package-size) |
| Approach lights appear twice or float | Compare native emitters, modeled housings, day and night renders, and stock placements. | [Lighting](../.agents/skills/arcus-site/SKILL.md#lighting-pass) |
| The download grows without a visible gain | Compare packed source, compiled ZIP and extracted sizes separately. Identify repeated maps and pages spent on low-detail areas. | [Distance and package size](../.agents/skills/arcus-delivery/SKILL.md#distance-and-package-size) |

## 1. Establish the survey and coverage

1. Pick a survey date. Record capture date, evidence ID, permitted uses, resolution, coordinates, projection and vertical datum. A recent article reused a much older photo at CYPK. Keep later construction on a separate layer. Save viewer-only sources as links. See [imagery](imagery.md).
2. Subtract one declared origin to get local east, north and up in metres. Lock a north-up orthophoto to its **outer bounds**. For a raster with square pixels of side `s`, pixel centre `(column, row)` maps to `(west + (column + 0.5) × s, north − (row + 0.5) × s)` before subtracting the origin. Check two far-apart controls and a third off-axis point. Round-trip a door on one side of a building through export. A heading error moved a pilot feature about 58 m despite a correct anchor.
3. Keep the tracing plane at zero, with survey elevations and raw points independently switchable. Exclude reference planes, guides and placeholder volumes from exports. Check terrain contact separately at thresholds, steps, tie-downs and sloping ramps.
4. Track each façade by building ID and facing, including doors, signs, returns and access paths. Record measured, inferred and invented features separately. Leave obscured observations blank. Of 236 pilot elevation checks, 199 lacked directional evidence. A good roof fit said little about the windows. Compare roof heights against interior scan returns, report unmatched rays and inspect outliers before changing walls. See [modeling](modeling.md).

## 2. Trace paint before adding wear

Keep the unmodified plate for measurement. In a derivative, mask aircraft, shadows, light footprints and any paint or cracks being replaced. Check the donor area before filling a hole. One cleanup copied a second stripe onto a runway.

* Define an axis along each strip and measure in metres along and across it. Distinguish pavement ends from displaced threshold bars. Count individual narrow stripes inside broad markings. Check each hold, break, turn, dashed return, stand T and wheel stop against the plate. A routing line is a poor paint template.
* Locate stripe endpoints at the local half-contrast transition. Sample several transverse profiles along each group and check peak count, spacing and offset. At CYPK, 193 visible endpoints agreed with the 7.5 cm imagery within 22 cm. One hidden endpoint remained inferred. This measures registration against the tracing source, with no independent accuracy claim.
* Estimate white paint strength per group in linear light with `clamp((paint − nearby pavement) / (fresh white − nearby pavement), 0, 1)`. Skip occlusions, saturation and weak denominators. Interpolate along the stripe. Use observed colour directly **or** blend fresh white once with that strength. Doing both fades it twice. Preserve fully painted areas when adjusting worn ones.
* Intersect paint with exposed turf, curbs, vehicle footprints and conflicting paint. Sample across joins to catch double lines from duplicate route sets. Check intentional crossings separately. Aim a low camera at lettering and fine stencils.

## 3. Separate scale, location and material

The pilot’s 1,554 integrated 4K tiles produced a roughly 23.8 GB SDK archive. The layered 0.4.9 archive was 2.53 GB. Its compiled ZIP was 1.55 GB and extracted to 3.68 GB. Track these sizes separately. Source resolution alone cannot predict sharpness in terrain rendering.

| Layer | Reusable method | Failure to check |
| --- | --- | --- |
| Site colour | Bake unlit, cleaned survey colour and broad transitions. Preserve full-colour turf. Increase resolution where actual pavement polygons intersect the frame. | Replacing field colour with a two-colour brightness ramp erased detail. Sunlight in the bake changes the result under new lighting. |
| Surface detail | Repeat the original scanned colour, normal and roughness at a common metric origin across frames. The pilot used a 2 m asphalt repeat at 4096². | Sampling tiny stones once per aerial pixel produced speckle. Artificial noise lost the stone shapes. A repeating 1.96 m band implicated the 2 m normal map. Compare individual channels under opposite grazing lights and at reduced resolution. |
| Edges and joins | Form the union of paving before finding turf-facing edges. Keep internal material boundaries separate. Follow all sides of a patch, including short ends. | Feathering every polygon created pale strips through intersections. Tile boundaries made false joints. Test each expected perimeter against the exported seam footprint. |
| Repairs and markings | Use separate transparent films for paint, tar, oil and rubber. Trace the actual repair past crossings. Give sealant its own relief and roughness. Keep construction seams thin and subtle. | Check for duplicate traces in the underlying image, missing ends, default wear over paint and tyre streaks on unrelated surfaces. |

Compute base pitch as `span / (pixels − 2 × gutter)`. A 76 m frame at 4096 with 16 pixels on each side gives 18.70 mm per usable pixel. The shared 2 m scan gives 0.488 mm per source texel. Compare adjacent frames at **the same ground positions and pitch**, including different resolutions. Ignore empty coverage and report outliers as well as averages. A repeating-map border check alone misses these problems.

### What changed in the 0.5.3–0.5.6 ground studies

The working SDK used 362 sections split into 940 charts on 54 colour pages. The pilot grouped pavement by surveyed edges and changes of direction. It aligned each chart to its course at 54 pixels per metre and snapped the padded bounds to whole 2 m scan repeats. Geometry and texture packing introduced extra boundaries. Only selected physical transitions received joints. A narrow transverse repair needed its two witnessed long edges. Its inferred shoulder ends did not justify additional tar.

The dark asphalt initially had much weaker chip detail than the repair strip. Strengthening the scan helped. Smoothing 88% of the local survey signal toward a broad average in 0.5.4 erased the runway wear and changed the character of the pavement. Partial restoration in 0.5.5 still removed evidence. In 0.5.6 the cleaned 0.5.3 colour returned at full strength with no extra grain baked into the base. All 54 pages matched outside the joint masks. This preserves source imperfections too. Fix a confirmed ghost in a separate registered cleanup step with an explicit mask.

* Keep the material opaque. Blurry survey blocks can already be present in its base colour. Inspect the base, detail colour, normal and roughness separately. In the pilot the chip layer came from a 4K scan repeated every 2 m, with the same offset across all maps. Check tangent handedness after rotating or reflecting UVs.
* Keep repairs, tar, paint and dust independently editable. For a redundant dark trace check both adjacent banks before lifting a trough. A tonal step on one side may be genuine. Exclude masked objects and existing films when interpreting deposits. Separate evidence of a stain from speculation about its age or cause.
* The original comparison set comprised four perspectives, five close-ups and four earlier pavement studies. A reported problem crop identifies a location. Preserve all approved cameras in the next batch. Check a crossing at distance, a dark patch against its neighbour and a tight view of the same joint near paint. Save PNG masters and compress review copies directly from them.

The [portable ground workflow](paving.md) implements the reusable single-frame steps. The full airport atlas layout, survey records and camera locations stay with the project. The 0.5.6 inspection used Blender previews of staged sources. It established no new simulator result.

## Audit night lighting against the actual fixtures

The CYPK review reported displaced emitters at buildings and poles. The preview exporter selected fixtures by object names and lens materials, then grouped some twin heads by the sign of a local coordinate. That assumes a pivot between the heads and a predictable local axis. A successful count can still hide a missed wall fixture, two swapped heads or an offset introduced during placement. The precise cause in the mounted build remains unconfirmed.

Carry a named point and aim per optical head through the full placement transform. Compare independently read-back emitter coordinates with the evaluated lens on the integrated model. For the [fixture audit](../.agents/skills/arcus-lighting/SKILL.md), include both sides of rotated buildings, multiple heads on a pole and the boundary between export cells. Verify the lit result at night in the simulator.

## 4. Inspect the exported model

* Keep material masters independent. Preserve shader UVs and make a separate padded bake UV on a copy. Check overlap, tiny faces, mirrored transforms and missing images. Follow the correct [material packing path](materials.md) for each target. Test normal direction with a known raised feature.
* Inspect albedo, normals, tangents, roughness, opacity and emission after reimport. A flat colour dropped weathering on containers. A uniform transparent panel made fencing disappear. Use a double-sided cutout for wire, inspect both faces and check distant models for solid proxies. Preserve the fade around light bases and clip grass against the steel cover.
* Keep artist corner normals on curved parts. Smooth across compatible edges while retaining hard rims, caps and panel folds. Recompute tangents after normal or UV changes. Restoring full close-up geometry fixed a blue lens simplified to 10% of its original mesh. Test silhouettes and object origins through every level of detail.
* Deduplicate only when every relevant attribute agrees, including UVs, normals, colour, material and light behavior. Reuse maps before reducing visible detail. Keep signs and unique artwork independent.

## 5. Prove what shipped

Give each parallel task a distinct output directory. Use one integration pass. Keep revision, source hashes, parameters, seed, tool versions and named cameras together. Invalidate cached tiles and seam results when their inputs change. Reopen the saved copy and compare a registered overhead crop, an eye-level view, grazing light, a distant approach and night lighting. Keep showcase renders separate from these repeatable checks.

| Checkpoint | Evidence to retain |
| --- | --- |
| SDK source | Version, placement-to-model IDs, resolved glTF images and buffers, map dimensions, missing assets, archive hash and included credits. Label split patches explicitly. |
| Compiled package | Compiler logs, matching version, expected BGLs and actual texture dimensions and mip levels. A pilot build produced both BGLs while omitting ground textures from the layout. For a Community ZIP check one package folder, manifest, layout paths and sizes, CRCs and hash. |
| Mounted revision | Verify the active package and rule out older copies. Inspect the same locations, camera and lighting. Compare stock and custom buildings, signs, vegetation, grass, wear and lights separately. Count active lights against modeled housings to catch duplicated approach aids. |

Keep taxi routing, parking, starts and threshold data independent of visual replacements. The pilot suppressed duplicate threshold paint by omitting functional displacement records in a preview. That can change AI and flight-planning behavior. Preserve original data and flag that compromise for resolution before release.

Report the latest editable scene, render, SDK source, compiled package and visually checked revision separately. A newer export can coexist with an older installed build. Local checks are portable. Compilation and simulator appearance still need the target environment.
