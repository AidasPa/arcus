"""Make a repeating ground detail set from aligned scans, independent of survey colour."""
import hashlib
import json
import math
from pathlib import Path
import tempfile


def smooth(a, radius):
    """Separable box mean with periodic boundaries and bounded working storage."""
    import numpy as np
    if radius < 1:
        return a
    def rows(x):
        out = np.empty_like(x)
        for start in range(0, len(x), 128):
            strip = x[start:start+128]
            padded = np.pad(strip, ((0,0),(radius+1,radius)), mode="wrap")
            total = padded.cumsum(axis=1, dtype="float64")
            width = 2*radius+1
            out[start:start+128] = (total[:,width:]-total[:,:-width])/width
        return out
    return rows(rows(a).T).T


def relief(data, period, gain):
    import numpy as np
    # Scale the pilot's 2 m / 4096 scan filters to the supplied texel pitch.
    scale = len(data)*2/(4096*period)
    def blur(a, r):
        return smooth(a, min(len(a)//2, round(r*scale)))
    signal = data-blur(blur(data, 35), 35)
    signal += .42*(blur(data, 2)-blur(data, 14))
    energy = blur(signal*signal, 85)
    signal *= gain/np.sqrt(.62*energy + .38*signal.var() + 1e-6)
    signal = 124*np.tanh(signal/124)
    return np.clip(128+np.rint(signal-signal.mean()), 4, 252).astype("uint8")


def detail(albedo, normal, roughness, output, convention, metres, evidence, offset=(0,0)):
    import numpy as np
    from PIL import Image
    if output.exists():
        raise ValueError("Choose a new destination directory")
    if not math.isfinite(metres) or metres <= 0 or convention not in ("gl","dx") or not evidence.strip():
        raise ValueError("Supply a physical width, normal convention and evidence ID")
    inputs, outputs = {}, {}
    def read(role, path):
        with path.open("rb") as f:
            sha = hashlib.file_digest(f, "sha256").hexdigest()
        with Image.open(path) as im:
            if (im.mode not in (("RGB",) if role == "normal" else ("RGB","L"))
                    or im.format not in ("PNG","JPEG") or "transparency" in im.info):
                raise ValueError(f"Expected opaque RGB normal and RGB or grey scans for {role}")
            if im.format == "PNG" and path.read_bytes()[24] != 8:
                raise ValueError("Use 8-bit scan masters")
            if im.width != im.height or im.width < 8 or im.width & (im.width-1):
                raise ValueError("Use square power-of-two scans of at least 8 pixels")
            if inputs and inputs["albedo"]["pixels"] != im.width:
                raise ValueError("Use matching dimensions for all maps")
            inputs[role] = dict(file=path.name, sha256=sha, pixels=im.width)
            arr = np.asarray(im if role == "normal" else im.convert("L"))
            return np.roll(arr, offset, axis=(1,0))
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp)/"detail"
        stage.mkdir()
        def save(name, data):
            path = stage/name
            Image.fromarray(data).save(path)
            with path.open("rb") as f:
                outputs[name] = hashlib.file_digest(f, "sha256").hexdigest()
        for role, path, name, gain in (("albedo",albedo,"color.png",42),
                                        ("roughness",roughness,"roughness.png",23)):
            save(name, relief(read(role, path).astype("float32"), metres, gain))
        normals = read("normal",normal)
        for start in range(0,len(normals),256):
            block = normals[start:start+256]
            n = block.astype("float32")-127.5
            n[:,:,0] *= 1.08
            n[:,:,1] *= -1.08 if convention == "gl" else 1.08
            n *= (127.5/np.linalg.norm(n,axis=2))[:,:,None]
            block[:] = np.rint(n+127.5).clip(0,255)
        save("normal.png", normals)
        report = dict(kind="ground_detail", evidence=evidence, inputs=inputs, outputs=outputs,
                      repeat_m=metres, offset_px=list(offset), source_normal=convention,
                      output_normal="dx", neutral=128, color_gain=42, roughness_gain=23,
                      slope_gain=1.08, mm_per_texel=1000*metres/len(normals))
        (stage/"recipe.json").write_text(json.dumps(report, indent=2), encoding="utf8")
        stage.rename(output)
    return report
