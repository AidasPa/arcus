import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
import zipfile

from tools import package


class PackageTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root/"test-airport"
        self.folder.mkdir()
        (self.folder/"manifest.json").write_bytes(b'{"content_type":"SCENERY","package_version":"1.0.0"}')
        (self.folder/"Site.BGL").write_bytes(b"fixture")
        self.out = self.root/"pilot.zip"
        self.source = self.root/"sdk.zip"
        self.layout()

    def layout(self):
        entries = [dict(path=p.name.lower(), size=p.stat().st_size) for p in self.folder.iterdir()
                   if p.name not in ("manifest.json", "layout.json")]
        (self.folder/"layout.json").write_bytes(json.dumps(dict(content=entries)).encode())

    def sdk(self, bad=False, flat=False, uv=0):
        with zipfile.ZipFile(self.source, "w") as z:
            z.writestr("site.xml", '<Project><Packages><Package>PackageDefinitions\\test-airport.xml</Package></Packages></Project>')
            z.writestr("PackageDefinitions/test-airport.xml", '<AssetPackage Version="1.0.0"/>')
            z.writestr("PackageSources/scene.xml", '<FSData><LibraryObject name="A"/></FSData>')
            z.writestr("PackageSources/m/m.xml", '<ModelInfo guid="A"><LODS><LOD ModelFile="m.gltf"/></LODS></ModelInfo>')
            doc = dict(buffers=[dict(byteLength=4,uri="m.bin")], images=[dict(uri="../texture/stone.png")],
                       textures=[dict(source=0)],
                       meshes=[dict(primitives=[dict(material=0,attributes={"TEXCOORD_0":0})])],
                       materials=[dict(alphaMode="BLEND", normalTexture=dict(index=0, texCoord=uv))])
            if flat:
                doc["materials"] = [dict(pbrMetallicRoughness=dict(baseColorFactor=[.3,.2,.1,1]))]
                doc["meshes"][0]["primitives"][0]["attributes"] = {"POSITION":0, "NORMAL":1}
                del doc["textures"], doc["images"]
            z.writestr("PackageSources/m/m.gltf", json.dumps(doc))
            z.writestr("PackageSources/m/m.bin", b"1" if bad else b"1234")
            z.writestr("PackageSources/texture/stone.png", b"\x89PNG\r\n\x1a\n"+struct.pack(">I4sII",13,b"IHDR",4,4))

    def texture(self, mips):
        header = b"\xabKTX 20\xbb\r\n\x1a\n"+struct.pack("<8I",0,1,4,4,0,0,1,mips)
        table = b"".join(struct.pack("<QQQ", 80+24*mips+i, 1, 1) for i in range(mips))
        (self.folder/"STONE.PNG.KTX2").write_bytes(header.ljust(80, b"\0")+table+bytes(mips))
        self.layout()

    def test_deterministic_and_distinct(self):
        self.sdk()
        first = package.wrap(self.folder, self.out)
        second = package.wrap(self.folder, self.root/"second.zip")
        self.assertEqual(first["sha256"], second["sha256"])
        self.assertEqual(first["kind"], "community")
        self.assertEqual(first["layout_entries"],1)
        sdk = package.check(self.source)
        self.assertEqual(sdk["kind"], "sdk")
        self.assertEqual(len(sdk["review"]),2)
        self.assertEqual(package.inventory(self.root)["latest_by_write_time"]["sdk"]["version"],"1.0.0")
        with self.assertRaises(ValueError):
            package.wrap(self.folder, self.out)

    def test_lost_texture_bindings_survive_archive_comparison(self):
        self.sdk(flat=True)
        report = package.check(self.source)
        self.assertEqual(report["counts"]["near_static_untextured"], 1)
        self.assertIn("No texture bindings (no UVs) in packagesources/m/m.gltf", report["review"][0])
        self.assertEqual(package.wrap(self.folder, self.out, self.source)["source_review"], report["review"])

    def test_missing_selected_uv(self):
        self.sdk(uv=1)
        self.assertTrue(any("Missing TEXCOORD_1 for normalTexture" in warning
                            for warning in package.check(self.source)["review"]))

    def test_detect_missing_texture_even_with_bgl(self):
        self.sdk()
        with self.assertRaisesRegex(ValueError,"missing or resized"):
            package.wrap(self.folder, self.out, self.source)
        self.assertFalse(self.out.exists())
        self.texture(1)
        with self.assertRaisesRegex(ValueError,"mip count"):
            package.wrap(self.folder, self.out, self.source)
        self.texture(3)
        self.assertEqual(package.wrap(self.folder,self.out,self.source)["matched_png"],1)

    def test_rejects_mixed_revisions(self):
        self.sdk()
        self.texture(3)
        (self.folder/"manifest.json").write_bytes(b'{"content_type":"SCENERY","package_version":"0.9.0"}')
        with self.assertRaisesRegex(ValueError, "Different version"):
            package.wrap(self.folder, self.out, self.source)
        self.assertFalse(self.out.exists())

    def test_rejects_bad_buffers_and_layout(self):
        self.sdk(bad=True)
        with self.assertRaisesRegex(ValueError,"Buffer size"):
            package.check(self.source)
        (self.folder/"Site.BGL").write_bytes(b"changed size")
        with self.assertRaisesRegex(ValueError,"size mismatch"):
            package.wrap(self.folder,self.out)
        self.layout()
        (self.folder/"secret.txt").write_bytes(b"private notes")
        with self.assertRaisesRegex(ValueError,"Layout mismatch"):
            package.wrap(self.folder,self.out)
        self.assertFalse(self.out.exists())

    def test_portable_names(self):
        for bad in ("../outside","C:/Windows","x/./y","x//y","x/CON.txt","x/a."):
            with self.assertRaises(ValueError):
                package.safe(bad)
        with self.assertRaises(ValueError):
            package.index(["texture/stone.png","Texture\\STONE.png"])
