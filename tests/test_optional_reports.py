"""Offline checks for optional reports and the public paper index."""

# --- Imports --- #

import hashlib
import json
import re
import runpy
import tomllib
from pathlib import Path

import pytest

# --- Configuration --- #

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "scripts/rebuild_reports.py"
PAPERS = ROOT / "docs/reference/papers"

# --- Tests --- #


################################################################
def test_digests_have_sources() -> None:
    """Each paper should have one working local link and an external citation."""
    text = (PAPERS / "README.md").read_text()
    rows = [line for line in text.splitlines() if line.startswith("| [L")]
    folders = sorted(PAPERS.glob("L*/digest.md"))
    assert len(rows) == len(folders) > 0
    for row, digest in zip(rows, folders, strict=True):
        folder = digest.parent
        credit = tomllib.loads((folder / "credit.toml").read_text())
        assert f"[{credit['key']}]({folder.name}/credit.toml)" in row
        assert f"]({folder.name}/digest.md)" in row
        assert re.search(r"\]\(https?://[^)\s]+\)", row)
        assert "owner's download" not in row


################################################################
def test_optional_reports() -> None:
    """The manifest covers exactly the ignored, reproducible files."""
    module = runpy.run_path(str(REPORTS))
    records = module["MANIFEST"]
    assert set(records) == set(module["NAMES"])
    patterns = (ROOT / ".gitignore").read_text().splitlines()
    for name, data in records.items():
        assert "/" + data["path"] in patterns
        assert re.fullmatch("[0-9a-f]{64}", data["sha256"])
        assert "rows" not in data.get("header", {})
        with pytest.raises(ValueError, match=r"mismatch|coverage"):
            module["verified_report"](name, json.dumps({"rows": []}).encode())


################################################################
def test_replay_missing_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Write a verified report in a clean tree and accept a second replay."""
    namespace = runpy.run_path(str(REPORTS))["rebuild"].__globals__
    record = namespace["MANIFEST"]["profiles"]
    target = tmp_path / record["path"]
    target.parent.mkdir(parents=True)
    monkeypatch.setitem(namespace, "ROOT", tmp_path)
    monkeypatch.setitem(namespace, "generate", lambda _: b"result")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        namespace["rebuild"]("profiles")
    assert not target.exists()
    monkeypatch.setitem(record, "sha256", hashlib.sha256(b"result").hexdigest())
    namespace["rebuild"]("profiles")
    assert target.read_bytes() == b"result"
    namespace["rebuild"]("profiles")
    assert target.read_bytes() == b"result"


################################################################
def test_preserve_different_output(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An existing file with local changes must survive a replay."""
    namespace = runpy.run_path(str(REPORTS))["rebuild"].__globals__
    target = tmp_path / namespace["MANIFEST"]["profiles"]["path"]
    target.parent.mkdir(parents=True)
    target.write_bytes(b"local work")
    monkeypatch.setitem(namespace, "ROOT", tmp_path)
    monkeypatch.setitem(namespace, "generate", lambda _: b"result")
    monkeypatch.setitem(namespace, "verified_report", lambda _, data: data)
    with pytest.raises(FileExistsError, match="left untouched"):
        namespace["rebuild"]("profiles")
    assert target.read_bytes() == b"local work"
