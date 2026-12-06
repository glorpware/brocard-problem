import Mathlib
import Brocard.Modular.HalfFactorial

/-!
Claim B7.2: n! + 1 is not a square if 2n + 3 is a prime ≡ 7 (mod 12), or n > 0 and 2n + 5
is a prime ≡ 5 (mod 12).
-/

namespace Brocard.HalfWilson

private theorem nonsquare_three {p : ℕ} [Fact p.Prime]
    (hp : p%12=5 ∨ p%12=7) : ¬IsSquare (3 : ZMod p) := by
  letI : Fact (Nat.Prime 3) := ⟨by decide⟩
  rcases hp with h | h
  · have eq := ZMod.exists_sq_eq_prime_iff_of_mod_four_eq_one (p:=p) (q:=3) (by omega) (by decide)
    apply mt eq.mp
    rw [←ZMod.natCast_mod p 3, show p%3=2 by omega]
    decide
  · have eq := ZMod.exists_sq_eq_prime_iff_of_mod_four_eq_three (p:=p) (q:=3)
      (by omega) (by decide) (by omega)
    apply mt eq.mp
    rw [←ZMod.natCast_mod p 3, show p%3=1 by omega]
    simp

/-- At p=2n+3=7 (mod 12), the only two possible residues are -1 and 3. -/
theorem first_left_obstruction {n p : ℕ} [Fact p.Prime] (hp : p=2*n+3)
    (hc : p%12=7) : ¬IsSquare ((n.factorial : ZMod p)+1) := by
  let H : ZMod p := (n+1).factorial
  have hH := signed_half_factorial (h:=n+1) (p:=p) (by omega)
  have ho : Odd (n+1) := ⟨(n+1)/2, by omega⟩
  rw [ho.neg_one_pow, neg_one_mul, neg_inj] at hH
  change H^2=1 at hH
  have e : 2*(n:ZMod p)+3=0 := by
    have t := midpoint_zero (n:=n+1) (p:=p) (by omega)
    push_cast at t
    linear_combination t
  have hf : 2*H = -(n.factorial : ZMod p) := by
    dsimp [H]
    rw [Nat.factorial_succ]
    push_cast
    linear_combination (n.factorial : ZMod p)*e
  have hcases : H=1 ∨ H= -1 := sq_eq_one_iff.mp hH
  rintro ⟨m, hm⟩
  rcases hcases with h | h
  · apply ZMod.mod_four_ne_three_of_sq_eq_neg_one (y:=m) _ (by omega)
    rw [h] at hf
    linear_combination hf - hm
  · apply nonsquare_three (Or.inr hc)
    refine ⟨m, ?_⟩
    rw [h] at hf
    linear_combination -hf + hm

/-- At p=2n+5=5 (mod 12), the identity 3+4i=(2+i)^2 removes the
unknown sign of the half factorial. The condition n>0 removes p=5. -/
theorem second_left_obstruction {n p : ℕ} [Fact p.Prime] (hp : p=2*n+5)
    (hc : p%12=5) (hn : 0<n) : ¬IsSquare ((n.factorial : ZMod p)+1) := by
  let H : ZMod p := (n+2).factorial
  have hH := signed_half_factorial (h:=n+2) (p:=p) (by omega)
  have he : Even (n+2) := ⟨(n+2)/2, by omega⟩
  rw [he.neg_one_pow, one_mul] at hH
  change H^2= -1 at hH
  have hz := midpoint_zero (p:=p) (n:=n+2) (by omega)
  push_cast at hz
  have f : 4*H=3*(n.factorial : ZMod p) := by
    dsimp [H]
    simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ]
    linear_combination (2*(n:ZMod p)+1)*(n.factorial : ZMod p)*hz
  have h5 : (5 : ZMod p)≠0 := by
    change ((5 : ℕ) : ZMod p) ≠ 0
    intro e
    exact (Nat.not_dvd_of_pos_of_lt (by decide : 0<5) (by omega : 5<p)) ((ZMod.natCast_eq_zero_iff 5 p).mp e)
  rintro ⟨m, hm⟩
  have b : (2+H)^2 = 3*m^2 := by linear_combination hH + f + 3*hm
  have hm0 : m≠0 := by
    intro hm0
    rw [hm0] at b
    have heq : 2+H=0 := by exact pow_eq_zero (by simpa using b : (2+H)^2 = 0)
    have hneg : H= -2 := by linear_combination heq
    rw [hneg] at hH
    apply h5
    linear_combination hH
  apply nonsquare_three (Or.inl hc)
  refine ⟨(2+H)/m, ?_⟩
  field_simp
  linear_combination -b

/-- The two prime tests exclude every natural candidate square root. -/
theorem shifted_prime_excludes {n p : ℕ} [Fact p.Prime]
    (hp : (p=2*n+3 ∧ p%12=7) ∨ (p=2*n+5 ∧ p%12=5 ∧ 0<n))
    (m : ℕ) : n.factorial+1 ≠ m^2 := by
  intro he
  have hs : IsSquare ((n.factorial : ZMod p)+1) := by
    refine ⟨(m : ZMod p), ?_⟩
    rw [←pow_two]
    exact_mod_cast congrArg (fun a : ℕ => (a : ZMod p)) he
  rcases hp with ⟨he, hc⟩ | ⟨he, hc, hn⟩
  · exact first_left_obstruction he hc hs
  · exact second_left_obstruction he hc hn hs

end Brocard.HalfWilson
