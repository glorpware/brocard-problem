import Mathlib

/-!
Claim B8.1: at a prime p ≡ 1 (mod 4), if t = cr² and t² ≡ 1 (mod p) then c has Legendre
symbol 1.
-/

namespace Brocard.Descent

/-- At primes 1 modulo 4, both square roots of 1 are themselves squares. -/
theorem square_of_square_one {p : ℕ} [Fact p.Prime] (hp : p % 4 = 1)
    (t : ZMod p) (ht : t^2 = 1) : IsSquare t := by
  have h : (t-1)*(t+1) = 0 := by linear_combination ht
  rcases mul_eq_zero.mp h with h | h
  · rw [sub_eq_zero.mp h]
    exact ⟨1, by simp⟩
  · rw [eq_neg_of_add_eq_zero_left h]
    exact ZMod.exists_sq_eq_neg_one_iff.mpr (by omega)

/-- All candidate squarefree parts of the upper square root obey this
Legendre-symbol row whenever t²=1 mod p. -/
theorem root_class_row {p : ℕ} [Fact p.Prime] (hp : p % 4 = 1)
    (c r t : ℤ) (hcr : t = c * r^2) (ht : (t : ZMod p)^2 = 1) :
    legendreSym p c = 1 := by
  have hcast := congrArg (Int.castRingHom (ZMod p)) hcr
  change (t : ZMod p) = _ at hcast
  simp only [map_mul, map_pow, Int.coe_castRingHom] at hcast
  have ht0 : (t : ZMod p) ≠ 0 := by
    intro h
    simp [h] at ht
  have hr : (r : ZMod p) ≠ 0 := by
    intro h
    simp [h, ht0] at hcast
  have hc : (c : ZMod p) ≠ 0 := by
    intro h
    simp [h, ht0] at hcast
  obtain ⟨v, hv⟩ := square_of_square_one hp (t : ZMod p) ht
  apply (legendreSym.eq_one_iff p hc).2
  refine ⟨v / (r : ZMod p), ?_⟩
  field_simp
  linear_combination hcast.symm.trans hv

end Brocard.Descent
