import base64
import json
import tempfile
import unittest
from pathlib import Path

from pack import pack


class PackTest(unittest.TestCase):
    def test_pack(self):
        template = Path(__file__).with_name("player.html").read_text(encoding="utf-8")
        data = dict(id="test:demo", title="Demo", frames=2, steps=[1])
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            dest = folder / "demo.html"
            (folder / "index.html").write_text(
                template.replace("/*METADATA*/null", json.dumps(data)), encoding="utf-8")
            png = base64.b64decode(
                "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=")
            (folder / "0.png").write_bytes(png)
            with self.assertRaises(FileNotFoundError):
                pack(folder, dest)
            self.assertFalse(dest.exists())
            (folder / "1.png").write_bytes(png)
            pack(folder, dest)
            self.assertEqual(dest.read_text(encoding="utf-8").count("base64,iVBOR"), 2)
            with self.assertRaises(ValueError):
                pack(folder, folder / "index.html")


if __name__ == "__main__":
    unittest.main()
