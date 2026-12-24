"""Pack a Ponder export into a standalone HTML, with no network dependencies."""

import argparse
import base64
import json
from pathlib import Path
from tempfile import NamedTemporaryFile


def pack(folder: Path, destination: Path):
    source = folder / "index.html"
    if destination.resolve() == source.resolve():
        raise ValueError("Do not overwrite the original index.html")
    html = source.read_text(encoding="utf-8")
    head, tail = html.split("/*FRAMES*/null")
    data, _ = json.JSONDecoder().raw_decode(head.split("const data=", 1)[1])
    with NamedTemporaryFile("w", encoding="utf-8", dir=destination.parent, delete=False) as out:
        temp = Path(out.name)
        try:
            out.write(head + "[")
            for i in range(data["frames"]):
                png = (folder / f"{i}.png").read_bytes()
                if not png.startswith(b"\x89PNG\r\n\x1a\n"):
                    raise ValueError(f"Invalid frame {i}")
                if i:
                    out.write(",")
                out.write('"data:image/png;base64,' + base64.b64encode(png).decode("ascii") + '"')
            out.write("]" + tail)
            out.close()
            temp.replace(destination)
        finally:
            out.close()
            temp.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    pack(args.folder, args.destination)
