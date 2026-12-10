import Mathlib.Tactic

/-! Claim H3.31: standalone UNBUILT proof draft, not part of generated project.
No formalized status or successful kernel check is claimed. -/
namespace Brocard.CenteredGapDraft

theorem centered_gap_bound
    (u q R K a : ℚ) (hu : 0 < u) (hq : 0 < q) (hR : 0 < R)
    (ha : 0 < a) (hidentity : u ^ 2 - q ^ 2 = R)
    (hbound : a ^ 2 * R ≤ K * u) :
    0 < u - q ∧ (u - q) * a ^ 2 < K := by
  have hgap : 0 < u - q := by
    by_contra! h
    have hprod : 0 ≤ (q - u) * (q + u) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith
  have hstrict : (u - q) * u < R := by
    have hprod := mul_pos hgap hq
    nlinarith [hidentity]
  have ha2 : 0 < a ^ 2 := by positivity
  have hscaled := mul_lt_mul_of_pos_right hstrict ha2
  have hcancel : ((u - q) * a ^ 2) * u < K * u := by
    calc
      ((u - q) * a ^ 2) * u = ((u - q) * u) * a ^ 2 := by ring
      _ < R * a ^ 2 := hscaled
      _ = a ^ 2 * R := by ring
      _ ≤ K * u := hbound
  refine ⟨hgap, ?_⟩
  by_contra! h
  have hprod : 0 ≤ ((u - q) * a ^ 2 - K) * u :=
    mul_nonneg (by linarith) (le_of_lt hu)
  nlinarith
end Brocard.CenteredGapDraft
