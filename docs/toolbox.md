# Optional Python helpers

The skills and [prompts](prompts.md) work on their own. Use a helper when a measurement, conversion or batch of renders needs to be repeatable. `arcus.py` dispatches commands to the scripts in `tools/`. The `arcus` and `arcus.cmd` launchers select a Python environment. Run the commands from the airport folder with `python ../arcus/arcus.py` so project files stay together.

| What you want to do | Command | Scripts involved |
| --- | --- | --- |
| Index source links and fetch selected Commons previews | [refs](../.agents/skills/arcus-references/SKILL.md#optional-catalog) | `refs.py` |
| Mosaic imagery, prepare height guides and start a [Blender scene](first-scene.md) | `plates SITE.json OUTPUT`, `scene INDEX.json NEW.blend` | `plates.py`, `scene.py`, `ortho.py` |
| Check map alignment or find unseen building faces | `survey register`, `survey coverage` | `survey.py` and the separate Blender placement helper `ortho.py` |
| Plan tiles, build traced polygons and check patch edges | `ground plan`, `ground build`, `ground seams` | `ground.py`, `pavement.py` |
| Measure paint, prepare scan detail or pack texture maps | `surface paint`, `surface detail`, `surface repeat`, `surface pack` | `surface.py`, `detail.py` |
| Inspect a Blender file or check a texture wrap | `inspect`, `tile` | `inspect_blend.py`, `check_tile.py` |
| Render a saved camera or a set of pavement views | `render`, `preview` | `render_view.py`, `preview_ground.py` |
| Make size-limited JPEG copies of the renders | `proofs` | `proofs.py` |
| Inspect or archive an existing simulator build | `package inventory`, `package check`, `package zip` | `package.py` |

The examples below run from the Arcus checkout after [setup](setup.md). They use anonymous fixtures. See [pilot lessons](pilot-lessons.md) for the problems behind the checks.

## Check an anonymous test area

```sh
python arcus.py survey register examples/survey.json
python arcus.py survey coverage examples/survey.json
python arcus.py ground plan examples/ground.json
python arcus.py ground seams examples/ground.json
python arcus.py surface paint examples/paint.json --fade 0.03
```

The tools print JSON. Save reports in a new project revision by redirecting output. Keep the input recipes, source hashes, units and review notes alongside the results. A malformed input exits with code 2. An uncovered seam exits with code 1 and prints the gap measurements.

### Survey and views

Use [survey.json](../examples/survey.json) for a north-up image with square pixels. Record a projection in metres and the imagery epoch. The first pixel centre is column 0, row 0. Set `outer_nw_m` to the outer corner. `control_m` is an optional **local** coordinate for comparison. The sample door has a 5 cm residual. This is a translation and scale check. Reproject rotated images first.

List required façade names explicitly. An observed view takes precedence over partial coverage. The two unsighted sides of the example shed stay missing. IDs refer to a reviewed local catalog. The tool does not grant usage rights or infer measurements.

### Imagery, UVs and seams

Use the [ground polygon workflow](paving.md) for `surface detail`, `ground build`, `ground seams --from-build`, `preview` and `proofs`. It includes an offline example, map conventions and the camera recipe.

[ground.json](../examples/ground.json) uses local XY metres. A polygon takes an outer `xy` ring and optional `holes` array of rings. Use `paved` for roads, parking, taxiways, aprons and runways. The plan assigns high resolution only for positive-area intersections. A border touch leaves the west field at 1024. The narrow east sliver gets 4096. Keep independent paint, oil, crack and shoulder decals out of the base inputs. The pilot kept those films at 4K.

Each frame reports interior and padded bounds in west, south, east, north order. Render the padded bounds. Map the interior using UVs from gutter/pixels through 1 − gutter/pixels. `detail_uv` gives the continuous south-west and north-east UVs across the padded frame, with V increasing north. Use repeat sampling. A negative UV or a value above one is intentional. Trim gutters once and flip V once only where required. `base_pixels` measures base raster work, excluding detail textures and compression.

For `seams`, supply expected repair polygons and the actual independent centreline paths recovered from the export, in the same frame. Include short ends and hole perimeters. Paths do not close automatically. The sample crosses two cells. Remove the eastern path in a copy to see the missing length and bounding box. Set `--tolerance-m` to an appropriate registration tolerance. The default is 3 mm. This checks coverage only. It cannot flag every extra line or certify that a repair exists in the survey.

### Paint

[paint.json](../examples/paint.json) uses median sRGB samples per visible group and optional ordered pairs of station in metres and sampled RGB. The linear-light strength is an estimate relative to local pavement and a declared fresh white. Crossings interpolate between samples at half the observed contrast. Use null RGB at an obstruction to interrupt interpolation. Obscured groups and weak denominators yield null. Supply reviewed samples, excluding shadows and nearby yellow paint. This estimator is for white markings.

Default fade is zero. A fade of 0.03 lowers worn paint strength by at most 3% relative and eases to zero loss at full white. The raw estimate and station measurements stay intact. Apply the resulting alpha once. Keep taxi and apron paint out of a runway-only adjustment.

## Inspect a repeat and pack standard model maps

```sh
python arcus.py surface repeat masters/normal.png --metres 2
python arcus.py surface pack build/metal --albedo masters/color.png --normal masters/normal.png --convention gl --roughness masters/rough.png --ao masters/ao.png --metallic masters/metal.png
```

Use a square repeat with a known physical width. The report gives millimetres per texel and variation in row and column means per channel. `once_per_tile` measures the amplitude of the first harmonic in 8-bit levels. Compare two versions at the same pitch under the same light. A low value can still hide repeating cracks or diagonal patterns. Run `tile` separately to inspect borders.

Use matching 8-bit power-of-two PNGs. Albedo may include alpha. Supply a three-channel normal and single-channel greyscale roughness. AO and metallic default to 255 and 0. Use `gl` for +Y or `dx` for a normal already converted to −Y. The new directory contains ALBD, NORM, COMP and a hash recipe. Store licence and evidence metadata with the masters. This packs **standard model** data. The [terrain editor NRM format](materials.md#two-distinct-export-paths) has a different channel layout.

## Inspect the saved scene

```sh
python arcus.py inspect work/review.blend
python arcus.py render work/review.blend "Apron eye" build/eye.png
python arcus.py tile masters/normal.png
```

Inspect lists camera names, render-hidden objects, polygon and smooth-face counts, transforms, material slots and missing images. Check round silhouettes, normals and tangents on reimport. Smooth-face counts alone cannot certify the exported shading. The render uses the saved frame, engine, lighting and resolution. It overrides marker cameras and bypasses the sequencer and compositor. Use a new PNG path. The reports start with `ARCUS_JSON`. Render only trusted working copies.

## Check delivery

Inspect `review` on the SDK report or `source_review` when supplying `--source`. The checker flags near static models with no standard texture bindings and reports missing UV sets selected by individual maps. A deliberate solid colour can be valid. Compare against the original material list to catch [partial losses](first-scene.md#catch-lost-textures). These checks cover the first static LOD and exclude projected meshes.

```sh
python arcus.py package inventory work
python arcus.py package check work/site-sdk.zip
python arcus.py package zip Packages/studio-airport build/site-community.zip --source work/site-sdk.zip
python arcus.py package check build/site-community.zip --source work/site-sdk.zip
```

Inventory reports newest files by modification time. An image could be a texture. An archive label comes from metadata. Neither establishes the mounted version. Run the full check before sharing.

* **SDK** expects one root project XML, one definition and an external glTF ModelLib under PackageSources. It checks GUIDs, projected model references, LOD files, buffer sizes, texture paths, PNG dimensions and archive CRCs. Review unplaced models, references to external libraries, explicit stock drawing switches, missing normal-map attributes and untextured transparent panels. Near material coverage counts primitives from the first LOD, excluding projected assets.
* **Community** expects one compiled scenery folder with manifest, layout, a nonempty BGL and all listed files. It matches layout paths case-insensitively and rejects duplicate, unsafe, missing or unlisted payloads. It checks KTX2 header dimensions, mip counts and level ranges. With `--source`, it also matches the package ID, version and each referenced PNG against the compiled PNG.KTX2 by basename and dimensions. This strict profile assumes unique texture names and full mip chains. A package without source comparison can pass despite missing textures.
* **ZIP** takes the single compiled folder. It ignores desktop metadata, sorts entries and fixes timestamps and permissions. It checks the archive before publishing to an unused path. Compression can vary across library versions. Keep the printed SHA-256 with the exact file. This command performs no compilation, installation, transfer or simulator control.

The checks target the pilot’s file conventions. Other SDK layouts and texture formats may require a different adapter. An archive check is independent of an in-sim check of functionality, scale and appearance.
