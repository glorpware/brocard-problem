import Mathlib

/-!
Claim E3.153. On restricting a low-rank rectangle to the same
selection on both sides, the side with many primes forces the
opposite selected tail to be small.

Uncompiled draft. The two quantitative implications are inputs
from the inverse rank estimate. Either indexed set can be larger.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

theorem selected_rectangle {ι I J : Type*} [Fintype ι] [Fintype I] [Fintype J]
    (A : Matrix ι J (ZMod 2)) (f : I → ι)
    {b H : ℕ} {u v e : ℝ} (hs : 2 * b ≤ Fintype.card I + Fintype.card J)
    (hr : A.rank ≤ H)
    (hp : (A.submatrix f (Equiv.refl J)).rank ≤ H → b ≤ Fintype.card I → v ≤ e)
    (hq : (A.submatrix f (Equiv.refl J)).rank ≤ H → b ≤ Fintype.card J → u ≤ e) :
    (b ≤ Fintype.card I ∧ v ≤ e) ∨ (b ≤ Fintype.card J ∧ u ≤ e) := by
  have hs' := (Matrix.rank_submatrix_le f (Equiv.refl J) A).trans hr
  by_cases hi : b ≤ Fintype.card I
  · exact Or.inl ⟨hi, hp hs' hi⟩
  · have hj : b ≤ Fintype.card J := by omega
    exact Or.inr ⟨hj, hq hs' hj⟩

end Brocard.Draft.CrossResidue
