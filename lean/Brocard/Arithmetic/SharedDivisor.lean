import Mathlib

/-!
Claim A6.6: if p divides t² − 1 and also the y-coordinate of the k-th power of
t + √(t² − 1), then p divides k.
-/

namespace Brocard

/-- The Pell element whose powers simultaneously encode T_k(t) and U_(k-1)(t). -/
def pellBase (t : ℤ) : Pell.Solution₁ (t^2 - 1) :=
  Pell.Solution₁.mk t 1 (by ring)

/-- Taking coordinates of a power in the quotient where the radicand vanishes.
The factor on the left lets the formula include the zeroth power. -/
theorem ramified_power {R : Type*} [CommRing R] (f : ℤ →+* R)
    {D : ℤ} (u : Pell.Solution₁ D) (hD : f D = 0) (k : ℕ) :
    f ((u^k).x) = f u.x ^ k ∧
    f u.x * f ((u^k).y) = (k : R) * f u.y * f u.x ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rcases ih with ⟨hx, hy⟩
    constructor
    · simp only [pow_succ u, pow_succ (f u.x), Pell.Solution₁.x_mul,
        map_add, map_mul, hD, zero_mul, add_zero, hx]
    · simp only [pow_succ u, pow_succ (f u.x), Pell.Solution₁.y_mul,
        map_add, map_mul, hx, Nat.cast_succ]
      linear_combination (f u.x) * hy

/-- Specializing to the Chebyshev parametrization gives the ramified
prime exception in the mass proof. -/
theorem chebyshev_reduction {R : Type*} [CommRing R] (f : ℤ →+* R)
    (t : ℤ) (ht : f t ^ 2 = 1) (k : ℕ) :
    f (((pellBase t)^k).x) = f t ^ k ∧
    f t * f (((pellBase t)^k).y) = (k : R) * f t ^ k := by
  have hD : f (t^2 - 1) = 0 := by rw [map_sub, map_pow, map_one, ht, sub_self]
  simpa only [pellBase, Pell.Solution₁.x_mk, Pell.Solution₁.y_mk, map_one, mul_one]
    using ramified_power f (pellBase t) hD k

/-- Any positive modulus shared by t²−1 and the Chebyshev coefficient divides the index. -/
theorem shared_divisor_divides_index (p k : ℕ) (t : ℤ)
    (hD : (p : ℤ) ∣ t^2 - 1)
    (hy : (p : ℤ) ∣ ((pellBase t)^k).y) : p ∣ k := by
  have h := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hD
  push_cast at h
  have ht : (t : ZMod p)^2 = 1 := sub_eq_zero.mp h
  have hrow := (chebyshev_reduction (Int.castRingHom (ZMod p)) t ht k).2
  have hcoef := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hy
  change (t : ZMod p) * ((((pellBase t)^k).y : ℤ) : ZMod p) = (k : ZMod p) * (t : ZMod p)^k at hrow
  rw [hcoef, mul_zero] at hrow
  apply (ZMod.natCast_eq_zero_iff k p).mp
  calc
    (k : ZMod p) = (k : ZMod p) * ((t : ZMod p)^2)^k := by rw [ht, one_pow, mul_one]
    _ = ((k : ZMod p) * (t : ZMod p)^k) * (t : ZMod p)^k := by rw [pow_two, mul_pow, mul_assoc]
    _ = 0 := by rw [← hrow, zero_mul]

end Brocard
