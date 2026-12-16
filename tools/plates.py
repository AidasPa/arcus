"""Prepare north-up tracing plates from georeferenced RGB imagery."""
import argparse
from contextlib import ExitStack
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
import rasterio
from rasterio.enums import ColorInterp, Resampling
from rasterio.transform import from_origin
from rasterio.vrt import WarpedVRT
from rasterio.windows import Window
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient


def pixels(length, resolution):
    size = length / resolution
    if not math.isfinite(size) or round(size) < 1 or abs(size - round(size)) > 1e-6:
        raise ValueError("Bounds must span whole pixels at the requested resolution")
    return round(size)


def buildings(rows):
    seen = set()
    for row in rows:
        label = row["id"]
        if not isinstance(label, str) or not label or label in seen:
            raise ValueError(f"Missing or duplicate building ID {label!r}")
        seen.add(label)
        shape = Polygon(row["ring"])
        height = row.get("height_m")
        if (not shape.is_valid or shape.is_empty or shape.has_z or
                (height is not None and (not math.isfinite(height) or height <= 0)) or
                not math.isfinite(row.get("base_m", 0))):
            raise ValueError(f"Invalid local XY footprint or height for {label}")
        yield dict(row, ring=list(orient(shape, sign=1).exterior.coords)[:-1])


def height_guides(site, folder, dest, crs):
    """Keep low-density reference data separate from renderable geometry."""
    if not (site.get("terrain") or site.get("lidar")):
        return
    west, south, east, north = site["bounds_m"]
    ox, oy = site["origin_m"]
    oz = site["zero_elevation_m"]
    if not math.isfinite(oz):
        raise ValueError("Choose a finite zero elevation")
    if site.get("terrain"):
        spec = site["terrain"]
        step = spec["step_m"]
        if step <= 0:
            raise ValueError("Choose a positive terrain step")
        cols, rows = math.ceil((east-west)/step), math.ceil((north-south)/step)
        if rows*cols > 500000 or min(rows, cols) < 2:
            raise ValueError("Adjust terrain step for a 2x2 to 500,000 sample guide")
        with rasterio.open(folder/spec["file"]) as ds:
            if ds.crs != crs or ds.count != 1:
                raise ValueError("Use a single-band terrain raster in the site CRS")
            # Sample at cell centres. Gaps remain holes, including at the edge.
            x = np.linspace(west, east, cols, endpoint=False)+(east-west)/(2*cols)
            y = np.linspace(north, south, rows, endpoint=False)-(north-south)/(2*rows)
            xx, yy = np.meshgrid(x, y)
            cc, rr = (~ds.transform) @ (xx, yy)
            inside = (cc >= 0) & (cc < ds.width) & (rr >= 0) & (rr < ds.height)
            with WarpedVRT(ds, crs=crs, width=cols, height=rows, dtype="float64",
                           nodata=float("nan"), transform=from_origin(
                               west, north, (east-west)/cols, (north-south)/rows)) as vrt:
                z = vrt.read(1, masked=True).filled(np.nan)*ds.scales[0]+ds.offsets[0]-oz
            z[~inside] = np.nan
            if not np.isfinite(z).any():
                raise ValueError("No terrain inside site bounds")
            np.savez(dest/"terrain.npz", x=x-ox, y=y-oy, z=z)
    if site.get("lidar"):
        import laspy
        from pyproj import CRS
        spec = site["lidar"]
        stride = spec.get("stride", 1)
        if not isinstance(stride, int) or stride < 1:
            raise ValueError("Use a positive integer LiDAR stride")
        points = []
        count = 0
        with laspy.open(folder/spec["file"]) as reader:
            if reader.header.parse_crs() != CRS.from_user_input(crs):
                raise ValueError("Reproject the point cloud to the site CRS first")
            for chunk in reader.chunk_iterator(250000):
                x, y = np.asarray(chunk.x), np.asarray(chunk.y)
                keep = (x >= west) & (x < east) & (y > south) & (y <= north)
                if "classes" in spec:
                    keep &= np.isin(chunk.classification, spec["classes"])
                ids = np.flatnonzero(keep)
                chosen = ids[(-count) % stride::stride]
                count += len(ids)
                if count > 500000*stride:
                    raise ValueError("Increase LiDAR stride or narrow bounds to at most 500,000 points")
                if len(chosen):
                    points.append(np.column_stack((x[chosen]-ox, y[chosen]-oy,
                                                   np.asarray(chunk.z)[chosen]-oz)))
        if not points:
            raise ValueError("No selected LiDAR points inside site bounds")
        np.save(dest/"lidar.npy", np.concatenate(points))


