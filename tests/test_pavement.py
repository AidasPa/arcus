"""Offline checks for portable paving, relief and proof sets."""
from importlib.util import find_spec
import json
from pathlib import Path
import tempfile
import unittest

from tools import detail, ground, pavement, proofs

FIXTURE = Path(__file__).resolve().parents[1]/"examples/paving.json"


@unittest.skipUnless(all(find_spec(m) for m in ("numpy","PIL","shapely")), "Install portable requirements")
class PavingTests(unittest.TestCase):
    def setUp(self):
        import numpy as np
        from PIL import Image
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.spec = json.loads(FIXTURE.read_bytes())
        self.src = self.root/"master.png"
        self.out = self.root/"ground"
        self.rgb = np.random.default_rng(37).integers(0,256,(256,256,3),dtype=np.uint8)
        Image.fromarray(self.rgb).save(self.src)

    def build(self):
        result = pavement.build(self.spec, self.src, self.out)
        self.assertEqual(result["outside_mask_changes"],0)
        return json.loads((self.out/"ground.json").read_bytes())

    def test_visible_polygons_uvs_holes_and_lossless_pixels(self):
        import numpy as np
        import shapely as sh
        from PIL import Image
        before = self.src.read_bytes()
        data = self.build()
        self.assertEqual(self.src.read_bytes(),before)
        self.assertAlmostEqual(data["area_m2"],63.)
        self.assertAlmostEqual(sum(p["area_m2"] for p in data["courses"]),63.)
        self.assertAlmostEqual(data["decals"][0]["area_m2"],8*.16)
        self.assertEqual(data["courses"][1]["evidence"],"trace-B")
        for row in data["courses"]:
            points = np.array(row["xy"])
            faces = sh.polygons(points[row["triangles"]])
            self.assertTrue(all(face.exterior.is_ccw for face in faces))
            self.assertAlmostEqual(sh.union_all(faces).area,row["area_m2"])
            self.assertFalse(sh.union_all(faces).covers(sh.Point(-2.5,2.5)))
            np.testing.assert_allclose(np.array(row["survey_uv"])*8-4,points)
            uv = np.array(row["detail_uv"])
            np.testing.assert_allclose(np.linalg.norm(uv, axis=1)*2,np.linalg.norm(points, axis=1))
        check = ground.seams(dict(patches=self.spec["courses"][1:],seams=data["seams"]),.001)
        self.assertTrue(check["complete"])
        with Image.open(self.out/"base.png") as im, Image.open(self.out/"joints.png") as mask:
            use = np.asarray(mask)>0
            self.assertGreater(use.sum(),0)
            self.assertTrue(np.array_equal(self.rgb[~use],np.asarray(im)[~use]))
            self.assertTrue((np.asarray(im)[use] <= self.rgb[use]).all())
        with self.assertRaises(ValueError):
            self.build()

    def test_no_automatic_seams_between_cuts(self):
        self.spec["joints"] = []
        self.spec["courses"][1]["heading_deg"] = 20
        data = self.build()
        self.assertEqual(data["masked_pixels"],0)
        self.assertFalse(data["seams"])
        a,b = data["courses"]
        lookup = dict(zip(map(tuple,a["xy"]),a["detail_uv"]))
        for point,uv in zip(b["xy"],b["detail_uv"]):
            self.assertEqual(lookup[tuple(point)],uv)

    def test_missing_transition_and_bad_coverage(self):
        self.spec["courses"][1]["xy"] = [[6,6],[7,6],[7,7]]
        with self.assertRaisesRegex(ValueError,"beyond"):
            self.build()
        self.spec["courses"][1]["xy"] = [[-2.9,2.1],[-2.2,2.1],[-2.2,2.8]]
        with self.assertRaisesRegex(ValueError,"No visible joint"):
            self.build()
        self.assertFalse(self.out.exists())

    def test_detail_maps_are_registered_and_verified(self):
        from PIL import Image
        import numpy as np
        normal = self.root/"normal.png"
        Image.new("RGB",(256,256),(128,190,240)).save(normal)
        for convention in ("gl","dx"):
            maps = self.root/convention
            report = detail.detail(self.src,normal,self.src,maps,convention,1.5,"scan-A",(3,-8))
            self.assertEqual(report["evidence"],"scan-A")
            with Image.open(maps/"color.png") as col, Image.open(maps/"normal.png") as n:
                self.assertAlmostEqual(np.asarray(col).mean(),128,delta=.51)
                self.assertGreater(np.asarray(col).std(),1)
                self.assertEqual(n.getpixel((0,0))[1]<128,convention=="gl")
                self.assertAlmostEqual(np.linalg.norm(np.array(n.getpixel((0,0)))-127.5),127.5,delta=1)
        self.spec["detail_sets"] = {"fresh":str(maps),"aged":str(maps)}
        self.spec["decals"][0]["mask"] = str(maps/"color.png")
        build = self.build()
        self.assertEqual(build["courses"][0]["repeat_m"],1.5)
        self.assertEqual(build["detail_sets"]["fresh"],build["detail_sets"]["aged"])
        self.assertTrue((self.out/build["decals"][0]["mask"]).exists())
        (maps/"roughness.png").write_bytes(b"stale")
        self.out = self.root/"other"
        with self.assertRaisesRegex(ValueError,"Modified detail"):
            self.build()
        self.assertFalse(self.out.exists())

    def test_parallel_budget_and_atomic_failure(self):
        from PIL import Image
        src = self.root/"shots"
        (src/"nested").mkdir(parents=True)
        for path in (src/"a.png",src/"nested"/"a.png"):
            path.write_bytes(self.src.read_bytes())
        with self.assertRaises(ValueError):
            proofs.proofs(src,self.out,.0001,2)
        self.assertFalse(self.out.exists())
        result = proofs.proofs(src,self.out,.065,2)
        self.assertEqual(len(result),2)
        for row in result:
            path = self.out/row["image"]
            self.assertLess(path.stat().st_size,65000)
            with Image.open(path) as im:
                self.assertEqual(im.size,(256,256))
