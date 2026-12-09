import Lean

/-! Auxiliary implication for claim T1.8.

Plain statement: when the depth-compatible Pell powers are exactly the multiples of J
and the coefficients form a divisibility sequence, a compatible power with only
allowed prime divisors exists if and only if power J has only allowed prime divisors
(`least_admissible_power`).

This file is a standalone check of auxiliary implications. It is not imported by
`Brocard.lean`, so it is outside `lake build`, `Audit.lean`, `AuditAll.lean` and the
project check, and no claim's `formalized` status rests on it. To compile it by
hand, run `lake env lean SmoothPellDepths.lean` in the `lean` folder. The theorems are
elementary steps; the claims named above have written proofs that use them. -/

namespace Brocard.SmoothPellDepths

/-- A set of allowed divisors can be specified by a predicate, e.g. primality. -/
def Allowed (bounded : Nat → Prop) (value : Nat) : Prop :=
  ∀ p : Nat, p ∣ value → bounded p

/-- Restricting to a divisor cannot introduce any new forbidden divisor. -/
theorem allowed_of_dvd {bounded : Nat → Prop} {u v : Nat}
    (huv : u ∣ v) (hv : Allowed bounded v) : Allowed bounded u := by
  intro p hpu
  exact hv p (Nat.dvd_trans hpu huv)

/-- When the depth-compatible powers are precisely the multiples of J and the
coefficient is a divisibility sequence, their existence reduces to power J. -/
theorem least_admissible_power {bounded compatible : Nat → Prop}
    {coeff : Nat → Nat} {J : Nat} (hJ : 0 < J)
    (hcompat : ∀ k, 0 < k → (compatible k ↔ J ∣ k))
    (hseq : ∀ c k, c ∣ k → coeff c ∣ coeff k) :
    (∃ k, 0 < k ∧ compatible k ∧ Allowed bounded (coeff k)) ↔
      Allowed bounded (coeff J) := by
  constructor
  · intro ⟨k, hk, hlocal, hallowed⟩
    exact allowed_of_dvd (hseq J k ((hcompat k hk).mp hlocal)) hallowed
  · intro h
    exact ⟨J, hJ, (hcompat J hJ).mpr (Nat.dvd_refl J), h⟩

end Brocard.SmoothPellDepths

#print axioms Brocard.SmoothPellDepths.allowed_of_dvd
#print axioms Brocard.SmoothPellDepths.least_admissible_power
