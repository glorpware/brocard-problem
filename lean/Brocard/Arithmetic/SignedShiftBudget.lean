import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Claim A10.59 (the divisibility step of A10.55). The factorial supplies the entire divisibility budget for
lifting the two special positive shifts throughout the signed window.
-/

namespace Brocard.RootShift

/-- If `u² ≤ n` and `8 ≤ n`, every prime through `n` can be included
along with `(4u)²` in the factorial. This includes primes dividing `4u`. -/
theorem signed_shift_budget {n u q : ℕ} (hn : 8 ≤ n) (hu : 1 ≤ u)
    (hs : u ^ 2 ≤ n) (hq : q.Prime) (hqn : q ≤ n) :
    (4 * u) ^ 2 * q ∣ n.factorial := by
  -- Use one extra factorial for primes that already divide the square.
  have budget : ∃ b : ℕ, (4 * u) ^ 2 * b ∣ n.factorial ∧ (q ∣ 4 * u → q ∣ b) := by
    by_cases hsmall : u ≤ 4
    · refine ⟨6, ?_, ?_⟩
      · apply dvd_trans _ (Nat.factorial_dvd_factorial (max_le hn hs))
        interval_cases u <;> decide
      · intro hd
        have hle : q ≤ 4 := by
          rcases hq.dvd_mul.mp hd with h | h
          · exact Nat.le_of_dvd (by decide) h
          · exact (Nat.le_of_dvd hu h).trans hsmall
        have hlo := hq.two_le
        interval_cases q
        · decide
        · decide
        · exact absurd hq (by decide)
    · have hlarge : 5 ≤ u := by omega
      refine ⟨u.factorial, ?_, ?_⟩
      · have hd := Nat.dvd_factorial hu (le_refl u)
        have h2 := (Nat.mul_dvd_mul hd hd).trans
          (Nat.factorial_mul_factorial_dvd_factorial_add u u)
        have h3 := (Nat.mul_dvd_mul h2 (dvd_refl u.factorial)).trans
          (Nat.factorial_mul_factorial_dvd_factorial_add (u + u) u)
        have h16 : 16 ∣ Nat.factorial 6 := by decide
        have hsize : 6 + (u + u + u) ≤ n := by nlinarith
        rw [show (4 * u) ^ 2 * u.factorial = 16 * (u * u * u.factorial) by ring]
        exact ((Nat.mul_dvd_mul h16 h3).trans
          (Nat.factorial_mul_factorial_dvd_factorial_add 6 (u + u + u))).trans
          (Nat.factorial_dvd_factorial hsize)
      · intro hd
        apply Nat.dvd_factorial hq.pos
        rcases hq.dvd_mul.mp hd with h | h
        · exact (Nat.le_of_dvd (by decide : 0 < 4) h).trans (by omega)
        · exact Nat.le_of_dvd hu h
  obtain ⟨b, hb, hbad⟩ := budget
  by_cases hdiv : q ∣ 4 * u
  · exact (Nat.mul_dvd_mul_left _ (hbad hdiv)).trans hb
  · have hcop := (hq.coprime_iff_not_dvd.mpr hdiv).symm.pow_left 2
    exact hcop.mul_dvd_of_dvd_of_dvd ((dvd_mul_right _ b).trans hb)
      (Nat.dvd_factorial hq.pos hqn)

end Brocard.RootShift
