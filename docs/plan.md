# Proposed extensions

These are design notes. Start with the [agent instructions](../AGENTS.md) for current workflows and the [helper guide](toolbox.md) for implemented commands.

## How work moves through the repo

| Step | Agent work | Reproducible output and review |
| --- | --- | --- |
| Discover | Search archives, Commons, planning documents, imagery catalogs and local-language sources in parallel. | Merge by provider ID into a single reference index. Review location, date, facing, author and permitted actions. |
| Interpret | Label rooflines, door bays, cladding, pavement types and occlusion. Propose a dimension table and identify missing views. | Attach evidence IDs, pixel coordinates, uncertainty and a scale anchor. Leave unknown fields empty. Flag inconsistent epochs. |
| Model | Propose changes to a building spec, then call Blender with the reviewed diff. | Rebuild a generated collection. Preserve artist work, camera calibration and origin. Compare silhouettes with withheld views. |
| Surface | Suggest material matches, mask edits and wear variants. | Produce independent PBR maps and measured curves. Review wrapping, highlights, scale and repeats under several lights and distances. |
| Review | Read scene reports and compare renders with cleared photos. | Attach a contact sheet, measurements, source hashes and outstanding issues. Keep accepted revisions and a rollback path. |
| Target | Map approved assets to simulator materials and placements. | Later, run the official SDK, inspect logs and perform target-specific visual and performance checks. |

**Current state** — the [portable toolbox](toolbox.md) implements reference records, registration, coverage, frame planning, seam checks, paint estimates, repeat analysis, standard model packing, camera previews and package checks. The [pilot guide](pilot-lessons.md) records the evidence behind those choices. The sections below retain design goals for broader automation.

## 1. Establish records and repeatable jobs

Keep each command runnable outside Codex. Extend the portable `arcus.py` launcher with a job runner that captures JSON, logs, inputs and tool versions. Add a dry run and an output directory per job. Compare hashes of stable outputs and mesh statistics across runs. Binary Blender saves and generative outputs can vary.

| Planned path | Responsibility |
| --- | --- |
| `src/arcus/` | CLI, validation, source adapters, camera math, materials, checks and target adapters. Add modules when they have a caller. |
| `tools/` | Executable scripts including Blender workers. Exchange JSON and file paths across Python environments. |
| `assets/<id>/asset.json` | Dimensions, evidence, local axes, origin, placement, material assignments and LOD intent. |
| `materials/<id>/recipe.json` | Physical tile size, orientation, map roles, colour spaces, seed, source IDs and allowed use. |
| `sources/<id>.json` | Reviewed, shareable citation and rights record for every promoted reference. Keep raw imagery local. |
| `work/` and `build/` | Private cache and disposable outputs. Keep irreplaceable licensed masters backed up separately. |
| `src/arcus/targets/msfs2024/` | Later, translate accepted geometry, materials and placement data. Keep simulator identifiers and packing here. |

Store geography in WGS84 plus a declared local projection, vertical datum and anchor. Use local east/north/up metres for site calculations and building-local coordinates for meshes. Transform to the site once. Record heading convention and test it with an asymmetric fixture. Avoid placing Blender geometry at full map coordinate magnitudes.

An illustrative dimension record follows. The values are synthetic.

```json
{
  "id": "eave_height",
  "value_m": 5.4,
  "uncertainty_m": 0.25,
  "basis": "inferred",
  "evidence": ["fixture-elevation-01"],
  "method": "rectified facade scaled from measured opening"
}
```

Validate references before a build. Distinguish local viewing, automated processing, cloud processing, deriving geometry, baking textures and redistributing results. A row marked unreviewed grants no production use. Keep API secrets out of files and logs. Use Git for recipes, code and approved metadata. Introduce Git LFS for owned binary masters once a remote and storage budget exist.

## 2A. Ground materials first

The [paving workflow](paving.md) now covers ordered ground polygons, directional scan detail, independent opacity films, masked joint baking, survey pixel checks and reproducible Blender views. Remaining work includes automatic multi-page packing, measurements across exported tile cuts and simulator comparison.

1. Build a reusable Blender scene with a scaled plane, two adjacent polygons, a curved edge, a paint curve, a patch and a joint. Give it fixed low, overhead and grazing cameras. This is a test fixture independent of any airport.
2. Compare one procedural asphalt, one CC0 surface and one rectified, owned pavement photograph at equal metres per tile. Hold light, camera and resolution constant. Record repeat visibility, shadow contamination, resolution, memory and edit time. Move the winning method into a reusable recipe.
3. Add concrete and gravel, then a grass transition. Separate broad variation, close grain, repair masks and measured markings. Changing a random seed must leave surveyed geometry and line widths unchanged.
4. Extend the current seam check to test registration, dimensions, normal lengths and map roles. Add a repeat sheet and downsampled previews. Pass when changing tile size keeps adjacent UVs aligned, no obvious repeat dominates at altitude, and bumps read correctly from both light directions.

See [material methods](materials.md) for the ground and model packing distinction. Keep uncertain target conversions unbaked.

## 2B. Reference-driven modeling

1. Compare [oblique sources](imagery.md) by dates, actual visible directions, camera metadata, usable resolution, access costs and rights. Query metadata before requesting pixels. Start with a licensed STAC source and public links. Add Vexcel if coverage and terms justify an account.
2. Normalize approved footprints and LiDAR into the local frame. Use a known-size synthetic façade to test perspective rectification and pose estimation before applying them to imagery. Measure held-out pixel error, scale error and human correction time.
3. Build parametric wall, roof, opening and trim components with Blender Python and Geometry Nodes. Test one rebuild after changing bay spacing. Artist detail and stable IDs must survive. Check for invalid openings and contradictory dimensions.
4. Compare manual masks with local segmentation on the same approved inputs. Keep AI assistance when it reduces total correction time without losing edge accuracy. Generate matched views and LOD reports. Follow the [modeling guide](modeling.md).

## 3. Close the Codex review loop

Add tools for rendering a named camera, comparing two revisions and proposing a JSON patch. Give the agent a render, a small set of cleared references and the last validation report. It should return evidence, proposed changes and unresolved questions. Reject invalid patches before Blender runs. Limit automated retries to two revisions per issue, then show the remaining discrepancy. Require a person to resolve ambiguous evidence or approve a new artistic direction.

A useful regression suite includes a rotated building, a missing façade, conflicting dates, a mirrored mesh, a missing texture, a painted line crossing polygons, an inverted normal and a deliberately broken tile. Track time to revise an asset, held-out error, triangle and material counts, texture memory and unresolved evidence. Avoid arbitrary global poly budgets until there is a representative scene.

## 4. Add simulator support when Windows is available

Use the [retail SDK release notes](https://docs.flightsimulator.com/msfs2024/retail/introduction/sdk-release-notes/) to pair the installed simulator, SDK and Blender exporter. Verify with the official samples. Implement adapters for ModelLib assets, MaterialLib terrain surfaces, placements, paint and projected details. Assign stable GUIDs. Build via the [Package Tool](https://docs.flightsimulator.com/msfs2024/retail/sdk-tools/package-tool/package-tool/) on the simulator machine. Compare ground channel ramps, wetness, shadowing, mip behaviour, markings, terrain conformity, night lighting and LOD transitions in the sim. Save build logs and screenshots with the exact versions.

Add another simulator by mapping the same source records to its available capabilities. Report unsupported features explicitly. Keep site work and simulator installation outside the toolbox. Use package checks on the returned build before testing in the sim.
