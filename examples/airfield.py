"""Make a tiny fictional survey in a new project directory for the first scene tutorial."""
import argparse
import json
from pathlib import Path
import shutil

import laspy
import numpy as np
from pyproj import CRS
import rasterio
from rasterio.transform import from_origin

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("directory", type=Path)
folder = parser.parse_args().directory
folder.mkdir(parents=True, exist_ok=False)
recipe = Path(__file__).with_name("site.json")
site = json.loads(recipe.read_bytes())
rgb = np.full((300, 400, 3), [90, 127, 72], dtype=np.uint8)
rgb[190:285, 30:370] = [105, 104, 100]
rgb[190:285, 199:201] = [230, 192, 62]
rgb[50:120, 80:320] = [194, 204, 211]
rgb[120:190, 80:320] = [160, 176, 188]
rgb[100:130, 340:380] = [135, 111, 90]
for i, source in enumerate(site["sources"]):
    with rasterio.open(folder/source["file"], "w", driver="GTiff", width=200, height=300,
                       count=3, dtype="uint8", photometric="RGB", crs=site["crs"],
                       transform=from_origin(499980+i*20, 5000015, .1, .1)) as ds:
        ds.write(rgb[:, i*200:(i+1)*200].transpose(2, 0, 1))
shutil.copyfile(recipe, folder/"site.json")

# Optional reference heights. Preserve a gap in the terrain and filter a tree return.
z = np.full((6, 8), 100, dtype="float32")
z[0, 0] = -9999
with rasterio.open(folder/"ground.tif", "w", driver="GTiff", width=8, height=6, count=1,
                   dtype="float32", crs=site["crs"], nodata=-9999,
                   transform=from_origin(499980, 5000015, 5, 5)) as ds:
    ds.write(z, 1)
scan = laspy.create(point_format=6, file_version="1.4")
scan.header.add_crs(CRS.from_user_input(site["crs"]))
scan.x = np.array([499990, 500010, 500000, 500015, 500025])
scan.y = np.array([4999996, 4999996, 5000003, 4999995, 5000000])
scan.z = np.array([106.15, 106.15, 107.55, 109, 100])
scan.classification = np.array([6, 6, 6, 5, 2])
scan.write(folder/"returns.las")
