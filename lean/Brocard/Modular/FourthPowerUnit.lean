import Mathlib

/-!
Claim B8.9: let p divide t, t = k·c·r² and k²·U = t²(t² − 1) with k ≠ 0. Then −U ≡ c²r⁴
(mod p); if also p ≡ 1 (mod 4) and p does not divide r, then (−U)^((p−1)/4) is the
Legendre symbol (c/p).
-/

namespace Brocard.PrimeMatrix

/-- Strip the whole assigned prime power before reducing the factorial unit.
Here k is the p-part of t and c is the square class after that prime is stripped. -/
theorem assigned_fourth_unit {p : ℕ} [Fact p.Prime]
    {k U t c r : ℤ} (hk : k ≠ 0) (hp : (t : ZMod p) = 0)
    (hstrip : t = k*(c*r^2)) (hproduct : k^2*U = t^2*(t^2-1)) :
    -(U : ZMod p) = (c : ZMod p)^2*(r : ZMod p)^4 := by
  have he : k^2 * U = k^2 * ((c*r^2)^2*(t^2-1)) := by
    calc
      _ = t^2*(t^2-1) := hproduct
      _ = (k*(c*r^2))^2*(t^2-1) := by nth_rw 1 [hstrip]
      _ = _ := by ring
  have h := congrArg (Int.castRingHom (ZMod p)) (mul_left_cancel₀ (pow_ne_zero _ hk) he)
  change (U : ZMod p) = ((((c*r^2)^2*(t^2-1) : ℤ) : ZMod p)) at h
  push_cast at h
  simp only [hp, zero_pow (by decide : 2 ≠ 0), zero_sub, mul_neg, mul_one] at h
  linear_combination -h

/-- The fourth-power indicator of the known stripped factorial unit yields
a binary diagonal sign, by Euler's criterion and Fermat's theorem. -/
theorem quartic_diagonal {p : ℕ} [Fact p.Prime] (hp : p % 4 = 1)
    {A : ZMod p} {c r : ℤ} (hr : (r : ZMod p) ≠ 0)
    (hA : A = (c : ZMod p)^2*(r : ZMod p)^4) :
    A^(p/4) = (legendreSym p c : ZMod p) := by
  rw [hA, mul_pow, ← pow_mul, ← pow_mul, legendreSym.eq_pow]
  rw [show 2*(p/4)=p/2 by omega, show 4*(p/4)=p-1 by omega,
    ZMod.pow_card_sub_one_eq_one hr, mul_one]

end Brocard.PrimeMatrix
