import Brocard.Probability.SignMoments

/-!
# UNBUILT auxiliary: negative fourth cumulant for a nontrivial signed sum

This standalone source uses the existing finite moment identities in
`Brocard.Probability.SignMoments`. It has not been compiled or axiom-audited
in the current research environment, where the pinned Lean 4.24.0 / Lake
executables and Mathlib build are unavailable. Keep it at draft/heuristic
status until a pinned build and audit succeed. It is not imported by the
generated `Brocard.lean` entry point.

The theorem is a finite algebraic corollary: a fair signed sum with at least
one nonzero supplied weight has strictly negative fourth cumulant. It does
not formalize the infinite random series, its analytic density, the sharp
factorial coupling error, convergence rates, or the interval-atom barrier.
-/

set_option autoImplicit false

namespace Brocard.RandomSplitDraft

/-- A nonzero first weight makes the fourth moment strictly smaller than
three times the squared second moment for the finite fair signed-sum model. -/
theorem negative_fourth_cumulant (a : ℝ) (weights : List ℝ) (ha : a ≠ 0) :
    Brocard.PrimePartition.signMean (a :: weights) (fun x => x ^ 4) 0
      - 3 * (Brocard.PrimePartition.signMean (a :: weights)
        (fun x => x ^ 2) 0) ^ 2 < 0 := by
  have htail : 0 ≤ (weights.map (fun b => b ^ 4)).sum := by
    induction weights with
    | nil => simp
    | cons b bs ih =>
      simp only [List.map_cons, List.sum_cons]
      have hb : 0 ≤ b ^ 4 := by positivity
      linarith
  have ha2 : 0 < a ^ 2 := sq_pos_of_ne_zero ha
  have ha4 : 0 < a ^ 4 := by
    simpa only [← pow_mul] using (pow_pos ha2 2)
  have hsum : 0 < ((a :: weights).map (fun b => b ^ 4)).sum := by
    simp only [List.map_cons, List.sum_cons]
    linarith
  have hsecond := Brocard.PrimePartition.sign_second (a :: weights) 0
  have hfourth := Brocard.PrimePartition.sign_fourth (a :: weights) 0
  dsimp only at hfourth
  rw [hsecond, hfourth]
  nlinarith

end Brocard.RandomSplitDraft

#print axioms Brocard.RandomSplitDraft.negative_fourth_cumulant
