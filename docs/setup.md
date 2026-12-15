# Set up a scenery workstation

Ask the agent to [set up the environment](prompts.md#set-up-the-environment) from the airport folder. The [setup skill](../.agents/skills/arcus-setup/SKILL.md) directs it to install, configure and test the tools needed for the requested work. Reading Arcus alone needs no installation.

## Choose the hosts

For the shortest path from a model edit to a live MSFS check, put Blender LTS, MSFS, its matching SDK and the project on a Windows machine with a current GPU driver. Budget local SSD space for the source maps, temporary bakes, compiled output and a known good revision at the same time. For a split setup, keep authoring local and run the simulator and SDK on Windows. Use the same Blender and exporter versions wherever the same file will be edited or exported.

| Work | Install and connect | Prove it works |
| --- | --- | --- |
| Research | Browser with computer use, project evidence folder and any requested [3D viewer](imagery.md#live-3d-reference) | Open a permitted source, record its ID and reopen the link |
| Geometry and review | Git, Python, Arcus dependencies and [Blender LTS](https://www.blender.org/download/lts/) | Render the temporary scene, reopen the paving example and verify named views |
| Survey and materials | Full authoring environment, QGIS for interactive GIS, FFmpeg for authorized local video, project texture tools | Check a known control, open a real data file and inspect a texture at native resolution |
| MSFS production | Target simulator, SDK Core, compatible Blender add-on and SDK package tool | Export a textured object, compile it in a sample project and check a visible change in DevMode |

## Install missing tools

1. Inspect the host before installing. In PowerShell use `Get-Command git,uv,python,blender,ffmpeg` and check installed applications and custom SDK paths. On macOS or Linux use `command -v` for each binary and check application bundles. Verify versions directly. A tool outside PATH may already be installed.
2. Install missing Git, [uv](https://docs.astral.sh/uv/getting-started/installation/) and any needed command-line tools using the system package manager or official installer. On Windows resolve package IDs with `winget search` and verify the publisher and version with `winget show --id <id> --exact` before `winget install --id <id> --exact`. On macOS with Homebrew use `brew install` for missing formulas. On Linux use the host distribution's packages and official binaries where needed. Use the vendor's runtime installer if a specific prerequisite is missing. Avoid unrelated SDKs and toolchains.
3. For a full setup run these commands in the Arcus checkout with a dedicated .venv. If a compatible environment is already in place, test it first. Use the portable setup below when only the core tools are needed or the host lacks wheels for the complete stack.

```sh
uv python install 3.13
uv sync --locked --inexact --python 3.13
uv run --no-sync python arcus.py test --portable
```

The full [authoring environment](../pyproject.toml) includes GIS, point cloud, image processing, material and geometry libraries. Leave Blender's bundled Python separate. Use the Arcus launcher from the airport folder for project commands. Keep executable paths in the harness environment or an ignored local launch script. Check them from a new terminal and the agent's own process.

## Portable setup

Use Python 3.11, 3.12 or 3.13. The reference catalog, survey tools, paint calculations and package checks use only the standard library. For geometry, repeat analysis and model packing install the [three portable dependencies](../requirements/portable.txt). Run from the Arcus checkout. No shell activation is required.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/portable.txt
.\arcus.cmd test --portable
.\arcus.cmd ground plan examples/ground.json
```

### Linux and macOS

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements/portable.txt
./arcus test --portable
./arcus ground plan examples/ground.json
```

### Other environments

Run `python arcus.py help` directly with an interpreter and the libraries for your platform. The launcher prefers the checkout’s .venv when present. It preserves the caller's working directory. Use `python ../arcus/arcus.py` from a sibling project. The [examples](toolbox.md) use local files and synthetic inputs.

## Optional tools

The [paving example](paving.md) uses Shapely 2.1 or later with GEOS 3.10 or later for constrained triangulation. Refresh the portable requirements on older installs. Only the scene and render steps require Blender.

Set an executable path with `BLENDER`, `MATERIAL_MAKER`, `QGIS` or `COLMAP`, or put the program on PATH. Use the executable inside an application bundle on macOS. Blender discovery also checks the pilot's LTS location on macOS and standard Program Files installs on Windows. The Arcus Python environment stays separate from Blender's Python.

```powershell
$env:BLENDER = 'D:\3D Tools\Blender\blender.exe'
python arcus.py inspect work/review.blend
```

```sh
BLENDER=/opt/blender/blender python3 arcus.py inspect work/review.blend
```

For the optional geospatial and reconstruction environment, see the [tool research archive](stack.md) and [original Mac runtime notes](mac-pilot.md). Keep experiments separate from the project environment.

## Verify

* `python arcus.py test --portable` requires the three portable dependencies and runs the unit tests and example commands.
* `python arcus.py test` runs the available checks, including Blender and the larger stack when detected. A minimal standard library environment skips dependent cases.
* `python arcus.py test --all` requires Blender and the full stack. The Blender check renders a temporary camera and verifies that the scene bytes are unchanged.

Portable CI exercises Windows, Linux and macOS with Python 3.11 and 3.13. The local pilot used Blender 5.2.5 LTS. Neither local tests nor CI compile an MSFS project or certify simulator appearance.

## Connect Blender and the simulator

1. Check the project's target and the [SDK Blender compatibility list](https://docs.flightsimulator.com/msfs2024/retail/models-and-textures/plugins/blender-plugin/the-blender-plugins/). For a new MSFS 2024 setup, choose a supported LTS build such as 5.2 LTS. Install the correct OS and CPU release from Blender, verify its published checksum and set `BLENDER` to the executable. Keep an existing compatible version for older projects. Run `./arcus test` or `.\arcus.cmd test` and confirm Blender ran. The factory-startup check exercises rendering separately from user add-ons.
2. On Windows locate the licensed simulator or install it from the owner's library. For MSFS 2024 enable [Developer Mode](https://docs.flightsimulator.com/msfs2024/retail/introduction/sdk-overview/) and obtain the matching Core MSI from [Help → SDK Installer](https://docs.flightsimulator.com/msfs2024/retail/devmode/menus/help/). Check the MSI product and version, verify a valid Microsoft signature with `Get-AuthenticodeSignature`, then install Core and obtain the separate scenery samples as needed. Check for `Tools\bin\fspackagetool.exe` and `Tools\Blender\addons` under the installed SDK root. Use the corresponding SDK for other simulator editions.
3. In the Blender profile used for exports, open **Preferences → File Paths → Script Directories**. Add the SDK's `Tools\Blender` folder. Restart Blender after saving work, enable `io_scene_gltf2_msfs_2024` in Add-ons and save preferences. Enable the matching LOD tools if needed. Keep only the intended simulator exporter active. If the authoring host lacks the exporter, transfer the scene with its dependencies and export on Windows.
4. Export a disposable textured object with distinct front and back faces and a known metre dimension. Inspect the glTF, linked buffers, maps, model definition and placement. Use a working copy of an SDK scenery sample. Build the unchanged sample first, then replace a test model through the project's normal export process. Check scale, orientation, texture and placement in the compiled revision. Save logs in the project work folder.
5. For a running simulator follow [Build and Mount and live reloading](../.agents/skills/arcus-msfs/SKILL.md). For a standalone [Package Tool](https://docs.flightsimulator.com/msfs2024/retail/sdk-tools/package-tool/package-tool/) check set `$sdkRoot` and `$projectXml` to the verified absolute paths and run from the airport folder.

```powershell
$tool = Join-Path $sdkRoot 'Tools\bin\fspackagetool.exe'
$run = Join-Path (Get-Location).Path ("work\sdk-" + [guid]::NewGuid().ToString())
$out = Join-Path $run 'output'
$temp = Join-Path $run 'temp'
New-Item -ItemType Directory -Path $out,$temp | Out-Null
& $tool $projectXml -outputdir $out -tempdir $temp -nopause
if ($LASTEXITCODE -ne 0) { throw "Package Tool failed ($LASTEXITCODE)" }
```

Inspect the build log, manifest, layout, model and texture outputs even on a zero exit. Check a distinctive change at the saved viewpoint before reporting a live integration. Preserve the existing Community install.

## Connect a remote Windows host

Use the developer's existing authorized transfer and desktop connection. Check free space and write a small probe into a fresh staging directory. Compare its hash at both ends. Transfer a complete revision with a relative path, size and checksum list. Resume interrupted transfers by sending missing or mismatched files. Verify the whole list before switching the project path. Build from that staged XML on Windows and confirm the mounted revision. Leave a working rollback path and record which stage each host verified.
