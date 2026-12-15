import Mathlib

/-!
Claim E3.152. A grid of m midpoints covers a nonnegative
interval up to half a step and a possible endpoint error.
Moving both ends of a symmetric interval costs at most
one step, apart from the stated errors.

Uncompiled draft. The limiting count uses the separate
one-band estimate of B8.150.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

theorem budget_midpoint (m : ℕ) (hm : 0 < m) {x h e : ℝ}
    (hx : 0 ≤ x) (he : 0 ≤ e) (hu : x ≤ (m : ℝ) * h + e) :
    ∃ j : ℕ, j < m ∧ |x - (j + (1 : ℝ) / 2) * h| ≤ h / 2 + e := by
  induction m with
  | zero => omega
  | succ m ih =>
    rw [Nat.cast_succ] at hu
    by_cases hprev : 0 < m ∧ x ≤ (m : ℝ) * h + e
    · obtain ⟨j, hj, hj'⟩ := ih hprev.1 hprev.2
      exact ⟨j, hj.trans (Nat.lt_succ_self _), hj'⟩
    · have hlo : (m : ℝ) * h ≤ x := by
        rcases m.eq_zero_or_pos with hm0 | hm'
        · simpa [hm0] using hx
        · have hlt : (m : ℝ) * h + e < x :=
            lt_of_not_ge fun hb => hprev ⟨hm', hb⟩
          linarith only [he, hlt]
      refine ⟨m, Nat.lt_succ_self _, abs_le.mpr ⟨?_, ?_⟩⟩
      · linarith only [hlo, he]
      · linarith only [hu]

theorem move_symmetric_band {A B D x y h e E : ℝ}
    (ha : D ≤ |A|) (hx : |x - y| ≤ h / 2 + e)
    (hc : |A - B| ≤ 2 * |x - y| + E) :
    D - h - 2 * e - E ≤ |B| := by
  have htri : |A| ≤ |A - B| + |B| := by
    simpa using abs_add_le (A - B) B
  linarith only [ha, hx, hc, htri]

end Brocard.Draft.CrossResidue
