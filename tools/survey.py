"""Register north-up imagery controls and report missing façade evidence."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path


def point(xy):
    if len(xy) != 2 or not all(type(n) in (int, float) and math.isfinite(n) for n in xy):
        raise ValueError("Expected two finite coordinates")
    return xy


def register(spec):
    ox, oy = point(spec["origin_m"])
    west, north = point(spec["outer_nw_m"])
    scale = spec["metres_per_pixel"]
    if type(scale) not in (float, int) or not math.isfinite(scale) or scale <= 0:
        raise ValueError("Expected positive metres_per_pixel")
    results = {}
    for row in spec["points"]:
        label = row["id"]
        if not label or label in results:
            raise ValueError(f"Empty or repeated point ID {label!r}")
        col, line = point(row["pixel"])
        xy = [(west-ox)+(col+.5)*scale, (north-oy)-(line+.5)*scale]
        results[label] = dict(evidence=row["evidence"], local_m=xy)
        if "control_m" in row:
            results[label]["error_m"] = math.dist(xy, point(row["control_m"]))
    return dict(crs=spec["crs"], epoch=spec["epoch"], points=results)


def coverage(spec):
    """Explicit required facings support rotated, nonrectangular and partial structures."""
    matrix = {}
    totals = Counter()
    for building in spec["buildings"]:
        key = building["id"]
        sides = building["facings"]
        if not key or key in matrix or not sides or len(set(sides)) != len(sides):
            raise ValueError(f"Check building ID and required facings for {key}")
        faces = matrix[key] = {s: dict(status="missing", evidence=[]) for s in sides}
        for obs in building.get("views", []):
            face = faces[obs["facing"]]
            status = obs["status"]
            if status not in ("observed", "partial") or not obs["evidence"]:
                raise ValueError("Each observation needs an evidence ID and observed or partial status")
            face["evidence"].append(obs["evidence"])
            if face["status"] != "observed":
                face["status"] = status
        for face in faces.values():
            face["evidence"] = sorted(set(face["evidence"]))
            totals[face["status"]] += 1
    return dict(counts=totals, buildings=matrix)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("register", "coverage"))
    parser.add_argument("spec", type=Path)
    args = parser.parse_args()
    try:
        spec = json.loads(args.spec.read_bytes())
        result = (register if args.action == "register" else coverage)(spec)
    except (KeyError, OSError, AttributeError, ValueError, TypeError) as e:
        parser.error(f"Check survey input: {e}")
    print(json.dumps(result, sort_keys=True, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
