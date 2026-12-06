import Mathlib

/-!
Claim R2.1: a cofactor coprime to n! is 1 or at least the next prime after n.
-/

namespace Brocard.ExactMultiplier

/-- The first prime strictly after n. -/
noncomputable def nextPrime (n : ℕ) : ℕ :=
  Nat.find (Nat.exists_infinite_primes (n+1))

theorem next_prime_spec (n : ℕ) : n < nextPrime n ∧ (nextPrime n).Prime :=
  Nat.find_spec (p := fun p => n+1 ≤ p ∧ p.Prime) _

/-- Exact valuations at the factorial primes force any nonunit cofactor
    to have a prime divisor outside the factorial. -/
theorem outside_prime {n Q : ℕ} (hQ : 0 < Q) (hc : Q.Coprime n.factorial) :
    Q=1 ∨ ∃ p : ℕ, p.Prime ∧ n < p ∧ p ∣ Q ∧ p ≤ Q := by
  by_cases e : Q=1
  · exact Or.inl e
  have pp := Nat.minFac_prime e
  have pd := Nat.minFac_dvd Q
  have hlt : n < Q.minFac := by
    by_contra! le
    exact (Nat.Prime.not_coprime_iff_dvd.mpr
      ⟨Q.minFac, pp, pd, Nat.dvd_factorial pp.pos le⟩) hc
  exact Or.inr ⟨Q.minFac,pp,hlt,pd,Nat.le_of_dvd hQ pd⟩

/-- The sharper lower threshold uses the next prime itself. -/
theorem gap {n Q : ℕ} (hQ : 0 < Q) (hc : Q.Coprime n.factorial) :
    Q=1 ∨ nextPrime n ≤ Q := by
  rcases outside_prime hQ hc with h | ⟨p,hp,hn,-,hle⟩
  · exact Or.inl h
  · exact Or.inr ((Nat.find_min' (Nat.exists_infinite_primes (n+1)) ⟨hn,hp⟩).trans hle)

end Brocard.ExactMultiplier
