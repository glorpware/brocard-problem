import Brocard.Arithmetic.OddBlockLoss
import Brocard.V.RelativeCriterion

/-!
Claim A6.26. A cubic step forces a complete block at two, a
parity-dependent exponent at three, and all odd-valuation blocks
above three. The proof also applies to nonfactorial inputs.
-/

namespace Brocard.Orders

open Pell Finset

variable {F A n p : ℕ} {D : ℤ}

def threeCost (F : ℕ) := if Even (F.factorization 3) then F.factorization 3 - 2 else 1

def cubicMass (F : ℕ) := 2^F.factorization 2 * 3^threeCost F * blocks F (oddFive F)

theorem triadic_cost (ha : 0 < A) (hf : F = A*(4*A+3)^2) (hd : 3 ∣ F) :
    3 ≤ F.factorization 3 ∧ 3^threeCost F ∣ A := by
  have hp : Nat.Prime 3 := by decide
  have h₃ : 3 ∣ A := by
    rw [hf] at hd
    rcases hp.dvd_mul.mp hd with h|h
    · exact h
    have := hp.dvd_of_dvd_pow h
    omega
  have hv := hp.factorization_pos_of_dvd ha.ne' h₃
  have hw := hp.factorization_pos_of_dvd (show 4*A+3 ≠ 0 by omega) (by omega)
  have he : F.factorization 3 = A.factorization 3+2*(4*A+3).factorization 3 := by
    rw [hf,Nat.factorization_mul ha.ne' (by positivity),Finsupp.add_apply,
      Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul]
  refine ⟨by omega,?_⟩
  rw [hp.pow_dvd_iff_le_factorization ha.ne',threeCost]
  split_ifs with h <;> rw [Nat.even_iff] at h
  · have h₉ : 9 ∣ A := (hp.pow_dvd_iff_le_factorization (k := 2) ha.ne').mpr (by omega)
    have h₂ : ¬ 9 ∣ 4*A+3 := by omega
    have hh := mt (hp.pow_dvd_iff_le_factorization (k := 2) (show 4*A+3 ≠ 0 by omega)).mpr h₂
    omega
  omega

theorem cubic_full (ha : 0 < A) (hf : F = A*(4*A+3)^2) :
    blocks F (insert 2 (oddFive F)) ∣ A := by
  have hn : 0 < F := by rw [hf]; positivity
  apply blocks_divide
  intro p hp
  have h : p.Prime ∧ p ≠ 3 ∧ ¬p ∣ 4*A+3 := by
    rcases mem_insert.mp hp with rfl|h
    · exact ⟨Nat.prime_two,by decide,by omega⟩
    obtain ⟨hp,hl,ho⟩ := mem_filter.mp h
    have hpd := odd_divisor hf hn ho
    have hpr := Nat.prime_of_mem_primeFactors hp
    refine ⟨hpr,by omega,fun hd => ?_⟩
    have hd₃ := (Nat.dvd_add_right (dvd_mul_of_dvd_right hpd 4)).mp hd
    exact Nat.not_dvd_of_pos_of_lt (by decide : 0 < 3) (by omega : 3 < p) hd₃
  have hv : F.factorization p = A.factorization p := by
    rw [hf,Nat.factorization_mul ha.ne' (by positivity),Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd (mt h.1.dvd_of_dvd_pow h.2.2),add_zero]
  exact ⟨h.1,by rw [hv]; exact Nat.ordProj_dvd _ _⟩

theorem cubic_bound (ha : 0 < A) (hf : F = A*(4*A+3)^2) (hd : 3 ∣ F) :
    3 ≤ F.factorization 3 ∧ cubicMass F ∣ A ∧ 16*cubicMass F^3 < F := by
  obtain ⟨hl,h₃⟩ := triadic_cost ha hf hd
  have hp : Nat.Prime 3 := by decide
  have hc : Nat.Coprime (3^threeCost F) (blocks F (insert 2 (oddFive F))) := by
    apply Nat.Coprime.pow_left
    apply hp.coprime_iff_not_dvd.mpr
    intro hdv
    unfold blocks at hdv
    obtain ⟨p,hp',hv⟩ := (hp.prime.dvd_finset_prod_iff _).mp hdv
    have h : 3 ∣ p := hp.dvd_of_dvd_pow hv
    rcases mem_insert.mp hp' with rfl|hmem
    · omega
    obtain ⟨hh,hle,_⟩ := mem_filter.mp hmem
    have := (Nat.prime_dvd_prime_iff_eq hp (Nat.prime_of_mem_primeFactors hh)).mp h
    omega
  have hm := hc.mul_dvd_of_dvd_of_dvd h₃ (cubic_full ha hf)
  have h₂ : 2 ∉ oddFive F := by simp [oddFive]
  rw [blocks,prod_insert h₂,← mul_assoc,mul_comm (3^threeCost F)] at hm
  change cubicMass F ∣ A at hm
  refine ⟨hl,hm,?_⟩
  calc
    16*cubicMass F^3 ≤ 16*A^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.le_of_dvd ha hm) _)
    _ = A*(4*A)^2 := by ring
    _ < A*(4*A+3)^2 := Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left (by omega) (by decide)) ha
    _ = F := hf.symm

theorem cubic_pell_mass (u : Solution₁ D) (hs : PositivePower u 3)
    (he : (F : ℤ) = D*u.y^2) (hd : 3 ∣ F) :
    3 ≤ F.factorization 3 ∧ 16*cubicMass F^3 < F := by
  obtain ⟨w,hx,_,rfl⟩ := hs
  have ht : 1 < w.x^2 := by nlinarith
  have h₁ : 0 < (w.x^2-1).natAbs := by omega
  have h₂ : (multiplier w.x 3).natAbs = 4*(w.x^2-1).natAbs+3 := by
    rw [multiplier_three,← Int.ofNat_inj,Int.natAbs_of_nonneg (by omega),
      Nat.cast_add,Nat.cast_mul,Int.natAbs_of_nonneg (by omega)]
    rfl
  have hf := power_factorization he
  rw [h₂] at hf
  have h := cubic_bound h₁ hf hd
  exact ⟨h.1,h.2.2⟩

theorem cubic_index (u : Solution₁ D) (hu : IsFundamental u) (hn : 3 ≤ n)
    {k : ℕ} (hk : 0 < k) (hd : 3 ∣ k) (he : (n.factorial : ℤ) = D*(u^k).y^2) :
    3 ≤ n.factorial.factorization 3 ∧ 16*cubicMass n.factorial^3 < n.factorial :=
  cubic_pell_mass _ (positive_of_index hu hk hd) he (Nat.dvd_factorial (by decide) hn)

end Brocard.Orders
