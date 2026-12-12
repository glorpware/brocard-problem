import Brocard.Modular.UpperRootCRT
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity

/-!
Claim B5.29. Suppose F = a b k² > 0, a = c x², b = d y² and b = a+r². Assume each odd
prime p dividing F avoids r and, if it divides k, satisfies b ≡ 2 modulo p. Then −c is
square at p dividing d, and d is square at p dividing c or at an unselected p where
2 is square.
-/

namespace Brocard.Descent

/-- Among odd prime divisors outside W′, the square class of 2 determines the next row. -/
def thirdPrime (F p : ℕ) : Prop := ¬firstRow F p ∧ IsSquare (2 : ZMod p)

/-- Decide the next row without computing a unit or a local order. -/
scoped instance decidableThirdPrime (F p : ℕ) : Decidable (thirdPrime F p) := by
  unfold thirdPrime
  infer_instance

/-- This is exactly the conductor test 8 ∣ p − (D/p) at an odd prime away from D. -/
lemma thirdPrime_iff_eight_dvd {F D s p : ℕ} [hp : Fact p.Prime] (ho : p ≠ 2)
    (hF : F ≠ 0) (he : F = D * s ^ 2) (hD : Squarefree D) (hd : ¬p ∣ D) :
    thirdPrime F p ↔ (8 : ℤ) ∣ (p : ℤ) - legendreSym p D := by
  have hn : (D : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff _ _).mp hd
  have hn' : (((D : ℕ) : ℤ) : ZMod p) ≠ 0 := by simpa using hn
  have hm : (((-1 : ℤ)) : ZMod p) ≠ 0 := by simp
  have hminus : legendreSym p (-1) = 1 ↔ p % 4 ≠ 3 := by
    rw [legendreSym.eq_one_iff p hm]
    simpa using (ZMod.exists_sq_eq_neg_one_iff (p := p))
  have hs : IsSquare (-(D : ZMod p)) ↔ legendreSym p (-1) * legendreSym p D = 1 := by
    rw [← legendreSym.mul, legendreSym.eq_one_iff p (a := -1 * (D : ℤ)) (by simpa using hn)]
    simp
  rw [thirdPrime, firstRow_iff_of_squarefree hp.out hF he hD, or_iff_right hd, not_not, hs,
    ZMod.exists_sq_eq_two_iff ho]
  rcases legendreSym.eq_one_or_neg_one p hm with h | h <;>
    rcases legendreSym.eq_one_or_neg_one p hn' with h' | h' <;>
    rw [h, h'] <;> rw [h] at hminus <;> norm_num at hminus ⊢ <;> omega

/-- The two projected tests on the complementary factors c and d. -/
def passesThirdRows (F c d : ℕ) : Prop :=
  ∀ p ∈ F.primeFactors, p ≠ 2 →
    (p ∣ d → IsSquare (-(c : ZMod p))) ∧
    (p ∣ c ∨ thirdPrime F p → IsSquare (d : ZMod p))

/-- The finite row test runs over the prime divisors of F. -/
scoped instance decidablePassesThirdRows (F c d : ℕ) : Decidable (passesThirdRows F c d) := by
  unfold passesThirdRows
  infer_instance

/-- A nonzero square product with a square factor forces the other factor to be square. -/
private lemma square_of_mul_sq {p : ℕ} (hp : p.Prime) {u v w : ZMod p}
    (he : u * v ^ 2 = w) (hn : w ≠ 0) (hw : IsSquare w) : IsSquare u := by
  letI : Fact p.Prime := ⟨hp⟩
  have hv : v ≠ 0 := by intro h; simp [h, hn.symm] at he
  exact (isSquare_mul_sq_iff hv).mp (he.symm ▸ hw)

/-- Suppose F = a b k² > 0, a = c x², b = d y² and b = a+r². Assume each odd
prime p dividing F avoids r and, if it divides k, satisfies b ≡ 2 modulo p. Then −c is
square at p dividing d, and d is square at p dividing c or at an unselected p where
2 is square. -/
theorem square_gap_third_rows {F a b c d k r x y : ℕ} (hF : 0 < F)
    (he : F = a * b * k ^ 2) (hg : a + r ^ 2 = b)
    (hx : a = c * x ^ 2) (hy : b = d * y ^ 2)
    (hlocal : ∀ p ∈ F.primeFactors, p ≠ 2 → ¬p ∣ r ∧ (p ∣ k → (b : ZMod p) = 2)) :
    passesThirdRows F c d := by
  intro p hp ho
  have hprime := Nat.prime_of_mem_primeFactors hp
  letI : Fact p.Prime := ⟨hprime⟩
  obtain ⟨hr, hk⟩ := hlocal p hp ho
  constructor
  · intro hd
    have hb : p ∣ b := dvd_trans hd (show d ∣ b from ⟨_, hy⟩)
    have hzero : (c : ZMod p) * x ^ 2 + r ^ 2 = 0 := by
      rw [hx] at hg
      simpa [(ZMod.natCast_eq_zero_iff _ _).mpr hb] using congrArg (Nat.castRingHom (ZMod p)) hg
    have hneg : -(c : ZMod p) * x ^ 2 = r ^ 2 := by
      rw [neg_mul, neg_eq_of_add_eq_zero_right hzero]
    have hn : (r : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff _ _).mp hr
    exact square_of_mul_sq hprime hneg (pow_ne_zero 2 hn) (IsSquare.sq _)
  · rintro (hc | ⟨hrow, htwo⟩)
    · have ha : p ∣ a := dvd_trans hc (show c ∣ a from ⟨_, hx⟩)
      by_contra hn
      exact not_upperBit_of_dvd_lower hprime hr (hg.trans hy) ha (Or.inr hn)
    · by_contra hn
      have hv := root_extra_exponent hprime hr hF.ne' he hg hy hrow hn
      have hk' : p ∣ k := by
        have hpos := hprime.factorization_pos_of_dvd hF.ne' (Nat.dvd_of_mem_primeFactors hp)
        exact Nat.dvd_of_factorization_pos (by omega : k.factorization p ≠ 0)
      have hs : (d : ZMod p) * y ^ 2 = 2 := by
        have h := hk hk'
        rw [hy, Nat.cast_mul, Nat.cast_pow] at h
        exact h
      have h2 : (2 : ZMod p) ≠ 0 := by
        have h := (Nat.coprime_primes hprime Nat.prime_two).mpr ho
        simpa using (mt (ZMod.natCast_eq_zero_iff 2 p).mp (hprime.coprime_iff_not_dvd.mp h))
      exact hn (square_of_mul_sq hprime hs h2 htwo)

end Brocard.Descent
