import Mathlib

/-!
Claim B8.2: for coprime a, t: a prime of t has exponent in at² twice its exponent in t,
and when a + 1 = t² a prime with odd exponent in at² gives t² ≡ 1 (mod p).
-/

namespace Brocard.Descent

/-- The exact exponent of a block of t in a coprime factorization a*t². -/
theorem upper_block_valuation {a t q : ℕ} (ha : a ≠ 0) (ht : t ≠ 0)
    (hq : q.Prime) (hd : q ∣ t) (hcop : a.Coprime t) :
    (a*t^2).factorization q = 2*t.factorization q := by
  have hqa : ¬q ∣ a := by
    intro h
    have hboth := Nat.dvd_gcd h hd
    rw [hcop.gcd_eq_one] at hboth
    exact hq.not_dvd_one hboth
  simp [Nat.factorization_mul ha (pow_ne_zero _ ht), Nat.factorization_pow,
    Nat.factorization_eq_zero_of_not_dvd hqa]

/-- If q occurs to odd exponent in the upper root, its full block is 2 mod 4. -/
theorem upper_block_mod_four {a t q : ℕ} (ha : a ≠ 0) (ht : t ≠ 0)
    (hq : q.Prime) (hd : q ∣ t) (hcop : a.Coprime t)
    (hodd : t.factorization q % 2 = 1) : (a*t^2).factorization q % 4 = 2 := by
  rw [upper_block_valuation ha ht hq hd hcop]
  omega

/-- In a square-upper solution, an odd-valuation prime divides the lower
factor. This gives t²=1 in its residue field. -/
theorem odd_row_mod {a t p : ℕ} (ha : a ≠ 0) (ht : t ≠ 0)
    [hf : Fact p.Prime] (hcop : a.Coprime t) (h : a + 1 = t^2)
    (hodd : (a*t^2).factorization p % 2 = 1) : (t : ZMod p)^2 = 1 := by
  have hn : ¬p ∣ t := by
    intro hd
    rw [upper_block_valuation ha ht hf.out hd hcop] at hodd
    omega
  have hpos : 0 < (a*t^2).factorization p := by omega
  have hd := Nat.dvd_of_factorization_pos hpos.ne'
  rcases hf.out.dvd_mul.mp hd with hd | hd
  · have hz := (ZMod.natCast_eq_zero_iff a p).2 hd
    have he := congrArg (Nat.castRingHom (ZMod p)) h
    simpa [hz] using he.symm
  · exact False.elim (hn (hf.out.dvd_of_dvd_pow hd))

end Brocard.Descent
