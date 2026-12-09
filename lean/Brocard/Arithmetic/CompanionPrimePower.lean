import Mathlib
import Brocard.Problem.Statement

/-!
Claim A10.32: let q be a prime dividing p + 2 such that 2 is not a square modulo q. If
n! + 1 = m², m = w² + p + 1 and q^k divides n!, then q^k divides w² + p + 2, and −(p + 2)
is a square modulo q^k. Neither primality of p nor a bound on p is needed.
This is a necessary finite congruence for an actual solution, not a local sufficiency
theorem.
-/

namespace Brocard.ExceptionalPrime

/-- If `q ∣ p+2` and `2` is not a square modulo `q`, then an actual Brown
root `m = w²+p+1` forces `q^k ∣ w²+p+2` whenever `q^k ∣ n!`.
In particular, `-(p+2)` is a square modulo that full prime power.
No primality or size assumption on `p` is used. -/
theorem companion_prime_power {p q n m w k : ℕ} (hq : q.Prime)
    (hqd : q ∣ p + 2) (hs : ¬ IsSquare (2 : ZMod q))
    (hB : Brocard.IsSolution n m) (hroot : m = w ^ 2 + (p + 1))
    (hk : q ^ k ∣ n.factorial) :
    q ^ k ∣ w ^ 2 + (p + 2) ∧
      IsSquare (-(↑(p + 2) : ZMod (q ^ k))) := by
  have hc : ¬ q ∣ w ^ 2 + p := by
    intro hd
    have h1 := (ZMod.natCast_eq_zero_iff _ q).mpr hqd
    have h2 := (ZMod.natCast_eq_zero_iff _ q).mpr hd
    push_cast at h1 h2
    exact hs ⟨(w : ZMod q), by linear_combination h1 - h2⟩
  have fac : n.factorial = (w ^ 2 + p) * (w ^ 2 + (p + 2)) := by
    change n.factorial + 1 = m ^ 2 at hB
    rw [hroot] at hB
    nlinarith
  have hcop : Nat.Coprime (q ^ k) (w ^ 2 + p) :=
    (hq.coprime_iff_not_dvd.mpr hc).pow_left k
  have hprod : q ^ k ∣ (w ^ 2 + p) * (w ^ 2 + (p + 2)) := by
    rwa [← fac]
  have hd : q ^ k ∣ w ^ 2 + (p + 2) := hcop.dvd_of_dvd_mul_left hprod
  refine ⟨hd, (w : ZMod (q ^ k)), ?_⟩
  have hzero := (ZMod.natCast_eq_zero_iff _ (q ^ k)).mpr hd
  push_cast at hzero ⊢
  linear_combination -hzero

end Brocard.ExceptionalPrime
