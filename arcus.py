"""Arcus local scenery tools

Run python arcus.py COMMAND from the directory that owns your inputs.

  refs                       build a reference catalog
  survey                     register imagery controls or list missing views
  plates SITE.json OUTPUT    mosaic local georeferenced images into tracing tiles
  scene INDEX.json NEW.blend create Blender reference planes and building massing
  ground                     plan frames, build paving polygons or check seams
  surface                    prepare scan detail, measure paint, check or pack maps
  preview BUILD VIEWS OUTPUT build a Blender ground scene and render saved views
  proofs INPUT OUTPUT        parallel full-resolution JPEGs under 5 MB by default
  package                    check SDK/Community ZIPs or wrap a compiled folder
  inspect SCENE              inventory a trusted Blender file
  render SCENE CAMERA PNG    render a named camera to a new PNG
  tile IMAGE ...             inspect repeating texture edges with Blender
  test [--portable | --all]  run offline checks
  blender, python, material, qgis, colmap, laspy, overturemaps, oiiotool, rio,
  sam-python, comfy          run an installed tool with the remaining arguments

Use --help after refs, survey, ground, surface or package for options.
"""
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TOOLS = ROOT / "tools"


def venv_bin(folder, program="python", windows=None):
    if windows is None:
        windows = os.name == "nt"
    return folder / "Scripts" / (program + ".exe") if windows else folder / "bin" / program


def executable(name):
    override = os.getenv({"material": "MATERIAL_MAKER"}.get(name, name.upper()))
    if override:
        return override
    if sys.platform == "darwin" and name == "blender":
        # Prefer the author's LTS installation to a different version on PATH.
        for base in (Path.home() / "Applications", Path("/Applications")):
            for app in ("Blender 5.2 LTS.app", "Blender.app"):
                binary = base / app / "Contents/MacOS/Blender"
                if binary.is_file():
                    return str(binary)
    for candidate in {"material": ["material_maker", "material-maker"]}.get(name, [name]):
        local = venv_bin(ROOT / ".venv", candidate)
        if local.is_file():
            return str(local)
        found = shutil.which(candidate)
        if found:
            return found
    if os.name == "nt" and name == "blender":
        installs = sorted((Path(os.getenv("ProgramFiles", "C:/Program Files")) /
                           "Blender Foundation").glob("Blender */blender.exe"))
        if installs:
            return str(installs[-1])
    return None


def run(*args, cwd=None, **env):
    child = dict(os.environ, **env)
    if os.name != "nt":
        if cwd:
            os.chdir(cwd)
        os.execvpe(str(args[0]), [str(x) for x in args], child)
    return subprocess.call(args, cwd=cwd, env=child)


def checks(python, args):
    if args not in ([], ["--portable"], ["--all"]):
        raise ValueError("Usage: python arcus.py test [--portable | --all]")
    jobs = [(["-m", "unittest", "discover", "-s", "tests"], {})]
    portable = subprocess.call([python, "-c",
        "from importlib.util import find_spec; "
        "raise SystemExit(any(find_spec(m) is None for m in ('numpy', 'PIL', 'shapely')))"]) == 0
    if portable:
        jobs.append((["tests/portable_smoke.py"], {}))
    elif args:
        raise ValueError("Install requirements/portable.txt before a full test run (see docs/setup.md)")
    else:
        print("Skipping portable examples (install requirements/portable.txt)", flush=True)
    if args != ["--portable"]:
        blender = executable("blender")
        if blender:
            jobs.append((["tests/blender_smoke.py"], {"BLENDER": blender}))
        elif args:
            raise ValueError("Set BLENDER to an installed executable")
        else:
            print("Skipping Blender checks (executable unavailable)", flush=True)
        if args or subprocess.call([python, "-c",
                "from importlib.util import find_spec; raise SystemExit(find_spec('pycolmap') is None)"]) == 0:
            jobs.append((["tests/stack_smoke.py"], {}))
        else:
            print("Use test --all to include the full authoring stack", flush=True)
    for command, env in jobs:
        code = subprocess.call([python, "-X", "utf8", *command], cwd=ROOT, env=dict(os.environ, **env))
        if code:
            return code
    return 0


