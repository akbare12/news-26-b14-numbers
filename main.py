#!/usr/bin/env python3
"""news-image-20261126 entry (b14, numbers, V12): copy the pre-rendered
entry.png from this repository into MAKEFUN_OUTPUT_DIR. Standard library
only -- the grader runs with no third-party packages installed.
"""
import os
import shutil


def entry_paths():
    """Return (source, destination) for the entry image copy.

    The destination always honours MAKEFUN_OUTPUT_DIR, defaulting to
    a local ``out`` directory for manual runs.
    """
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return src, os.path.join(out_dir, "entry.png")


def main():
    src, dst = entry_paths()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
