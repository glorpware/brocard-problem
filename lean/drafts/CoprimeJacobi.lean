import Mathlib

/-!
Claim E3.108. Cancel the gcd of each pair of squarefree indices
before taking their two Jacobi symbols. The resulting sum is the
sum of squares grouped by the common gcd with the numerator,
and dominates the ordinary squared sum.

Uncompiled draft. The pair indices i,j encode Δ = gcd i j and
the two coprime quotients, so there is no sum over redundant Δ.
The coefficients are complex. The numerator m is any nonzero
natural number.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Finset
open scoped ComplexConjugate

variable {m i j d h : ℕ}

private lemma gcd_eq_of_symbol_ne (hi : i ≠ 0) (hd : d ∣ i)
    (hs : jacobiSym (m : ℤ) (i / d) ≠ 0) :
    Nat.gcd m i = Nat.gcd m d := by
  have hu : i / d ≠ 0 := fun e => hi (Nat.eq_zero_of_dvd_of_div_eq_zero hd e)
  have hc : Nat.Coprime m (i / d) := by
    change Nat.gcd m (i / d) = 1
    by_contra he
    exact hs (jacobiSym.eq_zero_iff.mpr ⟨hu, by rwa [Int.gcd_natCast_natCast]⟩)
  simpa only [Nat.div_mul_cancel hd] using hc.symm.gcd_mul_left_cancel_right d

