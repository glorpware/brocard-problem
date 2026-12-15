import Mathlib

/-!
Claim E3.134. For odd m not divisible by seven, 4096^m is
one modulo 65 and minus one modulo 17. Its difference from
one contains exactly one factor of seven. The indicated
Legendre symbols at five and seventeen are both negative.

Uncompiled draft. These arithmetic witnesses supply the
two blocks. The descent and orthogonal lift are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Finset

theorem power_witness {m : ℕ} (ho : Odd m) (h : ¬7 ∣ m) :
    (4096 : ZMod 65)^m = 1 ∧ (4096 : ZMod 17)^m = -1 ∧
      7 ∣ (4096 : ℕ)^m - 1 ∧ ¬49 ∣ (4096 : ℕ)^m - 1 := by
  let s := ∑ i ∈ range m, (4096 : ℕ)^i
  have he : s * 4095 = (4096 : ℕ)^m - 1 :=
    geom_sum_mul_of_one_le (show (1 : ℕ) ≤ 4096 by decide) m
  have hs : (s : ZMod 7) = (m : ZMod 7) := by
    simp only [s, Nat.cast_sum, Nat.cast_pow, Nat.cast_ofNat,
      show (4096 : ZMod 7) = 1 by decide, one_pow, sum_const, card_range,
      nsmul_eq_mul, mul_one]
  have hn : ¬7 ∣ s := by
    rwa [← ZMod.natCast_eq_zero_iff, hs, ZMod.natCast_eq_zero_iff]
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [show (4096 : ZMod 65) = 1 by decide, one_pow]
  · rw [show (4096 : ZMod 17) = -1 by decide, ho.neg_one_pow]
  · rw [← he]
    exact dvd_mul_of_dvd_right (by decide : (7 : ℕ) ∣ 4095) s
  · rw [← he]
    omega

private instance : Fact (Nat.Prime 5) := ⟨by norm_num⟩
private instance : Fact (Nat.Prime 17) := ⟨by norm_num⟩

theorem power_symbols : legendreSym 5 2 = -1 ∧ legendreSym 17 65 = -1 := by
  constructor <;> norm_num

end Brocard.Draft.Frey
