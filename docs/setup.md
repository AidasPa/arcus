# Portable setup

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
