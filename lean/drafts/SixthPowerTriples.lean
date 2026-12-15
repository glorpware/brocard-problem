import drafts.PowerBlockRoots

/-!
Claim W1.16, exceptional case. If m is positive and divisible by six,
there are arbitrarily large starts x and primes p > x+2 for which
the mth powers of the factorials at x, x+1 and x+2 are equal modulo p.

Uncompiled draft. These are unit residues since all indices are below p.
The common residue is not prescribed.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

private theorem large_root (B : ℕ) :
    ∃ p : ℕ, p.Prime ∧ ∃ z : ZMod p, B + 1 < z.val ∧ z ^ 2 + z + 1 = 0 := by
  let T := (B + 1) ^ 2 + (B + 1) + 1
  have hT := Nat.factorial_pos T
  obtain ⟨p, hp, hd⟩ := Nat.exists_prime_and_dvd
    (show T.factorial ^ 2 + T.factorial + 1 ≠ 1 by omega)
  letI : Fact p.Prime := ⟨hp⟩
  let z := (T.factorial : ZMod p)
  have he : z ^ 2 + z + 1 = 0 := by
    simpa only [Nat.cast_add, Nat.cast_pow, Nat.cast_one] using
      (ZMod.natCast_eq_zero_iff _ _).mpr hd
  have hpT : T < p := by
    by_contra! h
    have hz : z = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr (hp.dvd_factorial.mpr h)
    simp [hz] at he
  refine ⟨p, hp, z, ?_, he⟩
  have hd' : p ∣ z.val ^ 2 + z.val + 1 := by
    rw [← ZMod.natCast_eq_zero_iff, Nat.cast_add, Nat.cast_add, Nat.cast_pow,
      ZMod.natCast_zmod_val, Nat.cast_one]
    exact he
  have hb := Nat.le_of_dvd (Nat.succ_pos _) hd'
  by_contra! h
  have hle : z.val ^ 2 + z.val + 1 ≤ (B + 1) ^ 2 + (B + 1) + 1 := by gcongr
  exact hpT.not_ge (hb.trans hle)

/-- There is no uniform cutoff for these adjacent triples of powers. -/
theorem arbitrarily_late_triple {m : ℕ} (hm : 0 < m) (hm6 : 6 ∣ m) (B : ℕ) :
    ∃ p x : ℕ, p.Prime ∧ B < x ∧ x + 2 < p ∧
      (x.factorial : ZMod p) ^ m = ((x + 1).factorial : ZMod p) ^ m ∧
      ((x + 1).factorial : ZMod p) ^ m = ((x + 2).factorial : ZMod p) ^ m := by
  obtain ⟨p, hp, z, hz, he⟩ := large_root B
  letI : Fact p.Prime := ⟨hp⟩
  obtain ⟨hl, hr⟩ := sixth_pair he hm6
  let x := z.val - 1
  have hx : x + 1 = z.val := by dsimp [x]; omega
  have h₁ : ((x + 1 : ℕ) : ZMod p) = z := by rw [hx, ZMod.natCast_zmod_val]
  have h₂ : ((x + 2 : ℕ) : ZMod p) = z + 1 := by
    rw [show x + 2 = x + 1 + 1 by omega, Nat.cast_add, h₁, Nat.cast_one]
  have hp' : x + 2 < p := by
    have hv := ZMod.val_lt z
    by_contra! h
    have heq : x + 2 = p := by omega
    rw [heq, ZMod.natCast_self] at h₂
    rw [← h₂, zero_pow hm.ne'] at hr
    exact zero_ne_one hr
  refine ⟨p, x, hp, by omega, hp', ?_, ?_⟩
  · rw [Nat.factorial_succ x, Nat.cast_mul, h₁, mul_pow, hl, one_mul]
  · rw [Nat.factorial_succ (x + 1), Nat.cast_mul, h₂, mul_pow, hr, one_mul]

end Brocard.Draft.FactorialGaps
