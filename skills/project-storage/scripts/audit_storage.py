#!/usr/bin/env python3
"""Read-only inventory for explicit, disjoint paths on local Unix filesystems."""
import argparse
import hashlib
import json
import os
import re
import stat
from datetime import datetime, timezone
from pathlib import Path


def mount_points():
    table = Path("/proc/self/mountinfo")
    if not table.exists():
        return set()
    with table.open(encoding="utf-8", errors="surrogateescape") as stream:
        return {re.sub(r"\\([0-7]{3})", lambda m: chr(int(m[1], 8)), line.split()[4])
                for line in stream}


def inventory(root, mounts, seen):
    top = root.lstat()
    fs = os.statvfs(root)
    out = dict(path=str(root), device=top.st_dev, available_bytes=fs.f_bavail * fs.f_frsize,
               capacity_bytes=fs.f_blocks * fs.f_frsize, regular_files=0, directories=0,
               logical_bytes=0, allocated_bytes=0, single_link_file_bytes=0, aliases=0,
               hardlinked_files=0, symlinks=0, special=0, boundaries=0, errors=0, issues=[])
    digest = hashlib.sha256()

    def issue(kind, path, detail):
        out[kind] += 1
        if len(out["issues"]) < 10:
            out["issues"].append([str(path), detail])

    def visit(path):
        try:
            s = path.lstat()
            if stat.S_ISLNK(s.st_mode):
                kind = "symlinks"
            elif path != root and (s.st_dev != top.st_dev or str(path) in mounts
                                   or (not mounts and os.path.ismount(path))):
                issue("boundaries", path, "nested mount")
                return
            elif stat.S_ISDIR(s.st_mode):
                kind = "directories"
            elif stat.S_ISREG(s.st_mode):
                kind = "regular_files"
            else:
                kind = "special"
            out[kind] += 1
            key = (s.st_dev, s.st_ino)
            digest.update(json.dumps([str(path), *key, s.st_mode, s.st_size, s.st_blocks,
                                      s.st_nlink, s.st_mtime_ns, s.st_ctime_ns]).encode())
            if kind in ("symlinks", "special"):
                return
            if s.st_nlink > 1 or kind == "directories":
                if key in seen:
                    out["aliases"] += 1
                    return
                seen.add(key)
            allocated = s.st_blocks * 512
            out["allocated_bytes"] += allocated
            if kind == "directories":
                for child in sorted(path.iterdir()):
                    visit(child)
            else:
                out["logical_bytes"] += s.st_size
                if s.st_nlink == 1:
                    out["single_link_file_bytes"] += allocated
                else:
                    out["hardlinked_files"] += 1
        except OSError as exc:
            issue("errors", path, exc.strerror)

    visit(root)
    out["metadata_sha256"] = digest.hexdigest()
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Explicit file or directory")
    args = parser.parse_args()
    roots = []
    for arg in args.paths:
        root = arg.absolute()
        if ".." in root.parts or root.resolve(strict=True) != root or root == Path(root.anchor):
            parser.error(f"Use a physical path below the filesystem root without '..' or links: {root}")
        if any(root == p or root in p.parents or p in root.parents for p in roots):
            parser.error(f"Overlapping paths: {root}")
        roots.append(root)
    mounts, seen = mount_points(), set()
    rows = [inventory(root, mounts, seen) for root in roots]
    print(json.dumps(dict(timestamp_utc=datetime.now(timezone.utc).isoformat(), roots=rows), indent=2))
    return int(any(r["errors"] or r["boundaries"] for r in rows))


if __name__ == "__main__":
    raise SystemExit(main())
