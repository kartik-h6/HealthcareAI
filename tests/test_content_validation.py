"""The citation gate must actually fail when a claim is unsourced."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_validator() -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "scripts/validate_content.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )


def test_shipped_content_passes():
    result = run_validator()
    assert result.returncode == 0, result.stdout + result.stderr


def test_published_claim_on_placeholder_source_fails(tmp_path):
    """Copy the content tree, publish a condition on a placeholder, expect failure."""
    import shutil

    work = tmp_path / "repo"
    work.mkdir()
    shutil.copytree(ROOT / "content", work / "content")
    shutil.copytree(ROOT / "scripts", work / "scripts")

    (work / "content" / "sources.yml").write_text(
        "sources:\n"
        "  - id: src-todo\n"
        "    title: TODO\n"
        "    publisher: TODO\n"
        "    year: 2026\n"
        "    placeholder: true\n",
        encoding="utf-8",
    )
    (work / "content" / "conditions" / "bad.yml").write_text(
        "slug: bad\n"
        "name: Bad condition\n"
        "body_system: test\n"
        "status: published\n"
        "last_reviewed_on: 2026-12-01\n"
        "symptoms:\n"
        "  - {term: a symptom, weight: 0.5, source: src-todo}\n"
        "content:\n"
        "  - {kind: diet, body: A statement long enough to pass, source: src-todo, status: published}\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [sys.executable, "scripts/validate_content.py"],
        cwd=work,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1, result.stdout
    assert "placeholder source" in result.stdout


def test_dose_like_text_is_rejected(tmp_path):
    import shutil

    work = tmp_path / "repo"
    work.mkdir()
    shutil.copytree(ROOT / "content", work / "content")
    shutil.copytree(ROOT / "scripts", work / "scripts")

    (work / "content" / "sources.yml").write_text(
        "sources:\n"
        "  - id: src-real\n"
        "    title: Real\n"
        "    publisher: Real\n"
        "    year: 2026\n",
        encoding="utf-8",
    )
    (work / "content" / "conditions" / "dosed.yml").write_text(
        "slug: dosed\n"
        "name: Dosed condition\n"
        "body_system: test\n"
        "status: published\n"
        "last_reviewed_on: 2026-12-01\n"
        "symptoms:\n"
        "  - {term: a symptom, weight: 0.5, source: src-real}\n"
        "content:\n"
        "  - {kind: diet, body: Take 500 mg twice daily with food, source: src-real, status: published}\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [sys.executable, "scripts/validate_content.py"],
        cwd=work,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1, result.stdout
    assert "dose-like text" in result.stdout
