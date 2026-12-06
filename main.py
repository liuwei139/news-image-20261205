"""make.fun news-image-20261205: write the bundled collage to /output/entry.png."""

from hashlib import sha256
from pathlib import Path


def _digest(path: Path) -> str:
    h = sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(1 << 16)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def build() -> Path:
    root = Path(__file__).resolve().parent
    source = root / "image.jpg"
    target = Path("/output") / "entry.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())
    if _digest(source) != _digest(target):
        raise RuntimeError("output bytes differ from the bundled image")
    return target


def _run() -> None:
    out = build()
    print(f"entry ready: {out} ({out.stat().st_size} bytes)")


_run()
