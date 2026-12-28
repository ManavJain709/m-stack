"""Read a feature record or append a reviewed entry against its last read revision."""
import argparse
import fcntl
import hashlib
from fnmatch import fnmatchcase
from functools import cache
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("feature", nargs="?")
parser.add_argument("--philosophy", action="store_true", help="Use product or feature-<flow> guidance")
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--active", action="store_true")
mode.add_argument("--matching", nargs="+", metavar="PATH")
mode.add_argument("--append", metavar="REVISION", help="read new Markdown from stdin")
args = parser.parse_args()
if args.matching and args.feature:
    parser.error("--matching scans all features")
if not args.matching and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.feature or ""):
    parser.error("Use a lowercase hyphenated feature name")

if args.philosophy and not re.fullmatch(r"product|feature-[a-z0-9]+(-[a-z0-9]+)*", args.feature or ""):
    parser.error("Use product or feature-<flow> for philosophy")

listing = subprocess.check_output(["git", "worktree", "list", "--porcelain", "-z"])
first = os.fsdecode(listing.split(b"\0", 1)[0].removeprefix(b"worktree "))
root = Path(first).resolve()
if not (root / ".git").exists():
    parser.error("No primary checkout. Use the original project root from the handoff.")
folder = root / "context" / ("philosophy" if args.philosophy else "decisions")
if (root / "context").is_symlink() or folder.is_symlink():
    parser.error("Refusing redirected decision paths")


def read(path):
    if path.is_symlink():
        parser.error(f"Refusing redirected decision path {path}")
    return path.read_bytes() if path.exists() else b""


def active(data):
    entries = {}
    retired = set()
    for block in re.split(r"(?m)(?=^## )", data.decode()):
        if not block.strip():
            continue
        if not block.startswith("## "):
            parser.error("Unexpected text before first decision. Read the full record.")
        key = block[3:].splitlines()[0].split("|")[0].strip()
        if not key or key in entries:
            parser.error(f"Missing or duplicate decision ID {key}")
        fields = dict(re.findall(r"(?m)^- ([^:\n]+):[ \t]*(.*)$", block))
        for old in fields.get("Supersedes", "").split(","):
            old = old.strip()
            if old and old != "none":
                if old not in entries:
                    parser.error(f"Unknown earlier decision {old}")
                retired.add(old)
        entries[key] = (block.strip(), fields)
    for key, (block, fields) in entries.items():
        if key not in retired:
            yield key, block, fields


def matches(pattern, path):
    parts, names = pattern.split("/"), path.removeprefix("./").split("/")

    @cache
    def visit(i, j):
        if i == len(parts):
            return j == len(names)
        if parts[i] == "**":
            return visit(i + 1, j) or (j < len(names) and visit(i, j + 1))
        return (j < len(names) and fnmatchcase(names[j], parts[i])
                and visit(i + 1, j + 1))

    return visit(0, 0)


if args.matching:
    for path in sorted(folder.glob("*.md")):
        for key, _, fields in active(read(path)):
            patterns = fields.get("Paths", "").split(",")
            if any(matches(g.strip(), name) for g in patterns if g.strip()
                   for name in args.matching):
                print(f"{path.name} | {key}")
                for label in ("Choice", "Reopen when"):
                    print(f"- {label}: {fields.get(label, 'unknown')}")
    sys.exit()

path = folder / (args.feature + ".md")


def revision(data):
    return hashlib.sha256(data).hexdigest()


if args.append is None:
    data = read(path)
    print(path, revision(data))
    print("\n\n".join(block for _, block, _ in active(data)) if args.active else data.decode())
else:
    entry = sys.stdin.buffer.read().strip()
    if not entry:
        parser.error("Empty decision")
    folder.mkdir(parents=True, exist_ok=True)
    lock = os.open(folder, os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = read(path)
        if revision(data) != args.append:
            parser.error("Record changed. Reread and reconcile before appending.")
        updated = data.rstrip() + (b"\n\n" if data else b"") + entry + b"\n"
        if args.philosophy:
            list(active(updated))
            block = entry.decode()
            fields = dict(re.findall(r"(?m)^- ([^:\n]+):[ \t]*(.*)$", block))
            required = ("Choice", "Reason", "Limits", "Evidence", "Source", "Reopen when", "Supersedes")
            if (not block.startswith("## ") or len(re.findall(r"(?m)^## ", block)) != 1
                    or block.splitlines()[0].split("|")[-1].strip() != args.feature
                    or fields.get("Kind") not in ("principle", "preference", "trade-off", "exception")
                    or any(not fields.get(label, "").strip() for label in required)):
                parser.error("Expected one scoped philosophy entry with kind, evidence and approval source")
        tmp = tempfile.NamedTemporaryFile(dir=folder, delete=False)
        try:
            with tmp:
                tmp.write(updated)
            os.replace(tmp.name, path)
        except BaseException:
            os.unlink(tmp.name)
            raise
        print(path, revision(updated))
    finally:
        os.close(lock)
