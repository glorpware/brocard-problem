import Brocard.Analytic.BlockIntersections
import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim C9.1. Both signed roots from a Brown index assign the blocks of
the base modulus, with opposite choices at every prime. In all four
orientations at increasing indices the agreement divides the nonzero
difference and the square of the gcd divides the nonzero scaled difference.
-/

namespace Brocard.Analytic

variable {N i j a b m : ℕ} {u v : ℤ}

theorem factor_roots_of_solution (hi : 4 ≤ i) (h : IsSolution i m) :
    ∃ a : ℕ, m = 2 * a + 1 ∧ 0 < a ∧
      ∀ x : ℤ, FactorRoot i x ↔ x = a ∨ x = -((a : ℤ) + 1) := by
  obtain ⟨a, ha, hm⟩ := (solution_iff_consecutive (by omega)).mp h
  have hx : FactorRoot i a := FactorRoot.of_factorial hi (by exact_mod_cast ha)
  have hp : a ≠ 0 := by exact_mod_cast hx.ne_zero hi
  refine ⟨a, hm, Nat.pos_of_ne_zero hp, ?_⟩
  intro x
  constructor
  · intro hy
    have hc : x * (x + 1) = (a : ℤ) * (a + 1) :=
      Eq.trans (show x * (x + 1) = _ from hy) (Eq.symm hx)
    have hzero : (x - (a : ℤ)) * (x + (a + 1)) = 0 := by linarith only [hc]
    exact (mul_eq_zero.mp hzero).imp sub_eq_zero.mp eq_neg_of_add_eq_zero_left
  · rintro (rfl | rfl)
    · exact hx
    · exact hx.flip

theorem factorial_ratio_gt_one (hi : 0 < i) (hij : i < j) :
    1 < j.factorial / i.factorial := by
  have hm := Nat.div_mul_cancel (Nat.factorial_dvd_factorial hij.le)
  have hlt := (Nat.factorial_lt hi).mpr hij
  by_contra! hle
  have := Nat.mul_le_mul_right i.factorial hle
  omega

/-- The factor 1 in the difference between adjacent factors can be
charged to R even when both chosen representatives are negative. -/
theorem oriented_abs_bound {R : ℤ} (hR : 1 ≤ R)
    (hu : u = a ∨ u = -((a : ℤ) + 1)) (hv : v = b ∨ v = -((b : ℤ) + 1)) :
    |R * u - v| ≤ R * (a + 1) + b := by
  have ha := mul_nonneg (by omega : 0 ≤ R) (Int.natCast_nonneg a)
  have hb := Int.natCast_nonneg b
  rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;>
    rw [abs_le] <;> constructor <;> linarith

/-- A signed choice complements the entire block assignment on reversal. -/
theorem oriented_placement (hN : 4 ≤ N) (hi : N ≤ i) (hu : FactorRoot i u)
    {p : ℕ} (hp : p ∈ (N.factorial / 4).primeFactors) :
    let q : ℤ := fullBlock (N.factorial / 4) p
    (q ∣ u + 1 ↔ ¬ q ∣ u) ∧ (q ∣ -(u + 1) ↔ ¬ q ∣ u) := by
  dsimp only
  rw [dvd_neg]
  exact ⟨hu.placement hN hi hp, hu.placement hN hi hp⟩

/-- All four choices are explicitly quantified. The final bound is uniform
in the orientation, including the two mixed cases. -/
theorem four_root_choices {m₁ m₂ : ℕ} (hN : 4 ≤ N) (hi : N ≤ i) (hij : i < j)
    (h₁ : IsSolution i m₁) (h₂ : IsSolution j m₂) :
    let T := N.factorial / 4
    let R : ℤ := (j.factorial / i.factorial : ℕ)
    ∃ a b : ℕ, m₁ = 2 * a + 1 ∧ m₂ = 2 * b + 1 ∧
      ∀ u v : ℤ, (u = a ∨ u = -((a : ℤ) + 1)) → (v = b ∨ v = -((b : ℤ) + 1)) →
      FactorRoot i u ∧ FactorRoot j v ∧
      (∀ p ∈ T.primeFactors, ((fullBlock T p : ℤ) ∣ u + 1 ↔ ¬ (fullBlock T p : ℤ) ∣ u) ∧
                          ((fullBlock T p : ℤ) ∣ v + 1 ↔ ¬ (fullBlock T p : ℤ) ∣ v)) ∧
      (agreementProduct T u v : ℤ) ∣ u - v ∧ u - v ≠ 0 ∧
      (Int.gcd u v : ℤ) ^ 2 ∣ R * u - v ∧ R * u - v ≠ 0 ∧
      (Int.gcd u v : ℤ) ^ 2 ≤ R * (a + 1) + b := by
  intro T R
  have hi' := hN.trans hi
  have hj := hi.trans hij.le
  obtain ⟨a, hm₁, _, ha⟩ := factor_roots_of_solution hi' h₁
  obtain ⟨b, hm₂, _, hb⟩ := factor_roots_of_solution (hi'.trans hij.le) h₂
  refine ⟨a, b, hm₁, hm₂, ?_⟩
  intro u v hu hv
  have hx := (ha u).mpr hu
  have hy := (hb v).mpr hv
  obtain ⟨he, _, hn, _, hg⟩ := signed_agreements hN hi hj hij.ne hx hy
  obtain ⟨hd, hne⟩ := hg hij
  refine ⟨hx, hy, fun p hp => ⟨hx.placement hN hi hp, hy.placement hN hj hp⟩,
    Int.natCast_dvd.mpr (he.symm ▸ Nat.gcd_dvd_right T (u - v).natAbs), hn, hd, hne, ?_⟩
  have hr : 1 < R := by
    dsimp [R]
    exact_mod_cast factorial_ratio_gt_one (by omega) hij
  apply le_trans _ (oriented_abs_bound hr.le hu hv)
  apply Int.le_of_dvd (abs_pos.mpr hne)
  rcases le_total 0 (R * u - v) with h | h
  · rw [abs_of_nonneg h]
    exact hd
  · rw [abs_of_nonpos h]
    exact dvd_neg.mpr hd

end Brocard.Analytic
