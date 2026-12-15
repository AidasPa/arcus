"""Compress a folder of RGB PNG renders in parallel without resizing the masters."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import io
import json
import math
from pathlib import Path
import tempfile


def proofs(source, output, max_mb=5, jobs=4):
    from PIL import Image
    if not source.is_dir() or output.exists():
        raise ValueError("Choose a source folder and an unused destination")
    if not math.isfinite(max_mb) or max_mb <= 0 or jobs < 1:
        raise ValueError("Use positive --max-mb and --jobs")
    files = sorted(p.relative_to(source) for p in source.rglob("*")
                   if p.is_file() and p.suffix.lower()==".png")
    if not files or len({str(p.with_suffix(".jpg")).casefold() for p in files}) != len(files):
        raise ValueError("Expected PNG files with distinct output names")
    limit = max_mb*1_000_000
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as folder:
        stage = Path(folder)/"review"
        def encode(rel):
            dest = stage/rel.with_suffix(".jpg")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with Image.open(source/rel) as im:
                if im.mode != "RGB" or im.format != "PNG" or "transparency" in im.info:
                    raise ValueError(f"Expected opaque RGB PNG: {rel}")
                # Find a high usable quality. The byte count is checked again on disk.
                low, high, best = 1, 100, 0
                payload = None
                while low <= high:
                    q = (low+high)//2
                    buffer = io.BytesIO()
                    opts = dict(quality=q, subsampling=0, icc_profile=im.info.get("icc_profile"))
                    im.save(buffer, "JPEG", **opts)
                    # Avoid exhausting the optimising encoder's fixed buffer on
                    # high entropy frames. A plain JPEG may already fit.
                    capacity = im.width*im.height*(2 if q >= 95 else 1)
                    if limit <= buffer.tell() < capacity:
                        buffer = io.BytesIO()
                        im.save(buffer, "JPEG", optimize=True, **opts)
                    if buffer.tell() < limit:
                        best, low = q, q+1
                        payload = buffer.getvalue()
                    else:
                        high = q-1
                if payload is None:
                    raise ValueError(f"Cannot fit {rel} at original resolution")
                dest.write_bytes(payload)
                with Image.open(dest) as check:
                    check.load()
                    if check.size != im.size or dest.stat().st_size >= limit:
                        raise ValueError(f"Output check failed for {rel}")
                return dict(image=dest.relative_to(stage).as_posix(), quality=best,
                            size=list(im.size), bytes=dest.stat().st_size)
        with ThreadPoolExecutor(max_workers=min(jobs,len(files))) as pool:
            report = list(pool.map(encode, files))
        stage.rename(output)
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--max-mb", type=float, default=5)
    p.add_argument("--jobs", type=int, default=4)
    try:
        print(json.dumps(proofs(**vars(p.parse_args())), indent=2))
    except ImportError:
        p.error("Install the portable requirements listed in docs/setup.md")
    except (OSError, ValueError, OverflowError) as e:
        p.error(str(e))
