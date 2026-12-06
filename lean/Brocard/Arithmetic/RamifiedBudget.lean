import Mathlib

/-!
Claim A10.5: if the prime p has an odd exponent in u > 0 and n! = (w² + u)·t with p not
dividing t, then v_p(n!) ≤ v_p(u). A helper adds: if moreover p ≥ 3, v_p(n!) ≤ e with e >
0 and p^e ≤ n, then e = 1 and n < 2p.
-/

namespace Brocard.RootShift

/-- When a nonzero offset has odd p-adic valuation, a square added to
it can never increase that valuation. -/
theorem odd_val_square_add {p w u : ℕ} [Fact p.Prime] (hu : 0<u)
    (ho : Odd (padicValNat p u)) :
    padicValNat p (w^2+u) ≤ padicValNat p u := by
  by_cases hw : w=0
  · simp [hw]
  have hq := @padicValRat.add_eq_min p _ (w^2 : ℚ) (u : ℚ)
  have hwq : 0<(w:ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hw
  have huq : 0<(u:ℚ) := by exact_mod_cast hu
  have hv : padicValRat p ((w:ℚ)^2) ≠ padicValRat p (u:ℚ) := by
    rw [padicValRat.pow (ne_of_gt hwq), padicValRat.of_nat, padicValRat.of_nat]
    obtain ⟨j,hj⟩ := ho
    omega
  have h := hq (by positivity) (by positivity) (ne_of_gt huq) hv
  have hh : padicValRat p ((w:ℚ)^2+(u:ℚ)) ≤ padicValRat p (u:ℚ) := h.trans_le (min_le_right _ _)
  have hc : (((w^2+u:ℕ):ℚ))=(w:ℚ)^2+(u:ℚ) := by push_cast; rfl
  rw [←hc, padicValRat.of_nat, padicValRat.of_nat] at hh
  exact_mod_cast hh

/-- A ramified branch survives only if the factorial valuation is small
enough. The complementary unit factor carries none of this prime. -/
theorem ramified_valuation_budget {p n w u t : ℕ} [Fact p.Prime] (hu : 0<u)
    (ht : t≠0) (hcop : ¬p ∣ t) (ho : Odd (padicValNat p u))
    (hF : n.factorial=(w^2+u)*t) : padicValNat p n.factorial ≤ padicValNat p u := by
  rw [hF,padicValNat.mul (by positivity) ht, padicValNat.eq_zero_of_not_dvd hcop, add_zero]
  exact odd_val_square_add hu ho

/-- At an odd ramified prime with an admissible valuation budget, its first
power is the only possibility and the prime exceeds half the index. -/
theorem upper_half_of_budget {p e n : ℕ} [Fact p.Prime] (hp : 3≤p) (he : 0<e)
    (hpn : p^e≤n) (hE : padicValNat p n.factorial≤e) : e=1 ∧ n<2*p := by
  have hval : n/p ≤ padicValNat p n.factorial := by
    have hh := padicValNat_factorial_mul (p:=p) (n/p)
    rw [padicValNat_mul_div_factorial] at hh
    omega
  have hsmall : n < p*(e+1) := by
    have hd : n / p < e+1 := by omega
    simpa [Nat.mul_comm] using (Nat.div_lt_iff_lt_mul (by omega : 0<p)).mp hd
  have hpow : ∀ k : ℕ, k+3 ≤ p^(k+1) := by
    intro k
    induction k with
    | zero => simpa using hp
    | succ k ih =>
      rw [pow_succ]
      nlinarith [Nat.mul_le_mul ih hp]
  have h1 : e=1 := by
    by_contra hn
    obtain ⟨k,hk⟩ : ∃ k, e=k+2 := ⟨e-2, by omega⟩
    rw [hk, pow_succ] at hpn
    have hh := Nat.mul_le_mul_right p (hpow k)
    rw [show k+3=(k+2)+1 by omega, Nat.mul_comm _ p, ←hk] at hh
    omega
  exact ⟨h1, by simpa [h1,Nat.mul_comm] using hsmall⟩

end Brocard.RootShift
