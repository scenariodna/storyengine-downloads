#!/usr/bin/env python3
"""Preview or apply a local standalone-skill update with backup and recovery.

Run this from the extracted NEW skill, targeting one existing standalone copy:
  python3 scripts/update_skill.py --target /path/to/storyengine-integration
  python3 scripts/update_skill.py --target /path/to/storyengine-integration --apply

No network, global configuration, project-record writes or third-party packages.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files(folder: Path) -> dict[str, str]:
    return {p.relative_to(folder).as_posix(): digest(p) for p in sorted(folder.rglob("*")) if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}


def preflight(source: Path, target: Path) -> dict:
    source, target = source.expanduser(), target.expanduser()
    if target.is_symlink() or source.is_symlink():
        raise ValueError("Select real standalone directories; symlink installations need their supported update mechanism.")
    source, target = source.resolve(), target.expanduser().resolve()
    if source == target or source.is_relative_to(target) or target.is_relative_to(source):
        raise ValueError("Extract the new skill separately from the installed target before updating.")
    if target.name != "storyengine-integration" or not (target / "SKILL.md").is_file():
        raise ValueError("Target must be an existing storyengine-integration skill directory, not a project or skill root.")
    if not re.search(r"(?m)^name:\s*[\"']?storyengine-integration[\"']?\s*$", (target / "SKILL.md").read_text()):
        raise ValueError("Target has a different skill identity.")
    # Plugin caches are not standalone authoring locations.
    if any(a == "plugins" and b == "cache" for a, b in zip(target.parts, target.parts[1:])):
        raise ValueError("Plugin caches must be updated through the plugin, not this standalone updater.")
    for folder in (source, target):
        if any(p.is_symlink() for p in folder.rglob("*")):
            raise ValueError("Symlinked contents need manual review before replacement.")
    release = json.loads((source / "release.json").read_text())
    if release.get("name") != "storyengine-integration":
        raise ValueError("Replacement has a different skill identity.")
    inventory = release.get("files")
    if not isinstance(inventory, dict) or not inventory:
        raise ValueError("Replacement has no release inventory.")
    for rel, expected in inventory.items():
        p = (source / rel).resolve()
        if Path(rel).is_absolute() or not p.is_relative_to(source) or not p.is_file() or digest(p) != expected:
            raise ValueError(f"Replacement inventory mismatch: {rel}")
    incoming = files(source)
    if set(incoming) != set(inventory) | {"release.json"}:
        raise ValueError("Replacement contains unlisted files or is missing managed files.")
    current = files(target)
    baselines = list(release.get("upgrade_baselines", []))
    if (target / "release.json").is_file():
        try:
            installed = json.loads((target / "release.json").read_text())
            if isinstance(installed.get("files"), dict):
                baselines.insert(0, {"id": "installed-release-" + str(installed.get("version", "unknown")), "files": installed["files"]})
        except (ValueError, OSError):
            pass
    scores = [(sum(current.get(k) == v for k, v in b.get("files", {}).items()), b) for b in baselines if b.get("files")]
    best_score, best = max(scores, key=lambda x: x[0]) if scores else (0, None)
    if best is not None and best_score / len(best["files"]) < 0.7:
        best = None
    baseline = best.get("files", {}) if best else {}
    changed = sorted(k for k in incoming if current.get(k) != incoming[k])
    customized = sorted(k for k, v in baseline.items() if k in current and current[k] != v and k in incoming)
    return {"status": "preview", "version": release["version"], "source": str(source), "target": str(target), "recognized_baseline": best.get("id") if best else None, "replace_or_add": changed, "additional_files_retained": sorted(set(current) - set(incoming)), "customized_managed_files_backed_up": customized, "backup_root": str(target.parent.parent / ".storyengine-integration-backups"), "research_records": "untouched outside target skill directory"}


def update(source: Path, target: Path, apply: bool = False) -> dict:
    report = preflight(source, target)
    source, target = Path(report["source"]), Path(report["target"])
    if not report["replace_or_add"]:
        report["status"] = "up_to_date"
        return report
    if not apply:
        return report
    backup_root = Path(report["backup_root"])
    if backup_root.is_relative_to(target.parent):
        raise ValueError("Backup must be outside the active skill-discovery root.")
    backup_root.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid4().hex[:8]
    saved = backup_root / stamp
    saved.mkdir()
    backup = saved / target.name
    stage_root = Path(tempfile.mkdtemp(prefix=".stage-", dir=backup_root))
    stage = stage_root / target.name
    moved = False
    try:
        shutil.copytree(target, stage)
        shutil.copytree(source, stage, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        incoming = files(source)
        for rel, expected in incoming.items():
            if digest(stage / rel) != expected:
                raise ValueError(f"Staged file mismatch: {rel}")
        os.replace(target, backup)
        moved = True
        os.replace(stage, target)
        for rel, expected in incoming.items():
            if digest(target / rel) != expected:
                raise ValueError(f"Installed file mismatch: {rel}")
    except Exception:
        if moved and backup.exists():
            if target.exists():
                os.replace(target, stage_root / "failed-copy")
            os.replace(backup, target)
        raise
    finally:
        shutil.rmtree(stage_root, ignore_errors=True)
    report.update(status="updated", backup=str(backup), activation="Start a fresh chat and verify the active saved skill; restart Codex if needed.")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--apply", action="store_true", help="Apply after previewing; creates a complete backup.")
    args = parser.parse_args()
    try:
        result = update(Path(__file__).resolve().parents[1], args.target, args.apply)
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f"Update not completed: {exc}\n")
