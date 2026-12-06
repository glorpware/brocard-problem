import Mathlib
import Brocard.Arithmetic.SimpleBranchLifts

/-!
Claim H1.2: if x² = b·n! + d·t² with t ≥ 1, 3t ≤ n and p ≤ n prime, then d is a square
modulo p.
-/

namespace Brocard.FactorialWindow

/-- If a square is shifted by d*t², a full power t²p in the factorial
allows t to be cancelled even when p divides t. -/
theorem cancel_square_block {t p : ℕ} {F x d : ℤ} (ht : 0<t) (hd : (t:ℤ)^2*p ∣ F)
    (h : x^2 = F+d*(t:ℤ)^2) : IsSquare (d : ZMod p) := by
  obtain ⟨k,hk⟩ := hd
  rw [hk] at h
  have hdiv : (t:ℤ)^2 ∣ x^2 := ⟨(p:ℤ)*k+d, by linear_combination h⟩
  obtain ⟨y,hy⟩ := (Int.pow_dvd_pow_iff two_ne_zero).mp hdiv
  have ht0 : (t:ℤ)^2 ≠ 0 := by positivity
  have yeq : y^2=(p:ℤ)*k+d := by
    apply mul_left_cancel₀ ht0
    rw [hy] at h
    linear_combination h
  have he := congrArg (Int.castRingHom (ZMod p)) yeq
  change ((y^2 : ℤ) : ZMod p) = (((p:ℤ)*k+d : ℤ) : ZMod p) at he
  push_cast at he
  simp only [ZMod.natCast_self, zero_mul, zero_add] at he
  exact (isSquare_iff_exists_sq _).mpr ⟨y,he.symm⟩

theorem kernel_square_mod {n p t : ℕ} {x d : ℤ} (hp : p.Prime) (hle : p≤n)
    (ht : 0<t) (hsize : 3*t≤n) (h : x^2=(n.factorial:ℤ)+d*(t:ℤ)^2) :
    IsSquare (d : ZMod p) := by
  have hd := Brocard.RootShift.factorial_lift_budget hp ht hsize hle
  exact cancel_square_block ht (by exact_mod_cast hd) h

/-- Normalizing the square part also works against every multiple of the factorial. -/
theorem kernel_square_mod_multiple {n p t : ℕ} {x d b : ℤ} (hp : p.Prime)
    (hle : p≤n) (ht : 0<t) (hsize : 3*t≤n)
    (h : x^2=b*(n.factorial:ℤ)+d*(t:ℤ)^2) : IsSquare (d : ZMod p) := by
  have hd := Brocard.RootShift.factorial_lift_budget hp ht hsize hle
  have hz : (t:ℤ)^2*p ∣ (n.factorial:ℤ) := by exact_mod_cast hd
  exact cancel_square_block ht (dvd_mul_of_dvd_right hz b) h

end Brocard.FactorialWindow
