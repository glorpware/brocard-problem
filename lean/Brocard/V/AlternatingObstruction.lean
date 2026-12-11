-- --- Imports --- --

import Brocard.V.AlternatingParseval
import Brocard.V.AlternatingSigns

/-!
Claim V5.9. If n ≥ 9 and n! + 1 = m², there is an order d equal to 12 or to
3p for a prime 5 ≤ p ≤ ⌈n/2⌉ such that every list of d integers of sum m has
d times its sum of squares minus m² at least 2(d − 2), strictly above d − 1.
This excludes the integral multiplicities needed for the abelian restriction in V5.1.
-/

namespace Brocard.Alternating

-- --- Orders with neither sign --- --

----------------------------------------------------------------
/-- At an order divisible by 3, the solution precludes residue zero as well. -/
private theorem residue_bounds {n m d : ℕ} (hn : 3 ≤ n) (hs : IsSolution n m)
    (hd : 0 < d) (hthree : 3 ∣ d) (hmiss : ¬ (d ∣ m - 1 ∨ d ∣ m + 1)) :
    2 ≤ m % d ∧ m % d + 2 ≤ d := by
  have hdiv := Nat.mod_add_div m d
  have hlt := Nat.mod_lt m hd
  have hzero : m % d ≠ 0 := by
    intro hz
    have hm : 3 ∣ m := hthree.trans (Nat.dvd_of_mod_eq_zero hz)
    have hsq : 3 ∣ m ^ 2 := hm.trans (dvd_pow_self _ (by decide))
    have hf : 3 ∣ n.factorial := Nat.dvd_factorial (by decide) hn
    change n.factorial + 1 = m ^ 2 at hs
    omega
  have hone : m % d ≠ 1 := by
    intro h
    exact hmiss (Or.inl ⟨m / d, by omega⟩)
  have hneg : m % d + 1 ≠ d := by
    intro h
    exact hmiss (Or.inr ⟨m / d + 1, by rw [mul_add, mul_one]; omega⟩)
  omega

----------------------------------------------------------------
/-- The quadratic bound is smallest at the two ends of the remaining interval. -/
private theorem parseval_gap {m d : ℕ} (hr : 2 ≤ m % d ∧ m % d + 2 ≤ d)
    (b : Fin d → ℤ) (hm : ∑ i, b i = (m : ℤ)) :
    2 * ((d : ℤ) - 2) ≤ (d : ℤ) * (∑ i, b i ^ 2) - (m : ℤ) ^ 2 := by
  have hlo : (2 : ℤ) ≤ (m : ℤ) % (d : ℤ) := by exact_mod_cast hr.1
  have hhi : (m : ℤ) % (d : ℤ) + 2 ≤ d := by exact_mod_cast hr.2
  refine le_trans ?_ (residue_mul_complement_le b hm)
  nlinarith only [mul_nonneg (sub_nonneg.mpr hlo) (sub_nonneg.mpr hhi)]

-- --- The obstruction --- --

----------------------------------------------------------------
/-- A solution would force excess squared trace on at least one of the tested orders. -/
theorem exists_parseval_gap {n m : ℕ} (hn : 9 ≤ n) (hs : IsSolution n m) :
    ∃ d : ℕ, (d = 12 ∨ ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧ p ≤ (n + 1) / 2 ∧ d = 3 * p) ∧
      (d : ℤ) - 1 < 2 * ((d : ℤ) - 2) ∧
      ∀ b : Fin d → ℤ, ∑ i, b i = (m : ℤ) →
        2 * ((d : ℤ) - 2) ≤ (d : ℤ) * (∑ i, b i ^ 2) - (m : ℤ) ^ 2 := by
  rcases exists_mixed_order_obstruction hn hs with h | ⟨p, hp, hp5, hpn, h⟩
  · refine ⟨12, Or.inl rfl, by norm_num, ?_⟩
    exact parseval_gap (residue_bounds (by omega) hs (by decide) (by decide) h)
  · refine ⟨3 * p, Or.inr ⟨p, hp, hp5, hpn, rfl⟩, by omega, ?_⟩
    exact parseval_gap (residue_bounds (by omega) hs (by omega) (dvd_mul_right _ _) h)

end Brocard.Alternating
