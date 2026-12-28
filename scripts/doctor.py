"""Optional read-only checks. Run from the project you want to inspect."""
import json
import os
from pathlib import Path
import subprocess
import sys


def config(path):
    if not path.exists():
        print("Optional config absent", path)
        return True
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("models"), dict):
            raise ValueError("expected a models object")
        for role, model in data["models"].items():
            if role not in ("orchestrator", "builder", "verifier", "gapChecker"):
                raise ValueError(f"unknown model role {role}")
            if not isinstance(model, str) or not model.strip():
                raise ValueError(f"expected nonempty model ID for {role}")
        print("Config OK", path)
        return True
    except (OSError, ValueError) as error:
        print("Invalid config", path, error)
        return False


def main():
    ok = sys.version_info >= (3, 9)
    print("Python", sys.version.split()[0], "OK" if ok else "requires 3.9+")
    try:
        import fcntl
        print("Unix locking available")
    except ImportError:
        print("WARNING: no Unix fcntl. Use the manual single-writer protocol.")
        ok = False
    ok &= config(Path.home() / ".mstack/config.json")
    try:
        listing = subprocess.check_output(["git", "worktree", "list", "--porcelain", "-z"])
        first = os.fsdecode(listing.split(b"\0", 1)[0])
        root = Path(first[len("worktree "):]).resolve()
        if not first.startswith("worktree ") or not (root / ".git").exists():
            raise ValueError("no primary checkout")
        print("Primary checkout", root)
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        print("Cannot resolve Git worktrees", error)
        return 1
    ok &= config(root / ".mstack/config.json")
    for storage in ("decisions", "philosophy"):
        folder = root / "context" / storage
        for part in (folder.parent, folder):
            if part.is_symlink() or (part.exists() and not part.is_dir()):
                print("Unsafe decision directory", part)
                ok = False
                break
        else:
            parent = next(p for p in (folder, folder.parent, root) if p.exists())
            writable = os.access(parent, os.W_OK | os.X_OK)
            print(storage, "writable" if writable else "not writable", parent)
            ok &= writable
    rules = root / ".greptile/rules.md"
    try:
        content = rules.read_text(encoding="utf-8")
        start, marker, tail = content.partition("<!-- mstack:engineering -->")
        found = marker and "<!-- /mstack:engineering -->" in tail
        print("Greptile rules present, engineering block", "present" if found else "missing")
    except (OSError, ValueError) as error:
        print("Optional Greptile rules unavailable", error)
    return int(not ok)


if __name__ == "__main__":
    sys.exit(main())
