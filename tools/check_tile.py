"""Compare a tile's wrap boundary to adjacent pixel differences inside the image."""
import json
from pathlib import Path
import sys

import bpy
import numpy as np


def compare(data, axis):
    # Average across each row or column, retaining individual channels.
    lines = np.moveaxis(data, axis, 0)
    seam = np.abs(lines[-1] - lines[0]).mean(axis=0)
    # Chunk the differences to avoid a full float image copy for large inputs.
    baseline = np.concatenate([
        np.abs(np.diff(lines[i:i+65], axis=0)).mean(axis=1)
        for i in range(0, len(lines)-1, 64)
    ])
    p95 = np.percentile(baseline, 95, axis=0)
    return dict(edge_mae=seam.tolist(), interior_p95=p95.tolist(),
                review_channels=[name for name, flag in zip("RGBA", seam > p95 + 1e-6) if flag])


def check(path):
    image = bpy.data.images.load(str(path.resolve()), check_existing=False)
    try:
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        w, h = image.size
        if min(w, h) < 2 or image.channels != 4:
            raise ValueError(f"Expected an RGBA buffer at least 2x2 for {path}")
        data = np.empty(w*h*4, dtype=np.float32)
        image.pixels.foreach_get(data)
        data = data.reshape(h, w, 4)
        if not np.isfinite(data).all():
            raise ValueError(f"Non-finite pixels in {path}")
        return dict(path=str(path), size=[w, h], left_right=compare(data, 1),
                    top_bottom=compare(data, 0))
    finally:
        bpy.data.images.remove(image)


paths = sys.argv[sys.argv.index("--")+1:]
if not paths:
    raise ValueError("Provide at least one tile path after --")
print("ARCUS_JSON " + json.dumps([check(Path(p)) for p in paths]))
