#!/usr/bin/env python3
"""The citation gate.

Runs in CI and locally. Exits non-zero if any published clinical claim lacks a
resolvable, non-placeholder source. This is what turns "we cite our sources"
from a claim in the README into an invariant the build enforces.

    python scripts/validate_content.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
TARGET_CONDITIONS = 25

ALLOWED_KINDS = (
    "diet", "activity", "medicine", "tests", "specialist",
    "appointment_prep", "prevention", "severity", "when_to_seek_care",
)

# A dose is never allowed to reach a patient, in any form. This is a coarse
# net, not a parser: it catches the obvious shapes so a human catches the rest.
DOSE_PATTERNS = [
    re.compile(r"\b\d+(\.\d+)?\s?(mg|mcg|µg|g|ml|mL|IU|units)\b", re.IGNORECASE),
    re.compile(r"\b\d+(\.\d+)?\s?(mg|mcg|g)\s*/\s*(kg|day|d)\b", re.IGNORECASE),
    re.compile(r"\b(once|twice|thrice)\s+(a\s+)?(day|daily|week)\b", re.IGNORECASE),
    re.compile(r"\b(OD|BD|TDS|QID|SOS|PRN)\b"),
]


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")


def load_sources(report: Report) -> dict[str, dict]:
    path = CONTENT / "sources.yml"
    if not path.exists():
        report.error("content/sources.yml", "missing source registry")
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    registry: dict[str, dict] = {}
    for entry in data.get("sources", []) or []:
        sid = entry.get("id")
        if not sid:
            report.error("content/sources.yml", "source entry without an id")
            continue
        if sid in registry:
            report.error("content/sources.yml", f"duplicate source id {sid!r}")
            continue
        for field in ("title", "publisher", "year"):
            if not entry.get(field):
                report.error(f"source {sid}", f"missing required field {field!r}")
        registry[sid] = entry
    return registry


def check_source(report: Report, registry: dict[str, dict], source_id: str | None, where: str, published: bool) -> None:
    if not source_id:
        report.error(where, "no source attached to a clinical claim")
        return
    source = registry.get(source_id)
    if source is None:
        report.error(where, f"source {source_id!r} is not in the registry")
        return
    if published and source.get("placeholder"):
        report.error(where, f"published claim rests on placeholder source {source_id!r}")
    if published and source.get("superseded"):
        report.error(where, f"published claim rests on superseded source {source_id!r}")


def check_dose_free(report: Report, text: str, where: str) -> None:
    for pattern in DOSE_PATTERNS:
        match = pattern.search(text)
        if match:
            report.error(where, f"dose-like text in patient-facing content: {match.group(0)!r}")


def validate_condition(report: Report, registry: dict[str, dict], path: Path) -> dict:
    where = f"content/conditions/{path.name}"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        report.error(where, "file is not a mapping")
        return {"status": "invalid", "blocks": 0, "sourced": 0, "verified": 0}

    for field in ("slug", "name", "body_system", "status"):
        if not data.get(field):
            report.error(where, f"missing required field {field!r}")

    if path.stem != data.get("slug"):
        report.error(where, f"filename {path.stem!r} does not match slug {data.get('slug')!r}")

    status = data.get("status", "draft")
    if status not in ("draft", "in_review", "published"):
        report.error(where, f"unknown status {status!r}")
    published = status == "published"

    if published and not data.get("last_reviewed_on"):
        report.error(where, "published condition has no last_reviewed_on date")

    blocks = data.get("content") or []
    sourced = 0
    verified = 0
    for i, block in enumerate(blocks):
        bwhere = f"{where} content[{i}]"
        check_source(report, registry, block.get("source"), bwhere, published)
        if block.get("source") and block["source"] in registry:
            sourced += 1
            if not registry[block["source"]].get("placeholder"):
                verified += 1
        body = block.get("body") or ""
        check_dose_free(report, body, bwhere)
        if published and block.get("status") != "published":
            report.error(bwhere, "condition is published but this block is not")
        if block.get("kind") not in ALLOWED_KINDS:
            report.error(bwhere, f"unknown content kind {block.get('kind')!r}")

    for i, symptom in enumerate(data.get("symptoms") or []):
        check_source(report, registry, symptom.get("source"), f"{where} symptoms[{i}]", published)

    for i, flag in enumerate(data.get("red_flags") or []):
        fwhere = f"{where} red_flags[{i}]"
        check_source(report, registry, flag.get("source"), fwhere, published)
        if not flag.get("protocol_ref"):
            report.error(fwhere, "red flag has no protocol_ref — rules must be traceable")

    return {"status": status, "blocks": len(blocks), "sourced": sourced, "verified": verified}


def main() -> int:
    report = Report()
    registry = load_sources(report)

    condition_dir = CONTENT / "conditions"
    files = sorted(p for p in condition_dir.glob("*.yml") if not p.name.startswith("_"))
    results = [validate_condition(report, registry, p) for p in files]

    published = [r for r in results if r["status"] == "published"]
    drafts = [r for r in results if r["status"] == "draft"]
    total_blocks = sum(r["blocks"] for r in results)
    total_sourced = sum(r["sourced"] for r in results)
    total_verified = sum(r["verified"] for r in results)
    coverage = (100.0 * total_verified / total_blocks) if total_blocks else 0.0

    print("=" * 68)
    print("CONTENT VALIDATION")
    print("=" * 68)
    print(f"  sources registered      : {len(registry)}")
    print(f"  condition files         : {len(files)}  (target {TARGET_CONDITIONS})")
    print(f"  draft conditions        : {len(drafts)}")
    print(f"  published conditions    : {len(published)}")
    print(f"  content blocks          : {total_blocks}")
    print(f"  blocks with a source id : {total_sourced}")
    print("  blocks with a verified  ")
    print(f"    (non-placeholder)     : {total_verified}  ({coverage:.0f}%)  <- the number that matters")

    if report.warnings:
        print("\nWARNINGS")
        for w in report.warnings:
            print(f"  - {w}")

    if report.errors:
        print(f"\nFAILED — {len(report.errors)} error(s)")
        for e in report.errors:
            print(f"  x {e}")
        return 1

    print("\nPASSED — every published claim resolves to a source.")
    if len(published) < TARGET_CONDITIONS:
        print(f"note: {TARGET_CONDITIONS - len(published)} conditions still to publish.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
