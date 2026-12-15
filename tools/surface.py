"""Measure a repeat or paint profile and prepare model textures without changing the masters."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import io
import tempfile


def linear(c):
    v = c / 255
    return ((v+.055)/1.055)**2.4 if v > .04045 else v / 12.92


def sample(rgb):
    if len(rgb) != 3 or not all(type(v) is int and 0 <= v <= 255 for v in rgb):
        raise ValueError("Use three 8-bit sRGB integers per sample")
    return sum(map(linear, rgb))/3


def crossings(profile, level):
    """Find transitions across the local half-contrast level in station metres."""
    hits = []
    prev = None
    for station, rgb in profile:
        if not math.isfinite(station) or (prev is not None and station <= prev[0]):
            raise ValueError("Use increasing finite stations")
        if rgb is None:
            prev = (station, None)
            continue
        value = sample(rgb)
        if prev is not None and prev[1] is not None:
            x, y = prev
            if (y < level) != (value < level):
                hits.append(x + (station-x)*(level-y)/(value-y))
        prev = (station, value)
    return hits


def paint(spec, fade):
    """Preserve missing observations and permit an explicitly bounded artistic trim."""
    if not 0 <= fade <= 1:
        raise ValueError("Fade must be between zero and one")
    white = sample(spec["fresh_rgb"])
    result = []
    seen = set()
    for group in spec["groups"]:
        label = group["id"]
        if not label or label in seen:
            raise ValueError("Each group needs a unique ID")
        seen.add(label)
        strength = adjusted = edges = None
        if group.get("visible", True) and group.get("paint_rgb") and group.get("pavement_rgb"):
            base = sample(group["pavement_rgb"])
            if white-base > .01:
                observed = sample(group["paint_rgb"])
                strength = min(1., max(0., (observed-base)/(white-base)))
                if "profile" in group and observed-base > .01:
                    edges = crossings(group["profile"], (observed+base)/2)
                x = min(1., (1-strength)*3)
                adjusted = strength*(1-fade*x*x*(3-2*x))
        result.append(dict(id=label, evidence=group["evidence"], strength=strength, alpha=adjusted, crossings_m=edges))
    return dict(groups=result, max_relative_fade=fade)


def repeat(path, period):
    import numpy as np
    from PIL import Image
    if not math.isfinite(period) or period <= 0:
        raise ValueError("Use a positive physical repeat in metres")
    with Image.open(path) as im:
        if im.mode not in ("RGB", "RGBA", "L") or min(im.size) < 4 or im.width != im.height:
            raise ValueError("Provide a square RGB, RGBA or grey tile of at least 4 pixels")
        report = dict(size=list(im.size), mm_per_texel=1000*period/im.width, channels={})
        for name in im.getbands():
            a = np.asarray(im.getchannel(name))
            axes = {}
            for axis, label in enumerate(("column", "row")):
                profile = a.mean(axis=axis)
                harmonic = 2*abs(np.fft.rfft(profile)[1])/len(profile)
                axes[label] = dict(mean_std=float(profile.std()), once_per_tile=float(harmonic))
            report["channels"][name] = axes
    return report


def pack(albedo, normal, roughness, output, convention, ao=None, metallic=None):
    """MSFS standard model maps only. Keep alpha and all dimensions intact."""
    from PIL import Image, ImageOps
    if output.exists():
        raise ValueError("Choose a new destination directory")
    if convention not in ("gl", "dx"):
        raise ValueError("Explicitly choose gl or dx normals")
    inputs = {}
    def read(role, path, modes):
        raw = path.read_bytes()
        with Image.open(io.BytesIO(raw)) as im:
            if im.mode not in modes or im.format != "PNG" or raw[24] != 8:
                raise ValueError(f"{role}: expected an 8-bit {' or '.join(modes)} PNG")
            inputs[role] = dict(file=path.name, sha256=hashlib.sha256(raw).hexdigest())
            if "transparency" in im.info:
                if role != "albedo":
                    raise ValueError(f"{role}: data maps must be opaque")
                return im.convert("RGBA")
            return im.copy()
    color = read("albedo", albedo, ("RGB", "RGBA"))
    if any(n & (n-1) for n in color.size):
        raise ValueError("Use power-of-two dimensions")
    n = read("normal", normal, ("RGB",))
    rough = read("roughness", roughness, ("L",))
    occ = read("ao", ao, ("L",)) if ao else Image.new("L", color.size, 255)
    metal = read("metallic", metallic, ("L",)) if metallic else Image.new("L", color.size, 0)
    if any(im.size != color.size for im in (rough, n, occ, metal)):
        raise ValueError("All masters must have identical dimensions")
    if convention == "gl":
        x, y, z = n.split()
        n = Image.merge("RGB", (x, ImageOps.invert(y), z))
    comp = Image.merge("RGB", (occ, rough, metal))
    report = dict(inputs=inputs, dimensions=list(color.size), source_normal=convention,
                  output_normal="dx", comp=["ao" if ao else 255, "roughness", "metallic" if metallic else 0],
                  outputs={})
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as name:
        stage = Path(name) / "maps"
        stage.mkdir()
        for filename, im in [("albd.png", color), ("norm.png", n), ("comp.png", comp)]:
            im.info.clear()
            target = stage / filename
            im.save(target)
            report["outputs"][filename] = hashlib.sha256(target.read_bytes()).hexdigest()
        (stage/"recipe.json").write_bytes((json.dumps(report, sort_keys=True, indent=2)+"\n").encode())
        stage.replace(output)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    measure = sub.add_parser("paint", help="Estimate linear-light paint strength from local sRGB medians")
    measure.add_argument("spec", type=Path)
    measure.add_argument("--fade", type=float, default=0, help="Optional maximum relative trim, e.g. 0.03")
    tile = sub.add_parser("repeat", help="Measure physical pitch and broad directional bands")
    tile.add_argument("image", type=Path)
    tile.add_argument("--metres", required=True, type=float)
    model = sub.add_parser("pack", help="Write standard model ALBD, DirectX NORM, COMP and hashes")
    for role in ("albedo", "normal", "roughness", "ao", "metallic"):
        model.add_argument("--"+role, type=Path, required=role not in ("ao", "metallic"))
    model.add_argument("--convention", choices=("gl", "dx"), required=True)
    model.add_argument("output", type=Path)
    ground = sub.add_parser("detail", help="Prepare separate scanned ground relief and colour detail")
    ground.add_argument("output", type=Path)
    for role in ("albedo", "normal", "roughness"):
        ground.add_argument("--"+role, type=Path, required=True)
    ground.add_argument("--metres", type=float, required=True)
    ground.add_argument("--convention", choices=("gl", "dx"), required=True)
    ground.add_argument("--evidence", required=True)
    ground.add_argument("--offset", nargs=2, type=int, metavar=("X", "Y"), default=(0,0))
    args = vars(parser.parse_args())
    cmd = args.pop("cmd")
    try:
        if cmd == "detail":
            from detail import detail
            result = detail(**args)
        elif cmd == "paint":
            result = paint(json.loads(args["spec"].read_bytes()), args["fade"])
        elif cmd == "repeat":
            result = repeat(args["image"], args["metres"])
        else:
            result = pack(**args)
    except ImportError:
        parser.error("Install the portable requirements listed in docs/setup.md")
    except (OSError, TypeError, ValueError, KeyError, AttributeError) as e:
        parser.error(str(e))
    print(json.dumps(result, sort_keys=True, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
