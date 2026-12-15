# Ground polygons, detail and repeatable views

The cleaned survey owns the **site colour**. The repeat supplies **aggregate, surface relief and roughness**. Paving geometry sets the direction of each pour. Joints, sealant and paint have explicit paths or masks. This is the approach retained in the CYPK 0.5.6 working copy.

## Match the real surface up close

**Aim for a 1:1 match to the actual airport at ground level.** Start with [local photographs and video](imagery.md#airport-photography-and-video) before picking a scan or tuning the shader. The aerial survey fixes where the patch belongs. A close photograph can show whether the line between two pours is a fine saw cut, a wide sealed joint or just a change in colour.

1. Group the traced pavement by actual finish, age and repair history. Find a located JetPhotos photo or timecoded ground view for each distinct surface and transition. Record the patch ID, source, orientation and which features are resolved. Search for dry daylight and grazing views of the same area. Where the texture is unresolved, request a close photograph with a scale and flag the fallback as an estimate.
2. Match a known measured feature on the **same plane**, such as a surveyed paint stripe or cover. Rectify perspective using measured controls before using pixel ratios. A 150 mm stripe spanning 75 pixels in a rectified reference implies 2 mm per pixel there. A 4-pixel chip then spans about 8 mm. This example assumes a measured stripe. Never assume a standard stripe width or measure distant stones from compressed frames.
3. Match stone size distribution, exposed binder, grooves, repair edges, sealant width, paint thickness and chipping where visible. Set the scan repeat in metres. Check that a metre in the survey spans a metre on the exported mesh. Preserve local colour and the location of every witnessed repair. Inspect the base, detail and lit result separately to catch uniform grey, grain, exaggerated relief or a soft aerial layer showing through.
4. Reproduce the source angle, field of view, scale and comparable light in a separate diagnostic camera. Compare the permitted reference and render side by side at native resolution. Check the same joints and wear from taxi height and overhead, then repeat on the compiled surface where available. Keep the approved cameras intact. Record unresolved areas and measured differences. A crisp render alone cannot substantiate an exact match.

## Build one review area

Run these from the airport project with Arcus in a sibling directory. The example uses a local 8 × 8 m frame, a patch, a hole, two joints and one painted line. For a quick test with an invented flat survey, run the first command. Substitute a reviewed 8-bit RGB PNG and its registration for site work.

```sh
python ../arcus/arcus.py python -c "from PIL import Image; Image.new('RGB',(256,256),(107,109,110)).save('example-survey.png')"
python ../arcus/arcus.py ground build ../arcus/examples/paving.json example-survey.png build/paving-01
python ../arcus/arcus.py ground seams ../arcus/examples/paving.json --from-build build/paving-01
python ../arcus/arcus.py preview build/paving-01 ../arcus/examples/views.json build/review-01
python ../arcus/arcus.py inspect build/review-01/ground.blend
python ../arcus/arcus.py proofs build/review-01 build/share-01 --max-mb 5 --jobs 4
```

The first three steps and JPEG compression use the [portable dependencies](setup.md). Preview and inspection also need Blender. Each command that creates a folder expects a new destination. All input paths, including map paths in a recipe, resolve from the calling directory. Keep inputs, generated files and licensed masters in the project.

## Put a real scan on the pavement

The quick test runs without a scan. To add one, prepare a **seamless, aligned** albedo, tangent normal and roughness set from one approved source. Keep the physical width from the source. The example uses a two-metre scan with OpenGL normals.

```sh
python ../arcus/arcus.py surface detail build/asphalt --albedo masters/colour.jpg --normal masters/normal-gl.jpg --roughness masters/rough.jpg --metres 2 --convention gl --evidence scan-01
python ../arcus/arcus.py surface repeat build/asphalt/color.png --metres 2
```

Copy [paving.json](../examples/paving.json) into the project. Add this top-level member, then run the build and preview commands with that copy and new output directories.

```json
"detail_sets": {"fresh":"build/asphalt", "aged":"build/asphalt"}
```

* Use registered, square, power-of-two 8-bit PNG or JPEG inputs. Normal maps require RGB. Albedo and roughness accept greyscale or RGB. Use lossless data maps when available. The optional `--offset X Y` rolls every channel by the same integer texel offset. The pilot used 960 right and 1728 down for its fresh 4096² scan.
* Wrapped filters separate chip contrast from broad scan stains. Local energy controls the gain. The high-pass operation applies **only to the scan**. The ground bake does no colour grading, smoothing, artificial grain injection or imagery blending. The output colour and roughness are single-channel data maps centred near 128. The normal is unit length before quantisation, with DirectX Y polarity.
* The preview multiplies the linear survey colour by detail divided by 128, offsets roughness around 0.84 and converts DirectX normals to the Blender tangent frame. The recipe records the input hashes, evidence ID, pitch, slope gain and output hashes. Keep asset author, licence and source URL with the evidence ID. These are intermediate maps. See [packing distinctions](materials.md#two-distinct-export-paths) before target export.
* Materials without a detail set show the survey alone. The same folder can serve several materials. Use different sets for fresh and aged mixes when warranted. Do a second inspection at reduced resolution and under opposite grazing light to catch banding and shimmer.

## Build contract

| Input in [paving.json](../examples/paving.json) | Meaning |
| --- | --- |
| `survey` | Evidence ID, local east/north of the outer north-west corner, square metres-per-pixel pitch. Supply an opaque, north-up, cleaned RGB survey. Keep raw imagery separate. |
| `courses` | Ordered paving polygons. Each has a unique ID, evidence ID, material, outer `xy` and optional `holes`. Later polygons replace earlier coverage. A fully hidden course is an input error. |
| `heading_deg`, `origin_m`, `repeat_m` | Course angle counterclockwise from east, shared detail origin in local metres and fallback repeat width. An assigned detail recipe supplies its own width. |
| `joints` | Supply `between` with two IDs for the whole shared visible boundary, or `xy` for individual traced segments. Include ID, evidence, positive `width_m` and `strength` in (0,1]. Width and finish may be inferred. |
| `decals` | Optional ordered polygons with linear `rgba` in [0,1]. Use an optional `mask` path to an 8-bit grey PNG on the same survey grid. White preserves the specified opacity. Black removes it. Later films sit above earlier ones. |
| `patches` | Independent expected perimeters for `ground seams`. Include short ends and inner rings when supported. This check measures path coverage only. |

The builder triangulates exposed surfaces around holes and clips decals to their union. It never invents seams at crop boundaries, UV splits or heading changes. A centreline receives a dark core and feathered shoulder evaluated at pixel centres. Crossing paths take the larger attenuation once. For a partial join supply only the witnessed lengths. Avoid double-applying a seal already present in a film. Record the basis of each choice separately from the measured trace.

The output includes `ground.json` with local XY triangles, separate north-up survey UVs and rotated, unbounded detail UVs, material bindings, seam paths and hashes. `joints.png` stores attenuation. `base.png` holds the cleaned survey with selected seams. Arcus reopens the PNG and rejects any changed RGB pixel outside the joint mask. Compare the mask with the evidence independently. A clean pixel check cannot prove the line is in the right place.

For larger areas use [ground plan](toolbox.md#imagery-uvs-and-seams) first. Build one registered padded image at a time. Clip geometry to the intended interior, retain the gutter for filtering and use one common origin across all cuts. Carry traced paths across cuts and compare the same world positions. The builder does not automatically pack a whole airport into SDK texture pages.

## Preserve the camera set

Use a project-owned copy of [views.json](../examples/views.json). Keep named, ordered views for both context and detail. Add experimental angles to a separate list. Repeat the exact approved list on every revision.

* `target_m` is local east/north. `width_m` is the horizontal span at the target. `azimuth_deg` runs clockwise from north. `off_nadir_deg` is zero looking straight down. The lens uses a 36 mm horizontal sensor. A downward `sun_ray` gives the direction of incoming light.
* The batch accepts `samples`, `pixels`, `sun_ray` and an optional Blender `look`. Individual cameras can override pixels and sun direction. Keep the same frame, lens, lighting and resolution for comparisons. The pilot used 3200 × 2304 for oblique shots and 2880 × 1620 for earlier wide shots.
* The preview creates a fresh scene, an Arcus ground collection, packed maps, the named cameras and numbered lossless PNGs. The saved scene opens on the first view. The output `views.json` records the original settings, frame names and hashes. For an exact rerun use the input recipe or the output's `settings` object.
* `proofs` processes a folder of opaque RGB PNG renders recursively, preserving dimensions and relative names. It finds a high JPEG quality per frame, keeps full chroma resolution and verifies every decoded size and strict decimal byte limit before publishing. Keep the PNG masters for later budgets. Use a renders-only folder.

The preview is a material and geometry study. Airport-specific survey cleanup, obstacle masking, original paint tracing, SDK atlas packing, fixtures and simulator testing remain project work.
