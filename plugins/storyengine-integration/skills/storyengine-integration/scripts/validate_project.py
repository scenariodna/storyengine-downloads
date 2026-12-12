#!/usr/bin/env python3
"""Validate portable project records; no network or third-party packages."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from urllib.parse import urlparse

CLAIM_FIELDS = ["claim_id", "original_text", "origin_type", "origin_ref", "epistemic_status", "evidence_assessment", "structural_confidence", "evidentiary_confidence", "source_ids", "effect", "disposition", "analyst_notes"]
SOURCE_FIELDS = ["source_id", "title", "publisher", "url_or_path", "published_at", "accessed_at", "source_kind", "inspected", "scope", "what_it_establishes", "limitations"]


def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors: list[str] = []

    def local_path(value: str, label: str) -> Path | None:
        if not value:
            errors.append(f"{label}: missing path")
            return None
        path = (root / value).resolve()
        if Path(value).is_absolute() or not path.is_relative_to(root):
            errors.append(f"{label}: path must stay inside the project")
            return None
        if not path.is_file():
            errors.append(f"{label}: missing file {value}")
        return path

    def rows(path: str, expected: list[str]) -> list[dict]:
        target = local_path(path, path)
        if target is None or not target.is_file():
            return []
        with target.open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != expected:
                errors.append(f"{path}: unexpected CSV columns")
            records = list(reader)
        if any(None in row or any(v is None for v in row.values()) for row in records):
            errors.append(f"{path}: malformed CSV row; quote commas and newlines")
        return [{k: v or "" for k, v in row.items() if k is not None} for row in records]

    state_path = local_path("project/state.json", "checkpoint")
    if state_path is None or not state_path.is_file():
        return errors
    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        return errors + [f"checkpoint: {exc}"]
    if not isinstance(state, dict):
        return errors + ["checkpoint must be an object"]
    if state.get("schema_version") != 1:
        errors.append("checkpoint: expected schema_version 1")
    if state.get("status") not in {"not_started", "active", "complete", "paused", "blocked"}:
        errors.append("checkpoint: unknown project status")
    if not state.get("next_action"):
        errors.append("checkpoint: next_action is required")
    for field in ("steps", "gates", "connections", "unresolved"):
        if not isinstance(state.get(field), list):
            errors.append(f"checkpoint: {field} must be a list")
    records = state.get("record_paths", {})
    if not isinstance(records, dict):
        return errors + ["checkpoint: record_paths must be an object"]
    for name in ("brief", "claims", "sources", "decisions"):
        local_path(records.get(name, ""), f"record_paths.{name}")
    claims = rows(records.get("claims", "evidence/claims.csv"), CLAIM_FIELDS)
    sources = rows(records.get("sources", "evidence/sources.csv"), SOURCE_FIELDS)

    def ids(items: list[dict], field: str) -> set[str]:
        seen: set[str] = set()
        for item in items:
            ident = item.get(field, "")
            if not ident or ident in seen:
                errors.append(f"{field}: missing or duplicate ID {ident!r}")
            seen.add(ident)
        return seen

    source_ids = ids(sources, "source_id")
    ids(claims, "claim_id")
    for row in sources:
        ident = row.get("source_id", "source")
        ref = row.get("url_or_path", "")
        if urlparse(ref).scheme in {"https", "http"}:
            if not urlparse(ref).netloc:
                errors.append(f"{ident}: invalid source URL")
        else:
            local_path(ref, ident)
        if row.get("inspected") not in {"yes", "no", "partial"}:
            errors.append(f"{ident}: inspected must be yes/no/partial")
    for row in claims:
        ident = row.get("claim_id", "claim")
        refs = {part.strip() for part in row.get("source_ids", "").split("|") if part.strip()}
        if refs - source_ids:
            errors.append(f"{ident}: unknown source IDs {sorted(refs - source_ids)}")
        if not row.get("original_text"):
            errors.append(f"{ident}: original_text is required")
        for field, allowed in {
            "epistemic_status": {"observed", "inferred", "hypothesis"},
            "evidence_assessment": {"supported", "complicated", "contradicted", "unresolved", "not_checked"},
            "disposition": {"proceed", "revise", "hold"},
        }.items():
            if row.get(field) not in allowed:
                errors.append(f"{ident}: invalid {field}")
        if row.get("epistemic_status") == "observed" and not refs:
            errors.append(f"{ident}: observed claim requires source references")
        if row.get("evidence_assessment") == "supported" and not refs:
            errors.append(f"{ident}: supported claim requires source references")
        if row.get("evidentiary_confidence", "").lower() == "high" and row.get("evidence_assessment") in {"not_checked", "unresolved"}:
            errors.append(f"{ident}: high evidence confidence conflicts with unchecked/unresolved evidence")

    for group in ("steps", "gates"):
        items = state.get(group, [])
        if not isinstance(items, list):
            continue
        if not all(isinstance(item, dict) for item in items):
            errors.append(f"checkpoint: {group} entries must be objects")
            continue
        ids(items, "id")
        for item in items:
            ident = item.get("id", group)
            if group == "gates":
                execution = item.get("execution")
                if execution not in {"not_run", "running", "complete", "partial", "unavailable"}:
                    errors.append(f"{ident}: invalid gate execution state")
                if execution in {"not_run", "running", "partial", "unavailable"} and item.get("disposition") == "proceed":
                    errors.append(f"{ident}: incomplete/unavailable gate cannot certify proceed")
            else:
                if item.get("status") not in {"pending", "running", "partial", "complete", "deferred", "blocked"}:
                    errors.append(f"{ident}: invalid step status")
                coverage = item.get("coverage", {})
                if not isinstance(coverage, dict):
                    errors.append(f"{ident}: coverage must be an object")
                elif item.get("status") == "complete" and any(v not in {"complete", "not_applicable"} for v in coverage.values()):
                    errors.append(f"{ident}: complete step has unfinished coverage")
            for field in ("prompt_ref", "response_ref"):
                if item.get(field):
                    local_path(item[field], f"{ident}.{field}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    problems = validate(args.project)
    for problem in problems:
        print(f"ERROR: {problem}")
    print("Project records valid." if not problems else f"{len(problems)} record error(s).")
    raise SystemExit(bool(problems))
