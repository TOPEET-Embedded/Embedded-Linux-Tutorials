#!/usr/bin/env python3
"""Read-only structural check for an extracted Linux kernel source tree."""

from __future__ import annotations

import argparse
from pathlib import Path

EXPECTED_DIRECTORIES = (
    "arch", "block", "crypto", "Documentation", "drivers", "firmware", "fs",
    "include", "init", "ipc", "kernel", "lib", "mm", "net", "scripts",
    "security", "sound", "tools", "usr", "virt",
)

def inspect_tree(root: Path) -> tuple[list[str], list[str]]:
    """Return expected directories that are present and missing under root."""
    present: list[str] = []
    missing: list[str] = []
    for name in EXPECTED_DIRECTORIES:
        target = root / name
        (present if target.is_dir() else missing).append(name)
    return present, missing

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect the top-level layout of a Linux kernel source tree."
    )
    parser.add_argument("source_tree", type=Path, help="path to an extracted kernel tree")
    args = parser.parse_args()
    root = args.source_tree.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    present, missing = inspect_tree(root)
    print(f"Kernel source root: {root}")
    print(f"Expected directories present: {len(present)}/{len(EXPECTED_DIRECTORIES)}")
    print("Present: " + (", ".join(present) if present else "none"))
    print("Missing: " + (", ".join(missing) if missing else "none"))
    return 0 if not missing else 1

if __name__ == "__main__":
    raise SystemExit(main())
