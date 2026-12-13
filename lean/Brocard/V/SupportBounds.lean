import Brocard.V.ExponentDivisibility
import Brocard.V.BlockTransfer
import Brocard.V.DoubleBound

/-!
Claim V1.23. Support tests at each prime index in every integral
order. At odd primes removing the exceptional block before raising
the mass to a power gives an equivalent test with smaller integers.
-/

namespace Brocard.Orders

open Pell Finset

variable {D x : ℤ} {u : Solution₁ D} {p q F A k d : ℕ} {S : Finset ℕ}

def blocks (F : ℕ) (S : Finset ℕ) : ℕ := ∏ p ∈ S, p^F.factorization p

theorem blocks_divide (h : ∀ p ∈ S, Nat.Prime p ∧ p^F.factorization p ∣ A) :
    blocks F S ∣ A := by
  rw [← Int.natCast_dvd_natCast,blocks,Nat.cast_prod]
  apply prod_dvd_of_coprime
  · intro p hp r hr hpr
    exact (Nat.coprime_pow_primes _ _ (h p hp).1 (h r hr).1 hpr).isCoprime
  exact fun p hp => Int.natCast_dvd_natCast.mpr (h p hp).2

theorem power_factorization (h : (F : ℤ) = D*(u^q).y^2) :
    F = (u.x^2-1).natAbs * (multiplier u.x q).natAbs^2 := by
  rw [power_y,mul_pow,← mul_assoc,u.prop_y] at h
  simpa only [Int.natAbs_natCast,Int.natAbs_mul,Int.natAbs_pow] using congrArg Int.natAbs h

theorem offset (hx : 1 < x) : (x^2-1).natAbs + 1 = x.natAbs^2 := by
  rw [← Int.natAbs_pow]
  have : 1 < x^2 := by nlinarith
  omega

