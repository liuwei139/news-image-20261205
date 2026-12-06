"""Entry for make.fun bounty news-image-20261205.

Writes one image that sums up the world news of 5 December 2026 to
/output/entry.png. The image is bundled in this repository (image.jpg);
the program simply copies it, byte for byte, so every run produces the
exact same file. No network access is used.
"""

import hashlib
import os
import shutil


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.jpg")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    # Verify the copy landed byte for byte; a truncated write would
    # silently produce an invalid entry, so fail loudly instead.
    if _sha256(src) != _sha256(dst):
        raise IOError("entry.png does not match the bundled image")
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
