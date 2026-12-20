"""World's Worst Guard Dog: The Snack Heist — entry program.

Writes the wordless guard-dog image (JPEG, 1024x1024, under 1 MiB)
to /output/entry.png, where the bounty gate reads it. The dopey dog
proudly holds the pantry wide open while a tiny masked raccoon hauls off
a sack of snacks. The image ships beside this program as entry.jpg.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
