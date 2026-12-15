import drafts.ReflectedRadiusSeparation
import Mathlib.NumberTheory.LegendreSymbol.Basic

/-!
Claim U1.20. After a hit at $r$, the hit at $r+d$ with parameter $\eta$ is equivalent
to $p^j\mid B^2-\epsilon\eta4^d$. At positive depth the effective sign of a hit is
unique, and must be positive for $p\equiv3\bmod4$.

# Compatibility of the effective signs at reflected radii

Standalone proof-source draft, 2026-12-14. Not compiled or axiom-audited:
the owner explicitly requested further Lean sources without compilation.

This extends the fixed-sign radius argument to a later effective sign η.
Given a hit with effective sign ε, the later hit is equivalent to
p^j ∣ M^2 - εη 4^d, where M is the intervening odd product.
Opposite signs instead give a sum of two squares. At a prime congruent
to 3 modulo 4 that is impossible at every positive depth.

The initial radius draft must be compiled before this dependent module
in any future verification. Neither file is included in the generated
library import root. All statements below are unconditional.
-/

set_option autoImplicit false

namespace Brocard.PrimeJets.Draft.SignedRadiusCompatibility

open Brocard.PrimeJets.Draft.RadiusSeparation

/-- The transfer identity with independently chosen effective signs. -/
theorem signed_radius_transfer (r d : ℕ) (ε η : ℤ) (hε : ε ^ 2 = 1) :
    radiusDefect (r + d) η - (oddBlock r d : ℤ) ^ 2 * radiusDefect r ε =
      ε * 4 ^ r * ((oddBlock r d : ℤ) ^ 2 - ε * η * 4 ^ d) := by
  calc
    radiusDefect (r + d) η - (oddBlock r d : ℤ) ^ 2 * radiusDefect r ε =
        4 ^ r * (ε * (oddBlock r d : ℤ) ^ 2 - η * 4 ^ d) := by
      unfold radiusDefect
      rw [oddProduct_add, Nat.cast_mul, pow_add]
      ring
    _ = 4 ^ r * (ε * (oddBlock r d : ℤ) ^ 2 - ε ^ 2 * η * 4 ^ d) := by
      rw [hε, one_mul]
    _ = ε * 4 ^ r * ((oddBlock r d : ℤ) ^ 2 - ε * η * 4 ^ d) := by ring

variable {p r d j : ℕ} {ε η : ℤ}

/-- Once the first defect vanishes, the shorter block exactly detects the next one. -/
theorem signed_radius_iff (hp : p.Prime) (ho : p ≠ 2) (hε : ε ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε) :
    (p : ℤ) ^ j ∣ radiusDefect (r + d) η ↔
      (p : ℤ) ^ j ∣ (oddBlock r d : ℤ) ^ 2 - ε * η * 4 ^ d := by
  constructor
  · intro hrd
    have hsub := dvd_sub hrd (dvd_mul_of_dvd_right hr ((oddBlock r d : ℤ) ^ 2))
    rw [signed_radius_transfer r d ε η hε] at hsub
    have hεu : IsUnit (ε : ZMod (p ^ j)) := by
      have h2 : (ε : ZMod (p ^ j)) * ε = 1 := by
        rw [← Int.cast_mul, ← pow_two, hε, Int.cast_one]
      exact isUnit_of_mul_eq_one _ _ h2
    have h4 : IsUnit ((4 : ZMod (p ^ j)) ^ r) := by
      rw [show (4 : ZMod (p ^ j)) = 2 ^ 2 by norm_num]
      exact ((two_unit hp ho j).pow 2).pow r
    rw [← Nat.cast_pow, ← ZMod.intCast_zmod_eq_zero_iff_dvd] at hsub ⊢
    push_cast at hsub ⊢
    exact (hεu.mul h4).mul_right_eq_zero.mp hsub
  · intro hblock
    have hdiff : (p : ℤ) ^ j ∣
        radiusDefect (r + d) η - (oddBlock r d : ℤ) ^ 2 * radiusDefect r ε := by
      rw [signed_radius_transfer r d ε η hε]
      exact dvd_mul_of_dvd_right hblock (ε * 4 ^ r)
    have hsum := dvd_add hdiff (dvd_mul_of_dvd_right hr ((oddBlock r d : ℤ) ^ 2))
    simpa only [sub_add_cancel] using hsum

/-- Opposite effective signs are detected by a sum of two squares. -/
theorem opposite_radius_iff (hp : p.Prime) (ho : p ≠ 2) (hε : ε ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε) :
    (p : ℤ) ^ j ∣ radiusDefect (r + d) (-ε) ↔
      (p : ℤ) ^ j ∣ (oddBlock r d : ℤ) ^ 2 + 4 ^ d := by
  simpa only [mul_neg, ← pow_two, hε, neg_one_mul, sub_neg_eq_add] using
    (signed_radius_iff (η := -ε) hp ho hε hr)

/-- The positive sum gives an explicit bound, including the zero-gap case. -/
theorem opposite_radius_bound (hp : p.Prime) (ho : p ≠ 2) (hε : ε ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε)
    (hrd : (p : ℤ) ^ j ∣ radiusDefect (r + d) (-ε)) :
    p ^ j ≤ oddBlock r d ^ 2 + 4 ^ d := by
  have hsum := (opposite_radius_iff hp ho hε hr).mp hrd
  have hnat : p ^ j ∣ oddBlock r d ^ 2 + 4 ^ d :=
    Int.natCast_dvd_natCast.mp (by
      push_cast
      exact hsum)
  exact Nat.le_of_dvd (by positivity) hnat

