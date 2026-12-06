import Mathlib

/-!
Claim R3.16: a composite N ≥ 9 divides (N−1)!/4.
-/

namespace Brocard.RootTransport

private theorem four_mul_large_factor {a b : ℕ} (ha : 2 ≤ a) (hb : 5 ≤ b) :
    4*(a*b) ∣ (a*b-1).factorial := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : b ≠ 0)
  have hd := Nat.dvd_factorial (by decide : 0 < 4) (by omega : 4 ≤ j)
  have hb4 : 4*(j+1) ∣ (j+1).factorial := by
    rw [Nat.factorial_succ, Nat.mul_comm 4 (j+1)]
    exact Nat.mul_dvd_mul_left _ hd
  have hd2 := Nat.mul_dvd_mul (Nat.dvd_factorial (by omega : 0 < a) (le_refl a)) hb4
  have hs : a+(j+1) ≤ a*(j+1)-1 := by
    have h := Nat.mul_le_mul_right j ha
    rw [Nat.mul_add]
    omega
  have htrans := hd2.trans ((Nat.factorial_mul_factorial_dvd_factorial_add _ _).trans
      (Nat.factorial_dvd_factorial hs))
  simpa only [Nat.succ_eq_add_one, Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using htrans

/-- Every actual composite step N≥9 satisfies N | (N−1)!/4. This justifies
    the single-digit law for all such steps, without a parity exception. -/
theorem composite_step {N : ℕ} (hN : 9 ≤ N) (hc : ¬N.Prime) :
    N ∣ (N-1).factorial / 4 := by
  have d4 := Nat.dvd_factorial (by decide : 0 < 4) (by omega : 4 ≤ N-1)
  apply (Nat.dvd_div_iff_mul_dvd d4).mpr
  obtain ⟨a,b,ha,hb,hab⟩ := (Nat.not_prime_iff_exists_mul_eq (by omega : 2 ≤ N)).mp hc
  have ha2 : 2 ≤ a := by
    by_contra! q
    interval_cases a <;> simp_all
  have hb2 : 2 ≤ b := by
    by_contra! q
    interval_cases b <;> simp_all
  subst N
  by_cases hb5 : 5 ≤ b
  · simpa [Nat.mul_comm 4] using four_mul_large_factor ha2 hb5
  by_cases ha5 : 5 ≤ a
  · simpa [Nat.mul_comm] using four_mul_large_factor hb2 ha5
  interval_cases a <;> interval_cases b <;> first | decide | omega

end Brocard.RootTransport
