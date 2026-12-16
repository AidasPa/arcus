"""Geospatial checks run when the full authoring dependencies are installed."""
from importlib.util import find_spec
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(all(find_spec(m) for m in ("rasterio", "laspy", "pyproj", "shapely", "PIL")),
                     "requires full authoring stack")
class PlateTests(unittest.TestCase):
    def setUp(self):
        from tools.plates import build
        self.build = build
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.recipe = self.root/"survey/site.json"
        subprocess.run([sys.executable, ROOT/"examples/airfield.py", self.recipe.parent], check=True)
        self.site = json.loads(self.recipe.read_bytes())
        self.out = self.root/"plates"

    def test_windows_and_guides(self):
        import numpy as np
        from PIL import Image
        report = self.build(self.recipe, self.out)
        self.assertEqual(report["pixels"], [400, 300])
        tiles = json.loads((self.out/"index.json").read_bytes())["tiles"]
        self.assertEqual(tiles[0]["sources"], ["west", "east"])
        self.assertEqual(tiles[-1]["south"], 4999985)
        self.assertAlmostEqual(tiles[-1]["width"], 14.4)
        self.assertAlmostEqual(tiles[-1]["height"], 4.4)
        with Image.open(self.out/tiles[0]["file"]) as a, Image.open(self.out/tiles[1]["file"]) as b:
            self.assertEqual(a.getpixel((199, 210)), (230, 192, 62))
            self.assertEqual(a.getpixel((199, 210)), a.getpixel((200, 210)))
            self.assertEqual(a.getpixel((255, 51)), b.getpixel((0, 51)))
        with np.load(self.out/"terrain.npz") as grid:
            self.assertTrue(np.isnan(grid["z"][0, 0]))
            self.assertEqual(grid["z"][1, 1], 0)
        np.testing.assert_allclose(np.load(self.out/"lidar.npy"),
                                   [[-10,-4,6.15], [10,-4,6.15], [0,3,7.55]])
        with self.assertRaisesRegex(ValueError, "new plate"):
            self.build(self.recipe, self.out)

    def test_reprojection_and_masked_overlap(self):
        import numpy as np
        from PIL import Image
        import rasterio
        from rasterio.transform import from_bounds
        from rasterio.warp import transform_bounds
        # Cover the complete site with a geographic image, except one transparent half.
        bounds = transform_bounds(self.site["crs"], "EPSG:4326", 499979, 4999984, 500021, 5000016)
        with rasterio.open(self.recipe.parent/"geo.tif", "w", driver="GTiff", width=42,
                           height=32, count=4, dtype="uint8", crs="EPSG:4326",
                           transform=from_bounds(*bounds, 42, 32), photometric="RGB",
                           alpha="yes") as ds:
            data = np.zeros((4, 32, 42), dtype="uint8")
            data[3, :, :21] = 255
            ds.write(data)
        self.site["sources"].insert(0, {"id":"geo", "file":"geo.tif"})
        self.recipe.write_text(json.dumps(self.site))
        self.build(self.recipe, self.out)
        with Image.open(self.out/"r000_c000.png") as tile:
            self.assertEqual(tile.getpixel((99, 210)), (0, 0, 0))
            self.assertEqual(tile.getpixel((240, 210)), (105, 104, 100))

    def test_gap_and_invalid_coordinates(self):
        self.site["sources"].pop()
        self.recipe.write_text(json.dumps(self.site))
        with self.assertRaisesRegex(ValueError, "uncovered"):
            self.build(self.recipe, self.out)
        self.assertFalse(self.out.exists())
        self.site["crs"] = "EPSG:4326"
        self.recipe.write_text(json.dumps(self.site))
        with self.assertRaisesRegex(ValueError, "projected"):
            self.build(self.recipe, self.out)
