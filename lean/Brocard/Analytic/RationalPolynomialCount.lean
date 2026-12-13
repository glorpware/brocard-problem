import Brocard.Analytic.PolynomialWindow

/-!
Claim C7.3. A single integral monic polynomial realizes exactly the
indices obtained using rational witnesses. Coefficients are cleared
once, before the leading coefficient scales the witness.
-/

namespace Brocard.PolynomialCount

open Polynomial Finset Filter Asymptotics
open scoped nonZeroDivisors

def RatHit (P : ℚ[X]) (s : ℚ) (n : ℕ) : Prop :=
  ∃ x : ℚ, P.eval x = s * n.factorial

/-- Clear P/s at once. This identity also applies to integer witnesses. -/
theorem clear_coefficients (P : ℚ[X]) {s : ℚ} (hs : s ≠ 0) :
    ∃ (A : ℤ[X]) (t : ℤ), A.natDegree = P.natDegree ∧ t ≠ 0 ∧
      ∀ (x : ℚ) (z : ℤ), P.eval x = s * z ↔ aeval x A = algebraMap ℤ ℚ (t * z) := by
  let B := s⁻¹ • P
  let A := IsLocalization.integerNormalization ℤ⁰ B
  obtain ⟨t,ht⟩ := IsLocalization.integerNormalization_map_to_map ℤ⁰ B
  have ht0 : (t : ℤ) ≠ 0 := mem_nonZeroDivisors_iff_ne_zero.mp t.property
  have hA : A.map (algebraMap ℤ ℚ) = (t : ℤ) • B := ht
  refine ⟨A,t,?_,ht0,?_⟩
  · rw [← natDegree_map_eq_of_injective (IsFractionRing.injective ℤ ℚ) A, hA,
      natDegree_smul _ ht0, natDegree_smul _ (inv_ne_zero hs)]
  intro x z
  rw [aeval_def, ← eval_map, hA, eval_smul, zsmul_eq_mul, map_mul,
    algebraMap_int_eq, Int.coe_castRingHom,
    mul_right_inj' (by exact_mod_cast ht0 : ((t : ℤ) : ℚ) ≠ 0)]
  unfold B
  rw [eval_smul, smul_eq_mul, ← div_eq_inv_mul, div_eq_iff hs, mul_comm (s : ℚ)]

theorem rational_denominator {A : ℤ[X]} (hd : 1 ≤ A.natDegree) {x : ℚ} {z : ℤ}
    (h : aeval x A = algebraMap ℤ ℚ z) :
    (IsFractionRing.den ℤ x : ℤ) ∣ A.leadingCoeff ∧
      ∃ y : ℤ, algebraMap ℤ ℚ y = algebraMap ℤ ℚ A.leadingCoeff * x := by
  have hr : aeval x (A - C z) = 0 := by rw [map_sub, aeval_C, h, sub_self]
  have hden := den_dvd_of_is_root hr
  have hg : (A - C z).leadingCoeff = A.leadingCoeff := by
    rw [leadingCoeff, natDegree_sub_C, coeff_sub, coeff_C,
      if_neg (show A.natDegree ≠ 0 by omega), sub_zero, leadingCoeff]
  rw [hg] at hden
  refine ⟨hden,?_⟩
  obtain ⟨a,ha⟩ := hden
  have he := IsLocalization.mk'_spec' ℚ (IsFractionRing.num ℤ x) (IsFractionRing.den ℤ x)
  rw [IsFractionRing.mk'_num_den] at he
  refine ⟨a * IsFractionRing.num ℤ x, ?_⟩
  rw [ha, map_mul, map_mul, ← he]
  ring

/-- Evaluating at the scaled argument loses no solutions in either direction. -/
theorem scale_witness {A : ℤ[X]} (hd : 1 ≤ A.natDegree) (z : ℤ) :
    (∃ x : ℚ, aeval x A = algebraMap ℤ ℚ z) ↔
      ∃ y : ℤ, A.integralNormalization.eval y = A.leadingCoeff^(A.natDegree-1) * z := by
  let f := algebraMap ℤ ℚ
  have h0 : A ≠ 0 := by intro h; simp [h] at hd
  have hi := IsFractionRing.injective ℤ ℚ
  have hf : f A.leadingCoeff ≠ 0 := by
    exact (map_ne_zero_iff f hi).mpr (leadingCoeff_ne_zero.mpr h0)
  have he (x : ℚ) (y : ℤ) (hy : f y = f A.leadingCoeff * x) :
      aeval x A = f z ↔
        A.integralNormalization.eval y = A.leadingCoeff^(A.natDegree-1) * z := by
    rw [← hi.eq_iff (a := A.integralNormalization.eval y)]
    change _ ↔ f _ = f _
    rw [← eval₂_at_apply, hy, integralNormalization_eval₂_leadingCoeff_mul hd,
      map_mul, map_pow, mul_right_inj' (pow_ne_zero _ hf), aeval_def]
  constructor
  · rintro ⟨x,hx⟩
    obtain ⟨y,hy⟩ := (rational_denominator hd hx).2
    exact ⟨y, (he x y hy).mp hx⟩
  · rintro ⟨y,hy⟩
    exact ⟨f y / f A.leadingCoeff, (he _ y (mul_div_cancel₀ _ hf).symm).mpr hy⟩

theorem monic_reduction (P : ℚ[X]) {s : ℚ} (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    ∃ (Q : ℤ[X]) (b : ℤ), Q.Monic ∧ Q.natDegree = P.natDegree ∧ b ≠ 0 ∧
      RatHit P s = Hit Q b := by
  obtain ⟨A,t,hA,ht,he⟩ := clear_coefficients P hs
  have hA0 : A ≠ 0 := by intro h; rw [← hA,h,natDegree_zero] at hd; omega
  have hd' : 1 ≤ A.natDegree := by omega
  refine ⟨A.integralNormalization, A.leadingCoeff ^ (A.natDegree-1) * t,
    monic_integralNormalization hA0, ?_, mul_ne_zero
      (pow_ne_zero _ (leadingCoeff_ne_zero.mpr hA0)) ht, ?_⟩
  · rw [← hA, natDegree, integralNormalization_degree]; rfl
  funext n
  apply propext
  unfold RatHit Hit
  simp_rw [mul_assoc (A.leadingCoeff ^ (A.natDegree-1)) t, ← scale_witness hd']
  apply exists_congr
  intro x
  simpa only [Int.cast_natCast] using he x n.factorial

theorem rational_polynomial_count (P : ℚ[X]) {s : ℚ} (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    (∃ (Q : ℤ[X]) (b : ℤ), Q.Monic ∧ Q.natDegree = P.natDegree ∧ b ≠ 0 ∧
      RatHit P s = Hit Q b) ∧ LogWindow (RatHit P s) ∧
    indexCount (RatHit P s) =O[atTop] (fun X : ℝ => (1 + Real.log X)^3) := by
  refine ⟨monic_reduction P hd hs, ?_⟩
  obtain ⟨Q,b,_,hQ,hb,he⟩ := monic_reduction P hd hs
  rw [he]
  exact (integral_polynomial_windows Q (by omega) hb).2

end Brocard.PolynomialCount
