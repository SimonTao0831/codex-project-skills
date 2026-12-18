"""Check a local Markdown knowledge archive without modifying project files."""

import argparse
from datetime import date
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    sys.exit("Use a Python environment with PyYAML installed.")

CATEGORIES = ("management", "research", "development", "experiments", "analysis",
              "decisions", "references")
FOLDERS = {f"{i:02d}-{name}": name for i, name in enumerate(CATEGORIES)}
STATUSES = "draft proposed verified accepted superseded deprecated".split()
RESOLUTIONS = "open in_progress resolved not_applicable".split()
HEADER = "ID Record Date Author Status Resolution Tasks Keywords Summary".split()
LEGACY = HEADER[:5] + HEADER[7:]
KB = r"KB-\d{3,}"
TASK = r"T-\d{3,}"
LINK = re.compile(r"\[([^\]\n]*)\]\(([^)\n]+)\)")


class RecordLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value):
            raise ValueError("duplicate YAML key")
        return mapping


def text(value):
    return isinstance(value, str) and bool(value.strip()) and "\n" not in value


def parse_date(value):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(value)):
        raise ValueError(f"expected YYYY-MM-DD, got {value!r}")
    return date.fromisoformat(str(value))


def table(body, required):
    """Read matching pipe-delimited tables, skipping fenced examples."""
    header = None
    for line in without_fences(body).splitlines():
        if not line.strip().startswith("|"):
            header = None
            continue
        cells = [x.strip() for x in line.strip()[1:].removesuffix("|").split("|")]
        if required.issubset(cells):
            header = cells
            yield header, None
        elif header and not all(re.fullmatch(r":?-+:?", x) for x in cells):
            yield header, cells


def without_fences(body):
    return re.sub(r"(?ms)^ *(\x60{3,}|~{3,})[^\n]*\n.*?^ *\1 *$", "", body)


def visible(body):
    body = without_fences(body)
    return re.sub(r"\x60[^\x60\n]*\x60", "", body)


def anchor_ok(path, fragment):
    body = path.read_text(encoding="utf-8")
    lines = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
    if lines:
        start, end = lines.groups()
        return 1 <= int(start) <= int(end or start) <= len(body.splitlines())
    for heading in re.findall(r"^#{1,6}\s+(.+)$", body, re.M):
        if re.sub(r"[^\w -]", "", heading.lower()).strip().replace(" ", "-") == fragment:
            return True
    return False


