import Mathlib

/-!
Claim W1.16. Suppose that at distinct indices below a prime p, every
column of a square integer matrix evaluates to zero modulo a power
of p. The size of the matrix is at least the number of indices. The
power may depend on the index. The product of all these powers divides
the determinant.

Uncompiled draft. The inputs are the column evaluations of the reduced
multiplication matrix. Index the first r coefficients and the remaining
c coefficients separately to make the Vandermonde minor explicit.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset Matrix

private theorem row_factors {ι : Type} [Fintype ι] [DecidableEq ι]
    {p : ℤ} (U M : Matrix ι ι ℤ) (e : ι → ℕ) (hu : IsCoprime p U.det)
    (h : ∀ i j, p ^ e i ∣ (U * M) i j) :
    p ^ (∑ i, e i) ∣ M.det := by
  choose c hc using h
  let C : Matrix ι ι ℤ := Matrix.of c
  have he : U * M = diagonal (fun i => p ^ e i) * C := by
    ext i j
    rw [Matrix.diagonal_mul]
    exact hc i j
  have hd := congrArg Matrix.det he
  rw [det_mul, det_mul, det_diagonal, prod_pow_eq_pow_sum] at hd
  apply (hu.pow_left (m := ∑ i, e i)).dvd_of_dvd_mul_left
  exact ⟨C.det, hd⟩

/-- Distinct evaluation rows contribute their full precisions simultaneously. -/
theorem determinant_evaluations {p r c : ℕ} (hp : p.Prime)
    (z e : Fin r → ℕ) (hz : StrictMono z) (hzp : ∀ i, z i < p)
    (M : Matrix (Fin r ⊕ Fin c) (Fin r ⊕ Fin c) ℤ)
    (h : ∀ i j, (p : ℤ) ^ e i ∣
      (∑ t : Fin r, (z i : ℤ) ^ (t : ℕ) * M (.inl t) j) +
      (∑ t : Fin c, (z i : ℤ) ^ (r + (t : ℕ)) * M (.inr t) j)) :
    (p : ℤ) ^ (∑ i, e i) ∣ M.det := by
  let V := vandermonde (fun i => (z i : ℤ))
  let B : Matrix (Fin r) (Fin c) ℤ := Matrix.of fun i t => (z i : ℤ) ^ (r + (t : ℕ))
  let U := fromBlocks V B 0 (1 : Matrix (Fin c) (Fin c) ℤ)
  have hu : IsCoprime (p : ℤ) U.det := by
    dsimp only [U, V]
    rw [det_fromBlocks_zero₂₁, det_one, mul_one, det_vandermonde]
    refine IsCoprime.prod_right fun i _ => IsCoprime.prod_right fun j hj => ?_
    have hij := hz (mem_Ioi.mp hj)
    rw [← Nat.cast_sub hij.le, Nat.isCoprime_iff_coprime]
    exact hp.coprime_iff_not_dvd.mpr fun hd =>
      (not_le_of_gt (lt_of_le_of_lt (Nat.sub_le (z j) (z i)) (hzp j)))
        (Nat.le_of_dvd (Nat.sub_pos_of_lt hij) hd)
  let E : Fin r ⊕ Fin c → ℕ := Sum.elim e (fun _ => 0)
  have hr : ∀ i j, (p : ℤ) ^ E i ∣ (U * M) i j := by
    rintro (i | i) j
    · simp only [E, Sum.elim_inl, U, V, B, Matrix.mul_apply, Fintype.sum_sum_type,
        fromBlocks_apply₁₁, fromBlocks_apply₁₂, vandermonde_apply, Matrix.of_apply]
      exact h i j
    · simp [E]
  simpa [E, Fintype.sum_sum_type] using row_factors U M E hu hr

end Brocard.Draft.FactorialGaps
