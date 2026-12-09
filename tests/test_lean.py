"""Tests for reading Lean's axiom report."""

# --- Imports --- #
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
def test_judge_axioms_accepts_only_the_standard_three() -> None:
    """sorry and new axioms are named in the reason."""
    assert judge_axioms(("propext", "Classical.choice", "Quot.sound")) is None
    assert judge_axioms(()) is None
    assert judge_axioms(("propext", "sorryAx")) == "depends on sorry"
    assert "myAxiom" in str(judge_axioms(("myAxiom",)))
