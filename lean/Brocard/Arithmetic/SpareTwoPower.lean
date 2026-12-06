import Mathlib

/-!
Claim A10.10: for n ≥ 32 and 0 < a ≤ n, 16a divides n!.
-/

namespace Brocard.WilsonEdges

/-- A factorial gives four extra binary digits at every integer up to its index. -/
theorem sixteen_mul_dvd {n a : ℕ} (hn : 32 ≤ n) (ha : 0 < a) (hu : a ≤ n) :
    16*a ∣ n.factorial := by
  by_cases hs : a ≤ 16
  · have h1 := Nat.mul_dvd_mul (Nat.dvd_factorial (by decide : 0 < 16) (le_refl 16))
      (Nat.dvd_factorial ha (le_refl a))
    exact (h1.trans (Nat.factorial_mul_factorial_dvd_factorial_add 16 a)).trans
      (Nat.factorial_dvd_factorial (by omega))
  · obtain ⟨b,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (ne_of_gt ha)
    apply dvd_trans _ (Nat.factorial_dvd_factorial hu)
    rw [Nat.factorial_succ, Nat.mul_comm 16]
    exact Nat.mul_dvd_mul_left _ (Nat.dvd_factorial (by decide) (by omega))

theorem factorial_two_precision {n a : ℕ} (hn : 32 ≤ n) (ha : 0<a) (hu : a≤n) :
    2^(padicValNat 2 a+4) ∣ n.factorial := by
  rw [pow_add, Nat.mul_comm]
  exact (Nat.mul_dvd_mul_left 16 (pow_padicValNat_dvd : 2^(padicValNat 2 a) ∣ a)).trans
    (sixteen_mul_dvd hn ha hu)

end Brocard.WilsonEdges
