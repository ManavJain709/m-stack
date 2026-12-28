"""Validate manifests and exercise both helpers in a disposable project."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
helper = root / "skills/feature-assumptions/scripts/decisions.py"
doctor = root / "scripts/doctor.py"
python = sys.executable


def manifest(name):
    return json.loads((root / name).read_text())


base = manifest("plugin.json")
assert base["name"] and base["version"]
for host in ("claude", "codex", "cursor"):
    plugin = manifest(f".{host}-plugin/plugin.json")
    for key in ("name", "version"):
        assert plugin[key] == base[key], (host, key)
for directory in (".claude-plugin", ".agents/plugins"):
    market = manifest(directory + "/marketplace.json")
    assert market["name"] == base["name"]
    plugin, = market["plugins"]
    assert plugin["name"] == base["name"]
    if directory == ".claude-plugin" or "version" in plugin:
        assert plugin["version"] == base["version"]


def run(*args, data="", success=True):
    result = subprocess.run(args, text=True, input=data, capture_output=True, timeout=10)
    assert (result.returncode == 0) == success, (args, result.stderr, result.stdout)
    return result.stdout


def entry(key, old="none"):
    return (f"## {key} | 2026-12-26 | S1\n- Choice: {key} seats\n"
            f"- Paths: src/**/*.py, tests/a.js\n- Reopen when: quota changes\n- Supersedes: {old}")


with tempfile.TemporaryDirectory() as tmp:
    workspace = Path(tmp).resolve()
    os.environ["HOME"] = str(workspace)
    repo = workspace / "repo"
    repo.mkdir()
    os.chdir(repo)
    run("git", "init")
    run(python, doctor)
    config = repo / ".mstack/config.json"
    config.parent.mkdir()
    config.write_text('{"models":{"builder":false}}')
    run(python, doctor, success=False)
    config.write_text('{"models":{"builder":"example","gapChecker":"example"}}')
    run(python, doctor)
    alias = workspace / "alias"
    alias.symlink_to(workspace)
    # Git usually canonicalizes cwd. Force a symlinked listing to exercise the guard.
    listing = b"worktree " + os.fsencode(alias / "repo") + b"\0"
    run(python, "-c", f"import subprocess,runpy; subprocess.check_output=lambda *a:{listing!r};"
        f"runpy.run_path({str(helper)!r})", "flow")
    cmd = [python, helper, "flow"]
    rev = run(*cmd).splitlines()[0].split()[-1]
    writers = [subprocess.Popen(cmd + ["--append", rev], stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
               for _ in range(2)]
    for writer in writers:
        writer.stdin.write(entry("one"))
        writer.stdin.close()
    assert sorted(w.wait(timeout=10) for w in writers) == [0, 2]
    run(*cmd, "--append", rev, data="stale", success=False)
    rev = run(*cmd).splitlines()[0].split()[-1]
    run(*cmd, "--append", rev, data=entry("two", "one"))
    folder = repo / "context/decisions"
    path = folder / "flow.md"
    rev = hashlib.sha256(path.read_bytes()).hexdigest()
    active = run(*cmd, "--active")
    assert rev in active and "## one" not in active and "## two" in active
    assert "## one" in run(*cmd)
    for name in ("src/a.py", "src/lib/a.py", "tests/a.js"):
        match = run(python, helper, "--matching", name)
        assert "two seats" in match and "quota changes" in match and "one seats" not in match
    assert not run(python, helper, "--matching", "other/src/a.py")
    run(python, "-c", "import os,runpy; from unittest.mock import Mock;"
        "os.replace=Mock(side_effect=OSError('forced'));"
        f"runpy.run_path({str(helper)!r})", "flow", "--append", rev, data="x", success=False)
    assert list(folder.iterdir()) == [path] and rev in run(*cmd)
    for scope in ("product", "feature-flow"):
        guidance = [python, helper, "--philosophy", scope]
        initial = run(*guidance, "--active").splitlines()[0].split()[-1]
        item = entry("first").replace("| S1", "| " + scope) + (
            "\n- Kind: principle\n- Reason: convenience\n- Limits: guests"
            "\n- Evidence: flow-1\n- Source: approved item 1")
        run(*guidance, "--append", initial, data=entry("bad"), success=False)
        version = run(*guidance, "--append", initial, data=item).split()[-1]
        replacement = item.replace("first", "second").replace("Supersedes: none", "Supersedes: first")
        run(*guidance, "--append", initial, data=replacement, success=False)
        run(*guidance, "--append", version, data=replacement)
        assert "first seats" in run(*guidance) and "first seats" not in run(*guidance, "--active")
        assert "second seats" in run(*guidance, "--active")
    assert rev in run(*cmd) and "second seats" not in run(python, helper, "--matching", "src/a.py")
    run(python, helper, "--philosophy", "flow", success=False)
    link = folder / "link.md"
    link.symlink_to(path)
    run(python, helper, "--matching", "src/a.py", success=False)
    run(python, helper, "link", success=False)
    folder.rename(repo / "saved")
    folder.symlink_to(repo / "saved")
    run(*cmd, success=False)
    run(python, doctor, success=False)
    os.chdir(root)
print("Manifest parity, decisions, philosophy and doctor passed")
