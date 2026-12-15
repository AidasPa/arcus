from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from importlib.util import find_spec

import arcus
from tools import ground, surface, survey


class SurveyTests(unittest.TestCase):
    def test_centres_and_axis_order(self):
        points = survey.register(dict(crs="local", epoch="2025", origin_m=[200, 100],
            outer_nw_m=[201, 104], metres_per_pixel=.5,
            points=[dict(id="A", pixel=[2, 1], evidence="top", control_m=[2.25, 3.25])]))
        self.assertEqual(points["points"]["A"]["error_m"], 0)

    def test_missing_side_and_partial_coverage(self):
        result = survey.coverage(dict(buildings=[dict(id="shed", facings=["SW", "NW", "E"],
            views=[dict(facing="SW", status="observed", evidence="A"),
                   dict(facing="SW", status="partial", evidence="B"),
                   dict(facing="E", status="partial", evidence="B")])]))
        self.assertEqual(result["counts"], dict(observed=1, partial=1, missing=1))
        self.assertEqual(result["buildings"]["shed"]["SW"]["evidence"], ["A", "B"])

    def test_local_paint(self):
        spec = dict(fresh_rgb=[240]*3, groups=[
            dict(id=str(n), paint_rgb=[n]*3, pavement_rgb=[60]*3, evidence="strip", visible=n>0)
            for n in [0, 60, 150, 240]])
        hidden, bare, worn, fresh = surface.paint(spec, .03)["groups"]
        self.assertIsNone(hidden["alpha"])
        self.assertEqual(bare["alpha"], 0)
        self.assertAlmostEqual(worn["strength"], .314, delta=.003)
        self.assertAlmostEqual(worn["alpha"], worn["strength"]*.97)
        self.assertEqual(fresh["alpha"], 1)

    def test_endpoints_do_not_bridge_occlusions(self):
        samples = [[0,[0]*3],[1,[255]*3],[2,None],[3,[0]*3]]
        self.assertEqual(surface.crossings(samples, .5), [.5])

    def test_cross_platform_launcher(self):
        for win, expected in [(True, "Scripts/python.exe"), (False, "bin/python")]:
            self.assertEqual(arcus.venv_bin(Path("."), windows=win).as_posix(), expected)
        with TemporaryDirectory(prefix="arcus space ") as folder:
            subprocess.run([sys.executable, str(arcus.ROOT/"arcus.py"), "refs", "link",
                "https://example.org/view", "--title", "école", "--subject", "east"],
                check=True, cwd=folder, stdout=subprocess.PIPE)
            self.assertIn("école", (Path(folder)/"work/references/index.md").read_text(encoding="utf8"))


@unittest.skipUnless(find_spec("shapely"), "Install portable requirements")
class GroundTests(unittest.TestCase):
    def test_interiors_and_phase(self):
        spec = dict(span_m=5, repeat_m=2, surfaces=[
            dict(id="field", role="other", xy=[[-5,0],[5,0],[5,5],[-5,5]]),
            dict(id="walk", role="paved", xy=[[0,0],[.1,0],[.1,5],[0,5]])])
        a, b = ground.plan(spec)["tiles"]
        self.assertEqual((a["pixels"], b["pixels"]), (1024,4096))
        self.assertEqual(b["paved_ids"], ["walk"])
        self.assertAlmostEqual(a["detail_uv"][2]-16*a["pitch_m"]/2, b["detail_uv"][0]+16*b["pitch_m"]/2)

    def test_missing_short_end_and_inner_ring(self):
        ring = [[0,0],[10,0],[10,1],[0,1]]
        spec = dict(patches=[dict(id="cut", xy=ring)], seams=[dict(id="seal", xy=ring)])
        self.assertAlmostEqual(ground.seams(spec, .003)["patches"]["cut"]["missing_m"], .994)
        spec["seams"][0]["xy"] = ring + [ring[0]]
        self.assertTrue(ground.seams(spec, .003)["complete"])
        spec["patches"][0]["holes"] = [[[1,.2],[2,.2],[2,.8],[1,.8]]]
        self.assertFalse(ground.seams(spec, .003)["complete"])
        spec["seams"][0]["xy"] = [[1,0]]
        with self.assertRaisesRegex(ValueError, "Too few points"):
            ground.seams(spec, .003)


@unittest.skipUnless(find_spec("PIL") and find_spec("numpy"), "Install portable requirements")
class TextureTests(unittest.TestCase):
    def test_packing(self):
        from PIL import Image
        with TemporaryDirectory() as folder:
            root = Path(folder)
            a, n, r = [root/(key+".png") for key in "anr"]
            for file, mode, color in [(a,"RGBA",(12,34,56,78)),(n,"RGB",(127,140,254)),(r,"L",92)]:
                Image.new(mode, (4,4), color).save(file)
            for convention, green in [("gl",115), ("dx",140)]:
                out = root/convention
                surface.pack(a,n,r,out,convention)
                for image, expected in [("albd",(12,34,56,78)),("comp",(255,92,0)),("norm",(127,green,254))]:
                    with Image.open(out/(image+".png")) as packed:
                        self.assertEqual(packed.getpixel((2,2)), expected)
            Image.new("RGB", (4,4), (12,34,56)).save(a, transparency=(12,34,56))
            surface.pack(a,n,r,root/"keyed","dx")
            with Image.open(root/"keyed/albd.png") as packed:
                self.assertEqual(packed.getpixel((0,0)), (12,34,56,0))
            Image.new("L",(4,8)).save(r)
            with self.assertRaises(ValueError):
                surface.pack(a,n,r,root/"bad","dx")
            self.assertFalse((root/"bad").exists())

    def test_directional_repeat(self):
        from PIL import Image
        with TemporaryDirectory() as folder:
            p = Path(folder)/"bands.png"
            Image.frombytes("L",(8,8),bytes(range(8))*8).save(p)
            report = surface.repeat(p, 2)
            self.assertEqual(report["mm_per_texel"], 250)
            self.assertEqual(report["channels"]["L"]["row"]["once_per_tile"],0)
            self.assertGreater(report["channels"]["L"]["column"]["once_per_tile"],1)
