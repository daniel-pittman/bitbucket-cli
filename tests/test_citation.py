"""CITATION.cff must describe the release it ships with.

Releases bump the VERSION file by hand, and GitHub's "Cite this repository"
box reads the version from CITATION.cff, so the two must move together.
(Zenodo takes a record's version from the release tag, not from this file.)
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _cff_field(name: str) -> str:
    text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    # One match only: a duplicated top-level key is invalid YAML for strict
    # parsers, and a lenient one takes the LAST value, not the first.
    matches = re.findall(rf"^{name}:[ \t]*(.+?)[ \t]*$", text, re.MULTILINE)
    assert len(matches) == 1, f"CITATION.cff needs exactly one top-level `{name}:`"
    return matches[0].strip("\"'")


def test_citation_version_matches_version_file() -> None:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert _cff_field("version") == version


def test_citation_license_matches_pyproject() -> None:
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^license\s*=\s*"([^"]+)"', pyproject, re.MULTILINE)
    assert match, "pyproject.toml has no SPDX `license = \"...\"` string"
    assert _cff_field("license") == match.group(1)
