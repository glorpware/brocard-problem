import Mathlib
import Brocard.Problem.Statement

/-!
Claim A10.1: if n! + 1 = m², w² = m + c and p ≤ n is prime, then w² ≡ c − 1 or c + 1
(mod p); so if neither is a square mod p, m + c is not a square.
-/

namespace Brocard.RootShift

/-- A square at shift c of a Brown root must occupy one of two branches
at every factorial prime. Negative shifts are allowed. -/
theorem prime_branches {n m p : ℕ} [hp : Fact p.Prime] (hp_le : p ≤ n)
    (h : Brocard.IsSolution n m) {w c : ℤ} (hc : w^2 = (m : ℤ)+c) :
    (w : ZMod p)^2 = (c : ZMod p)-1 ∨ (w : ZMod p)^2 = (c : ZMod p)+1 := by
  have hf : ((n.factorial : ℕ) : ZMod p) = 0 :=
    (ZMod.natCast_eq_zero_iff _ _).mpr (Nat.dvd_factorial hp.out.pos hp_le)
  have hm := congrArg (fun x : ℕ => (x : ZMod p)) h
  change ((n.factorial+1 : ℕ) : ZMod p) = ((m^2 : ℕ) : ZMod p) at hm
  push_cast at hm
  rw [hf,zero_add] at hm
  have hw := congrArg (fun x : ℤ => (x : ZMod p)) hc
  push_cast at hw
  have fac : ((m : ZMod p)-1)*((m : ZMod p)+1)=0 := by linear_combination -hm
  rcases mul_eq_zero.mp fac with hm | hm
  · right; linear_combination hw+hm
  · left; linear_combination hw+hm

/-- A residue-class certificate rules out every root at this shift and index. -/
theorem prime_excludes {n m p : ℕ} [Fact p.Prime] (hp : p ≤ n)
    (h : Brocard.IsSolution n m) (c : ℤ)
    (hm : ¬ IsSquare ((c : ZMod p)-1)) (hp' : ¬ IsSquare ((c : ZMod p)+1)) :
    ¬ IsSquare ((m : ℤ)+c) := by
  rintro ⟨w,hw⟩
  have e : w^2 = (m : ℤ)+c := by rw [pow_two, hw]
  rcases prime_branches hp h e with h1 | h2
  · exact hm ⟨(w : ZMod p),by simpa only [←pow_two] using h1.symm⟩
  · exact hp' ⟨(w : ZMod p),by simpa only [←pow_two] using h2.symm⟩

end Brocard.RootShift
