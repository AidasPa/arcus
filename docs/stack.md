# Optional tool research archive

These notes compare options considered on 13 December 2026. An installation or smoke test does not establish use in scenery production. Skip these experiments when following the [scenery skills](../AGENTS.md). See [portable setup](setup.md) for the optional Python helpers.

## Use Codex as the harness

| Interface | Decision |
| --- | --- |
| [Codex CLI 0.177.4](https://github.com/openai/codex/releases/tag/rust-v0.177.4) | Installed. Put working conventions in [AGENTS.md](../AGENTS.md) and use [repo skills](https://developers.openai.com/codex/skills/) for repeatable tasks. Use interactive sessions to reconcile evidence and approve visual changes. |
| [Codex exec](https://developers.openai.com/codex/noninteractive/) | Next batch interface. Pass approved images with `-i`, constrain a final review with `--output-schema` and log events with `--json`. Validate each referenced ID and measurement in Python. Running the CLI locally can still send inputs to a remote model. |
| [Blender Python](https://docs.blender.org/api/5.2/info_overview.html) | Primary control surface. Run reviewed scripts in fresh processes, capture JSON and render named views. Keep artist work outside regenerated collections. |
| [Vexcel MCP](https://vexceldata.com/platform/vexcel-mcp/mcp-get-started/) | Best commercial connector to assess for directional imagery. Check geographic coverage and use rights first. See [configuration](imagery.md). |
| [MCP for Blender 2.5.2](https://pypi.org/project/mcp-for-blender/2.5.2/) | Optional for live viewport exploration. The [community bridge](https://github.com/ahujasid/mcp-for-blender) exposes arbitrary Python execution. Use a disposable scene and avoid leaving a bridge running while processing untrusted web content. Prefer narrow commands for repeatable edits. |
| [MCP Python 2.3.0](https://pypi.org/project/mcp/2.3.0/) | Only add a local stdio server if another client needs the same commands. Expose operations like `inspect_scene` and `render_view` with constrained paths. |
| [Codex SDK](https://developers.openai.com/codex/sdk/), [OpenAI Python 3.68.0](https://pypi.org/project/openai/3.68.0/), [Agents SDK 0.27.0](https://pypi.org/project/openai-agents/0.27.0/) | Defer. Use the Codex SDK for embedding threads in a future application. Consider the API for structured image review at volume and the Agents SDK if multi-agent routing needs its own application. The starter tools need none of these packages. |

When delegating, split discovery by provider or subject, and keep material work independent of geometry. Give each worker its own output root. One reviewer merges records and resolves contradictory dimensions. Avoid concurrent writes to a catalog or Blender file.

## Keep Python environments small

Use [uv 0.13.15](https://pypi.org/project/uv/0.13.15/) with CPython 3.13 arm64 when introducing third-party packages. This matches [sam3-mlx 0.4.2](https://pypi.org/project/sam3-mlx/0.4.2/)'s Python range. Keep Blender's bundled Python intact. The core environment uses `pyproject.toml` and `uv.lock`. Optional ML runtimes have separate environments.

| Proposed group | Release candidates and jobs |
| --- | --- |
| Contracts | [Pydantic 2.14.4](https://pypi.org/project/pydantic/2.14.4/) for evidence and build schemas. Standard argparse covers the current CLI. |
| Raster and vision | [NumPy 2.5.5](https://pypi.org/project/numpy/2.5.5/), [Pillow 13.0.0](https://pypi.org/project/pillow/13.0.0/) for previews, [OpenCV headless 5.1.0.95](https://pypi.org/project/opencv-python-headless/5.1.0.95/) for rectification. Consider [OpenImageIO 3.2.3.0](https://pypi.org/project/openimageio/3.2.3.0/) for linear HDR and multichannel masters. |
| Site geometry | [Shapely 2.2.0](https://pypi.org/project/shapely/2.2.0/) for polygon repair, [pyproj 3.8.0](https://pypi.org/project/pyproj/3.8.0/) for coordinates, [Rasterio 1.5.2](https://pypi.org/project/rasterio/1.5.2/) for windowed orthophotos, [PySTAC Client 0.9.1](https://pypi.org/project/pystac-client/0.9.1/) for catalogs. Use [QGIS 4.4](https://qgis.org/download/) for visual cross-checks. |
| Footprints and roofs | [Overture Maps 2.1.2](https://pypi.org/project/overturemaps/2.1.2/) for [bounded building queries](https://docs.overturemaps.org/getting-data/overturemaps-py/). Preserve source attribution and release. Check for missing height, annexes and outdated outlines. Use [laspy 2.7.0](https://pypi.org/project/laspy/2.7.0/) and [lazrs 0.9.0](https://pypi.org/project/lazrs/0.9.0/) for point cloud subsets. |
| Mesh QA | [trimesh 5.2.5](https://pypi.org/project/trimesh/5.2.5/) for independent geometry checks on exported copies. Use Blender to inspect modifiers and shader assignments. |

## Version boundary for simulator work

[Blender 5.3](https://www.blender.org/releases/) is a newer feature line. Choose [5.2.5 LTS for Apple silicon](https://download.blender.org/release/Blender5.2/) because the [retail MSFS 2024 exporter matrix](https://docs.flightsimulator.com/msfs2024/retail/models-and-textures/plugins/blender-plugin/the-blender-plugins/) lists 5.2.x, 4.5.x, 4.2.x and 3.6.x LTS. The [retail SDK notes](https://docs.flightsimulator.com/msfs2024/retail/introduction/sdk-release-notes/) currently lead with 1.8.2. Recheck the installed pair when Windows is available. Blender version compatibility alone does not verify the plug-in on macOS.

## Modeling candidates

- **Blender 5.2.5 LTS** alongside the installed 5.1.2. The [Apple silicon builds](https://download.blender.org/release/Blender5.2/) include this patch. The [MSFS 2024 plug-in matrix](https://docs.flightsimulator.com/msfs2024/retail/models-and-textures/plugins/blender-plugin/the-blender-plugins/) includes 5.2.x LTS and omits 5.1.x. Use 5.1.2 for early local experiments. Qualify the target version with a copy of the source file before migrating.
- **[OpenCV headless 5.1.0.95](https://pypi.org/project/opencv-python-headless/5.1.0.95/)** for lens correction, homographies and [pose solving](https://docs.opencv.org/4.x/d5/d1f/calib3d_solvePnP.html). For calibrated views, use well-spaced 3D-to-pixel correspondences across multiple planes, fit with RANSAC and inspect held-out landmarks. A single wall gives a planar homography and can leave pose ambiguous. [fSpy 1.0.3](https://github.com/perarnia/fSpy/releases/tag/v1.0.3) is an optional manual aid. Its [Blender importer's last tagged release](https://github.com/perarnia/fSpy-Blender/releases/tag/v1.0.3) dates to 2019, so test compatibility before depending on it.
- **[COLMAP 4.2.1](https://github.com/colmap/colmap/releases/tag/4.2.1) and [pycolmap 4.2.1](https://pypi.org/project/pycolmap/4.2.1/)** for multi-view registration. Use CPU matching and sparse reconstruction as the portable baseline. Keep [dense stereo](https://colmap.github.io/faq.html) out of the local baseline. For small props with controlled captures, try [RealityKit Object Capture](https://developer.apple.com/documentation/realitykit/creating-3d-objects-from-photographs) to USDZ after checking `PhotogrammetrySession.isSupported`. Apple recommends [substantial view overlap](https://developer.apple.com/documentation/realitykit/capturing-photographs-for-realitykit-object-capture/).
- Run vision dependencies in an external environment, initially Python 3.13 arm64. Hand Blender JSON and image paths. Use its bundled `bpy` through the [background CLI](https://docs.blender.org/manual/en/5.2/advanced/command_line/arguments.html) with `--factory-startup --background --disable-autoexec --python-exit-code 1 --python` followed by a reviewed script and `--` before script arguments.

## Image analysis experiments

| Candidate | Concrete job | Recommendation |
|---|---|---|
| Codex with image input | Classify views, count door panels, mark uncertain observations, compare a clay render with the source. | Start here. Require evidence IDs and have code check measurements. |
| [SAM 3 via sam3-mlx 0.4.2](https://github.com/MedMLX/sam3-mlx/tree/v0.4.2) | Prompt with points or boxes to isolate a roof, doors or occluding vehicles. Save masks and view overlays. | First optional local experiment. This is a community port. The author reports 4.4 GB peak MLX memory at 1008 px for a still image. Review weight terms and validate edges on corrugated surfaces. |
| [Depth Anything 3 Small](https://github.com/ByteDance-Seed/Depth-Anything-3/tree/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4) | Suggest which annex projects forward and where roof planes break. | Small has 80M parameters and an Apache 2.0 listing. Use relative depth only. The upstream example uses CUDA, so verify CPU or MPS operation before adoption. |
| [Apple SHARP](https://github.com/apple-aiml-research/ml-sharp) and [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | Explore novel views or generate rough prop shapes. | Defer both. SHARP predicts Gaussian splats with [research-restricted weights](https://github.com/apple-aiml-research/ml-sharp/blob/main/LICENSE_MODEL). TRELLIS.2 targets Linux and NVIDIA GPUs with at least 24 GB VRAM. Neither resolves missing survey evidence. |

## Tool choices on Apple silicon

Versions below are release snapshots. They have not been integration-tested together.

| Choice | Recommended role |
| --- | --- |
| Blender [5.2 LTS](https://www.blender.org/releases/) with Cycles, Python and NumPy | Default for physically scaled geometry, node graphs, deterministic masks, baking and review. Bake procedural graphs to images for interchange. |
| [Material Maker 1.8](https://github.com/RodZill4/material-maker/releases/tag/1.8) | Free optional node editor for tiling procedural textures. Keep editable graphs and export individual maps. |
| [Substance 3D Sampler 6.1](https://experienceleague.adobe.com/en/docs/substance-3d-sampler/using/release-notes/all-changes) | Paid option for repeated photo processing. [Image to Material](https://experienceleague.adobe.com/en/docs/substance-3d-sampler/using/filters/tools/image-to-material) estimates surface maps and removes lighting. Check [Mac requirements](https://experienceleague.adobe.com/en/docs/substance-3d-sampler/using/getting-started/system-requirements) before purchase. |
| [ComfyUI 0.48.0](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.48.0) | Optional local synthesis and repair. Commit an [API workflow](https://github.com/Comfy-Org/ComfyUI/blob/master/script_examples/basic_api_example.py), pin nodes and weights, and test one small crop before scaling up on 24 GB unified memory. |
| [StableGen 0.5.0](https://github.com/sakalond/StableGen/releases/tag/v0.5.0) | Experimental Blender integration with a macOS ARM build. Try [Marigold-based PBR estimation](https://github.com/sakalond/StableGen/wiki/PBR-maps) on generic props. Verify custom node compatibility on Metal and rights for each checkpoint. Avoid generated signs and dimension-critical details. |
