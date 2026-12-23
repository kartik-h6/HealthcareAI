#!/usr/bin/env python3
"""One-time import of the earlier project's clinical content into content/.

    python scripts/import_v0_content.py --dataset /path/to/v0/dataset

What this does and does not do
------------------------------
It converts the sixteen CSVs of the earlier project into the content model of this
repository. It does NOT invent citations. That project recorded no source for any
statement it made, so every imported claim points at a single placeholder entry in
content/sources.yml which the validator refuses to accept for a published condition.

Everything it writes is status: draft. Nothing here is publishable until a person
opens a reference, reads it, and enters it against the claim.

Symptom weights are the observed frequency of each symptom within that condition in
the earlier project's generated training set — a property of the generator, not of
medicine. They are recorded so the retrieval engine has something to rank on, and
they carry the same placeholder source as everything else.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd
import yaml

PLACEHOLDER_SOURCE = "src-v0-unsourced"
MIN_SYMPTOM_WEIGHT = 0.30
MAX_SYMPTOMS = 12

# v0 CSV column -> content block kind
BLOCK_MAP = {
    "diet": ("diet", ["Recommended", "Avoid"]),
    "exercise": ("activity", ["Exercise", "Duration"]),
    "medicine": ("medicine", ["Medicine", "Type"]),
    "doctor_specialist": ("specialist", ["Specialist"]),
    "disease_lab_tests": ("tests", ["LabTests"]),
    "disease_severity": ("severity", ["Severity"]),
}

# Deliberately not imported, with reasons:
#   disease_causes, disease_complications, disease_diagnosis, disease_risk_factors,
#   disease_treatment, health_tips   -> clinician-facing reference, no matching
#                                       patient-navigation kind, and unsourced
#   symptom_description              -> a glossary, not condition content
#   symptom_precaution               -> duplicates disease_prevention
#   emergency_level                  -> belongs in the triage rule table, which needs
#                                       a real protocol_ref; see docs/06-content-import.md

LABELS = {
    "Recommended": "Recommended",
    "Avoid": "Avoid",
    "Exercise": "Activity",
    "Duration": "Suggested duration",
    "Medicine": "Medicine",
    "Type": "Type",
    "Specialist": "Specialist to consult",
    "LabTests": "Investigations usually ordered",
    "Severity": "Typical severity",
}


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"[()/,]", " ", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return re.sub(r"-+", "-", s).strip("-")


def clean(value) -> str:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    text = str(value).strip()
    return "" if text.lower() in ("nan", "none", "") else text


def join_labeled(row, columns) -> str:
    parts = []
    for col in columns:
        val = clean(row.get(col))
        if val:
            parts.append(f"{LABELS.get(col, col)}: {val}")
    return ". ".join(parts) + "." if parts else ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True, help="path to the earlier project's dataset/ directory")
    ap.add_argument("--out", default="content", help="content directory to write into")
    args = ap.parse_args()

    src = Path(args.dataset)
    out = Path(args.out)
    if not (src / "diet.csv").exists():
        print(f"no diet.csv under {src}", file=sys.stderr)
        return 1

    # Canonical condition list, from the content CSVs.
    diet = pd.read_csv(src / "diet.csv")
    names = [clean(n) for n in diet["Disease"]]
    names = [n for n in names if n]
    print(f"conditions in v0 content: {len(names)}")

    # v0 training data uses a slightly different label for one condition.
    alias = {"Gastroesophageal Reflux Disease (GERD)": "GERD"}

    tables = {}
    for fname in ["diet", "exercise", "medicine", "doctor_specialist", "disease_lab_tests",
                  "disease_severity", "disease_prevention"]:
        path = src / f"{fname}.csv"
        if not path.exists():
            print(f"  missing {path.name}, skipping", file=sys.stderr)
            continue
        df = pd.read_csv(path)
        df["Disease"] = df["Disease"].map(lambda x: alias.get(clean(x), clean(x)))
        tables[fname] = df.set_index("Disease")

    # Symptom weights from the generated training set.
    weights: dict[str, list[tuple[str, float]]] = {}
    train_path = src / "Training.csv"
    if train_path.exists():
        train = pd.read_csv(train_path)
        label = train.columns[-1]
        train["_d"] = train[label].map(lambda x: alias.get(clean(x), clean(x)))
        for disease, group in train.groupby("_d"):
            prevalence = group.drop(columns=[label, "_d"]).mean()
            picked = prevalence[prevalence >= MIN_SYMPTOM_WEIGHT].sort_values(ascending=False)
            weights[disease] = [
                (term.replace("_", " "), round(float(value), 2))
                for term, value in picked.head(MAX_SYMPTOMS).items()
            ]
        print(f"symptom profiles derived: {len(weights)}")

    cond_dir = out / "conditions"
    cond_dir.mkdir(parents=True, exist_ok=True)

    written = 0
    for name in names:
        slug = slugify(name)
        symptoms = weights.get(name, [])

        content = []
        for fname, (kind, columns) in BLOCK_MAP.items():
            table = tables.get(fname)
            if table is None or name not in table.index:
                continue
            row = table.loc[name]
            if isinstance(row, pd.DataFrame):  # duplicate rows
                row = row.iloc[0]
            body = join_labeled(row, columns)
            if len(body) < 12:
                continue
            content.append({"kind": kind, "body": body,
                            "source": PLACEHOLDER_SOURCE, "status": "draft"})

        prev = tables.get("disease_prevention")
        if prev is not None and name in prev.index:
            row = prev.loc[name]
            if isinstance(row, pd.DataFrame):
                row = row.iloc[0]
            items = [clean(row.get(f"Prevention{i}")) for i in (1, 2, 3)]
            items = [i for i in items if i]
            if items:
                content.append({"kind": "prevention", "body": "; ".join(items) + ".",
                                "source": PLACEHOLDER_SOURCE, "status": "draft"})

        doc = {
            "slug": slug,
            "name": name,
            "icd10": None,
            "body_system": "unclassified",
            "status": "draft",
            "last_reviewed_on": None,
            "symptoms": [
                {"term": term, "weight": w, "source": PLACEHOLDER_SOURCE}
                for term, w in symptoms
            ],
            "red_flags": [],
            "content": content,
        }

        header = (
            "# Imported from the earlier project's dataset. No source was recorded there,\n"
            "# so every claim below points at a placeholder. Do not publish until each\n"
            "# statement is checked against a real reference in content/sources.yml.\n"
            "# Symptom weights are prevalence in that project's generated training set.\n"
        )
        (cond_dir / f"{slug}.yml").write_text(
            header + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=100),
            encoding="utf-8",
        )
        written += 1

    sources = {
        "sources": [
            {
                "id": PLACEHOLDER_SOURCE,
                "title": "Unverified — imported from the earlier project's dataset",
                "publisher": "No source recorded",
                "edition": None,
                "year": 2026,
                "url": None,
                "accessed_on": None,
                "superseded": False,
                "placeholder": True,
            }
        ]
    }
    (out / "sources.yml").write_text(
        "# Source registry. Every claim in content/conditions/*.yml points at one of these.\n"
        "#\n"
        "# The single entry below is a placeholder: the earlier project recorded no\n"
        "# references, so nothing imported from it can be published. Add real references\n"
        "# here (ICMR STG, WHO, national programme guidance, BNF / IP) and repoint claims\n"
        "# at them one at a time. The validator blocks a published claim on a placeholder.\n"
        "\n" + yaml.safe_dump(sources, sort_keys=False, allow_unicode=True, width=100),
        encoding="utf-8",
    )

    print(f"wrote {written} condition files to {cond_dir}")
    print(f"wrote {out / 'sources.yml'} with 1 placeholder source")
    return 0


if __name__ == "__main__":
    sys.exit(main())
