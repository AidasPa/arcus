from contextlib import redirect_stdout
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import refs


class CatalogTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.db = self.root / "index.json"

    def run_cli(self, *args):
        with patch("sys.argv", ["refs", "--root", str(self.root), *args]), redirect_stdout(io.StringIO()):
            refs.main()

    def test_repeat_link_preserves_review_and_never_downloads(self):
        args = ["link", "https://example.org/view", "--title", "Wall | door", "--subject", "hangar"]
        self.run_cli(*args)
        data = json.loads(self.db.read_text())
        row = next(iter(data.values()))
        self.assertEqual(row["use"], "unreviewed")
        row["notes"] = "East wall"
        self.db.write_text(json.dumps(data))
        self.run_cli(*args)
        self.assertEqual(json.loads(self.db.read_text()), data)
        self.assertIn("Wall &#124; door", (self.root / "index.md").read_text())
        with self.assertRaises(ValueError), patch.object(refs, "urlopen") as http:
            self.run_cli("fetch", row["id"])
        http.assert_not_called()

    def test_metadata(self):
        info = dict(mime="image/jpeg", descriptionurl="https://commons.wikimedia.org/wiki/File:Test",
                    url="https://upload.wikimedia.org/test.jpg", width=50, height=20, sha1="abc",
                    extmetadata={"Artist": {"value": "<b>A &amp; B</b>"}})
        page = dict(pageid=2, title="File:Test", imageinfo=[info])
        payload = {"query": {"pages": {"2": page}}}
        with patch.object(refs, "urlopen", return_value=io.StringIO(json.dumps(payload))):
            self.run_cli("search", "roof", "--subject", "hangar")
        row = json.loads(self.db.read_text())["commons-2"]
        self.assertEqual(row["author"], "A & B")
        self.assertEqual(row["license"], "")
        self.assertEqual(row["size"], [50, 20])

    def test_preview_domain(self):
        with self.assertRaises(ValueError):
            refs.fetch({"preview": "https://upload.wikimedia.org.example.org/a.jpg"}, self.root)

    def test_no_hits(self):
        with patch.object(refs, "urlopen", return_value=io.StringIO("{}")):
            self.run_cli("search", "nothing", "--subject", "unknown")
        self.assertEqual(self.db.read_text(), "{}\n")
