"""Verify the files that search engines read."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_docs_seo_assets_exist():
    robots = (ROOT / "docs" / "source" / "robots.txt").read_text(encoding="utf-8")
    assert "Content-Signal: search=yes, ai-input=yes, ai-train=yes" in robots
    assert (ROOT / "docs" / "source" / "llms.txt").is_file()
