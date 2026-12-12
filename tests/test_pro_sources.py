"""Verify report coverage and protect the offline replay extractor."""

# --- Imports --- #
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

import pytest

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/review/pro_sources.py"
SOURCES = run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_actual_extraction(tmp_path: Path) -> None:
    """Check every program and all PRO-02 to 10 embedded output digests."""
    target = tmp_path / "programs"
    result = subprocess.run(
        [sys.executable, "-I", "-O", str(SCRIPT), "--extract", str(target)],
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "verified sources 72 Python runs 71" in result.stdout
    assert len(list(target.rglob("*.py"))) == 70
    assert len(list(target.rglob("*.cpp"))) == 2
    assert not list(target.rglob("*.lean"))
    assert not list(target.rglob("*.sh"))
    reports = json.loads(SOURCES["LEDGER"].read_bytes())["reports"]
    for report in reports[1:]:
        text = (ROOT / "docs/research" / report["report"]).read_text()
        # Each of these Python programs has its own stdout block after it.
        programs = text.split("```python\n")[1:]
        for item, body in zip(report["programs"], programs, strict=True):
            code = (target / item["path"]).read_text()
            assert code == body.split("\n```", 1)[0] + "\n"
            output = body.split("```text\n", 1)[1].split("\n```", 1)[0] + "\n"
            if item["path"] == "matrix_experiments.py":
                output = output.replace(
                    "Python 3.12.16 SymPy", "Python 3.14.6 SymPy", 1
                )
            assert (
                hashlib.sha256(output.encode()).hexdigest() == item["runs"][0]["sha256"]
            )


################################################################
def test_refuse_existing_output(tmp_path: Path) -> None:
    """Leave an existing directory and even a same-named source intact."""
    keep = tmp_path / "pro01_table.py"
    keep.write_text("owner's text")
    with pytest.raises(FileExistsError):
        SOURCES["extract"](SOURCES["load_replay"](), tmp_path)
    assert list(tmp_path.iterdir()) == [keep]
    assert keep.read_text() == "owner's text"


################################################################
def test_ledger_hash_before_paths(tmp_path: Path) -> None:
    """An edited path cannot authorize a different extraction destination."""
    ledger = tmp_path / "broken.json"
    raw = SOURCES["LEDGER"].read_bytes()
    ledger.write_bytes(raw.replace(b"pro01_table.py", b"../elsewhere.py"))
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        SOURCES["load_replay"](ledger=ledger)


################################################################
@pytest.mark.parametrize("damage", ["extra", "modified"])
def test_damage_to_final_source(tmp_path: Path, damage: str) -> None:
    """An extra program or one wrong byte invalidates the batch before extraction."""
    folder = tmp_path / "docs/research"
    folder.mkdir(parents=True)
    for path in (ROOT / "docs/research").glob("2026-12-12-pro-[01][0-9]-*.md"):
        text = path.read_text()
        if path.name.endswith("-independent.md"):
            if damage == "extra":
                text += "\n```python\nprint(42)\n```\n"
            else:
                start, code = text.rsplit("```python\n", 1)
                text = start + "```python\n# change\n" + code
        (folder / path.name).write_text(text)
    with pytest.raises(ValueError, match=r"expected 6|SHA-256 mismatch"):
        SOURCES["load_replay"](root=tmp_path)


################################################################
def test_log_change_and_cli(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """The log check is exact, and displaying commands does not execute them."""
    check = SOURCES["main"]
    with patch("sys.argv", [str(SCRIPT), "--commands"]):
        check()
    commands = capsys.readouterr().out.splitlines()
    assert len(commands) == 71
    assert all(c.startswith("python3 -I -B ") for c in commands)
    assert any("pro07_screen_mitm.py --last 300 > " in c for c in commands)
    assert not list(tmp_path.iterdir())
    test_data = b"sample\n"
    log = tmp_path / "example.txt"
    log.write_bytes(test_data)
    sample = SOURCES["Replay"](
        {}, {log.name: hashlib.sha256(test_data).hexdigest()}, ()
    )
    with (
        patch.dict(check.__globals__, {"load_replay": lambda: sample}),
        patch("sys.argv", [str(SCRIPT), "--outputs", str(tmp_path)]),
    ):
        check()
        assert "verified output hashes 1" in capsys.readouterr().out
        log.write_bytes(test_data.rstrip())
        with pytest.raises(ValueError, match="SHA-256 mismatch"):
            check()