private lemma split_symbol (hi : i ≠ 0) (hd : d ∣ i) (hh : h ∣ d) :
    jacobiSym (m : ℤ) (i / h) =
      jacobiSym (m : ℤ) (i / d) * jacobiSym (m : ℤ) (d / h) := by
  have hn : d ≠ 0 := by
    rintro rfl
    exact hi (zero_dvd_iff.mp hd)
  have hu : i / d ≠ 0 := fun e => hi (Nat.eq_zero_of_dvd_of_div_eq_zero hd e)
  have hv : d / h ≠ 0 := fun e => hn (Nat.eq_zero_of_dvd_of_div_eq_zero hh e)
  rw [← jacobiSym.mul_right' _ hu hv, ← Nat.mul_div_assoc _ hh, Nat.div_mul_cancel hd]

lemma jacobi_pair (hm : m ≠ 0) (hi : Squarefree i) (hj : Squarefree j) :
    jacobiSym (m : ℤ) (i / Nat.gcd i j) * jacobiSym (m : ℤ) (j / Nat.gcd i j) =
      if Nat.gcd m i = Nat.gcd m j then
        jacobiSym (m : ℤ) (i / Nat.gcd m i) * jacobiSym (m : ℤ) (j / Nat.gcd m i)
      else 0 := by
  have di := Nat.gcd_dvd_left i j
  have dj := Nat.gcd_dvd_right i j
  split
  next he =>
    have hh : Nat.gcd m i ∣ Nat.gcd i j :=
      Nat.dvd_gcd (Nat.gcd_dvd_right m i) (he.symm ▸ Nat.gcd_dvd_right m j)
    have hco : Nat.Coprime (Nat.gcd i j / Nat.gcd m i) m := by
      have ht := Nat.coprime_div_gcd_of_squarefree hi hm
      rw [Nat.gcd_comm i m] at ht
      exact ht.of_dvd_left (Nat.div_dvd_div hh di)
    have hs : jacobiSym (m : ℤ) (Nat.gcd i j / Nat.gcd m i) ^ 2 = 1 :=
      jacobiSym.sq_one (by rw [Int.gcd_natCast_natCast]; exact hco.symm.gcd_eq_one)
    rw [split_symbol hi.ne_zero di hh, split_symbol hj.ne_zero dj hh]
    conv_lhs => rw [← mul_one (_ * _), ← hs]
    ring
  next he =>
    by_contra hne
    obtain ⟨h₁, h₂⟩ := mul_ne_zero_iff.mp hne
    exact he ((gcd_eq_of_symbol_ne hi.ne_zero di h₁).trans
      (gcd_eq_of_symbol_ne hj.ne_zero dj h₂).symm)

/-- The term for i on the class on which gcd m i is h. -/
def classCoeff (m h i : ℕ) (a : ℕ → ℂ) : ℂ :=
  if Nat.gcd m i = h then a i * (jacobiSym (m : ℤ) (i / h) : ℂ) else 0

private lemma sum_classes (hm : m ≠ 0) (hi : Squarefree i) (hj : Squarefree j)
    (a : ℕ → ℂ) :
    (a i * conj (a j)) * ((jacobiSym (m : ℤ) (i / Nat.gcd i j) *
        jacobiSym (m : ℤ) (j / Nat.gcd i j) : ℤ) : ℂ) =
      ∑ h ∈ m.divisors, classCoeff m h i a * conj (classCoeff m h j a) := by
  rw [jacobi_pair hm hi hj, sum_eq_single_of_mem (Nat.gcd m i)
    (Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_left m i, hm⟩)]
  · unfold classCoeff
    by_cases he : Nat.gcd m i = Nat.gcd m j
    · rw [if_pos he, if_pos rfl, if_pos he.symm, map_mul, map_intCast, Int.cast_mul]
      ring
    · rw [if_neg he, Int.cast_zero, mul_zero, if_neg (Ne.symm he), map_zero, mul_zero]
  · intro h _ hn
    unfold classCoeff
    rw [if_neg (Ne.symm hn), zero_mul]

/-- The full coprime sum indexed by the original pair of indices. -/
def coprimeSum (m : ℕ) (S : Finset ℕ) (a : ℕ → ℂ) : ℂ :=
  ∑ i ∈ S, ∑ j ∈ S, (a i * conj (a j)) * ((jacobiSym (m : ℤ) (i / Nat.gcd i j) *
    jacobiSym (m : ℤ) (j / Nat.gcd i j) : ℤ) : ℂ)

theorem coprime_identity (hm : m ≠ 0) (S : Finset ℕ) (hs : ∀ i ∈ S, Squarefree i)
    (a : ℕ → ℂ) :
    coprimeSum m S a =
      ((∑ h ∈ m.divisors, Complex.normSq (∑ i ∈ S, classCoeff m h i a) : ℝ) : ℂ) := by
  calc
    _ = ∑ i ∈ S, ∑ j ∈ S, ∑ h ∈ m.divisors,
        classCoeff m h i a * conj (classCoeff m h j a) := by
      exact sum_congr rfl fun i hi => sum_congr rfl fun j hj =>
        sum_classes hm (hs i hi) (hs j hj) a
    _ = ∑ i ∈ S, ∑ h ∈ m.divisors, ∑ j ∈ S,
        classCoeff m h i a * conj (classCoeff m h j a) :=
      sum_congr rfl fun _ _ => sum_comm
    _ = _ := by
      rw [sum_comm, Complex.ofReal_sum]
      apply sum_congr rfl
      intro h _
      rw [← Complex.mul_conj, map_sum, sum_mul]
      exact sum_congr rfl fun _ _ => (mul_sum _ _ _).symm

theorem coprime_majorant (hm : m ≠ 0) (S : Finset ℕ) (hs : ∀ i ∈ S, Squarefree i)
    (a : ℕ → ℂ) :
    ‖∑ i ∈ S, a i * (jacobiSym (m : ℤ) i : ℂ)‖ ^ 2 ≤ (coprimeSum m S a).re := by
  have h₁ : ∑ i ∈ S, a i * (jacobiSym (m : ℤ) i : ℂ) =
      ∑ i ∈ S, classCoeff m 1 i a := by
    apply sum_congr rfl
    intro i hi
    by_cases hc : Nat.gcd m i = 1
    · rw [classCoeff, if_pos hc, Nat.div_one]
    · have hz : jacobiSym (m : ℤ) i = 0 :=
        jacobiSym.eq_zero_iff.mpr ⟨(hs i hi).ne_zero, by rwa [Int.gcd_natCast_natCast]⟩
      rw [classCoeff, if_neg hc, hz, Int.cast_zero, mul_zero]
  rw [h₁, ← Complex.normSq_eq_norm_sq, coprime_identity hm S hs, Complex.ofReal_re]
  exact single_le_sum (f := fun h => Complex.normSq (∑ i ∈ S, classCoeff m h i a))
    (fun _ _ => Complex.normSq_nonneg _) (Nat.mem_divisors.mpr ⟨one_dvd m, hm⟩)

end Brocard.Draft.QuadraticSieve
