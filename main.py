"""Tiny Robot Coffee Buddy Art Jam entry.

Copies the pre-rendered artwork (entry.png, shipped in this repo) to
/output/entry.png. Standard library only: the grader runs
`python3 -P -s /bot/main.py` from cwd `/` with no Pillow installed, so the
image is rendered locally beforehand and shipped as a file.
"""
import os
import shutil

_HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(_HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
