import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.MinusTwoWitness
import Brocard.Arithmetic.RamifiedBudget

/-!
Claim A10.13: if m = w² + l + 1 with l ≤ n and the odd part of l is 5 or 7 mod 8, then l is
a prime above n/2 that divides w.
-/

namespace Brocard.RootShift

theorem inert_factor_budget {l n m w p : ℕ} [Fact p.Prime]
    (hl : 0<l) (hB : Brocard.IsSolution n m) (hw : m=w^2+(l+1))
    (hd : p ∣ l) (ho : Odd (padicValNat p l)) (hr : p%8=5 ∨ p%8=7) :
    (¬p ∣ w^2+l+2) ∧ n.factorial=(w^2+l)*(w^2+l+2) ∧
      padicValNat p n.factorial ≤ padicValNat p l := by
  have ns : ¬ IsSquare (-2 : ZMod p) := by
    rw [ZMod.exists_sq_eq_neg_two_iff (by omega : p≠2)]
    omega
  have hz := (ZMod.natCast_eq_zero_iff _ p).mpr hd
  have hunit : ¬p ∣ w^2+l+2 := by
    intro he
    have hzero := (ZMod.natCast_eq_zero_iff _ p).mpr he
    push_cast at hzero
    exact ns ⟨(w:ZMod p),by linear_combination hz-hzero⟩
  have hfac : n.factorial=(w^2+l)*(w^2+l+2) := by
    change n.factorial+1=m^2 at hB
    rw [hw] at hB
    nlinarith
  exact ⟨hunit,hfac,ramified_valuation_budget hl (by positivity : w^2+l+2≠0) hunit ho hfac⟩

/-- An odd-part witness at l=s-1 forces l itself to be the upper-half
prime. Otherwise its full power fits in n! with excessive precision. -/
theorem upper_prime_from_odd_part {l n m w : ℕ} (hl : 0<l) (hsize : l≤n)
    (hB : Brocard.IsSolution n m) (hw : m=w^2+(l+1))
    (h : (ordCompl[2] l)%8=5 ∨ (ordCompl[2] l)%8=7) :
    l.Prime ∧ n<2*l ∧ (l%8=5 ∨ l%8=7) ∧ l ∣ w := by
  obtain ⟨p,hp,hd,ho,hr⟩ := odd_part_witness h
  letI : Fact p.Prime := ⟨hp⟩
  have hp3 : 3≤p := by omega
  obtain ⟨hunit,hfac,hval⟩ := inert_factor_budget hl hB hw hd ho hr
  have hpown : p^(padicValNat p l)≤n :=
    (Nat.le_of_dvd hl pow_padicValNat_dvd).trans hsize
  have hhalf := (upper_half_of_budget hp3 ho.pos hpown hval).2
  have hpeq : p=l := by
    obtain ⟨r,hr⟩ := hd
    have hr1 : r=1 := by
      by_contra hn
      have hr0 : r≠0 := by rintro rfl; simp_all
      have ht := Nat.mul_le_mul_left p (by omega : 2≤r)
      omega
    simp [hr,hr1]
  subst l
  have hdiv := (hp.dvd_mul.mp (hfac ▸ Nat.dvd_factorial hp.pos hsize)).resolve_right hunit
  have hws : p ∣ w^2 := (Nat.dvd_add_left (dvd_refl p)).mp hdiv
  exact ⟨hp,hhalf,hr,hp.dvd_of_dvd_pow hws⟩

end Brocard.RootShift
