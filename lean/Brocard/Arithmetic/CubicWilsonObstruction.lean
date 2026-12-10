import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.Wilson
import Mathlib.Tactic.LinearCombination

/-!
Claim A8.70. If 2 fails the cubic-residue test modulo p, the signed cubic-neighbor polynomial cannot attain the Wilson residue at n=p−1. The two declarations cover the finite-field assertion and its signed factorial consequence.
-/

namespace Brocard.OddCapacity

/-- If `2` fails the cubic Euler test at a prime `p`, the signed cubic-neighbor
polynomial cannot take the Wilson residue `-1/4` modulo `p`. -/
theorem cubic_wilson_obstruction {p : ℕ} (hp : p.Prime)
    (hthree : 3 ∣ p - 1)
    (hresidue : (2 : ZMod p) ^ ((p - 1) / 3) ≠ 1)
    (t : ZMod p) :
    4 * (t ^ 6 - t ^ 3) ≠ (-1 : ZMod p) := by
  letI : Fact p.Prime := ⟨hp⟩
  intro heq
  have hsquare : (2 * t ^ 3 - 1) ^ 2 = (0 : ZMod p) := by
    linear_combination heq
  have hzero : (2 * t ^ 3 - 1 : ZMod p) = 0 := by
    have hmul : (2 * t ^ 3 - 1) * (2 * t ^ 3 - 1) = (0 : ZMod p) := by
      simpa only [pow_two] using hsquare
    rcases mul_eq_zero.mp hmul with h | h <;> exact h
  have hlinear : (2 : ZMod p) * t ^ 3 = 1 := sub_eq_zero.mp hzero
  have ht : t ≠ 0 := by
    intro ht
    simp [ht] at hlinear
  have hdegree : 3 * ((p - 1) / 3) = p - 1 := by
    simpa only [Nat.mul_comm] using Nat.div_mul_cancel hthree
  have hfermat : t ^ (p - 1) = 1 := ZMod.pow_card_sub_one_eq_one ht
  have hpower := congrArg (fun x : ZMod p => x ^ ((p - 1) / 3)) hlinear
  dsimp only at hpower
  rw [mul_pow, ← pow_mul, hdegree, hfermat, mul_one, one_pow] at hpower
  exact hresidue hpower

/-- Wilson's theorem converts the modular obstruction into an exclusion of
both signs of the cubic factor at the factorial index `n = p - 1`. -/
theorem cubic_wilson_factorial_obstruction {n p : ℕ} (hp : p.Prime)
    (hn : n + 1 = p) (hthree : 3 ∣ p - 1)
    (hresidue : (2 : ZMod p) ^ ((p - 1) / 3) ≠ 1)
    (t : ℤ) :
    (n.factorial : ℤ) ≠ 4 * (t ^ 6 - t ^ 3) := by
  letI : Fact p.Prime := ⟨hp⟩
  intro heq
  have hn' : n = p - 1 := by rw [← hn, Nat.add_sub_cancel]
  have hwilson : (n.factorial : ZMod p) = -1 := by
    rw [hn']
    exact ZMod.wilsons_lemma p
  have hcast := congrArg (fun z : ℤ => (z : ZMod p)) heq
  simp only [Int.cast_natCast, Int.cast_mul, Int.cast_ofNat, Int.cast_sub,
    Int.cast_pow] at hcast
  exact cubic_wilson_obstruction hp hthree hresidue (t : ZMod p)
    (hcast.symm.trans hwilson)

end Brocard.OddCapacity
