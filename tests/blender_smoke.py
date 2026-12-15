"""Run from the repo root with python3 tests/blender_smoke.py."""
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import zlib


def run(script, *args):
    cmd = [os.getenv("BLENDER", "blender"), "-b", "--factory-startup", "--disable-autoexec",
           "--python-exit-code", "1", "-P", "tools/" + script, "--", *args]
    output = subprocess.check_output(cmd, text=True)
    return json.loads(next(line[11:] for line in output.splitlines() if line.startswith("ARCUS_JSON ")))


def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))


def ramp(path):
    # X ramp in red, Y ramp in alpha. Green and blue are uniform.
    pixels = b"".join(b"\0" + b"".join(bytes((x, 32, 0, y)) for x in range(128)) for y in range(128))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 128, 128, 8, 6, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b""))


scene = run("inspect_blend.py")
assert scene["meshes"][0]["triangles"] == 12, scene
assert scene["meshes"][0]["world_bbox_m"] == [2, 2, 2], scene
with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "test.png"
    ramp(path)
    tile, = run("check_tile.py", path)
    assert tile["left_right"]["review_channels"] == ["R"], tile
    assert tile["top_bottom"]["review_channels"] == ["A"], tile
print("Passed mesh and RGBA tile checks with Blender", scene["blender"])

# Check a named view in a temporary file. The source must remain identical.
with tempfile.TemporaryDirectory(prefix="arcus render ") as folder:
    source = Path(folder)/"studio.blend"
    png = Path(folder)/"preview.png"
    expr = ("import bpy; s=bpy.context.scene; s.render.engine='CYCLES'; "
            "s.render.resolution_x=64; s.render.resolution_y=48; s.cycles.samples=1; "
            "s.cycles.use_denoising=False; "
            f"bpy.ops.wm.save_as_mainfile(filepath={str(source)!r})")
    subprocess.check_output([os.getenv("BLENDER", "blender"), "-b", "--factory-startup",
        "--disable-autoexec", "--python-exit-code", "1", "--python-expr", expr])
    before = source.read_bytes()
    import sys
    output = subprocess.check_output([sys.executable, "arcus.py", "render", str(source),
                                      "Camera", str(png)], text=True)
    assert "ARCUS_JSON " in output and png.read_bytes().startswith(b"\x89PNG")
    assert before == source.read_bytes()
    print("Passed named-camera render without scene changes")

# Build a two-course pavement with a masked film. Reopen without its source maps.
with tempfile.TemporaryDirectory(prefix="arcus paving ") as folder:
    from PIL import Image
    import shutil
    d = Path(folder)
    survey, normal, mask = d/"survey.png", d/"normal.png", d/"opacity.png"
    Image.new("RGB",(256,256),(105,110,115)).save(survey)
    Image.new("RGB",(256,256),(128,128,255)).save(normal)
    Image.new("L",(256,256),190).save(mask)
    spec = json.loads(Path("examples/paving.json").read_bytes())
    spec["detail_sets"] = {"fresh":str(d/"scan")}
    spec["decals"][0]["mask"] = str(mask)
    views = json.loads(Path("examples/views.json").read_bytes())
    views.update(pixels=[96,64],samples=1)
    for name, data in (("paving",spec),("views",views)):
        (d/(name+".json")).write_text(json.dumps(data),encoding="utf8")
    def command(*args):
        return subprocess.check_output([sys.executable,"arcus.py",*args],text=True)
    command("surface","detail",d/"scan","--albedo",survey,"--normal",normal,
            "--roughness",mask,"--metres","2","--convention","gl","--evidence","synthetic")
    command("ground","build",d/"paving.json",survey,d/"build")
    command("preview",d/"build",d/"views.json",d/"out")
    for n in ("01.png","02.png"):
        with Image.open(d/"out"/n) as frame:
            assert frame.size == (96,64)
    shutil.rmtree(d/"build")
    report = command("inspect",d/"out/ground.blend")
    saved = json.loads(next(line[11:] for line in report.splitlines() if line.startswith("ARCUS_JSON ")))
    assert saved["cameras"] == sorted(v["name"] for v in views["views"])
    assert len(saved["meshes"]) == 3 and not saved["missing_images"]
    assert all(m["uv_layers"] == ["Survey","Detail"] for m in saved["meshes"])
    print("Passed packed paving scene and named views")
