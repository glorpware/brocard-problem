import Mathlib
import Brocard.Problem.Statement

/-!
Claim A10.6: if m = w² + p + 1 with p | w then n! ≡ 2p (mod p²); and (p + k)!/p ≡ −k!
(mod p).
-/

namespace Brocard.RootShift

/-- A square below the Brown root at distance p+1, with p dividing its
square root, forces the second congruence digit n! = 2p modulo p². -/
theorem second_digit {p n m w : ℕ} (hB : Brocard.IsSolution n m)
    (h : m=w^2+(p+1)) (hw : p ∣ w) : (p:ℤ)^2 ∣ (n.factorial:ℤ)-2*(p:ℤ) := by
  obtain ⟨r,hr⟩ := hw
  change n.factorial + 1=m^2 at hB
  rw [h,hr] at hB
  have hz := congrArg (Nat.castRingHom ℤ) hB
  change ((n.factorial+1:ℕ):ℤ)=((((p*r)^2+(p+1))^2:ℕ):ℤ) at hz
  push_cast at hz
  refine ⟨(p:ℤ)^2*(r:ℤ)^4+2*(p:ℤ)*(r:ℤ)^2+2*(r:ℤ)^2+1,?_⟩
  linear_combination hz

/-- Wilson identifies the quotient (p+k)!/p modulo p for every k. -/
theorem wilson_tail_quotient (p : ℕ) [hp : Fact p.Prime] (k : ℕ) :
    (((p+k).factorial / p : ℕ) : ZMod p) = -(k.factorial : ZMod p) := by
  induction k with
  | zero =>
    have hdiv : p.factorial / p = (p-1).factorial := by
      obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero hp.out.ne_zero
      rw [hj, Nat.factorial_succ, Nat.mul_div_cancel_left _ (Nat.succ_pos _)]
      simp
    simp [hdiv, ZMod.wilsons_lemma]
  | succ k ih =>
    have hd : p ∣ (p+k).factorial := Nat.dvd_factorial hp.out.pos (by omega)
    rw [Nat.add_succ, Nat.factorial_succ,Nat.mul_div_assoc _ hd, Nat.factorial_succ]
    push_cast
    rw [ih]
    simp

end Brocard.RootShift
