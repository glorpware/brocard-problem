import drafts.MiddleForward
import drafts.MiddleReverse

/-!
Claim B8.112, factorial application. If n! = 4 U V and 0 < U < V,
then n is a Brown index exactly when the continued fraction of
√(U/V) has a hit on three successive denominators at the cutoff.

Uncompiled draft. This uses Brocard.IsSolution and the denominators of
GenContFract.of. It neither decides the conjecture nor assumes that
U and V are coprime or that U V is nonsquare.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

private theorem split_ratio {U V : ℕ} (hu : 0 < U) (huv : U < V) :
    let R := Real.sqrt ((U : ℝ) / V)
    1 < V ∧ 0 < R ∧ R < 1 ∧ R ^ 2 * V = (U : ℝ) := by
  intro R
  have hv : 1 < V := by omega
  have hv' : (0 : ℝ) < V := by exact_mod_cast hu.trans huv
  have hp : (0 : ℝ) < (U : ℝ) / V := div_pos (by exact_mod_cast hu) hv'
  have hR : 0 < R := Real.sqrt_pos.mpr hp
  have hR₂ : R ^ 2 * V = (U : ℝ) := by
    dsimp [R]
    rw [Real.sq_sqrt hp.le, div_mul_cancel₀ _ hv'.ne']
  have hlt : R < 1 := by
    by_contra! h
    have hb := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ zero_le_one h 2) hv'.le
    linarith only [hb, hR₂, show (U : ℝ) < V by exact_mod_cast huv]
  exact ⟨hv, hR, hlt, hR₂⟩

/-- Test for a solution at any positive factor split in increasing order. -/
theorem solution_iff_middle_hit {n U V : ℕ} (hn : 4 ≤ n) (hu : 0 < U)
    (huv : U < V) (hsplit : n.factorial = 4 * (U * V)) :
    (∃ m : ℕ, Brocard.IsSolution n m) ↔ HasMiddleHit (Real.sqrt ((U : ℝ) / V)) V := by
  obtain ⟨hv, hR, hlt, hR₂⟩ := split_ratio hu huv
  constructor
  · rintro ⟨m, hm⟩
    obtain ⟨h, he, _⟩ := (Brocard.solution_iff_consecutive (by omega : 2 ≤ n)).mp hm
    have hN : U * V = h * (h + 1) := by omega
    have hh : 0 < h := by
      have hprod : 0 < U * V := Nat.mul_pos hu (hu.trans huv)
      rw [hN] at hprod
      exact Nat.pos_of_mul_pos_right hprod
    exact hit_of_neighbors hv hh hN hR hR₂
  · intro hit
    obtain ⟨m, hm⟩ := square_of_hit hv hR hlt hR₂ hit
    have hf : (n.factorial : ℤ) = 4 * ((U : ℤ) * V) := by exact_mod_cast hsplit
    have he : (n.factorial : ℤ) + 1 = (m.natAbs : ℤ) ^ 2 := by
      rw [hf, Int.natCast_natAbs, sq_abs]
      exact hm
    refine ⟨m.natAbs, ?_⟩
    unfold Brocard.IsSolution
    exact_mod_cast he

/-- Equivalently, there is a unique hit among all actual positions.
The same criterion also handles terminating continued fractions. -/
theorem solution_iff_unique_hit {n U V : ℕ} (hn : 4 ≤ n) (hu : 0 < U)
    (huv : U < V) (hsplit : n.factorial = 4 * (U * V)) :
    (∃ m : ℕ, Brocard.IsSolution n m) ↔
      ∃! i : ℕ, LiveHit (Real.sqrt ((U : ℝ) / V)) V i := by
  obtain ⟨hv, hR, hlt, hR₂⟩ := split_ratio hu huv
  exact (solution_iff_middle_hit hn hu huv hsplit).trans (unique_position hv hR hlt hR₂)

end Brocard.Draft.Middle
