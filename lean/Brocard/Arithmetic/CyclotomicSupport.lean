import Mathlib

/-!
Claim A8.14: a prime dividing the k-th cyclotomic polynomial at an integer divides k or is
1 mod k.
-/

namespace Brocard.OddPowers

/-- Prime support of an integral cyclotomic value, including negative arguments.
A divisor outside k lies in the progression 1 mod k. -/
theorem cyclotomic_prime_support {p k : ℕ} [Fact p.Prime] (hk : 0<k)
    (u : ℤ) (hd : (p:ℤ) ∣ (Polynomial.cyclotomic k ℤ).eval u) :
    p ∣ k ∨ k ∣ p-1 := by
  by_cases hpk : p ∣ k
  · exact Or.inl hpk
  · haveI : NeZero (k:ZMod p) := ⟨fun h => hpk ((ZMod.natCast_eq_zero_iff _ _).mp h)⟩
    have hz := (ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mpr hd
    have hr : (Polynomial.cyclotomic k (ZMod p)).IsRoot (u:ZMod p) := by
      rw [Polynomial.IsRoot.def]
      exact (Polynomial.cyclotomic.eval_apply u k (Int.castRingHom (ZMod p))).trans hz
    have hprim := Polynomial.isRoot_cyclotomic_iff.mp hr
    exact Or.inr ((hprim.pow_eq_one_iff_dvd _).mp
      (ZMod.pow_card_sub_one_eq_one (hprim.ne_zero hk.ne')))

end Brocard.OddPowers