/-- A positive-depth opposite-sign recurrence forces p not congruent to 3 modulo 4. -/
theorem opposite_radius_mod_four (hp : p.Prime) (ho : p ≠ 2)
    (hj : 0 < j) (hε : ε ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε)
    (hrd : (p : ℤ) ^ j ∣ radiusDefect (r + d) (-ε)) : p % 4 ≠ 3 := by
  letI : Fact p.Prime := ⟨hp⟩
  have hsum := (opposite_radius_iff hp ho hε hr).mp hrd
  have hpj : (p : ℤ) ∣ (p : ℤ) ^ j := by
    rw [show j = (j - 1) + 1 by omega, pow_succ]
    exact dvd_mul_left _ _
  have hdiv := hpj.trans hsum
  have hz : (oddBlock r d : ZMod p) ^ 2 + (4 : ZMod p) ^ d = 0 := by
    have h := (ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mpr hdiv
    push_cast at h
    exact h
  have hfour : (4 : ZMod p) ^ d = ((2 : ZMod p) ^ d) ^ 2 := by
    calc
      (4 : ZMod p) ^ d = ((2 : ZMod p) ^ 2) ^ d := by norm_num
      _ = ((2 : ZMod p) ^ d) ^ 2 := by
        rw [← pow_mul, ← pow_mul, mul_comm]
  rw [hfour] at hz
  have hxy : (oddBlock r d : ZMod p) ^ 2 = -(((2 : ZMod p) ^ d) ^ 2) := by
    linear_combination hz
  have htwo : IsUnit (2 : ZMod p) := by simpa using two_unit hp ho 1
  exact ZMod.mod_four_ne_three_of_sq_eq_neg_sq' (pow_ne_zero _ htwo.ne_zero) hxy

/-- At primes 3 modulo 4, opposite signs cannot occur at two tested radii. -/
theorem no_opposite_radius_lifts (hp : p.Prime) (hmod : p % 4 = 3)
    (hj : 0 < j) (hε : ε ^ 2 = 1) :
    ¬ ((p : ℤ) ^ j ∣ radiusDefect r ε ∧
      (p : ℤ) ^ j ∣ radiusDefect (r + d) (-ε)) := by
  rintro ⟨hr, hrd⟩
  exact (opposite_radius_mod_four hp (by omega) hj hε hr hrd) hmod

/-- At a fixed radius, an odd prime power of positive depth cannot accept both signs. -/
theorem no_both_signs_at_radius (hp : p.Prime) (ho : p ≠ 2)
    (hj : 0 < j) (hε : ε ^ 2 = 1) :
    ¬ ((p : ℤ) ^ j ∣ radiusDefect r ε ∧
      (p : ℤ) ^ j ∣ radiusDefect r (-ε)) := by
  rintro ⟨hr, hrneg⟩
  have hrd : (p : ℤ) ^ j ∣ radiusDefect (r + 0) (-ε) := by simpa using hrneg
  have hsum := (opposite_radius_iff hp ho hε hr).mp hrd
  norm_num [oddBlock] at hsum
  have hpj : (p : ℤ) ∣ (p : ℤ) ^ j := by
    rw [show j = (j - 1) + 1 by omega, pow_succ]
    exact dvd_mul_left _ _
  have htwo : p ∣ 2 := Int.natCast_dvd_natCast.mp (hpj.trans hsum)
  exact ho ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp htwo)

/-- A positive-depth hit uniquely determines its effective sign at an odd prime. -/
theorem effective_sign_unique (hp : p.Prime) (ho : p ≠ 2)
    (hj : 0 < j) (hε : ε ^ 2 = 1) (hη : η ^ 2 = 1)
    (hrε : (p : ℤ) ^ j ∣ radiusDefect r ε)
    (hrη : (p : ℤ) ^ j ∣ radiusDefect r η) : ε = η := by
  have hprod : (ε - η) * (ε + η) = 0 := by nlinarith [hε, hη]
  rcases mul_eq_zero.mp hprod with heq | hneg
  · omega
  · have heq : η = -ε := by omega
    rw [heq] at hrη
    exact False.elim ((no_both_signs_at_radius hp ho hj hε) ⟨hrε, hrη⟩)

/-- Every hit at a prime 3 modulo 4 has effective sign +1. -/
theorem effective_sign_eq_one (hp : p.Prime) (hmod : p % 4 = 3)
    (hj : 0 < j) (hε : ε ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ radiusDefect r ε) : ε = 1 := by
  have hprod : (ε - 1) * (ε + 1) = 0 := by nlinarith [hε]
  rcases mul_eq_zero.mp hprod with hpos | hneg
  · omega
  · have heq : ε = -1 := by omega
    subst ε
    have hzero : (p : ℤ) ^ j ∣ radiusDefect 0 1 := by
      norm_num [radiusDefect, show oddProduct 0 = 1 by rfl]
    have hrd : (p : ℤ) ^ j ∣ radiusDefect (0 + r) (-1) := by simpa using hr
    exact False.elim
      ((no_opposite_radius_lifts (r := 0) (d := r) (ε := 1) hp hmod hj (by norm_num))
        ⟨hzero, hrd⟩)

/-- Adapter: the parity-adjusted sign in the existing central constant must be +1. -/
theorem central_effective_sign_eq_one {e : ℤ} (hp : p.Prime) (hmod : p % 4 = 3)
    (hj : 0 < j) (he : e ^ 2 = 1)
    (hr : (p : ℤ) ^ j ∣ centralConstant r e) : (-1 : ℤ) ^ r * e = 1 := by
  have hsign : ((-1 : ℤ) ^ r * e) ^ 2 = 1 := by
    rw [mul_pow, ← pow_mul, mul_comm r 2, pow_mul]
    simp [he]
  apply effective_sign_eq_one (r := r) hp hmod hj hsign
  simpa only [radiusDefect_centralConstant] using hr

end Brocard.PrimeJets.Draft.SignedRadiusCompatibility
