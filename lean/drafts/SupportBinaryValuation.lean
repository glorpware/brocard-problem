import drafts.SupportBinary

/-!
Claim B8.126. For every prime dividing q, the integral error against
the exact split has valuation k times that of V plus (k+1) times
that of U. This includes the prime two.

Uncompiled draft. The two coordinates must be taken before reduction.
The assignment gives V = q z and q b² - b = U z.
We also require p ∤ z, which follows from z ∣ D, q ∣ E and adjacency.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

private theorem val_power {p : ℕ} [Fact p.Prime] {a : ℤ}
    (ha : a ≠ 0) (k : ℕ) : padicValInt p (a ^ k) = k * padicValInt p a := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, padicValInt.mul (pow_ne_zero _ ha) ha, ih, Nat.succ_mul]

private theorem error_product {q z U b : ℤ} (he : q * b ^ 2 - b = U * z) (x y : ℤ) :
    z * form U (q * z) (x, y) = (b * y - x * z) * (y - q * (b * y + x * z)) := by
  simp only [form]
  linarith only [congrArg (fun t => t * y ^ 2) he]

private theorem valuation_of_product {p k : ℕ} [Fact p.Prime] {z U V e f : ℤ}
    (hz : z ≠ 0) (hu : U ≠ 0) (hv : V ≠ 0)
    (hnz : ¬ (p : ℤ) ∣ z) (hnf : ¬ (p : ℤ) ∣ f)
    (he : z * (V ^ k * (-U) ^ (k + 1)) = e * f) :
    padicValInt p e = k * padicValInt p V + (k + 1) * padicValInt p U := by
  have h₁ := pow_ne_zero k hv
  have h₂ := pow_ne_zero (k + 1) (neg_ne_zero.mpr hu)
  have h₃ : e * f ≠ 0 := by rw [← he]; exact mul_ne_zero hz (mul_ne_zero h₁ h₂)
  have h₄ : padicValInt p (-U) = padicValInt p U := by simp [padicValInt]
  have h := congrArg (padicValInt p) he
  rw [padicValInt.mul hz (mul_ne_zero h₁ h₂), padicValInt.mul h₁ h₂,
    padicValInt.mul (left_ne_zero_of_mul h₃) (right_ne_zero_of_mul h₃),
    val_power hv, val_power (neg_ne_zero.mpr hu), h₄, padicValInt.eq_zero_of_not_dvd hnz,
    padicValInt.eq_zero_of_not_dvd hnf, zero_add, add_zero] at h
  exact h.symm

theorem liftPair_valuation {p : ℕ} (hp : p.Prime) {q z U b : ℤ}
    (hu : U ≠ 0) (hv : q * z ≠ 0)
    (hpq : (p : ℤ) ∣ q) (hpz : ¬ (p : ℤ) ∣ z) (he : q * b ^ 2 - b = U * z)
    (k : ℕ) :
    let P := liftPair U (q * z) k
    padicValInt p (b * P.2 - P.1 * z) =
      k * padicValInt p (q * z) + (k + 1) * padicValInt p U := by
  intro P
  letI : Fact p.Prime := ⟨hp⟩
  have hunit : ¬ (p : ℤ) ∣ P.2 := by
    intro h
    obtain ⟨r, s, hr⟩ := liftPair_unit U (q * z) k
    have hh : (p : ℤ) ∣ (1 : ℤ) := by
      rw [← hr]
      exact dvd_add (dvd_mul_of_dvd_right (dvd_mul_of_dvd_left hpq z) r)
        (dvd_mul_of_dvd_right h s)
    exact hp.not_dvd_one (by exact_mod_cast hh)
  have hnf : ¬ (p : ℤ) ∣ P.2 - q * (b * P.2 + P.1 * z) :=
    fun h => hunit ((dvd_sub_left (dvd_mul_of_dvd_left hpq _)).mp h)
  apply valuation_of_product (right_ne_zero_of_mul hv) hu hv hpz hnf
  rw [← liftPair_form]
  exact error_product he P.1 P.2

end Brocard.Draft.Support
