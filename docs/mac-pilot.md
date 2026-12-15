# Optional Mac pilot environment

This records the original development machine. For new installations use [portable setup](setup.md). No shell activation is required. The desktop apps live under `~/Applications`. The original Blender 5.1.2 remains the global `blender` command.

| Command | Installed tool | Purpose |
| --- | --- | --- |
| `./arcus blender` | Blender 5.2.5 LTS | Open the pilot authoring version. Set `BLENDER` to override its executable. |
| `./arcus inspect model.blend` | Blender background worker | Inventory a trusted local scene. |
| `./arcus tile pavement.png` | Blender and NumPy | Compare opposite edges of a seamless material. |
| `./arcus material` | Material Maker 1.8 | Build procedural pavement and wall materials. |
| `./arcus qgis` | QGIS 4.4.0 | Inspect imagery, elevation grids, footprints and coordinate systems. |
| `./arcus colmap gui` | COLMAP 4.2.1 | CPU camera matching and sparse reconstruction. |
| `./arcus refs --help` | Reference catalog | Discover Commons images, record web links and build a table. |
| `./arcus overturemaps --help` | Overture Maps 2.1.2 | Query footprints by bounding box. |
| `./arcus laspy --help` | laspy 2.7.0 and lazrs | Inspect LAS and LAZ point clouds. |
| `./arcus rio --help` | Rasterio 1.5.2 | Work with georeferenced rasters. |
| `./arcus oiiotool --help` | OpenImageIO 3.2.3.0 | Inspect and convert texture channels. |
| `./arcus python` | CPython 3.13.13 | Use the [locked core packages](../pyproject.toml) including OpenCV, MaterialX, pycolmap and trimesh. |
| `./arcus sam-python` | SAM 3 MLX 0.4.2 | Use Apple GPU segmentation from a separate Python environment. |
| `./arcus comfy` | ComfyUI 0.48.0 with PyTorch 2.15.0 | Start the local workflow editor with Apple MPS. |

## AI runtimes

Codex CLI 0.177.4 is already on PATH. Start Codex in the repo to use [arcus-references](../.agents/skills/arcus-references/SKILL.md). Blender scripts run directly, without a persistent bridge. No accounts, credentials, third-party MCP servers or paid services were configured.

ComfyUI runs in the foreground at [127.0.0.1:8188](http://127.0.0.1:8188). Stop with Control-C. The launcher uses the offline frontend flag and disables partner nodes. It does not sandbox arbitrary custom Python. The editor and native image-processing nodes are available. Generative workflows require their own matching checkpoints and encoders. No generative checkpoint was selected. Keep models in `work/ComfyUI/models/` and back up authored workflows outside that checkout.

The [SAM 3 MLX package](https://github.com/MedMLX/sam3-mlx) downloads its approximately 3.4 GB [image weights](https://huggingface.co/mlx-community/sam3-image) on first inference. Check the [model license](https://huggingface.co/facebook/sam3/blob/main/LICENSE) for the intended use. The installed code and GPU runtime were checked without downloading weights. This example expects a photo cleared for local analysis.

```sh
./arcus sam-python -c 'from sam3_mlx import run; run(image_path="work/wall.jpg", prompt="door", output_dir="work/door-masks")'
```

## Recheck or restore

```sh
uv sync --locked
./arcus test
./arcus python tests/comfy_smoke.py
```

The first test group covers catalog behavior, Blender geometry and tile boundaries, image and projection libraries, and GeoTIFF and LAZ round trips. The ComfyUI test temporarily starts a loopback server, checks the API and built-in nodes, then stops it. Neither test requires model weights.

The core environment is in `.venv`. The optional environments and raw references live under ignored `work/`. Preserve local art, models and references when rebuilding environments. On a fresh Apple silicon checkout with Python 3.13 and uv available, restore the optional runtimes with these commands.

```sh
uv venv --python 3.13 work/sam
uv pip sync --python work/sam/bin/python requirements/sam-macos-arm64.txt
git clone --depth 1 --branch v0.48.0 https://github.com/Comfy-Org/ComfyUI.git work/ComfyUI
uv venv --python 3.13 work/ComfyUI/.venv
uv pip sync --python work/ComfyUI/.venv/bin/python requirements/comfy-macos-arm64.txt
```

Homebrew manages uv, Git LFS, COLMAP, Material Maker and QGIS. Git LFS was initialized locally for Arcus. No file patterns were migrated. Blender 5.2.5 was installed separately from the [official arm64 disk image](https://download.blender.org/release/Blender5.2/). Simulator SDK export and in-sim testing remain future Windows tasks.
