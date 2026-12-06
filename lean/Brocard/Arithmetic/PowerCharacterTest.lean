import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.UpperHalfPrime
import Brocard.Arithmetic.ConsecutiveFactors
import Brocard.Arithmetic.NeighborsNotSquare

/-!
Claim A8.13: let n! + 1 = m², q ≥ 3 odd, p a prime in (n/2, n] with p − 1 = qd and p not
dividing c. If 2^d and c^d differ modulo p, neither m − 1 nor m + 1 is c·u^q.
-/

namespace Brocard.OddPowers

/-- Fermat's criterion, in a form that avoids division by a coefficient. -/
theorem ratio_not_power {p q d : ℕ} [Fact p.Prime] (he : q*d=p-1)
    {a c : ZMod p} (ha : a ≠ 0) (ht : a^d ≠ c^d) :
    ¬ ∃ u : ZMod p, a=c*u^q := by
  rintro ⟨u, hu⟩
  have hq : 0 < q := by
    have hp : 2 ≤ p := (Fact.out : p.Prime).two_le
    by_contra! hn
    have : q=0 := by omega
    simp [this] at he
    omega
  have hn : u ≠ 0 := by
    rintro rfl
    simp [zero_pow hq.ne'] at hu
    exact ha hu
  apply ht
  rw [hu, mul_pow, ←pow_mul, he, ZMod.pow_card_sub_one_eq_one hn, mul_one]

private theorem sq_dvd_of_prime_in_power {q p c u : ℕ} [inst : Fact p.Prime]
    (hq : 2 ≤ q) (hc : ¬p ∣ c) (hp : p ∣ c*u^q) : p^2 ∣ c*u^q := by
  have hpu := inst.out.dvd_of_dvd_pow ((inst.out.dvd_mul.mp hp).resolve_left hc)
  exact dvd_mul_of_dvd_right ((pow_dvd_pow_of_dvd hpu 2).trans (pow_dvd_pow u hq)) c

/-- A prime occurring once rules out either actual neighbor equal to c times
an odd power. The other neighbor would produce qth root of 2/c; the sign
can be absorbed because q is odd. -/
theorem exclude_both {n r p q d c : ℕ} [inst : Fact p.Prime]
    (hF : n.factorial=r*(r+2)) (hq : 2≤q) (ho : Odd q) (hc : ¬p ∣ c)
    (hp : 2<p) (hn : p≤n) (hh : n<2*p) (hqd : q*d=p-1)
    (ht : (2 : ZMod p)^d ≠ (c : ZMod p)^d) :
    (¬ ∃ u : ℕ, r=c*u^q) ∧ (¬ ∃ u : ℕ, r+2=c*u^q) := by
  have hd : p ∣ r*(r+2) := hF ▸ Nat.dvd_factorial inst.out.pos hn
  have honce : ¬p^2 ∣ r*(r+2) := by
    rw [←hF, inst.out.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero n),
      Brocard.factorial_valuation_one_upper_half inst.out hn hh]
    decide
  have h2 : (2 : ZMod p) ≠ 0 := by
    exact fun hz => (Nat.not_dvd_of_pos_of_lt (by decide : 0<2) hp)
      ((ZMod.natCast_eq_zero_iff 2 p).mp hz)
  have bad := ratio_not_power hqd h2 ht
  constructor
  · rintro ⟨u, he⟩
    rcases inst.out.dvd_mul.mp hd with hl | hr
    · have hd₂ : p^2 ∣ r := he ▸ sq_dvd_of_prime_in_power hq hc (he ▸ hl)
      exact honce (dvd_mul_of_dvd_left hd₂ _)
    · have hz := (ZMod.natCast_eq_zero_iff _ p).mpr hr
      rw [he] at hz
      push_cast at hz
      apply bad
      refine ⟨-(u : ZMod p), ?_⟩
      rw [ho.neg_pow]
      linear_combination hz
  · rintro ⟨u, he⟩
    rcases inst.out.dvd_mul.mp hd with hl | hr
    · have hz := (ZMod.natCast_eq_zero_iff _ p).mpr hl
      have h := congrArg (Nat.castRingHom (ZMod p)) he
      change ((r+2 : ℕ) : ZMod p) = ((c*u^q : ℕ) : ZMod p) at h
      push_cast at h
      apply bad
      exact ⟨u, by linear_combination h - hz⟩
    · have hd₂ : p^2 ∣ r+2 := he ▸ sq_dvd_of_prime_in_power hq hc (he ▸ hr)
      exact honce (dvd_mul_of_dvd_right hd₂ _)

/-- Applying the local exclusion directly to both neighbors of a Brown root. -/
theorem brown_exclusion {n m p q d c : ℕ} [Fact p.Prime]
    (h : Brocard.IsSolution n m) (hq : 2≤q) (ho : Odd q) (hc : ¬p ∣ c)
    (hp : 2<p) (hn : p≤n) (hh : n<2*p) (hqd : q*d=p-1)
    (ht : (2 : ZMod p)^d ≠ (c : ZMod p)^d) :
    (¬ ∃ u : ℕ, m-1=c*u^q) ∧ (¬ ∃ u : ℕ, m+1=c*u^q) := by
  obtain ⟨a, ha, hm⟩ := (Brocard.solution_iff_consecutive (by omega)).mp h
  have hF : n.factorial=(2*a)*(2*a+2) := by rw [ha]; ring
  have hlocal := exclude_both hF hq ho hc hp hn hh hqd ht
  simpa [hm,Nat.add_assoc] using hlocal

end Brocard.OddPowers
