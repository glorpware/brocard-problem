import Brocard.Analytic.MultipleRootExclusion

/-!
Claim C5.45. Perfect powers and one-root polynomials contribute
only finitely many indices. The first bound is uniform in the
polynomial Q and the exponent r, and includes Q = 0.
-/

namespace Brocard.PolynomialCount

open Polynomial

variable {c s : ℤ} {r n : ℕ}

theorem perfect_power_cutoff (Q : ℤ[X]) (hc : c ≠ 0) (hs : s ≠ 0) (hr : 2 ≤ r)
    (h : Hit (C c * Q^r) s n) : n < 2 * max c.natAbs s.natAbs := by
  by_contra hn
  have := Int.natAbs_pos.mpr hc
  obtain ⟨p,hp,hl,_,hd,he⟩ := factorial_prime_once (by omega : 2 ≤ n) hs (by omega)
  have hpc : ¬ (p : ℤ) ∣ c := by
    intro hh
    have := Nat.le_of_dvd (Int.natAbs_pos.mpr hc) (Int.natCast_dvd.mp hh)
    omega
  obtain ⟨x,hx⟩ := h
  rw [eval_mul, eval_C, eval_pow] at hx
  rw [← hx] at hd he
  have hp' := Nat.prime_iff_prime_int.mp hp
  have hx' := hp'.dvd_of_dvd_pow ((hp'.dvd_or_dvd hd).resolve_left hpc)
  exact he (dvd_mul_of_dvd_right ((pow_dvd_pow_of_dvd hx' 2).trans (pow_dvd_pow _ hr)) _)

/-- If the degree is at least two, division by one linear factor leaves
a polynomial of positive degree. Its complex root must be the same. -/
theorem one_root_multiple {P : ℤ[X]} (hd : 2 ≤ P.natDegree)
    (hu : ∀ z w : ℂ, aeval z P = 0 → aeval w P = 0 → z = w)
    (z : ℂ) (hz : aeval z P = 0) : aeval z P.derivative = 0 := by
  let f := algebraMap ℤ ℂ
  have he (w : ℂ) : (P.map f).eval w = aeval w P := eval_map f w
  have hd' : 2 ≤ (P.map f).natDegree := by
    rw [natDegree_map_eq_of_injective (FaithfulSMul.algebraMap_injective ℤ ℂ)]
    exact hd
  obtain ⟨R,hR⟩ := dvd_iff_isRoot.mpr (show (P.map f).IsRoot z by
    rw [IsRoot.def,he,hz])
  have hdR : R.degree ≠ 0 := by
    intro h
    have hr : R.natDegree = 0 := natDegree_eq_of_degree_eq_some h
    rw [hR] at hd'
    have hh := natDegree_mul_le (p := X - C z) (q := R)
    rw [natDegree_X_sub_C,hr] at hh
    omega
  obtain ⟨w,hw⟩ := IsAlgClosed.exists_root R hdR
  have hw' : aeval w P = 0 := by
    rw [← he,hR,eval_mul,hw.eq_zero,mul_zero]
  obtain rfl := hu z w hz hw'
  rw [aeval_def, ← eval_map, ← derivative_map, hR, derivative_mul, eval_add, eval_mul, eval_mul,
      hw.eq_zero, mul_zero, eval_sub, eval_X, eval_C, sub_self, zero_mul, add_zero]

theorem perfect_power_exclusion (s : ℤ) (hs : s ≠ 0) :
    (∀ (c : ℤ) (Q : ℤ[X]) (r : ℕ), c ≠ 0 → 2 ≤ r →
      {n : ℕ | Hit (C c * Q^r) s n}.Finite) ∧
    (∀ P : ℤ[X], 2 ≤ P.natDegree →
      (∀ z w : ℂ, aeval z P = 0 → aeval w P = 0 → z = w) →
      {n : ℕ | Hit P s n}.Finite) := by
  constructor
  · intro c Q r hc hr
    exact (Set.finite_Iio _).subset (fun _ h => perfect_power_cutoff Q hc hs hr h)
  intro P hd hu
  have hP : P ≠ 0 := by intro h; simp [h] at hd
  exact (multiple_root_exclusion hP hs (one_root_multiple hd hu)).2

end Brocard.PolynomialCount
