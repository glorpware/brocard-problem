import Mathlib

/-!
Claim B7.5: ((2s − 1)!!)² + 4^s is a square exactly for s = 2 and s = 3.
-/

namespace Brocard.HalfWilson

/-- A natural shift has square Gaussian norm precisely at shifts two and three. -/
theorem square_norm_shifts (s : ℕ) :
    IsSquare (((2*s-1).doubleFactorial)^2+4^s) ↔ s=2 ∨ s=3 := by
  constructor
  · rintro ⟨t, ht⟩
    by_cases large : 5 ≤ s
    · have bound : 4^s ≤ 2*(2*s-1).doubleFactorial := by
        clear ht
        induction s, large using Nat.le_induction with
        | base => decide
        | succ k hk ih =>
          have ha : 2*(k+1)-1 = (2*k-1)+2 := by omega
          rw [pow_succ, ha, Nat.doubleFactorial_add_two]
          calc
            4^k*4 ≤ (2*(2*k-1).doubleFactorial)*4 := Nat.mul_le_mul_right 4 ih
            _ ≤ 2*((2*k-1+2)*(2*k-1).doubleFactorial) := by
              have h := Nat.mul_le_mul_right (2*k-1).doubleFactorial (show 4 ≤ 2*k-1+2 by omega)
              omega
      have hpos : 0 < 4^s := pow_pos (by decide) _
      by_cases hle : t ≤ (2*s-1).doubleFactorial
      · have hh := Nat.pow_le_pow_left hle 2
        rw [←pow_two] at ht
        omega
      · have hh := Nat.pow_le_pow_left (show (2*s-1).doubleFactorial+1 ≤ t by omega) 2
        nlinarith only [hh, ht, bound]
    · have gap (L N : ℕ) (lo : L^2 < N) (hi : N < (L+1)^2) : N ≠ t*t := by
        intro eq
        rcases le_or_gt t L with h | h
        · have hh := Nat.pow_le_pow_left h 2
          rw [←pow_two] at eq
          omega
        · have hh := Nat.pow_le_pow_left (show L+1 ≤ t by omega) 2
          rw [←pow_two] at eq
          omega
      have hs4 : s ≤ 4 := by omega
      interval_cases s
      · exact (gap 1 2 (by decide) (by decide) ht).elim
      · exact (gap 2 5 (by decide) (by decide) ht).elim
      · exact Or.inl rfl
      · exact Or.inr rfl
      · exact (gap 106 11281 (by decide) (by decide) ht).elim
  · rintro (rfl|rfl)
    · exact ⟨5, by decide⟩
    · exact ⟨17, by decide⟩

end Brocard.HalfWilson
