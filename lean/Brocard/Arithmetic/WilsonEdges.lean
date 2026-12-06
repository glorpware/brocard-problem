import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.WilsonDigits

/-!
Claim A10.9: at the exceptional prime p, (n − p)! ≡ −2 (mod p), and reflection gives
p ≤ 2j! + 1 and p ≤ k! + 2 for the complementary lengths j, k.
-/

namespace Brocard.WilsonEdges

/-- Wilson reflection for a complementary pair of factorials. -/
theorem reflect_factorials {p j k : ℕ} [Fact p.Prime] (hs : j + k + 1 = p) :
    (-1 : ZMod p)^j * (k.factorial : ZMod p) * (j.factorial : ZMod p) = -1 := by
  have e := Nat.factorial_mul_descFactorial (n := p-1) (k := j) (by omega)
  rw [show p-1-j=k by omega] at e
  have ec := congrArg (Nat.castRingHom (ZMod p)) e
  change ((k.factorial * (p-1).descFactorial j : ℕ) : ZMod p) = ((p-1).factorial : ZMod p) at ec
  rw [Nat.cast_mul, ZMod.cast_descFactorial (by omega : j ≤ p), ZMod.wilsons_lemma] at ec
  linear_combination ec

/-- The two complementary factorials bound the exceptional prime at both ends. -/
theorem edge_bounds {p j k : ℕ} [Fact p.Prime] (hs : j+k+1=p)
    (hc : (k.factorial : ZMod p) = -2) :
    p ≤ 2*j.factorial+1 ∧ p ≤ k.factorial+2 := by
  have hr := reflect_factorials hs
  rw [hc] at hr
  have h2 : 2 ≤ 2*j.factorial := by have := Nat.factorial_pos j; omega
  constructor
  · rcases Nat.even_or_odd j with he | ho
    · rw [he.neg_one_pow, one_mul] at hr
      have hz : ((2*j.factorial-1 : ℕ) : ZMod p) = 0 := by
        rw [Nat.cast_sub (by omega)]
        push_cast
        linear_combination -hr
      have hl := Nat.le_of_dvd (by omega : 0<2*j.factorial-1)
        ((ZMod.natCast_eq_zero_iff _ p).mp hz)
      omega
    · rw [ho.neg_one_pow] at hr
      have hz : ((2*j.factorial+1 : ℕ) : ZMod p) = 0 := by
        push_cast
        linear_combination hr
      exact Nat.le_of_dvd (by omega) ((ZMod.natCast_eq_zero_iff _ p).mp hz)
  · have hz : ((k.factorial+2 : ℕ) : ZMod p)=0 := by push_cast; rw [hc]; ring
    exact Nat.le_of_dvd (by omega) ((ZMod.natCast_eq_zero_iff _ p).mp hz)

/-- The Brown equation determines the factorial tail modulo the exceptional prime. -/
theorem brown_wilson {n m w p k : ℕ} [inst : Fact p.Prime]
    (hB : Brocard.IsSolution n m) (hw : p ∣ w) (hroot : m=w^2+(p+1))
    (hn : n=p+k) : (k.factorial : ZMod p) = -2 := by
  have hd := Brocard.RootShift.second_digit hB hroot hw
  have hp : p ∣ n.factorial := Nat.dvd_factorial inst.out.pos (by omega)
  obtain ⟨u,hu⟩ := hp
  have hc : (n.factorial:ℤ)=(p:ℤ)*u := by exact_mod_cast hu
  obtain ⟨z,hz⟩ := hd
  rw [hc] at hz
  have hpz : (p:ℤ) ≠ 0 := by exact_mod_cast inst.out.ne_zero
  have eq : (u:ℤ)-2=(p:ℤ)*z := by
    apply mul_left_cancel₀ hpz
    linear_combination hz
  have hzmod := congrArg (Int.castRingHom (ZMod p)) eq
  change (((u:ℤ)-2:ℤ):ZMod p) = (((p:ℤ)*z:ℤ):ZMod p) at hzmod
  push_cast at hzmod
  simp only [ZMod.natCast_self, zero_mul] at hzmod
  have eu : ((n.factorial/p : ℕ):ZMod p) = 2 := by
    rw [hu,Nat.mul_div_cancel_left _ inst.out.pos]
    simpa using (sub_eq_zero.mp hzmod)
  rw [hn,Brocard.RootShift.wilson_tail_quotient] at eu
  linear_combination -eu

/-- Brown's factorial equation and the ramified-prime witness imply both edge bounds. -/
theorem brown_edges {n m w p j k : ℕ} [Fact p.Prime]
    (hB : Brocard.IsSolution n m) (hw : p ∣ w) (hroot : m=w^2+(p+1))
    (hn : n=p+k) (hs : j+k+1=p) : p ≤ 2*j.factorial+1 ∧ p ≤ k.factorial+2 :=
  edge_bounds hs (brown_wilson hB hw hroot hn)

end Brocard.WilsonEdges
