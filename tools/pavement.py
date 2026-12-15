"""Build local ground polygons and a lossless survey base with explicit joint masks."""
import hashlib
import json
import math
from pathlib import Path
import shutil
import tempfile

if __package__:
    from .ground import finite, geometry
else:
    from ground import finite, geometry


def positive(value, name):
    if not finite(value) or value <= 0:
        raise ValueError(f"Expected positive {name}")
    return value


def label(row, key):
    value = row[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected a nonempty {key}")
    return value


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def polygons(shape):
    if shape.geom_type == "Polygon" and shape.area:
        yield shape
    elif hasattr(shape, "geoms"):
        for part in shape.geoms:
            yield from polygons(part)


def courses(rows):
    """Later pours replace earlier material. Only visible surfaces own joins."""
    import shapely as sh
    source = list(geometry(rows))
    if not source:
        raise ValueError("Supply at least one course")
    tree = sh.STRtree([p for _, p in source])
    exposed = {}
    for i, (row, shape) in enumerate(source):
        label(row, "evidence")
        label(row, "material")
        over = [source[j][1] for j in sorted(tree.query(shape)) if j > i]
        visible = shape.difference(sh.union_all(over)) if over else shape
        if visible.area <= 0:
            raise ValueError(f"Fully obscured course {row['id']}")
        exposed[row["id"]] = visible
    return exposed


def line_parts(shape):
    if shape.geom_type in ("LineString", "LinearRing") and shape.length:
        yield shape
    elif hasattr(shape, "geoms"):
        for part in shape.geoms:
            yield from line_parts(part)


def trace(spec, exposed, footprint):
    """Use only reviewed transitions. UV cuts and outer tile edges have no role."""
    import shapely as sh
    paths, ids, pairs = [], set(), set()
    for row in spec.get("joints", []):
        key = label(row, "id")
        if key in ids or ("between" in row) == ("xy" in row):
            raise ValueError(f"Expected unique joint with either between or xy: {key}")
        ids.add(key)
        if "between" in row:
            a, b = row["between"]
            pair = frozenset([a, b])
            if a == b or pair in pairs:
                raise ValueError(f"Invalid or duplicate joint pair {a}, {b}")
            pairs.add(pair)
            shared = exposed[a].boundary.intersection(exposed[b].boundary)
            path = sh.line_merge(shared)
        else:
            _, line = next(geometry([row], lines=True))
            path = line.intersection(footprint)
        lines = list(line_parts(path))
        if not lines:
            raise ValueError(f"No visible joint length for {key}")
        strength = row["strength"]
        if not finite(strength) or not 0 < strength <= 1:
            raise ValueError(f"Invalid joint strength for {key}")
        for i, line in enumerate(lines):
            paths.append(dict(id=f"{len(paths)+1}-{key}", joint=key,
                              evidence=label(row, "evidence"), xy=list(line.coords),
                              width_m=positive(row["width_m"], "joint width"),
                              strength=strength))
    return paths


def bake(rgb, origin, pitch, paths):
    """Rasterise metric distance at pixel centres, restricting work to segment bounds."""
    import numpy as np
    width, height = rgb.size
    west, north = origin
    loss = np.zeros((height, width), dtype=np.uint8)
    for path in paths:
        radius = .5 * path["width_m"] / pitch
        # Smooth coverage and a softer shoulder covering one more core radius.
        fade = max(1., radius)
        reach = radius + fade
        points = (np.array(path["xy"]) - [west, north]) / [pitch, -pitch] - .5
        for a, b in zip(points, points[1:]):
            dx, dy = b - a
            length2 = dx*dx + dy*dy
            if not length2:
                continue
            x0, y0 = np.maximum(0, np.floor(np.minimum(a, b)-reach)).astype(int)
            x1, y1 = np.minimum([width, height], np.ceil(np.maximum(a, b)+reach)+1).astype(int)
            for y in range(y0, y1, 128):
                end = min(y1, y+128)
                v, u = np.ogrid[y:end, x0:x1]
                u, v = u-a[0], v-a[1]
                t = np.clip((u*dx + v*dy)/length2, 0, 1)
                d = np.hypot(u-t*dx, v-t*dy)
                core = np.clip(radius+.5-d, 0, min(1., 2*radius))
                shoulder = np.clip((reach-d)/fade, 0, 1)
                amount = np.rint(255*path["strength"]*(.75*core+.25*shoulder**2))
                dst = loss[y:end, x0:x1]
                np.maximum(dst, amount.astype("uint8"), out=dst)
    result = np.array(rgb)
    use = loss != 0
    result[use] = (result[use].astype("uint16")*(255-loss[use, None])+127)//255
    return result, loss


def mesh(row, shape, origin, extent, phase, period):
    """Triangulate around holes and preserve a common repeat origin across cuts."""
    import shapely as sh
    angle = row.get("heading_deg", 0)
    if not finite(angle):
        raise ValueError("Invalid course heading")
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    vertices, base, detail, triangles = [], [], [], []
    index = {}
    for part in polygons(shape):
        faces = sh.constrained_delaunay_triangles(part)
        if not math.isclose(faces.area, part.area, rel_tol=1e-8, abs_tol=1e-10):
            raise ValueError(f"Triangulation lost area in {row['id']}")
        for face in faces.geoms:
            ring = face.exterior
            tri = []
            for x, y in list(ring.coords)[:3]:
                if (x, y) not in index:
                    index[x, y] = len(vertices)
                    vertices.append([x, y])
                    base.append([(x-origin[0])/extent[0], 1+(y-origin[1])/extent[1]])
                    dx, dy = x-phase[0], y-phase[1]
                    detail.append([(c*dx+s*dy)/period, (-s*dx+c*dy)/period])
                tri.append(index[x, y])
            triangles.append(tri if ring.is_ccw else tri[::-1])
    return dict(id=row["id"], evidence=row["evidence"], material=row["material"],
                heading_deg=angle, area_m2=shape.area, xy=vertices, triangles=triangles,
                survey_uv=base, detail_uv=detail, repeat_m=period)


def details(spec, stage):
    result = {}
    copied = {}
    for material, folder in spec.get("detail_sets", {}).items():
        source = Path(folder)
        if source.resolve() in copied:
            result[material] = copied[source.resolve()]
            continue
        recipe = json.loads((source/"recipe.json").read_bytes())
        if recipe["kind"] != "ground_detail" or recipe["output_normal"] != "dx":
            raise ValueError(f"Invalid detail recipe for {material}")
        dest = stage/f"detail-{len(copied)}"
        dest.mkdir()
        for name in ("color.png", "normal.png", "roughness.png"):
            shutil.copyfile(source/name, dest/name)
            if digest(dest/name) != recipe["outputs"][name]:
                raise ValueError(f"Modified detail map {source/name}")
        shutil.copyfile(source/"recipe.json", dest/"recipe.json")
        result[material] = dict(folder=dest.name, repeat_m=positive(recipe["repeat_m"], "repeat_m"),
                                recipe_sha256=digest(dest/"recipe.json"))
        copied[source.resolve()] = result[material]
    return result


def build(spec, survey, output):
    import numpy as np
    from PIL import Image
    import shapely as sh
    if not hasattr(sh, "constrained_delaunay_triangles"):
        raise ValueError("Install Shapely >= 2.1 with GEOS >= 3.10")
    if output.exists():
        raise ValueError("Choose a new build directory")
    info = spec["survey"]
    label(info, "evidence")
    pitch = positive(info["metres_per_pixel"], "metres_per_pixel")
    nw = info["outer_nw_m"]
    phase = spec.get("origin_m", [0, 0])
    if any(len(point) != 2 or not all(map(finite, point)) for point in (nw, phase)):
        raise ValueError("Supply two local metre coordinates for each origin")
    period = positive(spec["repeat_m"], "repeat_m")
    with Image.open(survey) as im:
        with survey.open("rb") as f:
            header = f.read(25)
        if im.format != "PNG" or im.mode != "RGB" or "transparency" in im.info or header[24] != 8:
            raise ValueError("Supply an opaque 8-bit RGB survey PNG")
        rgb = im.copy()
    extent = [v*pitch for v in rgb.size]
    bounds = sh.box(nw[0], nw[1]-extent[1], nw[0]+extent[0], nw[1])
    exposed = courses(spec["courses"])
    footprint = sh.union_all(list(exposed.values()))
    if not bounds.buffer(1e-8).covers(footprint):
        raise ValueError("Paving extends beyond the survey")
    paths = trace(spec, exposed, footprint)
    base, loss = bake(rgb, nw, pitch, paths)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        stage = Path(tmp)/"build"
        stage.mkdir()
        sets = details(spec, stage)
        meshes = [mesh(r, exposed[r["id"]], nw, extent, phase,
                       sets.get(r["material"], {}).get("repeat_m", period)) for r in spec["courses"]]
        if sets.keys() - {m["material"] for m in meshes}:
            raise ValueError("Unused detail material")
        decals = []
        for row, shape in geometry(spec.get("decals", [])):
            label(row, "evidence")
            label(row, "material")
            color = row["rgba"]
            if len(color) != 4 or not all(finite(v) and 0 <= v <= 1 for v in color):
                raise ValueError("Decal rgba must contain four values in [0,1]")
            clipped = shape.intersection(footprint)
            if not clipped.area:
                raise ValueError(f"Decal {row['id']} misses paving")
            decal = dict(mesh(row, clipped, nw, extent, phase, period), rgba=color)
            if "mask" in row:
                name = f"opacity-{len(decals)}.png"
                shutil.copyfile(row["mask"], stage/name)
                with Image.open(stage/name) as mask:
                    if (mask.format != "PNG" or mask.mode != "L" or mask.size != rgb.size
                            or "transparency" in mask.info):
                        raise ValueError("Use an 8-bit grey PNG mask on the survey grid")
                    mask.load()
                decal.update(mask=name, mask_sha256=digest(stage/name))
            decals.append(decal)
        Image.fromarray(base).save(stage/"base.png", icc_profile=rgb.info.get("icc_profile"))
        Image.fromarray(loss).save(stage/"joints.png")
        with Image.open(stage/"base.png") as saved:
            diff = np.any(np.asarray(saved) != np.asarray(rgb), axis=2)
        if np.any(diff & (loss == 0)):
            raise ValueError("Changed survey pixels outside the joint mask")
        report = dict(survey=info, survey_sha256=digest(survey), size=list(rgb.size),
                      origin_m=phase, area_m2=footprint.area, detail_sets=sets,
                      outside_mask_changes=0, masked_pixels=int(np.count_nonzero(loss)),
                      hashes={name:digest(stage/name) for name in ("base.png","joints.png")})
        data = dict(report, courses=meshes, decals=decals, seams=paths)
        (stage/"ground.json").write_text(json.dumps(data, allow_nan=False, indent=2), encoding="utf8")
        stage.rename(output)
    return dict(report, courses=len(meshes), decals=len(decals), seams=len(paths))
