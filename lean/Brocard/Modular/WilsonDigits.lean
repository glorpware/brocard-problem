import Brocard.Modular.ComplementaryFactorialDefect
import Mathlib

/-!
Claim U1.4. At a singular prime the first digit after zero comes
from the Wilson quotient, the integer carry of the signed factorial,
and the harmonic sum. Reflected odd indices share a first zero
but need not share a second one.
-/

namespace Brocard.PrimeJets

variable {n p k : ℕ}

def signedFactorial (k : ℕ) : ℤ := (-1) ^ k * k.factorial

def harmonicResidue (p k : ℕ) : ZMod p :=
  ∑ i ∈ Finset.range k, ((i : ZMod p) + 1)⁻¹

/-- The coefficient of p is an exact integer. Only that coefficient
is reduced modulo p in the harmonic formula. -/
theorem complementary_tail_carry (hp : p.Prime) (hk : k < p) :
    ∃ c : ℤ, (complementaryTail p k : ℤ) = signedFactorial k + p * c ∧
      (c : ZMod p) = -(signedFactorial k : ZMod p) * harmonicResidue p k := by
  letI : Fact p.Prime := ⟨hp⟩
  induction k with
  | zero => exact ⟨0, by simp [complementaryTail, signedFactorial, harmonicResidue]⟩
  | succ k ih =>
    obtain ⟨c, hc, hc'⟩ := ih (by omega)
    have hj : (k : ZMod p) + 1 ≠ 0 := by
      rw [← Nat.cast_add_one, Ne, ZMod.natCast_eq_zero_iff]
      exact Nat.not_dvd_of_pos_of_lt (by omega) hk
    have ht : (complementaryTail p (k + 1) : ℤ) =
        ((p : ℤ) - (k + 1)) * complementaryTail p k := by
      unfold complementaryTail
      rw [Nat.descFactorial_succ, Nat.cast_mul, Nat.cast_sub (by omega : k ≤ p - 1),
        Nat.cast_sub (by omega : 1 ≤ p), Nat.cast_one]
      ring
    have hs : signedFactorial (k + 1) = -(k + 1 : ℤ) * signedFactorial k := by
      simp only [signedFactorial, pow_succ, Nat.factorial_succ, Nat.cast_mul, Nat.cast_add_one]
      ring
    have hh : harmonicResidue p (k + 1) =
        harmonicResidue p k + ((k : ZMod p) + 1)⁻¹ := Finset.sum_range_succ _ _
    refine ⟨(complementaryTail p k : ℤ) - (k + 1 : ℤ) * c, ?_, ?_⟩
    · rw [ht, hs]; linear_combination -((k : ℤ) + 1) * hc
    · rw [hc, hs, hh]
      push_cast
      rw [ZMod.natCast_self, hc']
      field_simp
      ring

theorem singular_iff (hp : p.Prime) (hsize : n + k + 1 = p) :
    p ∣ n.factorial + 1 ↔ (p : ℤ) ∣ signedFactorial k - 1 := by
  obtain ⟨hc, ht⟩ := complementary_factorial_defect hp hsize
  obtain ⟨c, hd, _⟩ := complementary_tail_carry hp (by omega : k < p)
  have he : (((n.factorial + 1) * complementaryTail p k : ℕ) : ℤ) =
      signedFactorial k - 1 + (p : ℤ) * (c + wilsonQuotient p) := by
    rw [Nat.cast_mul, hc, hd]; ring
  have hh : (p : ℤ) ∣ (((n.factorial + 1) * complementaryTail p k : ℕ) : ℤ) ↔
      (p : ℤ) ∣ signedFactorial k - 1 := by
    rw [he, dvd_add_left (dvd_mul_right _ _)]
  rw [Int.natCast_dvd_natCast, hp.dvd_mul, or_iff_left ht] at hh
  exact hh

theorem singular_digit (hp : p.Prime) (hsize : n + k + 1 = p)
    (hs : p ∣ n.factorial + 1) :
    (((n.factorial + 1) / p : ℕ) : ZMod p) = (wilsonQuotient p : ZMod p) +
      (((signedFactorial k - 1) / (p : ℤ) : ℤ) : ZMod p) - harmonicResidue p k := by
  obtain ⟨hc, _⟩ := complementary_factorial_defect hp hsize
  obtain ⟨c, hd, hu⟩ := complementary_tail_carry hp (by omega : k < p)
  have hs' := (singular_iff hp hsize).mp hs
  have hA : (signedFactorial k : ZMod p) = 1 := by
    simpa [sub_eq_zero] using (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hs'
  have ht : (complementaryTail p k : ZMod p) = 1 := by
    have h := congrArg (Int.castRingHom (ZMod p)) hd
    simpa [hA] using h
  have hz : (((n.factorial + 1) / p : ℕ) : ℤ) * complementaryTail p k =
      (signedFactorial k - 1) / (p : ℤ) + c + wilsonQuotient p := by
    have hf : (p : ℤ) * (((n.factorial + 1) / p : ℕ) : ℤ) = ↑(n.factorial + 1 : ℕ) := by
      exact_mod_cast Nat.mul_div_cancel' hs
    apply mul_left_cancel₀ (by exact_mod_cast hp.ne_zero : (p : ℤ) ≠ 0)
    linear_combination hc + hd + (complementaryTail p k : ℤ) * hf - Int.mul_ediv_cancel' hs'
  have he := congrArg (Int.castRingHom (ZMod p)) hz
  simp only [Int.coe_castRingHom, Int.cast_mul, Int.cast_natCast, Int.cast_add, ht, mul_one, hu,
    hA] at he
  rw [he]
  ring

theorem odd_reflection (hp : p.Prime) (hsize : n + k + 1 = p) (ho : Odd k) :
    p ∣ n.factorial + 1 ↔ p ∣ k.factorial + 1 := by
  rw [singular_iff hp hsize, signedFactorial, ho.neg_one_pow,
    show (-1 : ℤ) * k.factorial - 1 = -((k.factorial + 1 : ℕ) : ℤ) by push_cast; ring,
    dvd_neg, Int.natCast_dvd_natCast]

/-- At reflected odd indices the sum of the two quotients has no
remaining signed factorial carry. -/
theorem reflected_digit_sum (hp : p.Prime) (hsize : n + k + 1 = p)
    (ho : Odd k) (hs : p ∣ n.factorial + 1) :
    (((n.factorial + 1) / p : ℕ) : ZMod p) + (((k.factorial + 1) / p : ℕ) : ZMod p) =
      (wilsonQuotient p : ZMod p) - harmonicResidue p k := by
  have hdiv := (odd_reflection hp hsize ho).mp hs
  have he : (signedFactorial k - 1) / (p : ℤ) = -(((k.factorial + 1) / p : ℕ) : ℤ) := by
    apply mul_left_cancel₀ (by exact_mod_cast hp.ne_zero : (p : ℤ) ≠ 0)
    rw [Int.mul_ediv_cancel' ((singular_iff hp hsize).mp hs), mul_neg, ← Nat.cast_mul,
      Nat.mul_div_cancel' hdiv, signedFactorial, ho.neg_one_pow]
    push_cast; ring
  rw [singular_digit hp hsize hs, he, Int.cast_neg, Int.cast_natCast]
  ring

theorem wilson_digits_and_reflection (hp : p.Prime) (hsize : n + k + 1 = p) :
    (p ∣ n.factorial + 1 ↔ (p : ℤ) ∣ signedFactorial k - 1) ∧
    (p ∣ n.factorial + 1 → (((n.factorial + 1) / p : ℕ) : ZMod p) =
      (wilsonQuotient p : ZMod p) + (((signedFactorial k - 1) / (p : ℤ) : ℤ) : ZMod p)
        - harmonicResidue p k) ∧
    (Odd k → (p ∣ n.factorial + 1 ↔ p ∣ k.factorial + 1)) ∧
    (Nat.Prime 71 ∧ 7 + 63 + 1 = 71 ∧ 71 ^ 2 ∣ Nat.factorial 7 + 1 ∧
      (Nat.factorial 63 + 1) % (71 ^ 2) = 2 * 71) := by
  exact ⟨singular_iff hp hsize, singular_digit hp hsize, odd_reflection hp hsize, by decide +kernel⟩

end Brocard.PrimeJets
