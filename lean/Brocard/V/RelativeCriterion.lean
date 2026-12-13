import Brocard.V.ExponentDivisibility

/-!
Claim V1.36. Relative index and corrected last-prime depth in
the absence of top-order primitivity. A and r below are independent
positive indices. No restriction on the prime divisors of A is used.
-/

namespace Brocard.Orders

open Pell

variable {D : ℤ} {u : Solution₁ D} {p r A L : ℕ} [Fact p.Prime]

def PositivePower (v : Solution₁ D) (q : ℕ) : Prop :=
  ∃ w : Solution₁ D, 1 < w.x ∧ 0 < w.y ∧ v = w^q

theorem positive_of_index (hu : IsFundamental u) {j q : ℕ} (hj : 0 < j) (h : q ∣ j) :
    PositivePower (u^j) q := by
  obtain ⟨k,rfl⟩ := h
  have hk : 0 < k := Nat.pos_of_ne_zero (by intro he; simp [he] at hj)
  exact ⟨u^k,x_positive_power hu.1 hu.2.1 hk,y_positive hu.x_pos hu.2.1 hk,
    by rw [← pow_mul,mul_comm]⟩

theorem relative_criterion (hu : IsFundamental u) (ho : Odd p)
    (hd : ¬ (p : ℤ) ∣ D) (hgen : RowGenerator u p r)
    (hA : 0 < A) (hL : 0 < L) (he : (u^(r*A)).y = p * (L : ℤ)) :
    r ∣ torusHalf D p ∧
    ((∀ q : ℕ, q.Prime → q ∣ torusHalf D p → ¬PositivePower (u^(r*A)) q) → r = 1) ∧
    (1 < r → (multiplier u.x r).natAbs.factorization p + A.factorization p =
      1 + L.factorization p) := by
  have hp : p.Prime := Fact.out
  have hρ := row_generator_unique hu hp.pos hgen
  have hr : 0 < r := hρ.symm ▸ (rho_spec u hp.pos).1
  have ht : r ∣ torusHalf D p := by rw [hρ]; exact return_divides_half ho hd u
  refine ⟨ht,?_,?_⟩
  · intro hn
    by_contra hh
    obtain ⟨q,hq,h⟩ := Nat.exists_prime_and_dvd hh
    exact hn q hq (h.trans ht) (positive_of_index hu (mul_pos hr hA) (dvd_mul_of_dvd_left h _))
  intro hr'
  have hn : ¬ (p : ℤ) ∣ u.y :=
    fun hh => hr'.ne ((hρ.trans ((rho_one_iff u hp.pos).mpr hh)).symm)
  have hm := multiplier_ne_zero hu.x_pos hu.2.1 hr
  have hz : (p : ℤ) ∣ (u^r).y := by rw [hρ]; exact (rho_spec u hp.pos).2
  have hv : yVal (u^(r*A)) p = 1 + L.factorization p := by
    unfold yVal
    rw [he,Int.natAbs_mul,Int.natAbs_natCast,Int.natAbs_natCast,
      Nat.factorization_mul hp.ne_zero hL.ne',Finsupp.add_apply,hp.factorization_self]
  rw [pow_mul,yVal_lift hp (Solution₁.x_pow_pos hu.x_pos _) (y_positive hu.x_pos hu.2.1 hr)
    hz hA] at hv
  unfold yVal at hv
  rw [power_y,Int.natAbs_mul,Nat.factorization_mul (Int.natAbs_ne_zero.mpr hu.2.1.ne')
    (Int.natAbs_ne_zero.mpr hm),Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd (mt Int.natCast_dvd.mpr hn),zero_add] at hv
  exact hv

end Brocard.Orders
