"""Tiny flour-dusted kitchen robot proudly holding a lopsided sourdough loaf.

One-image entry: copies the shipped entry.png to /output/entry.png.
Push v2 after round 1 placed 21st of 1,258: the loaf is now far more
lopsided, sagging to one side and squashing the chef hat while one foot
slips in spilled flour, so the gag reads harder at thumbnail size.
The image was generated for this bounty and checked visually: robot and
loaf read instantly, flour handprints on the apron, tipped flour sack,
no text, no collage. Gate verified locally: PNG 1024x1024, under 1 MiB.
"""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
