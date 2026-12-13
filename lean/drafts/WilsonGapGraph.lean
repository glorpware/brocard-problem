import Mathlib

/-!
Standalone supporting draft for WF5, 2026-12-13.
Not compiled: pinned Lean/Mathlib toolchain unavailable.
Only elementary additive relations are represented here; the graph
classification and analytic gap bounds remain written arguments.
-/

namespace Brocard.WilsonGapGraphDraft

variable {R : Type*} [AddCommGroup R]

/-- Each unanchored edge reverses the sign of its endpoint value. -/
theorem edge_neg (a b : R) (h : a + b = 0) : b = -a := by
  calc
    b = -a + (a + b) := by abel
    _ = -a := by rw [h, add_zero]

/-- Two consecutive edges restore the original value. -/
theorem two_edges (a b c : R) (hab : a + b = 0)
    (hbc : b + c = 0) : c = a := by
  rw [edge_neg b c hbc, edge_neg a b hab, neg_neg]

/-- An anchored vertex kills the value across each incident edge. -/
theorem anchor_propagates (a b : R) (ha : a = 0)
    (hab : a + b = 0) : b = 0 := by
  simpa [ha] using hab

/-- An odd return to a vertex forces its value to be killed by two. -/
theorem odd_return (a : R) (ha : a = -a) : a + a = 0 := by
  calc
    a + a = -a + a := congrArg (fun x : R => x + a) ha
    _ = 0 := neg_add_cancel a

/-- A triangle is an explicit odd-cycle constraint. -/
theorem triangle_two_torsion (a b c : R) (hab : a + b = 0)
    (hbc : b + c = 0) (hca : c + a = 0) : a + a = 0 := by
  have hc := two_edges a b c hab hbc
  simpa [hc] using hca

#print axioms edge_neg
#print axioms two_edges
#print axioms anchor_propagates
#print axioms odd_return
#print axioms triangle_two_torsion

end Brocard.WilsonGapGraphDraft
