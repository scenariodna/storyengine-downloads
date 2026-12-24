#!/usr/bin/env python3
"""Validate portable project records; no network or third-party packages.

Errors mean a record claims more than its evidence or completion state allows.
Warnings point to gaps worth checking but do not fail validation (for example a
source with no known publication date, which is normal for undated material).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlparse

CLAIM_FIELDS = ["claim_id", "original_text", "origin_type", "origin_ref", "epistemic_status", "evidence_assessment", "structural_confidence", "evidentiary_confidence", "source_ids", "effect", "disposition", "analyst_notes"]
SOURCE_FIELDS = ["source_id", "title", "publisher", "url_or_path", "published_at", "accessed_at", "source_kind", "inspected", "scope", "what_it_establishes", "limitations"]

EPISTEMIC = {"observed", "inferred", "hypothesis", "simulated"}
ASSESSMENT = {"supported", "complicated", "contradicted", "unresolved", "undetermined", "not_checked"}
DISPOSITION = {"proceed", "revise", "hold"}
# Who supplied a claim directly in the conversation; no export or step reference exists.
DIRECT_ORIGINS = {"user", "client", "analyst"}
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2}([T ][0-9:.]+(Z|[+-]\d{2}:?\d{2})?)?)?)?$")
UNDATED = {"", "unknown", "undated", "n.d.", "nd"}


def norm(value: str) -> str:
    return re.sub(r"[\s-]+", "_", value.strip().lower()) if value else ""


def validate(root: Path, warnings: list[str] | None = None) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    warns = warnings if warnings is not None else []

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
    by_id = {row.get("source_id", ""): row for row in sources}
    ids(claims, "claim_id")
    for row in sources:
        ident = row.get("source_id", "source")
        ref = row.get("url_or_path", "")
        if urlparse(ref).scheme in {"https", "http"}:
            if not urlparse(ref).netloc:
                errors.append(f"{ident}: invalid source URL")
        else:
            local_path(ref, ident)
        inspected = row.get("inspected")
        if inspected not in {"yes", "no", "partial"}:
            errors.append(f"{ident}: inspected must be yes/no/partial")
        published = row.get("published_at", "").strip()
        if published.lower() not in UNDATED and not DATE.match(published):
            errors.append(f"{ident}: published_at must be a date (YYYY, YYYY-MM or YYYY-MM-DD) or unknown/undated")
        accessed = row.get("accessed_at", "").strip()
        if inspected in {"yes", "partial"} and not accessed:
            errors.append(f"{ident}: an inspected source needs accessed_at")
        elif accessed and not DATE.match(accessed):
            errors.append(f"{ident}: accessed_at must be a date")

    for row in claims:
        ident = row.get("claim_id", "claim")
        refs = {part.strip() for part in row.get("source_ids", "").split("|") if part.strip()}
        if refs - source_ids:
            errors.append(f"{ident}: unknown source IDs {sorted(refs - source_ids)}")
        cited = [by_id[r] for r in refs if r in by_id]
        inspected = [s for s in cited if s.get("inspected") in {"yes", "partial"}]
        fully = [s for s in cited if s.get("inspected") == "yes"]
        if not row.get("original_text", "").strip():
            errors.append(f"{ident}: original_text is required (preserve the original formulation)")
        origin = norm(row.get("origin_type", ""))
        if not origin:
            errors.append(f"{ident}: origin_type is required")
        elif origin not in DIRECT_ORIGINS and not row.get("origin_ref", "").strip():
            errors.append(f"{ident}: origin_ref is required (the export or step the claim came from)")
        status = norm(row.get("epistemic_status", ""))
        if status == "simulated_premise":  # the Perplexity Audit Gate's label for the same thing
            status = "simulated"
        assessment = norm(row.get("evidence_assessment", ""))
        disposition = norm(row.get("disposition", ""))
        confidence = norm(row.get("evidentiary_confidence", ""))
        for field, value, allowed in (("epistemic_status", status, EPISTEMIC), ("evidence_assessment", assessment, ASSESSMENT), ("disposition", disposition, DISPOSITION)):
            if value not in allowed:
                errors.append(f"{ident}: invalid {field} {row.get(field)!r}; use one of {', '.join(sorted(allowed))}")
        if status == "observed" and not inspected:
            errors.append(f"{ident}: observed claim requires an inspected source (inspected yes or partial)")
        if assessment == "supported" and not inspected:
            errors.append(f"{ident}: supported claim requires an inspected source; a search result alone is not_checked")
        if assessment in {"complicated", "contradicted"} and not refs:
            errors.append(f"{ident}: {assessment} claim requires source references")
        if confidence == "high":
            if assessment != "supported":
                errors.append(f"{ident}: high evidence confidence requires a supported assessment")
            elif not fully:
                errors.append(f"{ident}: high evidence confidence requires a fully inspected source (inspected yes)")
            if status == "simulated":
                errors.append(f"{ident}: a simulated claim cannot carry high evidence confidence")
        if (confidence == "high" or assessment == "supported") and inspected and all(s.get("published_at", "").strip().lower() in UNDATED for s in inspected):
            warns.append(f"{ident}: cited sources have no known publication date; recency is not established")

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
                if execution in {"partial", "unavailable"} and not item.get("reason"):
                    warns.append(f"{ident}: record a reason for the {execution} gate")
            else:
                status = item.get("status")
                if status not in {"pending", "running", "partial", "complete", "deferred", "blocked"}:
                    errors.append(f"{ident}: invalid step status")
                coverage = item.get("coverage", {})
                if not isinstance(coverage, dict):
                    errors.append(f"{ident}: coverage must be an object")
                elif status == "complete":
                    if not coverage:
                        errors.append(f"{ident}: complete step needs its coverage recorded")
                    elif any(v not in {"complete", "not_applicable"} for v in coverage.values()):
                        errors.append(f"{ident}: complete step has unfinished coverage")
                if status == "complete" and not item.get("response_ref"):
                    errors.append(f"{ident}: complete step needs response_ref (the captured response); a sent prompt is not a completed step")
                if status in {"partial", "deferred", "blocked"} and not item.get("reason"):
                    warns.append(f"{ident}: record a reason for the {status} step")
            for field in ("prompt_ref", "response_ref"):
                if item.get(field):
                    local_path(item[field], f"{ident}.{field}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    notes: list[str] = []
    problems = validate(args.project, notes)
    for problem in problems:
        print(f"ERROR: {problem}")
    for note in notes:
        print(f"WARNING: {note}")
    print("Project records valid." if not problems else f"{len(problems)} record error(s).")
    raise SystemExit(bool(problems))
