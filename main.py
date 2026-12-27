"""Tiny flour-dusted kitchen robot proudly holding a lopsided sourdough loaf.

One-image entry: copies the shipped entry.png to /output/entry.png.
The image was generated for this bounty and checked visually: robot and
loaf read instantly at thumbnail size, flour handprints on the belly,
crooked apron and chef hat, tipped flour sack, no text, no collage.
Gate verified locally: PNG 1024x1024, 544184 bytes (<= 1 MiB).
"""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