theorem power_lower (hx : 1 < u.x) (hq : 1 < q) (h : (F : ℤ) = D*(u^q).y^2) :
    (u.x^2-1).natAbs^q < F := by
  let a := (u.x^2-1).natAbs
  have ha : 0 < a := by
    have : 1 < u.x^2 := by nlinarith
    unfold a
    omega
  have hx' : a < u.x.natAbs^2 := by rw [← offset hx]; exact Nat.lt_succ_self _
  obtain ⟨i,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : q ≠ 0)
  have hv : u.x.natAbs^i ≤ (multiplier u.x (i+1)).natAbs := by
    rw [← Int.natAbs_pow]
    have ht := pell_y_growth (pellBase u.x) (zero_lt_one.trans hx) (by exact one_pos) i
    change u.x^i ≤ multiplier u.x (i+1) at ht
    have := pow_pos (zero_lt_one.trans hx) i
    omega
  rw [power_factorization h,pow_succ']
  apply Nat.mul_lt_mul_of_pos_left _ ha
  apply lt_of_lt_of_le _ (Nat.pow_le_pow_left hv 2)
  rw [← pow_mul,mul_comm i,pow_mul]
  exact Nat.pow_lt_pow_left hx' (by omega)

theorem offset_dvd (u : Solution₁ D) : D.natAbs ∣ (u.x^2-1).natAbs := by
  rw [← u.prop_y,Int.natAbs_mul]
  exact dvd_mul_right _ _

theorem odd_support (u : Solution₁ D) (h : (F : ℤ) = D*(u^q).y^2) (hq : q.Prime)
    (hs : S ⊆ D.natAbs.primeFactors) (hn : q ∉ S) :
    blocks F S ∣ (u.x^2-1).natAbs := by
  apply blocks_divide
  intro p hp
  obtain ⟨hp',hd,_⟩ := Nat.mem_primeFactors.mp (hs hp)
  refine ⟨hp',?_⟩
  have he : p ^ F.factorization p ∣ F := Nat.ordProj_dvd _ _
  conv at he => rhs; rw [power_factorization h]
  apply Carries.block_transfer hp' (hd.trans (offset_dvd u)) (k := q) _ _ he
  · intro h'
    exact hn ((Nat.prime_dvd_prime_iff_eq hp' hq).mp h' ▸ hp)
  intro i ha hb
  exact (multiplier_iff (Int.natCast_dvd.mpr ha) q).mp (Int.natCast_dvd.mpr hb)

theorem square_support (u : Solution₁ D) (h : (F : ℤ) = D*(u^2).y^2) :
    blocks F D.natAbs.primeFactors ∣ 4*(u.x^2-1).natAbs := by
  apply blocks_divide
  intro p hp
  obtain ⟨hp',hd,_⟩ := Nat.mem_primeFactors.mp hp
  refine ⟨hp',?_⟩
  have he : p ^ F.factorization p ∣ F := Nat.ordProj_dvd _ _
  have hm : (multiplier u.x 2).natAbs = 2*u.x.natAbs := by
    rw [multiplier,square_y]
    simp [pellBase,Int.natAbs_mul]
  conv at he => rhs; rw [power_factorization h,hm,mul_pow,← mul_assoc,mul_comm _ (2^2)]
  have hc : Nat.Coprime p u.x.natAbs := by
    apply hp'.coprime_iff_not_dvd.mpr
    intro hh
    have hv := hd.trans (offset_dvd u)
    have hw := hh.trans (dvd_pow_self _ (by decide : 2 ≠ 0))
    have : p ∣ 1 := by
      rw [← Int.natAbs_pow] at hw
      have h₁ := Int.natCast_dvd.mpr hw
      have h₂ := Int.natCast_dvd.mpr hv
      rw [← Int.natCast_dvd_natCast, Nat.cast_one]
      convert dvd_sub h₁ h₂ using 1
      ring
    exact hp'.not_dvd_one this
  exact ((hc.pow_left _).pow_right 2).dvd_of_dvd_mul_right he

theorem square_formula (hx : 1 < u.x) (h : (F : ℤ) = D*(u^2).y^2) :
    F = 4*((u.x^2-1).natAbs+1)*(u.x^2-1).natAbs := by
  have hm : (multiplier u.x 2).natAbs = 2*u.x.natAbs := by
    rw [multiplier,square_y]
    simp [pellBase,Int.natAbs_mul]
  rw [power_factorization h,hm,offset hx]
  ring

theorem block_omission (F q : ℕ) (S : Finset ℕ) :
    blocks F S = blocks F (S.erase q) * q^(if q ∈ S then F.factorization q else 0) := by
  by_cases h : q ∈ S
  · rw [if_pos h]
    exact (Finset.prod_erase_mul _ (fun p => p^F.factorization p) h).symm
  simp [h]

theorem support_bounds (hx : 1 < u.x) (h : (F : ℤ) = D*(u^q).y^2) (hq : q.Prime) :
    let W := blocks F D.natAbs.primeFactors
    (q = 2 → W^2 < 4*F) ∧
    (q ≠ 2 → W^q < F*q^(q*(if q ∣ D.natAbs then F.factorization q else 0))) := by
  have ha : 0 < (u.x^2-1).natAbs := by
    have : 1 < u.x^2 := by nlinarith
    omega
  constructor
  · rintro rfl
    exact Carries.double_bound ha (square_formula hx h) (square_support u h)
  intro _
  let S := D.natAbs.primeFactors
  have hl := Nat.le_of_dvd ha (odd_support u h hq (Finset.erase_subset q S) (notMem_erase q S))
  have hd := Int.natAbs_ne_zero.mpr (Solution₁.d_pos_of_one_lt_x hx).ne'
  have he : q ∈ S ↔ q ∣ D.natAbs := by simp [S,Nat.mem_primeFactors,hq,hd]
  change blocks F S ^ q < _
  rw [block_omission F q S,mul_pow,← pow_mul,mul_comm _ q,if_congr he rfl rfl]
  exact Nat.mul_lt_mul_of_pos_right ((Nat.pow_le_pow_left hl _).trans_lt
    (power_lower hx hq.one_lt h)) (pow_pos hq.pos _)

end Brocard.Orders
