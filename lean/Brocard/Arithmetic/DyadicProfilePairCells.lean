import Brocard.Arithmetic.DyadicProfilePairResidue

/-! Claim A11.11: quotient cells for the common squarefree-kernel support. -/

namespace Brocard.Dyadic

/-- Exact integer cells for the common prime support of the two squarefree
factorial kernels. The strict upper inequality corresponds to an open lower
endpoint for the prime itself. -/
theorem pair_odd_iff_quotient_cells {p n : ℕ} (hp : p.Prime)
    (hb : 2 * n < p ^ 2) :
    (n.factorial.factorization p % 2 = 1 ∧
      (2 * n).factorial.factorization p % 2 = 1) ↔
      ∃ j : ℕ, (4 * j + 3) * p ≤ 2 * n ∧ 2 * n < (4 * j + 4) * p := by
  rw [pair_odd_iff_residue_three hp hb]
  constructor
  · intro h
    have hq : (2 * n) / p = 4 * (((2 * n) / p) / 4) + 3 := by omega
    have hlo := Nat.div_mul_le_self (2 * n) p
    have hhi := Nat.lt_mul_div_succ (2 * n) hp.pos
    rw [hq] at hlo hhi
    refine ⟨((2 * n) / p) / 4, hlo, ?_⟩
    simpa only [Nat.mul_comm, Nat.add_assoc] using hhi
  · rintro ⟨j, hl, hu⟩
    have hq : (2 * n) / p = 4 * j + 3 :=
      Nat.div_eq_of_lt_le (by simpa only [Nat.mul_comm] using hl)
        (by simpa only [Nat.mul_comm, Nat.add_assoc] using hu)
    rw [hq]
    omega

end Brocard.Dyadic
