import Brocard.Arithmetic.InternalValuation
import Brocard.V.SupportBounds

/-!
Claim A6.23. The exact loss in the odd-valuation blocks away
from two and three is controlled by the square of the exponent.
We use the elementary multiplier expansion at depth two.
-/

namespace Brocard.Orders

open Pell Finset

variable {x : ℤ} {F A p k b : ℕ}

def oddFive (F : ℕ) :=
  F.primeFactors.filter fun p => 5 ≤ p ∧ Odd (F.factorization p)

lemma odd_divisor (hF : F = A*b^2) (h : 0 < F)
    (ho : Odd (F.factorization p)) : p ∣ A := by
  have ha : A ≠ 0 := by intro hz; simp [hF,hz] at h
  have hb : b^2 ≠ 0 := by intro hz; simp [hF,hz] at h
  by_contra hn
  rw [hF,Nat.factorization_mul ha hb,Finsupp.add_apply,Nat.factorization_eq_zero_of_not_dvd hn,
    Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,Nat.odd_iff] at ho
  omega

theorem multiplier_five_val (hx : 1 < x) (hp : p.Prime) (h₅ : 5 ≤ p)
    (hd : p ∣ (x^2-1).natAbs) (hk : 0 < k) :
    (multiplier x k).natAbs.factorization p = k.factorization p := by
  have h := Int.natCast_dvd.mpr hd
  have he := ramified_lift (u := pellBase x) (show 0 < x by omega) (show (0 : ℤ) < 1 by decide)
    hp h (multiplier_depth_one hp h₅ h) hk
  change (multiplier x k).natAbs.factorization p = (1 : ℤ).natAbs.factorization p +
    k.factorization p at he
  simpa using he

theorem block_loss (hx : 1 < x) (hk : 0 < k)
    (hf : F = (x^2-1).natAbs * (multiplier x k).natAbs^2) :
    blocks F (oddFive F) ∣ (x^2-1).natAbs * k^2 ∧
    blocks F (oddFive F)^k ≤ k^(2*k)*F := by
  have ha : 0 < (x^2-1).natAbs := by
    have : 1 < x^2 := by nlinarith
    omega
  have hb : (multiplier x k).natAbs ≠ 0 :=
    Int.natAbs_ne_zero.mpr (multiplier_ne_zero (u := pellBase x)
      (show 0 < x by omega) (show (0 : ℤ) < 1 by decide) hk)
  have hF : 0 < F := by rw [hf]; positivity
  have hd : blocks F (oddFive F) ∣ (x^2-1).natAbs * k^2 := by
    apply blocks_divide
    intro p hp
    obtain ⟨hp,h₅,ho⟩ := mem_filter.mp hp
    have hpr := Nat.prime_of_mem_primeFactors hp
    have he := multiplier_five_val hx hpr h₅ (odd_divisor hf hF ho) hk
    refine ⟨hpr,?_⟩
    rw [hpr.pow_dvd_iff_le_factorization (by positivity),hf,
      Nat.factorization_mul ha.ne' (pow_ne_zero _ hb),Nat.factorization_mul ha.ne' (pow_ne_zero _ hk.ne')]
    simp only [Finsupp.add_apply,Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,he,le_refl]
  have hl : (x^2-1).natAbs^k ≤ F := by
    rcases (show 1 ≤ k from hk).eq_or_lt with hk|hk
    · rw [← hk,pow_one,hf]
      exact Nat.le_mul_of_pos_right _ (by positivity)
    have he : (F : ℤ) = (x^2-1)*((pellBase x)^k).y^2 := by
      rw [hf,Nat.cast_mul,Nat.cast_pow,Int.natAbs_of_nonneg (by nlinarith : 0 ≤ x^2-1)]
      rw [← Nat.cast_pow,← Int.natAbs_pow,Int.natAbs_of_nonneg (sq_nonneg _)]
      rfl
    exact (power_lower (u := pellBase x) hx hk he).le
  refine ⟨hd,?_⟩
  calc
    _ ≤ ((x^2-1).natAbs * k^2)^k :=
      Nat.pow_le_pow_left (Nat.le_of_dvd (by positivity) hd) _
    _ = k^(2*k)*(x^2-1).natAbs^k := by rw [mul_pow,← pow_mul,mul_comm]
    _ ≤ _ := Nat.mul_le_mul_left _ hl

end Brocard.Orders
