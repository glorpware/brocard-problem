"""Check the PRO-01 comparison against small exact records and damaged streams."""

# --- Imports --- #
import hashlib
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

import pytest

# --- Configuration --- #
CHECKER = (
    Path(__file__).resolve().parents[1] / "scripts/modular/pro_quadratic_stream.py"
)
STREAM = run_path(str(CHECKER))
ROWS = "[1,[],[]]\n[2,[],[[[2],[]]]]\n"
COLUMNS = "T 1 []\nT 2 []\nV 2 [2] []\nRANGE 1 2 COUNT 2 MAX_NULLITY 1\n"
# The three nonidentity classes at 22 are 42, 442 and 4641.
THREE = "[22,[],[[[2,3,7],[]],[[2,13,17],[]],[[3,7,13,17],[]]]]\n"
PERMUTED = (
    "T 22 []\nV 22 [3,7,13,17] []\nV 22 [2,3,7] []\nV 22 [2,13,17] []\n"
    "RANGE 22 22 COUNT 1 MAX_NULLITY 2\n"
)


# --- Tests --- #


################################################################
def test_same_vectors_different_order() -> None:
    """Different bases and empty prime lists are both valid."""
    rows = STREAM["compare"](iter([THREE]), iter(PERMUTED.splitlines(True)), 22, 22)
    assert rows == [STREAM["Margin"](22, 3, 0, 0, 0, 0)]
    rows = STREAM["compare"](
        iter(ROWS.splitlines(True)), iter(COLUMNS.splitlines(True)), 1, 2
    )
    assert [row.words for row in rows] == [0, 1]


################################################################
@pytest.mark.parametrize(
    ("table", "columns"),
    [
        ("", COLUMNS),
        (ROWS * 2, COLUMNS),
        (ROWS, COLUMNS + "V 2 [2] []\n"),
        (ROWS, COLUMNS.partition("RANGE")[0]),
        (ROWS, COLUMNS.replace("T 2 []", "T 2 [2]")),
        (ROWS, COLUMNS.replace("V 2 [2]", "V 2 [3]")),
        (ROWS.replace("2,[],", "true,[],"), COLUMNS),
        (ROWS.replace("[2]", "[]"), COLUMNS),
        (ROWS.replace("[2]", "[2,2]"), COLUMNS),
        (ROWS.replace("[2]", "[true]"), COLUMNS),
        (ROWS.replace("[2]", "[3]"), COLUMNS),
        (ROWS.replace("[2]", "2"), COLUMNS),
        (ROWS.replace("[2],[]", "[2],[2]"), COLUMNS),
        (ROWS.replace("[2],[]", "[2]"), COLUMNS),
        (ROWS.replace("[[2],[]]", "[[2],[]],[[2],[]]"), COLUMNS),
        (ROWS.replace("[1,[],[]]", "[1,[]]"), COLUMNS),
        (ROWS.replace("[1,[],[]]", "[1,[],1]"), COLUMNS),
    ],
)
def test_incomplete_or_corrupt_streams(table: str, columns: str) -> None:
    """Require coverage, types, one-to-one pairing and a valid range trailer."""
    with pytest.raises(ValueError, match=r".+"):
        STREAM["compare"](
            iter(table.splitlines(True)), iter(columns.splitlines(True)), 1, 2
        )


################################################################
def test_different_rejecting_sets() -> None:
    """An eligible singleton at n=17 rejects the only nonidentity word."""
    table = "[17,[7],[[[2,13],[7]]]]\n"
    lines = "T 17 [7]\nV 17 [2,13] [7]\nRANGE 17 17 COUNT 1 MAX_NULLITY 1\n"
    result = STREAM["compare"](iter([table]), iter(lines.splitlines(True)), 17, 17)
    assert result[0] == STREAM["Margin"](17, 1, 1, 1, 7, 1)
    wrong = lines.replace("[2,13] [7]", "[2,13] []")
    with pytest.raises(ValueError, match="disagreeing vector"):
        STREAM["compare"](iter([table]), iter(wrong.splitlines(True)), 17, 17)


################################################################
def test_duplicated_word_or_lost_control() -> None:
    """Identical damage in both input files still violates structural checks."""
    with pytest.raises(ValueError, match="repeated word"):
        STREAM["compare"](
            iter([THREE.replace("[2,13,17]", "[2,3,7]")]),
            iter(PERMUTED.replace("[2,13,17]", "[2,3,7]").splitlines(True)),
            22,
            22,
        )
    with pytest.raises(ValueError, match="lost a known solution"):
        STREAM["compare"](
            iter(["[4,[],[[[2],[]]]]\n"]), iter(["T 4 []\n", "V 4 [2] []\n"]), 4, 4
        )


################################################################
def test_hash_and_interval_report(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Use a synthetic equality at 737 to exercise the CLI and checksum guard."""
    table = "[737,[7,17,23,31,41,47,71,73,79],[[[3],[79]]]]\n"
    columns = (
        "T 737 [7,17,23,31,41,47,71,73,79]\nV 737 [3] [79]\n"
        "RANGE 737 737 COUNT 1 MAX_NULLITY 1\n"
    )
    left = tmp_path / "rows737.jsonl"
    right = tmp_path / "columns737.txt"
    left.write_text(table)
    right.write_text(columns)
    hashes = [hashlib.sha256(s.encode()).hexdigest() for s in (table, columns)]
    module = STREAM["main"].__globals__
    with (
        patch.dict(module, {"STREAMS": [(737, 737, *hashes)]}),
        patch("sys.argv", [str(CHECKER), str(tmp_path)]),
    ):
        STREAM["main"]()
        result = capsys.readouterr().out
        assert "below one ninth [] equal [737]" in result
        assert "all words 1" in result
        right.write_text(columns + "unexpected\n")
        with pytest.raises(ValueError, match="SHA-256 mismatch"):
            STREAM["main"]()
