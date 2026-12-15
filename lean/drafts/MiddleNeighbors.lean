import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim B8.109, input to the selection step. Split V between positive
neighbors. They give a pair of fractions on opposite sides of the
positive square root, with no assumption that U and V are coprime.

Uncompiled draft. R is the positive real satisfying R² V = U.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

theorem split_neighbor_factors {U V h : ℕ} (hV : 1 < V)
    (hh : 0 < h) (hN : U * V = h * (h + 1)) :
    ∃ a z r q : ℤ, 0 < a ∧ 0 < z ∧ 0 < r ∧ z < q ∧
      (U : ℤ) = a * r ∧ (V : ℤ) = z * q ∧ (a * q - r * z) ^ 2 = 1 := by
  let z := Nat.gcd V h
  let q := Nat.gcd V (h + 1)
  have hc := consecutive_coprime h
  have hv : z * q = V :=
    (Nat.gcd_mul_gcd_eq_iff_dvd_mul_of_coprime hc).mpr
      (by rw [← hN]; exact dvd_mul_left _ _)
  have hne : z ≠ q := by
    intro he
    have hg : Nat.gcd z q = 1 := hc.gcd_both V V
    rw [he, Nat.gcd_self] at hg
    rw [he, hg] at hv
    omega
  obtain ⟨r, hr⟩ : ∃ r : ℕ, h = z * r := Nat.gcd_dvd_right V h
  obtain ⟨a, ha⟩ : ∃ a : ℕ, h + 1 = q * a := Nat.gcd_dvd_right V (h + 1)
  have h₁ : 0 < z * r := by omega
  have h₂ : 0 < q * a := by omega
  have hz := Nat.pos_of_mul_pos_right h₁
  have hr' := Nat.pos_of_mul_pos_left h₁
  have hq := Nat.pos_of_mul_pos_right h₂
  have ha' := Nat.pos_of_mul_pos_left h₂
  have hu : U = a * r := by
    apply Nat.eq_of_mul_eq_mul_right (show 0 < V by omega)
    calc
      U * V = h * (h + 1) := hN
      _ = (z * r) * (q * a) := congrArg₂ Nat.mul hr ha
      _ = a * r * V := by rw [← hv]; ring
  have hdet : (a : ℤ) * q = (r : ℤ) * z + 1 := by
    exact_mod_cast (show a * q = r * z + 1 by rw [mul_comm a, mul_comm r, ← hr, ← ha])
  rcases lt_or_gt_of_ne hne with h | h
  · refine ⟨a, z, r, q, by omega, by omega, by omega, by omega,
      by exact_mod_cast hu, by exact_mod_cast hv.symm, ?_⟩
    rw [hdet]
    ring
  · refine ⟨r, q, a, z, by omega, by omega, by omega, by omega, ?_, ?_, ?_⟩
    · rw [mul_comm (r : ℤ)]
      exact_mod_cast hu
    · rw [mul_comm (q : ℤ)]
      exact_mod_cast hv.symm
    · rw [hdet]
      ring

private theorem inside {E D S : ℝ} (hE : 0 < E) (hD : 0 < D)
    (hS : 0 < S) (hdet : (E - D) ^ 2 = 1) (hsq : S ^ 2 = E * D) :
    (E - S) * (D - S) < 0 := by
  have hplus : 2 * S < E + D := by
    by_contra! h
    linarith only [pow_le_pow_left₀ (add_pos hE hD).le h 2, hdet, hsq]
  linarith only [mul_lt_mul_of_pos_left hplus hS, hsq]

/-- The whole factor V is recovered, including its common primes with U. -/
theorem neighbor_columns {U V h : ℕ} {R : ℝ} (hV : 1 < V) (hh : 0 < h)
    (hN : U * V = h * (h + 1)) (hR : 0 < R) (hR₂ : R ^ 2 * V = (U : ℝ)) :
    ∃ a z r q : ℤ, 0 < a ∧ 0 < z ∧ z < q ∧
      (V : ℤ) = z * q ∧ (a * q - r * z) ^ 2 = 1 ∧
      ((a : ℝ) - R * z) * (r - R * q) < 0 ∧
      (R * (z * (q : ℝ))) ^ 2 = ((a : ℝ) * q) * ((r : ℝ) * z) := by
  obtain ⟨a, z, r, q, ha, hz, hr, hzq, hu, hv, hg⟩ :=
    split_neighbor_factors hV hh hN
  have hq := hz.trans hzq
  have hu' : (U : ℝ) = (a : ℝ) * r := by exact_mod_cast hu
  have hv' : (V : ℝ) = (z : ℝ) * q := by exact_mod_cast hv
  have hsq : (R * (z * (q : ℝ))) ^ 2 = ((a : ℝ) * q) * ((r : ℝ) * z) := by
    rw [hv', hu'] at hR₂
    calc
      _ = (R ^ 2 * (z * (q : ℝ))) * (z * (q : ℝ)) := by ring
      _ = _ := by rw [hR₂]; ring
  refine ⟨a, z, r, q, ha, hz, hzq, hv, hg, ?_, hsq⟩
  have hn := inside (by positivity : 0 < (a : ℝ) * q) (by positivity : 0 < (r : ℝ) * z)
    (by positivity) (by exact_mod_cast hg) hsq
  by_contra! hn'
  have hprod := mul_nonneg hn' (show 0 ≤ (z : ℝ) * q by positivity)
  linarith only [hprod, hn]

end Brocard.Draft.Middle
