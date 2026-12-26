"""Read a feature record or append a reviewed entry against its last read revision."""
import argparse
import fcntl
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("feature")
parser.add_argument("--append", metavar="REVISION", help="read new Markdown from stdin")
args = parser.parse_args()
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.feature):
    parser.error("Use a lowercase hyphenated feature name")

listing = subprocess.check_output(["git", "worktree", "list", "--porcelain", "-z"])
first = os.fsdecode(listing.split(b"\0", 1)[0].removeprefix(b"worktree "))
root = Path(first)
if not (root / ".git").exists():
    parser.error("No primary checkout. Use the original project root from the handoff.")
folder = root / "context" / "decisions"
path = folder / (args.feature + ".md")
if folder.resolve() != folder or path.is_symlink():
    parser.error("Refusing redirected decision paths")


def revision(data):
    return hashlib.sha256(data).hexdigest()


if args.append is None:
    data = path.read_bytes() if path.exists() else b""
    print(path, revision(data))
    print(data.decode())
else:
    entry = sys.stdin.buffer.read().strip()
    if not entry:
        parser.error("Empty decision")
    folder.mkdir(parents=True, exist_ok=True)
    lock = os.open(folder, os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = path.read_bytes() if path.exists() else b""
        if revision(data) != args.append:
            parser.error("Record changed. Reread and reconcile before appending.")
        updated = data.rstrip() + (b"\n\n" if data else b"") + entry + b"\n"
        with tempfile.NamedTemporaryFile(dir=folder, delete=False) as tmp:
            tmp.write(updated)
        os.replace(tmp.name, path)
        print(path, revision(updated))
    finally:
        os.close(lock)
