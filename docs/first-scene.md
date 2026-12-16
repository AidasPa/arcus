# From aerial imagery to a Blender airport

Use the part that fits the project. An airport with a working coordinate frame can go straight to [developing the model](#from-a-footprint-to-a-finished-shape). For new work, first make the plan, height data and photographs agree in the same space.

## Try the workflow offline

Start in an empty airport folder beside Arcus with the [full authoring environment and Blender](setup.md). These commands create a fictional survey, assemble a Blender file, then develop the hangar in a second file. Use fresh output paths on subsequent passes.

```sh
python3 ../arcus/arcus.py python ../arcus/examples/airfield.py work/sample
python3 ../arcus/arcus.py plates work/sample/site.json build/plates
python3 ../arcus/arcus.py scene build/plates/index.json build/survey.blend
python3 ../arcus/arcus.py inspect build/survey.blend
python3 ../arcus/arcus.py blender -b --factory-startup --disable-autoexec build/survey.blend --python-exit-code 1 -P ../arcus/examples/hangar.py -- build/hangar.blend
python3 ../arcus/arcus.py render build/hangar.blend "Apron eye" review/apron.png
python3 ../arcus/arcus.py render build/hangar.blend "Roof check" review/roof.png
```

On Windows use `python` in place of `python3`. The [fictional survey](../examples/airfield.py) and [worked hangar](../examples/hangar.py) are teaching examples. Only `plates`, `scene`, `inspect` and `render` take general project inputs here. The example needs no simulator, online service or airport data.

In the survey file, hide **02 Massing** to see the roof footprint across two images. The yellow line crosses the input seam at x = 0. The first output tile ends at x = 5.6 m. Check that both joins disappear and that the smaller shed has only an outline. Toggle the eye icons inside **03 Terrain and scan guides**. Inspect the loose scan vertices in Edit Mode. The synthetic terrain has one deliberate hole.

## Prepare the survey

1. **Find the right date and coverage.** Ask for the developer's own aerials, plans, ground photos and construction dates after checking the project. Search the municipality, regional GIS portal or open mapping catalogue for orthophotos, footprints, bare-earth elevation, surface elevation and classified point clouds. Follow [imagery research](imagery.md) for missing directions, street-level views and permitted uses.
2. **Acquire the original files.** Draw the field and requested surroundings in the provider's tile index. Include crossing tiles for approach lights, perimeter roads and shorelines. Select intersecting footprints, inspect each acquisition date and download the original georeferenced assets using the provider's download links. For a catalogue with an API, query its collection by bounding box and date, follow pagination and choose the full-resolution data asset. Keep world files, projection files and masks together. Record source ID, date, public record, licence, pixel spacing and checksum. Use the provider's visual preview to catch a wrong year or building extension.
3. **Read the metadata.** Run `python3 ../arcus/arcus.py rio info work/raw/west.tif` for each raster. Compare CRS, dimensions, transform, masks and colour interpretation. For a format the installed reader cannot open, export a georeferenced RGB GeoTIFF in a GIS that supports the source format. Select the actual red, green and blue bands. Treat near-infrared separately. Preserve the original. Avoid treating valid black pixels as empty.
4. **Pick a frame.** Choose a projected horizontal CRS in metres and a stable origin near the site. Retain full survey coordinates outside Blender. Use east minus origin east for X and north minus origin north for Y. Record the vertical datum and subtract the same zero elevation from all absolute heights. Keep grid convergence with the placement transform. Check a distinctive corner after the inverse transform.
5. **Build an aligned grid.** Copy [site.json](../examples/site.json) into the airport project. Replace every example value. Input filenames are relative to that recipe. Use the following field conventions.

| Field | Meaning |
| --- | --- |
| `sources` | Ordered local 8-bit RGB rasters with CRS and unique evidence IDs. First fully valid pixel wins in overlaps. Put the preferred acquisition first. |
| `bounds_m`, `origin_m` | Outer west, south, east, north and separate east, north origin in projected coordinates. Snap edges to the chosen source grid. |
| `metres_per_pixel`, `tile_px` | Positive spacing and maximum tile side in pixels. Each extent must span whole pixels. Try 2048 or 4096 for a field. |
| `crs`, `epoch`, `datum` | Target metric grid, represented date and meaning of local Z. |
| `buildings` | Optional list of unique IDs, simple local XY rings, evidence IDs and optional base and height in metres. Omit height for unmeasured outlines. |
| `terrain`, `lidar`, `zero_elevation_m` | Optional terrain and point guides. Supply the common absolute Z origin if using either. Remove unused example entries. |

For example, download each selected GeoTIFF into a fresh project folder. Set `WEST_URL` and `EAST_URL` to the provider's approved data links in the current shell. This example uses a POSIX shell. On Windows use `curl.exe` with PowerShell environment variables.

```bash
mkdir -p work/raw
curl --fail --location --retry 3 --output work/raw/west.tif "$WEST_URL"
curl --fail --location --retry 3 --output work/raw/east.tif "$EAST_URL"
python3 ../arcus/arcus.py rio info work/raw/west.tif
python3 ../arcus/arcus.py rio info work/raw/east.tif
```

Match the downloads to published checksums where available. Inspect the bounds and a preview, since a portal may return an HTML sign-in page. Keep the site recipe next to the two files or adjust their relative paths. For a rotated or differently projected source, preserve its real transform and CRS. Relabeling coordinates would shift the airport.

Run `plates` with the project recipe. It reprojects the sources onto one north-up grid, reads windows, and writes lossless PNGs plus a placement index. It uses nearest sampling to preserve original RGB on matching grids. For large reductions, prefilter a separate overview in GIS. Cropping a 4096 px tile at 7.5 cm per pixel spans 307.2 m. The last row and column use their real extents. A gap aborts the output and names the affected tile. Check the index coverage, alpha mask and nodata first. Never stretch an edge image to fill a gap.

For an independent alignment check, use [survey register](toolbox.md#survey-and-views). For a tile, its northwest outer corner is `[west, south + height]`. Pixel (0, 0) is half a pixel east and south of it. Compare three spread-out controls plus a held-out feature. Record errors in metres and pixels. If roads double at a source seam, inspect original registration and construction dates before adjusting anything in Blender.

## Bring in grade, scans and footprints

- Prepare a single-band terrain raster and LAS or LAZ in the target CRS. Resolve vertical datum differences and convert Z to metres before import. The tools assume matching vertical units and datum. For a DSM and DTM, align cell centres, resolution and extent, mask invalid returns, then subtract ground from surface to estimate height above grade.
- Set `terrain.step_m` to the desired approximate spacing. The guide samples cell centres over the bounds and leaves faces out where a corner lacks data. Set `lidar.classes` using the dataset's classification table. Omit it to retain all classes. `stride` keeps every nth selected return for display. Use the original returns for [roof fitting](modeling.md#verify-building-heights). Each guide is limited to 500,000 samples. Use smaller study areas or coarser guides for large fields.
- Reproject footprint vectors to the same horizontal grid. Subtract the site origin from each vertex once. Compare roof overhangs to surveyed wall lines and photos. Preserve courtyards and multipart topology in the source. The example massing tool supports simple rings. Model courtyards separately or import the original geometry with holes. Split a stepped roof into labeled sections.
- Set `base_m` to the local slab elevation and `height_m` to the rise from that slab to the chosen block top. In the example, ground is 100 m, slab 100.15 m and eaves 106.15 m. The block starts at 0.15 and rises 6.00 m. Record the ridge separately. A flat tracing plane stays at its own display height.

Run `scene` on the resulting index. It starts from a clean file and links the PNGs externally. Keep the plate folder with the scene and reopen it after moving. Check the metre scale, image paths and object bounds with `inspect`. For an existing artist file, append only the needed guides from the new file after confirming origins. Hide reference collections in renders and positively select authored collections for export.

## From a footprint to a finished shape

The example's southwest corner is at (−12, −4) m. The apron is south. Distances below run east from that corner. These values demonstrate construction and checking. Replace them with evidence for each real structure.

1. **Draw the section.** The footprint is 24 × 14 m. The ridge is 7.55 m above local zero, 1.40 m above the eaves. Over a half-depth of 7 m the pitch is 1 in 5. Build each gable from its two feet, two eaves and ridge point. Run the roof planes along the long axis and continue their slope through the overhang. Inspect the silhouette from the side.
2. **Lay out the openings.** The front wall reads 1.5 m pier, 10 m door, 1 m pier, 10 m door, 1.5 m pier. The sum must equal 24 m. Form the wall around the openings. Recess the door leaves behind the piers and add the projecting track. Split each leaf into eight 1.25 m panels. Compare the shadow under the header and the reveal at each jamb.
3. **Resolve the ground contact.** Run a section from apron to floor through each door. At a 150 mm rise over 3 m the ramp rises 5%. Match the top edges, close exposed sides and inspect from grazing height. Recheck after applying terrain offsets. Trace the adjoining [pavement](paving.md) and stop grass at the real edge.
4. **Work across the requested area.** In [architecture](modeling.md), match cameras, compare plain shells, then add roof breaks, service wings, stairs, entrances and distinctive details. Instance confirmed repeats. Preserve irregular bays and unseen areas as separate decisions. Use the [production inventory](production.md) for vehicle routes, equipment, fixture heads, terrain and perimeter connections.
5. **Finish the surfaces.** The tutorial uses plain materials and metre UVs to expose shape errors. For production, orient wall U along the wall and V upward, check a one-metre grid, then divide by the real repeat size. Model recesses, edge profiles and deep shadows. Bake shallow corrugation, grain and printed signs. Follow [material preparation](materials.md) for colour, normal and roughness maps. Keep orthophoto reference planes separate from the cleaned site colour and continuous detail UVs on exported ground.
6. **Check the whole assembly.** Save matched views at eye level, above the roof and from the reverse side. Overlay a held-out photo. Compare ridge, corners, door heads and ground contact before refining weathering. Check night emitters against their individual fixture heads. Preserve artist edits in their own collection and retain the original camera names.

## Catch lost textures

A model can compile with a flat colour even when the artist scene shows scanned timber. At CYPK a preview conversion kept the board geometry and average colour but dropped the grain UVs. The later material pass skipped the slipway. Every referenced texture still passed the archive check because the ramp referenced none.

1. Before export record the expected material slots, image roles and UV set for each asset and LOD. For a board deck, check grain direction across the ramp, variation between boards and wetness along the waterline. Bake procedural effects to mapped images on an export copy.
2. Reopen the exported glTF independently. For each visible primitive follow its material binding through the texture index to the image URI and the selected `TEXCOORD_n`. Check nonzero UV area, scale and orientation. A file sitting in the texture directory proves only that the file exists.
3. Run [package check](toolbox.md#check-delivery) on the SDK ZIP and inspect `review`. Confirm deliberate flat colours individually. If only one slot disappeared, compare against the expected list even when the model still has other textures. Fix the first stage where a slot vanished, then repeat the original camera comparison.
4. Compare the Community ZIP with its exact SDK source, then verify the [mounted revision](../.agents/skills/arcus-msfs/SKILL.md) when requested. Keep separate evidence for what Blender showed, what shipped and what the simulator displayed.