class Archive:
    def __init__(self, root, folder, ledger, strict):
        self.root, self.folder, self.ledger = root, folder, ledger
        self.strict = strict
        self.errors = []
        self.records = {}
        self.rows = {}
        self.tasks = {}

    def error(self, path, reason):
        self.errors.append(f"{path.relative_to(self.root)}: {reason}")

    def check_links(self, path, body):
        for _, target in LINK.findall(visible(body)):
            try:
                url = urlsplit(target)
                if url.scheme or url.netloc:
                    continue
                relative = Path(unquote(url.path))
                dest = (path.parent / relative if url.path else path).resolve()
                if relative.is_absolute() or not dest.is_relative_to(self.root) or not dest.exists():
                    self.error(path, f"missing or non-project link {target}")
                elif url.fragment and not anchor_ok(dest, unquote(url.fragment)):
                    self.error(path, f"invalid anchor {target}")
            except (OSError, RuntimeError, ValueError) as exc:
                self.error(path, f"invalid link {target} ({exc})")

    def read_index(self):
        path = self.folder / "INDEX.md"
        body = path.read_text(encoding="utf-8")
        self.check_links(path, body)
        headers = 0
        for header, cells in table(body, {"ID", "Record"}):
            if cells is None:
                headers += 1
                if header != HEADER and (self.strict or header != LEGACY):
                    self.error(path, "unexpected index columns")
                continue
            row = dict(zip(header, cells))
            key = row.get("ID", "")
            if len(cells) != len(header) or not re.fullmatch(KB, key) or not row.get("Summary"):
                self.error(path, f"invalid index row {key!r}")
            if key in self.rows:
                self.error(path, f"duplicate index ID {key}")
            self.rows[key] = row
        if headers != 1:
            self.error(path, "expected one index table")
        if list(self.rows) != sorted(self.rows, key=lambda k: (len(k), k)):
            self.error(path, "index IDs out of order")

    def read_record(self, path):
        raw = path.read_text(encoding="utf-8")
        parts = re.split(r"^---[ \t]*$", raw, maxsplit=2, flags=re.M)
        if len(parts) != 3 or parts[0] or not parts[2].strip():
            raise ValueError("expected YAML front matter and a record body")
        data = yaml.load(parts[1], Loader=RecordLoader)
        if not isinstance(data, dict):
            raise ValueError("expected a YAML mapping")
        self.check_links(path, parts[2])
        key = data.get("id")
        if not text(key) or not re.fullmatch(KB, key):
            raise ValueError("invalid record ID")
        if key in self.records:
            raise ValueError(f"duplicate record ID {key}")
        for name in ("title", "author", "category"):
            if not text(data.get(name)) or "|" in data[name]:
                raise ValueError(f"invalid {name}")
        original = parse_date(data.get("date"))
        updated = parse_date(data.get("updated", None if self.strict else original))
        if updated < original:
            raise ValueError("updated precedes original date")
        if path.parent.parent != self.folder or FOLDERS.get(path.parent.name) != data["category"]:
            self.error(path, "unexpected category or folder")
        if not re.fullmatch(rf"{original}-.+\.md", path.name):
            self.error(path, "filename must match the original date and topic")
        kind = data.get("type", None if self.strict else "legacy")
        if not text(kind) or not re.fullmatch(r"[a-z][a-z0-9_-]*", kind):
            raise ValueError("invalid type")
        if data.get("status") not in STATUSES:
            raise ValueError("invalid status")
        if data.setdefault("resolution", "not_applicable") not in RESOLUTIONS:
            raise ValueError("invalid resolution")
        for name, pattern in (("tags", r"[^,|]+"), ("related", KB), ("tasks", TASK), ("runs", r".+")):
            values = data.get(name, None if name in ("tags", "related") else [])
            if (not isinstance(values, list) or (name == "tags" and not values)
                    or not all(text(x) and re.fullmatch(pattern, x) for x in values)
                    or len(set(values)) != len(values)):
                raise ValueError(f"invalid or duplicate {name}")
            data[name] = values
        self.records[key] = (path, data)

    def read_tasks(self):
        if not any(d["tasks"] for _, d in self.records.values()):
            return
        for header, cells in table(self.ledger.read_text(encoding="utf-8"), {"ID", "Status"}):
            if cells is None:
                continue
            row = dict(zip(header, cells))
            key = LINK.sub(r"\1", row.get("ID", ""))
            if key in self.tasks:
                self.error(self.ledger, f"duplicate task {key}")
            self.tasks[key] = row.get("Status", "")

    def reconcile(self):
        for key in self.rows.keys() - self.records.keys():
            self.error(self.folder / "INDEX.md", f"no record for {key}")
        successors = {}
        for key, (path, d) in self.records.items():
            if key not in self.rows:
                self.error(path, f"missing index row for {key}")
            else:
                row = self.rows[key]
                expected = {"Record": f"[{d['title']}]({path.relative_to(self.folder).as_posix()})",
                            "Date": str(d["date"]), "Author": d["author"], "Status": d["status"],
                            "Keywords": ", ".join(d["tags"]), "Resolution": d["resolution"],
                            "Tasks": ", ".join(d["tasks"]) or "-"}
                for field, value in expected.items():
                    if (self.strict or field in row) and value != row.get(field):
                        self.error(path, f"index mismatch in {field}")
            for ref in d["related"]:
                if ref not in self.records or ref == key:
                    self.error(path, f"invalid related ID {ref}")
            for task in d["tasks"]:
                if not self.tasks.get(task):
                    self.error(path, f"unknown task {task}")
            if "resolved_by" in d or (d["resolution"] == "resolved" and d["tasks"]):
                task = d.get("resolved_by")
                if d["resolution"] != "resolved" or task not in d["tasks"] or self.tasks.get(task) != "Done":
                    self.error(path, "resolved_by requires resolution resolved and a linked Done task")
            if d["status"] == "superseded" or "superseded_by" in d:
                target = d.get("superseded_by")
                if d["status"] != "superseded" or target not in d["related"]:
                    self.error(path, "superseded_by requires superseded status and a related successor")
                else:
                    successors[key] = target
        for key in successors:
            seen = set()
            current = key
            while current in successors:
                if current in seen:
                    self.error(self.records[key][0], "supersession cycle")
                    break
                seen.add(current)
                current = successors[current]

    def run(self):
        if self.strict:
            for name in FOLDERS:
                if not (self.folder / name).is_dir():
                    self.error(self.folder, f"missing folder {name}")
        self.read_index()
        for path in sorted(self.folder.rglob("*.md")):
            if path == self.folder / "INDEX.md":
                continue
            try:
                if not path.resolve().is_relative_to(self.folder):
                    raise ValueError("record outside archive")
                self.read_record(path)
            except (OSError, ValueError, yaml.YAMLError, OverflowError, RecursionError) as exc:
                self.error(path, exc)
        try:
            self.read_tasks()
        except (OSError, ValueError) as exc:
            self.error(self.ledger, exc)
        self.reconcile()
        for error in self.errors:
            print(error, file=sys.stderr)
        print(f"{len(self.records)} records, {len(self.rows)} index entries, "
              f"{len(self.tasks)} ledger tasks, {len(self.errors)} errors")
        return int(bool(self.errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", type=Path,
                        help="project root or knowledge directory")
    parser.add_argument("--archive", type=Path, help="archive relative to project")
    parser.add_argument("--tasks", default=Path("docs/tasks.md"), type=Path,
                        help="task ledger relative to project")
    parser.add_argument("--strict", action="store_true", help="require current metadata and layout")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.archive is None and (root / "INDEX.md").is_file() and not (root / "knowledge/INDEX.md").is_file():
        folder, root = root, root.parent
    else:
        folder = (root / (args.archive or "knowledge")).resolve()
    ledger = (root / args.tasks).resolve()
    for path in (folder, folder / "INDEX.md", ledger):
        if not path.resolve().is_relative_to(root):
            parser.error(f"path outside project: {path}")
    return Archive(root, folder, ledger, args.strict).run()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as exc:
        sys.exit(f"Validation failed: {exc}")
