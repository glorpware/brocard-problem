import Mathlib

/-!
Claim W1.10, arithmetic helper. A tree of modular block products
computes the corresponding factorial residue with a bounded depth.

Uncompiled draft. The leaves have length zero or one. The concrete
checks in the companion file use only natural-number kernel reduction.
-/

set_option autoImplicit false

namespace Brocard.Draft.ShortBlocks

/-- Multiply the next n factors, splitting before the multiplications.
With n ≤ 2^depth every leaf contains at most one factor. -/
def segment (p : ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, s, n => if n = 0 then 1 else s + 1
  | d + 1, s, n =>
    segment p d s (n / 2) * segment p d (s + n / 2) (n - n / 2) % p

theorem segment_sound (p depth s n : ℕ) (hn : n ≤ 2 ^ depth) :
    s.factorial * segment p depth s n ≡ (s + n).factorial [MOD p] := by
  induction depth generalizing s n with
  | zero =>
    rw [pow_zero] at hn
    rcases (show n = 0 ∨ n = 1 by omega) with rfl | rfl
    · simp [segment, Nat.ModEq]
    · simp [segment, Nat.ModEq, Nat.factorial_succ, mul_comm]
  | succ d ih =>
    rw [pow_succ] at hn
    have hl : n / 2 ≤ 2 ^ d := by omega
    have hr : n - n / 2 ≤ 2 ^ d := by omega
    rw [segment]
    refine ((Nat.mod_modEq _ p).mul_left s.factorial).trans ?_
    rw [← Nat.mul_assoc]
    refine ((ih s _ hl).mul_right _).trans ?_
    simpa only [show s + n / 2 + (n - n / 2) = s + n by omega] using
      ih (s + n / 2) _ hr

/-- At start zero the product directly represents the factorial. -/
theorem segment_factorial {n depth : ℕ} (p : ℕ) (hn : n ≤ 2 ^ depth) :
    segment p depth 0 n ≡ n.factorial [MOD p] := by
  simpa only [Nat.factorial_zero, one_mul, zero_add] using segment_sound p depth 0 n hn

/-- A unit linear coefficient pins down the starting index in the nonzero row. -/
theorem start_eq {p a b i x : ℕ} (hi : i < p) (hx : x < p)
    (hc : p.gcd a = 1) (h : p ∣ a * i + b) (h' : p ∣ a * x + b) : i = x := by
  have he := h.modEq_zero_nat.trans h'.zero_modEq_nat
  have hm := Nat.ModEq.cancel_left_of_coprime hc (Nat.ModEq.add_right_cancel' b he)
  exact hm.eq_of_lt_of_lt hi hx

/-- Check only the one forced starting factorial, at a chosen depth. -/
theorem exclude_start {p a b i : ℕ} (x depth : ℕ)
    (h : p ∣ a * i + b) (hi : i < p) (hf : p ∣ i.factorial + 1)
    (hx : x < p) (hc : p.gcd a = 1) (hr : p ∣ a * x + b)
    (hn : x ≤ 2 ^ depth) (ht : (segment p depth 0 x + 1) % p ≠ 0) : False := by
  have e := start_eq hi hx hc h hr
  subst i
  have hmod := ((segment_factorial p hn).add_right 1).trans hf.modEq_zero_nat
  exact ht (Nat.dvd_iff_mod_eq_zero.mp (Nat.modEq_zero_iff_dvd.mp hmod))

end Brocard.Draft.ShortBlocks
