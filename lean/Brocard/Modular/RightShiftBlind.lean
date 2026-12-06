import Mathlib
import Brocard.Modular.HalfFactorial

/-!
Claim B7.3: for a prime p = 2h + 1 ≡ 1 (mod 4), (h + 3)! + 1 is a square modulo every power
of p.
-/

namespace Brocard.HalfWilson

/-- The reflected third shift is blind for every p=1 modulo 4:
the actual residue has the square root (5+3H)/4. -/
theorem third_right_square_unit {h p : ℕ} [Fact p.Prime] (hp : p=2*h+1)
    (hc : p%4=1) : ∃ r : ZMod p, ((h+3).factorial : ZMod p)+1=r^2 ∧ r≠0 := by
  let H : ZMod p := h.factorial
  have hH := signed_half_factorial hp
  have he : Even h := ⟨h/2, by omega⟩
  rw [he.neg_one_pow, one_mul] at hH
  change H^2= -1 at hH
  have hz := midpoint_zero hp
  have f : 8*((h+3).factorial : ZMod p)=15*H := by
    dsimp [H]
    simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ]
    linear_combination (4*(h:ZMod p)^2+22*(h:ZMod p)+33)*H*hz
  have h2 : (2:ZMod p)≠0 := by
    change ((2:ℕ):ZMod p)≠0
    intro e
    have ht := (Fact.out : Nat.Prime p).two_le
    exact (Nat.not_dvd_of_pos_of_lt (by decide : 0<2) (by omega : 2<p)) ((ZMod.natCast_eq_zero_iff 2 p).mp e)
  have h4 : (4:ZMod p)≠0 := by
    rw [show (4:ZMod p) = 2*2 by norm_num]
    exact mul_ne_zero h2 h2
  refine ⟨(5+3*H)/4, ?_, ?_⟩
  · field_simp
    linear_combination 2*f - 9*hH
  · apply div_ne_zero _ h4
    by_cases hp17 : p=17
    · subst p
      have hh : h=8 := by omega
      subst h
      change 5+3*(Nat.factorial 8 : ZMod 17) ≠ 0
      intro hz17
      have hz17' : ((5+3*Nat.factorial 8 : ℕ) : ZMod 17)=0 := by
        push_cast
        exact hz17
      exact (by decide : ¬17 ∣ 5+3*Nat.factorial 8)
        ((ZMod.natCast_eq_zero_iff _ _).mp hz17')
    · letI : Fact (Nat.Prime 17) := ⟨by decide⟩
      have h17 : (17 : ZMod p) ≠ 0 := ZMod.prime_ne_zero p 17 hp17
      intro zero
      apply mul_ne_zero h2 h17
      linear_combination (5-3*H)*zero + 9*hH

/-- Discarding the nonzero condition gives the base prime square. -/
theorem third_right_is_square {h p : ℕ} [Fact p.Prime] (hp : p=2*h+1)
    (hc : p%4=1) : IsSquare (((h+3).factorial : ZMod p)+1) := by
  obtain ⟨r, hr, _⟩ := third_right_square_unit hp hc
  exact ⟨r, by simpa only [pow_two] using hr⟩

/-- A square with nonzero derivative at an odd prime lifts through all powers.
The chosen integer root keeps its original residue as the precision increases. -/
theorem lift_square_unit {p : ℕ} [Fact p.Prime] (hp2 : (2 : ZMod p) ≠ 0)
    (A : ℤ) (r : ZMod p) (hr : r≠0) (hA : (A : ZMod p)=r^2)
    (k : ℕ) : ∃ x : ℤ, (p : ℤ)^(k+1) ∣ A-x^2 ∧ (x : ZMod p)=r := by
  induction k with
  | zero =>
    refine ⟨(r.val : ℤ), ?_, by simp⟩
    simp only [Nat.zero_add, pow_one]
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
    simp [hA]
  | succ k ih =>
    obtain ⟨x, ⟨c, he⟩, hx⟩ := ih
    let t : ℤ := (((c : ZMod p)/(2*(x : ZMod p))).val : ℕ)
    have ht : (t : ZMod p)*(2*(x : ZMod p))=c := by
      simp [t, mul_ne_zero hp2 (hx ▸ hr)]
    have hd : (p : ℤ) ∣ c-2*x*t := by
      apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
      push_cast
      linear_combination -ht
    obtain ⟨d, hd⟩ := hd
    refine ⟨x+(p : ℤ)^(k+1)*t, ⟨d-(p : ℤ)^k*t^2, ?_⟩, ?_⟩
    · simp only [pow_succ] at he ⊢
      linear_combination he + ((p : ℤ)^k*p)*hd
    · simp [pow_succ, hx]

/-- For each prime p=2h+1 congruent to 1 modulo 4, the actual factorial
(h+3)!+1 is a square modulo p^(k+1) for every k, including p=5 and p=17. -/
theorem third_right_all_prime_powers {h p : ℕ} [Fact p.Prime] (hp : p=2*h+1)
    (hc : p%4=1) (k : ℕ) : IsSquare (((h+3).factorial : ZMod (p^(k+1)))+1) := by
  obtain ⟨r, hrA, hr⟩ := third_right_square_unit hp hc
  have ht := (Fact.out : Nat.Prime p).two_le
  have h2 : (2 : ZMod p)≠0 := by
    intro e
    exact (Nat.not_dvd_of_pos_of_lt (by decide : 0<2) (by omega : 2<p))
      ((ZMod.natCast_eq_zero_iff 2 p).mp e)
  let A : ℤ := (h+3).factorial+1
  have hA : (A : ZMod p)=r^2 := by simpa [A] using hrA
  obtain ⟨x, hdiv, _⟩ := lift_square_unit h2 A r hr hA k
  have hdiv' : ((p^(k+1) : ℕ) : ℤ) ∣ A-x^2 := by simpa using hdiv
  have hx := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hdiv'
  refine ⟨(x : ZMod (p^(k+1))), ?_⟩
  simpa only [A, Int.cast_sub, Int.cast_add, Int.cast_natCast, Int.cast_one,
    Int.cast_pow, Int.cast_mul, sub_eq_zero, pow_two] using hx

end Brocard.HalfWilson
