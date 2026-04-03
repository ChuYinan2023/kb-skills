#!/usr/bin/env python3
"""SessionStart hook: check for new files in raw/ not yet in RAW-REGISTRY.md."""
import os
import sys


def main():
    cwd = os.getcwd()
    registry = os.path.join(cwd, "index", "RAW-REGISTRY.md")

    # Not a knowledge base directory
    if not os.path.exists(registry):
        sys.exit(0)

    raw_dir = os.path.join(cwd, "raw")
    if not os.path.isdir(raw_dir):
        sys.exit(0)

    # Parse registered files from RAW-REGISTRY.md
    registered = set()
    with open(registry, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split("|")
            if len(parts) >= 2:
                path = parts[1].strip()
                if path.startswith("raw/"):
                    registered.add(path)

    # Scan raw/ for unregistered files
    new_files = []
    skip_dirs = {".extracted"}
    for root, dirs, files in os.walk(raw_dir):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for fname in sorted(files):
            if fname.startswith("."):
                continue
            fpath = os.path.join(root, fname)
            rel = os.path.relpath(fpath, cwd)
            if rel not in registered:
                new_files.append(rel)

    if new_files:
        print(f"检测到 raw/ 中有 {len(new_files)} 个新文件未登记，建议运行 /kb-ingest")
        for f in new_files[:5]:
            print(f"  - {f}")
        if len(new_files) > 5:
            print(f"  ... 还有 {len(new_files) - 5} 个")


if __name__ == "__main__":
    main()
