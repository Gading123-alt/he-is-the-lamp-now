"""Night-shift duty, delivered as one picture.

The lamp broke, so the keeper became the lamp: a round penguin on
tiptoe atop his tiny lighthouse, holding the light overhead with both
flippers while sleepy sailboats follow the beam home.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "picture.jpg"


def deliver():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    os.chmod(target, 0o644)
    # Gate guard: the picture must stay a whole image under 1 MiB.
    assert 0 < target.stat().st_size <= 1_048_576
    return target


if __name__ == "__main__":
    deliver()
