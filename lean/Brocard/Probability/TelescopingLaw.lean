import Mathlib

/-!
Claim I1.3: the law with mass 1/(n(n+1)) leaves 1/(K+1) beyond K; the known solutions carry
mass 17/168 (indices) and 11557/281160 (roots).
-/

namespace Brocard.Sampling

/-- Mass at n of the telescoping law on positive integers. -/
def telWeight (n : ℕ) : ℚ := 1 / ((n:ℚ) * ((n:ℚ)+1))

/-- Exact finite normalization, giving an unobserved mass of 1/(K+1). -/
theorem telWeight_partial (K : ℕ) :
    (∑ j ∈ Finset.range K, telWeight (j+1)) = 1-1/((K:ℚ)+1) := by
  induction K with
  | zero => norm_num
  | succ K ih =>
    rw [Finset.sum_range_succ, ih]
    simp only [telWeight, Nat.cast_succ]
    have hK : (0:ℚ) ≤ K := by positivity
    have h1 : (K:ℚ)+1 ≠ 0 := by linarith
    have h2 : (K:ℚ)+1+1 ≠ 0 := by linarith
    field_simp
    ring

/-- Unconditional contributions of the three observed indices and roots. -/
theorem known_tel_masses :
    telWeight 4+telWeight 5+telWeight 7 = 17/168 ∧
    telWeight 5+telWeight 11+telWeight 71 = 11557/281160 := by
  norm_num [telWeight]

end Brocard.Sampling
