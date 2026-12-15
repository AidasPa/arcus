"""Offline sanity checks for the Arcus authoring environment."""
from pathlib import Path
from tempfile import TemporaryDirectory

import cv2
import laspy
import MaterialX as mx
import numpy as np
import OpenImageIO as oiio
import overturemaps
from PIL import Image
import pycolmap
import pydantic
from pyproj import Transformer
import pystac_client
from rasterio.io import MemoryFile
from rasterio.transform import from_origin
from shapely.geometry import box
import trimesh


def main():
    assert mx.createDocument().validate()[0]
    assert pycolmap.Reconstruction().num_points3D() == 0
    assert trimesh.creation.box((2, 3, 5)).volume == 30
    assert box(0, 0, 2, 3).area == 6
    to_utm = Transformer.from_crs(4326, 32610, always_xy=True)
    assert np.allclose(to_utm.transform(-123, 0), (500000, 0))
    ramp = np.arange(64, dtype=np.uint8).reshape(8, 8)
    assert np.array_equal(cv2.warpPerspective(ramp, np.eye(3), (8, 8)), ramp)
    with MemoryFile() as mem:
        with mem.open(driver="GTiff", width=8, height=8, count=1, dtype="uint8",
                      transform=from_origin(500000, 5000000, 1, 1), crs="EPSG:32610") as src:
            src.write(ramp, 1)
        with mem.open() as src:
            assert np.array_equal(src.read(1), ramp)
    with TemporaryDirectory() as tmp:
        png = Path(tmp) / "test.png"
        Image.fromarray(ramp).save(png)
        assert np.array_equal(oiio.ImageBuf(str(png)).get_pixels(oiio.UINT8).squeeze(), ramp)
        cloud = laspy.create()
        cloud.xyz = np.array([[0., 1., 2.], [1., 2., 3.]])
        path = Path(tmp) / "test.laz"
        cloud.write(path)
        assert np.allclose(laspy.read(path).xyz, cloud.xyz)
    print("Passed geometry, projection, GeoTIFF, LAZ and texture checks")


if __name__ == "__main__":
    main()
