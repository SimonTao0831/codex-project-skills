"""Look up the current chat's role in the verified project root, without writes."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys


def fingerprint(root, thread):
    return hashlib.sha256(f"{root}\0{thread}".encode()).hexdigest()


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate binding or field")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fingerprint", action="store_true",
                        help="read one verified thread ID from stdin for setup only")
    args = parser.parse_args()
    root = Path.cwd().resolve()
    if not (root / "AGENTS.md").is_file():
        raise ValueError("run from the verified project root")
    thread = (sys.stdin.read() if args.fingerprint else os.getenv("CODEX_THREAD_ID", "")).strip()
    if not thread or any(c.isspace() for c in thread):
        raise ValueError("missing or ambiguous thread identity")
    key = fingerprint(root, thread)
    if args.fingerprint:
        print(key)
        return
    path = root / ".local/management/role-bindings.json"
    if not path.resolve().is_relative_to(root):
        raise ValueError("binding file outside the project")
    bindings = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    entry = bindings.get(key) if isinstance(bindings, dict) else None
    if not isinstance(entry, dict):
        raise ValueError("no verified binding for this chat and path")
    role, name = entry.get("role"), entry.get("definition")
    if not isinstance(role, str) or not role.strip() or not isinstance(name, str):
        raise ValueError("invalid role entry")
    definition = (root / name).resolve()
    if (Path(name).is_absolute() or not definition.is_relative_to(root)
            or definition.suffix not in {".md", ".txt"} or not definition.is_file()):
        raise ValueError("missing or invalid role definition")
    print(json.dumps({"role": role, "definition": str(definition.relative_to(root))}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"Role unresolved: {error}. Check the project roster and latest handoff.")
