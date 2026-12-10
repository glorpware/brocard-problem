"""Tests for reading Lean's axiom report."""

# --- Imports --- #
import pytest

from brocard_tools.lean import judge_axioms, parse_axiom_report

# --- Tests --- #

REPORT = """\
info: Brocard/X.lean:3:0: 'Brocard.x' depends on axioms: [propext, Quot.sound]
'Brocard.y' does not depend on any axioms
Audit.lean:9:0: 'Brocard.z' depends on axioms: [propext, sorryAx]
'Brocard.w' depends on axioms: [propext, myAxiom]
warning: unrelated line
"""


################################################################
def test_parse_axiom_report_reads_both_forms() -> None:
    """Both Lean report forms are read, with or without a prefix."""
    report = parse_axiom_report(REPORT)
    assert report["Brocard.x"] == ("propext", "Quot.sound")
    assert report["Brocard.y"] == ()
    assert set(report) == {"Brocard.x", "Brocard.y", "Brocard.z", "Brocard.w"}


################################################################
def test_parse_wrapped_axioms_without_accepting_an_incomplete_report() -> None:
    """Lean line wrapping preserves every dependency, including a late sorryAx."""
    output = """\
'Brocard.incomplete' depends on axioms: [propext,
'Brocard.complete' depends on axioms: [propext,
 Classical.choice,
 sorryAx]
"""
    report = parse_axiom_report(output)
    assert report == {"Brocard.complete": ("propext", "Classical.choice", "sorryAx")}
    assert judge_axioms(report["Brocard.complete"]) == "depends on sorry"


################################################################


def test_parse_axiom_report_reads_wrapped_output() -> None:
    """The actual long J8.2 report and a wrapped opening bracket are preserved."""
    output = (
        "'Brocard.GcdGapFrontier.eventually_factorial_power_gap_of_abc' "
        "depends on axioms: [propext,\n"
        " Classical.choice,\n"
        " Quot.sound]\n"
        "Audit.lean:4:0: 'Brocard.next' depends on axioms:\n"
        " [propext,\n"
        " Quot.sound]\n"
        "'Brocard.none' does not depend on any axioms\n"
    )
    assert parse_axiom_report(output) == {
        "Brocard.GcdGapFrontier.eventually_factorial_power_gap_of_abc": (
            "propext",
            "Classical.choice",
            "Quot.sound",
        ),
        "Brocard.next": ("propext", "Quot.sound"),
        "Brocard.none": (),
    }


################################################################
@pytest.mark.parametrize(
    ("axiom", "reason"),
    [
        ("sorryAx", "depends on sorry"),
        ("Custom.axiom", "depends on non-standard axioms: Custom.axiom"),
    ],
)
def test_wrapped_forbidden_axioms_remain_rejected(axiom: str, reason: str) -> None:
    """Wrapping cannot turn a forbidden axiom into an accepted audit result."""
    output = f"'Brocard.bad' depends on axioms: [propext,\n {axiom},\n Quot.sound]"
    axioms = parse_axiom_report(output)["Brocard.bad"]
    assert axioms == ("propext", axiom, "Quot.sound")
    assert judge_axioms(axioms) == reason


################################################################
def test_unterminated_report_does_not_consume_next_report() -> None:
    """An unfinished list stays missing while the following valid report survives."""
    output = """\
'Brocard.broken' depends on axioms: [propext,
'Brocard.valid' depends on axioms: [propext, Quot.sound]
'Brocard.none' does not depend on any axioms
"""
    assert parse_axiom_report(output) == {
        "Brocard.valid": ("propext", "Quot.sound"),
        "Brocard.none": (),
    }


################################################################
def test_truncated_report_is_not_accepted() -> None:
    """A missing closing bracket cannot produce a clean declaration entry."""
    assert parse_axiom_report("'Brocard.broken' depends on axioms: [propext,\n") == {}


################################################################
def test_report_order_preserves_later_forbidden_axioms() -> None:
    """Scanning the two report forms retains their original output order."""
    output = """\
'Brocard.repeated' does not depend on any axioms
'Brocard.repeated' depends on axioms: [propext,
 sorryAx]
"""
    axioms = parse_axiom_report(output)["Brocard.repeated"]
    assert judge_axioms(axioms) == "depends on sorry"


################################################################
def test_judge_axioms_accepts_only_the_standard_three() -> None:
    """sorry and new axioms are named in the reason."""
    assert judge_axioms(("propext", "Classical.choice", "Quot.sound")) is None
    assert judge_axioms(()) is None
    assert judge_axioms(("propext", "sorryAx")) == "depends on sorry"
    assert "myAxiom" in str(judge_axioms(("myAxiom",)))
