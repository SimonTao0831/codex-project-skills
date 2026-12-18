"""Link a fixed set of skills. Adopt identical directories only by explicit request."""
import argparse
import ctypes
import hashlib
import os
from pathlib import Path
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / "skills"
NAMES = ["project-" + n for n in ("init", "knowledge", "manage", "qa", "storage", "swe")]


def snapshot(root):
    if root.is_symlink() or not (root / "SKILL.md").is_file():
        raise SystemExit(f"Invalid skill directory: {root}")
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise SystemExit(f"Unexpected entry: {path}")
        digest = hashlib.sha256(path.read_bytes()).digest() if path.is_file() else None
        files[path.relative_to(root)] = (path.stat().st_mode & 0o777, digest)
    return files


def exchange(a, b):
    # Swap the link and directory in one filesystem operation, with no missing path.
    libc = ctypes.CDLL(None, use_errno=True)
    paths = os.fsencode(a), os.fsencode(b)
    if sys.platform.startswith("linux"):
        rc = libc.renameat2(-100, paths[0], -100, paths[1], 2)
    elif sys.platform == "darwin":
        rc = libc.renamex_np(*paths, 2)
    else:
        raise SystemExit("Atomic adoption requires Linux or macOS.")
    if rc:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify all six links")
    mode.add_argument("--adopt", action="store_true", help="back up and link identical directories")
    mode.add_argument("--restore", type=Path, help="swap backed-up originals back into place")
    mode.add_argument("--unlink", action="store_true", help="remove only this checkout's links")
    args = parser.parse_args()
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
    dest = home / "skills"
    backups = home / "project-skill-backups"
    if dest.resolve() == SOURCE or SOURCE.is_relative_to(dest.resolve()):
        raise SystemExit("Keep the checkout outside the installed skills directory.")
    backup = args.restore.resolve() if args.restore else None
    if backup and (backup.parent != backups.resolve() or not backup.is_dir()):
        raise SystemExit("Expected a backup directory created by --adopt.")
    plan = []
    for name in NAMES:
        src, live = SOURCE / name, dest / name
        linked = live.is_symlink() and live.resolve() == src
        if args.unlink:
            if linked:
                plan.append(("unlink", live, src))
            continue
        expected = snapshot(src)
        if backup:
            original = backup / name
            if original.exists() or original.is_symlink():
                snapshot(original)
                if not linked:
                    raise SystemExit(f"Refusing to replace {live}")
                plan.append(("restore", live, original))
        elif linked:
            print("OK", live)
        elif args.check or live.is_symlink():
            raise SystemExit(f"Missing or conflicting link: {live}")
        elif not live.exists():
            plan.append(("link", live, src))
        elif args.adopt and snapshot(live) == expected:
            plan.append(("adopt", live, src))
        else:
            raise SystemExit(f"Existing directory preserved: {live}")
    if not plan:
        return
    if any(op == "adopt" for op, _, _ in plan):
        backups.mkdir(mode=0o700, parents=True, exist_ok=True)
        backup = Path(tempfile.mkdtemp(prefix="original-", dir=backups))
        print("Backup:", backup, flush=True)
    dest.mkdir(parents=True, exist_ok=True)
    for op, live, target in plan:
        if op == "adopt":
            saved = backup / live.name
            saved.symlink_to(target, target_is_directory=True)
            if snapshot(live) != snapshot(target):
                saved.unlink()
                raise SystemExit(f"Changed during migration: {live}")
            try:
                exchange(live, saved)
            except BaseException:
                if saved.is_symlink():
                    saved.unlink()
                raise
        elif op == "restore":
            exchange(live, target)
            target.unlink()
        elif op == "unlink":
            live.unlink()
        else:
            live.symlink_to(target, target_is_directory=True)
        print(op, live)


if __name__ == "__main__":
    main()