def build(recipe, output):
    site = json.loads(recipe.read_bytes())
    crs = rasterio.crs.CRS.from_user_input(site["crs"])
    if not crs.is_projected or crs.linear_units_factor[1] != 1:
        raise ValueError("Choose a projected CRS in metres")
    west, south, east, north = site["bounds_m"]
    ox, oy = site["origin_m"]
    res, side = site["metres_per_pixel"], site["tile_px"]
    if not (res > 0 and type(side) is int and 1 <= side <= 8192
            and site["epoch"] and site["datum"]
            and math.isfinite(ox) and math.isfinite(oy) and site["sources"]):
        raise ValueError("Check origin, resolution, tile_px (1..8192) and source list")
    width, height = pixels(east-west, res), pixels(north-south, res)
    if len({src["id"] for src in site["sources"]}) != len(site["sources"]):
        raise ValueError("Give each source a unique evidence ID")
    site["buildings"] = list(buildings(site.get("buildings", [])))
    if output.exists():
        raise ValueError("Choose a new plate directory")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as tmp, ExitStack() as stack:
        dest = Path(tmp)/"plates"
        dest.mkdir()
        height_guides(site, recipe.parent, dest, crs)
        rasters = []
        for source in site["sources"]:
            path = recipe.parent/source["file"]
            ds = stack.enter_context(rasterio.open(path))
            if (not source["id"] or not ds.crs or ds.colorinterp[:3] !=
                    (ColorInterp.red, ColorInterp.green, ColorInterp.blue)
                    or ds.dtypes[:3] != ("uint8",)*3):
                raise ValueError(f"Expected identified, georeferenced 8-bit RGB imagery in {path}")
            # All windows share one transform. Alpha distinguishes valid black from gaps.
            rasters.append(stack.enter_context(WarpedVRT(
                ds, crs=crs, transform=from_origin(west, north, res, res),
                width=width, height=height, resampling=Resampling.nearest,
                add_alpha=ColorInterp.alpha not in ds.colorinterp)))
        tiles = []
        for row in range(0, height, side):
            for col in range(0, width, side):
                w, h = min(side, width-col), min(side, height-row)
                win = Window(col, row, w, h)
                rgb = np.empty((h, w, 3), dtype="uint8")
                missing = np.ones((h, w), dtype=bool)
                used = []
                for source, vrt in zip(site["sources"], rasters):
                    take = missing & (vrt.dataset_mask(window=win) == 255)
                    if not take.any():
                        continue
                    data = vrt.read([1, 2, 3], window=win).transpose(1, 2, 0)
                    np.copyto(rgb, data, where=take[:, :, None])
                    missing[take] = False
                    used.append(source["id"])
                    if not missing.any():
                        break
                name = f"r{row//side:03}_c{col//side:03}"
                if missing.any():
                    raise ValueError(f"{name} has {missing.sum()} uncovered pixels. Check masks and bounds")
                Image.fromarray(rgb).save(dest/(name+".png"))
                tiles.append(dict(name=name, file=name+".png", west=west+col*res,
                                  south=north-(row+h)*res, width=w*res, height=h*res,
                                  res=res, sources=used))
        (dest/"index.json").write_text(json.dumps(dict(site, tiles=tiles), indent=2,
                                                 allow_nan=False)+"\n", encoding="utf8")
        dest.rename(output)
    return dict(index=str(output/"index.json"), tiles=len(tiles), pixels=[width, height])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.recipe, args.output)))
    except (KeyError, ValueError, TypeError, OSError, rasterio.errors.RasterioError) as error:
        parser.error(str(error))
