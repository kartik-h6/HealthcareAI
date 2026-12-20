#!/usr/bin/env python3
"""Load content/ into the database.

    python scripts/seed.py
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.db import SessionLocal, init_db  # noqa: E402
from app.models import (  # noqa: E402
    Condition,
    ConditionSymptom,
    ContentBlock,
    RedFlag,
    Source,
    Symptom,
)

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def load_sources(db) -> int:
    data = yaml.safe_load((CONTENT / "sources.yml").read_text(encoding="utf-8")) or {}
    count = 0
    for entry in data.get("sources", []) or []:
        db.merge(
            Source(
                id=entry["id"],
                title=entry["title"],
                publisher=entry["publisher"],
                edition=entry.get("edition"),
                year=entry.get("year"),
                url=entry.get("url"),
                superseded=bool(entry.get("superseded", False)),
                placeholder=bool(entry.get("placeholder", False)),
            )
        )
        count += 1
    return count


def symptom(db, term: str, red_flag_capable: bool = False) -> Symptom:
    existing = db.query(Symptom).filter_by(term=term).one_or_none()
    if existing:
        return existing
    row = Symptom(term=term, plain_language_label=term, is_red_flag_capable=red_flag_capable)
    db.add(row)
    db.flush()
    return row


def load_conditions(db) -> int:
    count = 0
    for path in sorted((CONTENT / "conditions").glob("*.yml")):
        if path.name.startswith("_"):
            continue
        data = yaml.safe_load(path.read_text(encoding="utf-8"))

        condition = db.query(Condition).filter_by(slug=data["slug"]).one_or_none()
        if condition is None:
            condition = Condition(slug=data["slug"])
            db.add(condition)

        condition.name = data["name"]
        condition.icd10 = data.get("icd10")
        condition.body_system = data["body_system"]
        condition.status = data.get("status", "draft")
        reviewed = data.get("last_reviewed_on")
        condition.last_reviewed_on = date.fromisoformat(str(reviewed)) if reviewed else None
        db.flush()

        db.query(ConditionSymptom).filter_by(condition_id=condition.id).delete()
        db.query(ContentBlock).filter_by(condition_id=condition.id).delete()

        for entry in data.get("symptoms") or []:
            row = symptom(db, entry["term"])
            db.add(
                ConditionSymptom(
                    condition_id=condition.id,
                    symptom_id=row.id,
                    weight=float(entry.get("weight", 0.5)),
                    source_id=entry["source"],
                )
            )

        for entry in data.get("red_flags") or []:
            row = symptom(db, entry["term"], red_flag_capable=True)
            db.add(
                RedFlag(
                    symptom_id=row.id,
                    age_band=entry.get("age_band", "any"),
                    min_duration_days=int(entry.get("min_duration_days", 0)),
                    tier=entry.get("tier", "emergency"),
                    protocol_ref=entry["protocol_ref"],
                    source_id=entry["source"],
                )
            )

        for entry in data.get("content") or []:
            db.add(
                ContentBlock(
                    condition_id=condition.id,
                    kind=entry["kind"],
                    body_md=entry["body"],
                    source_id=entry["source"],
                    review_status=entry.get("status", "draft"),
                )
            )
        count += 1
    return count


def main() -> None:
    init_db()
    with SessionLocal() as db:
        sources = load_sources(db)
        conditions = load_conditions(db)
        db.commit()
    print(f"seeded {sources} sources, {conditions} conditions")


if __name__ == "__main__":
    main()