def main(argv):
    cmd, *args = argv or ["help"]
    if cmd in ("help", "-h", "--help"):
        print(__doc__)
        return 0
    python = venv_bin(ROOT / ".venv")
    if not python.is_file():
        python = Path(sys.executable)
    if cmd in ("refs", "survey", "plates", "ground", "surface", "package", "proofs"):
        return run(python, "-X", "utf8", TOOLS / (cmd + ".py"), *args)
    if cmd == "python":
        return run(python, *args)
    if cmd == "test":
        return checks(python, args)
    if cmd in ("inspect", "tile", "render", "preview", "scene"):
        script = {"inspect": "inspect_blend", "tile": "check_tile", "render": "render_view",
                  "preview": "preview_ground", "scene": "scene"}[cmd]
        scene = []
        if cmd == "scene":
            usage = "Usage: arcus scene INDEX.json NEW.blend"
            if args in (["--help"], ["-h"]):
                print(usage)
                return 0
            if (len(args) != 2 or not Path(args[0]).is_file() or Path(args[1]).exists()
                    or Path(args[1]).suffix.lower() != ".blend"):
                raise ValueError(usage)
            args = [Path(a).resolve() for a in args]
        elif cmd == "preview":
            if args in (["--help"], ["-h"]):
                print("Usage: arcus preview BUILD_DIRECTORY VIEWS.json NEW_OUTPUT_DIRECTORY")
                return 0
            if (len(args) != 3 or not (Path(args[0])/"ground.json").is_file()
                    or not Path(args[1]).is_file() or Path(args[2]).exists()):
                raise ValueError("Supply a ground build directory, views JSON and a new output folder")
            args = [Path(a).resolve() for a in args]
        elif cmd != "tile":
            if len(args) != (1 if cmd == "inspect" else 3) or not Path(args[0]).is_file():
                raise ValueError("Supply a scene path" + (" followed by CAMERA OUTPUT.png" if cmd == "render" else ""))
            scene = [Path(args.pop(0)).resolve()]
        if cmd == "render":
            output = Path(args[1]).resolve()
            if output.suffix.lower() != ".png" or output.exists():
                raise ValueError("Choose a new PNG path")
            args[1] = output
        args = ["-b", "--factory-startup", "--disable-autoexec", *scene,
                "--python-exit-code", "1", "-P", TOOLS / (script + ".py"), "--", *args]
        cmd = "blender"
    if cmd == "sam-python":
        return run(venv_bin(ROOT / "work/sam"), *args)
    if cmd == "comfy":
        base = ROOT / "work/ComfyUI"
        flags = []
        for name in ("input", "output", "temp", "user"):
            folder = Path.cwd() / "work/comfy" / name
            folder.mkdir(parents=True, exist_ok=True)
            flags.extend([f"--{name}-directory", folder])
        return run(venv_bin(base / ".venv"), "main.py", "--listen", "127.0.0.1",
                   "--offline", "--disable-auto-launch", *flags, *args, cwd=base)
    if cmd in ("blender", "material", "qgis", "colmap", "laspy", "overturemaps", "oiiotool", "rio"):
        binary = executable(cmd)
        if binary:
            return run(binary, *args)
        if sys.platform == "darwin" and cmd in ("material", "qgis"):
            app = "Material Maker" if cmd == "material" else "QGIS-final-4_4_0"
            return run("open", "-a", app, *args)
        raise ValueError(f"Cannot find {cmd}. Configure its executable or PATH (see docs/setup.md).")
    raise ValueError(f"Unknown command {cmd}. Run python arcus.py help")


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError) as error:
        sys.exit(f"Arcus: {error}")
