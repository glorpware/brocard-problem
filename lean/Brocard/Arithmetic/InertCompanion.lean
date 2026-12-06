import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.RamifiedBudget

/-!
Claim A10.8: if n! + 1 = m², m = w² + p + 1, p + 2 ≤ n, and q is a proper prime divisor of
p + 2 modulo which 2 is not a square, then q has even exponent in p + 2.
-/

namespace Brocard.RootShift

/-- For a possible lower distance p+1 below n, each proper prime divisor
of p+2 at which 2 is a nonsquare has even valuation. -/
theorem inert_neighbor_parity {p q n m w : ℕ} [Fact q.Prime] (hB : Brocard.IsSolution n m)
    (h : m=w^2+(p+1)) (hp : 0<p) (hn : p+2≤n) (hq : 3≤q)
    (hqd : q ∣ p+2) (hne : q≠p+2) (hs : ¬IsSquare (2:ZMod q)) :
    Even (padicValNat q (p+2)) := by
  have hc : ¬ q ∣ w^2+p := by
    intro hd
    have h1 := (ZMod.natCast_eq_zero_iff _ q).mpr hqd
    have h2 := (ZMod.natCast_eq_zero_iff _ q).mpr hd
    push_cast at h1 h2
    exact hs ⟨(w:ZMod q),by linear_combination h1-h2⟩
  by_contra hpar
  have ho := Nat.not_even_iff_odd.mp hpar
  have fac : n.factorial = (w^2+(p+2))*(w^2+p) := by
    change n.factorial+1=m^2 at hB
    rw [h] at hB
    nlinarith
  have budget := ramified_valuation_budget (by omega : 0<p+2)
    (by positivity : w^2+p≠0) hc ho fac
  have hpow : q^(padicValNat q (p+2))≤n :=
    (Nat.le_of_dvd (by omega : 0<p+2) pow_padicValNat_dvd).trans hn
  have hh := (upper_half_of_budget hq ho.pos hpow budget).2
  obtain ⟨d,hd⟩ := hqd
  have h2 : 2≤d := by
    by_contra! hsmall
    interval_cases d <;> simp_all
  have ht := Nat.mul_le_mul_left q h2
  omega

end Brocard.RootShift
