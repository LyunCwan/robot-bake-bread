"""One Image: A Friendly Robot Trying to Bake Bread: one image.

Push v3 after round2 448/1,558 (round1 was 21/1,258), final 16:10 WIB: back to proud presentation, loaf held high on tray, flour handprints, tipped sack, no text.
Copies entry.png to /output/entry.png. Gate verified locally: single PNG 1024x1024, 551156 bytes, no text, no collage.
"""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    data = open(src, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    assert len(data) <= 1_048_576, len(data)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
