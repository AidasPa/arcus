"""Plan imagery and check exported seams in a common local east/north metre frame."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path


def finite(n):
    return type(n) in (int, float) and math.isfinite(n)


def geometry(rows, lines=False):
    from shapely.geometry import LineString, Polygon
    ids = set()
    for row in rows:
        label = row["id"]
        if not isinstance(label, str) or not label or label in ids:
            raise ValueError(f"Expected unique nonempty ID, got {label!r}")
        ids.add(label)
        points = row["xy"]
        holes = row.get("holes", [])
        if lines and holes:
            raise ValueError("Supply exported seam paths individually")
        if any(len(ring) < (2 if lines else 3) for ring in [points, *holes]):
            raise ValueError(f"Too few points in {label}")
        if not all(len(p) == 2 and all(map(finite, p)) for ring in [points, *holes] for p in ring):
            raise ValueError(f"Invalid local XY in {label}")
        shape = LineString(points) if lines else Polygon(points, holes)
        if shape.is_empty or not shape.is_valid or shape.length <= 0:
            raise ValueError(f"Invalid geometry for {label}")
        yield row, shape


def plan(spec):
    from shapely import box, STRtree
    span = spec["span_m"]
    period = spec["repeat_m"]
    gutter = spec.get("gutter_px", 16)
    high, low = spec.get("paved_px", 4096), spec.get("other_px", 1024)
    if not all(finite(v) and v > 0 for v in (span, period)):
        raise ValueError("Use positive span_m and repeat_m")
    if not all(type(v) is int and v > 0 and (v & (v-1)) == 0 for v in (high, low)) or high < low:
        raise ValueError("Use power-of-two pixel sizes with paved_px >= other_px")
    if type(gutter) is not int or not 0 <= 2*gutter < low:
        raise ValueError("Gutter must leave a positive interior")
    ox, oy = spec.get("origin_m", [0, 0])
    if not all(map(finite, (ox, oy))):
        raise ValueError("Invalid origin_m")
    items = list(geometry(spec["surfaces"]))
    if not items or any(r["role"] not in ("paved", "other") for r, _ in items):
        raise ValueError("Supply at least one base surface. Use paved or other")
    # Enumerate candidate interiors per polygon. Disconnected aprons need no
    # empty intermediate frames. Gutter-only contact never raises priority.
    cells = set()
    for _, shape in items:
        w, s, e, n = shape.bounds
        for col in range(math.floor((w-ox)/span), math.ceil((e-ox)/span)):
            for row in range(math.floor((s-oy)/span), math.ceil((n-oy)/span)):
                cells.add((col, row))
    tree = STRtree([shape for _, shape in items])
    tiles = []
    for col, row in sorted(cells):
        w, s = ox+col*span, oy+row*span
        e, n = ox+(col+1)*span, oy+(row+1)*span
        frame = box(w, s, e, n)
        hits = [items[i][0] for i in tree.query(frame) if frame.intersection(items[i][1]).area > 0]
        if not hits:
            continue
        reasons = sorted(r["id"] for r in hits if r["role"] == "paved")
        size = high if reasons else low
        pitch = span/(size-2*gutter)
        g = pitch*gutter
        # The detail UV frame covers the padded raster. Do not reset phase on
        # seams, even for negative coordinates or noninteger repeat counts.
        tiles.append(dict(cell=[col, row], paved_ids=reasons, sources=sorted(r["id"] for r in hits),
                          pixels=size, pitch_m=pitch, bounds_m=[w, s, e, n],
                          padded_bounds_m=[w-g, s-g, e+g, n+g],
                          detail_uv=[(w-g-ox)/period, (s-g-oy)/period,
                                     (e+g-ox)/period, (n+g-oy)/period]))
    return dict(origin_m=[ox, oy], repeat_m=period, gutter_px=gutter,
                base_pixels=sum(t["pixels"]**2 for t in tiles),
                sizes=Counter(str(t["pixels"]) for t in tiles), tiles=tiles)


def seams(spec, tolerance):
    from shapely import union_all
    if not finite(tolerance) or tolerance <= 0:
        raise ValueError("Use a positive tolerance in metres")
    patches = list(geometry(spec["patches"]))
    if not patches:
        raise ValueError("Supply expected patches")
    cover = union_all([line.buffer(tolerance) for _, line in geometry(spec["seams"], lines=True)])
    result = {}
    for row, patch in patches:
        missing = patch.boundary.difference(cover)
        result[row["id"]] = dict(perimeter_m=patch.length, missing_m=missing.length,
                                  gap_bounds_m=list(missing.bounds) if not missing.is_empty else None)
    return dict(tolerance_m=tolerance, complete=all(r["missing_m"] < 1e-8 for r in result.values()),
                patches=result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    create = sub.add_parser("build", help="Cut paving courses, project survey colour and bake selected joints")
    create.add_argument("spec", type=Path)
    create.add_argument("survey", type=Path)
    create.add_argument("output", type=Path)
    sub.add_parser("plan", help="Plan padded base imagery tiles and continuous detail UVs").add_argument("spec", type=Path)
    check = sub.add_parser("seams", help="Test every side and hole of each patch against exported paths")
    check.add_argument("spec", type=Path)
    check.add_argument("--from-build", type=Path, help="Use joint paths from a ground build folder")
    check.add_argument("--tolerance-m", type=float, default=.003)
    args = parser.parse_args()
    try:
        spec = json.loads(args.spec.read_bytes())
        if args.action == "build":
            from pavement import build
            result = build(spec, args.survey, args.output)
        elif args.action == "seams":
            if args.from_build:
                spec["seams"] = json.loads((args.from_build/"ground.json").read_bytes())["seams"]
            result = seams(spec, args.tolerance_m)
        else:
            result = plan(spec)
    except ImportError:
        parser.error("Install the portable requirements listed in docs/setup.md")
    except (KeyError, OSError, AttributeError, ValueError, TypeError, OverflowError) as e:
        parser.error(f"Check the ground spec: {e}")
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    if result.get("complete") is False:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
