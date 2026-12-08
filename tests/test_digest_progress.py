"""Tests for scripts/digest_progress.py."""

# --- Imports --- #
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "digest_progress.py"


################################################################
def run(papers: Path) -> subprocess.CompletedProcess[str]:
    """Run the progress report on a papers folder."""
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPT), str(papers)],
        capture_output=True,
        text=True,
        check=False,
    )


################################################################
def test_progress_is_summed_and_bad_folders_fail(tmp_path: Path) -> None:
    """Pages are summed over folders; a bad progress line is reported."""
    good = tmp_path / "L001-a-2000"
    good.mkdir()
    (good / "digest.md").write_text("L001 | pp 1-8, 12-13 of 20 | partial\n# T\n")
    (good / "credit.toml").write_text('status = "in progress"\n')
    result = run(tmp_path)
    assert result.returncode == 0, result.stdout
    assert "10/20" in result.stdout
    assert "1 papers, 0 done; 10/20 pages" in result.stdout
    bad = tmp_path / "L002-b-2001"
    bad.mkdir()
    (bad / "digest.md").write_text("# no progress line\n")
    result = run(tmp_path)
    assert result.returncode == 1
    assert "bad progress line" in result.stdout
