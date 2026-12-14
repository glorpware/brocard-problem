import Brocard.Modular.QuarticLocalRoots

/-!
Claim B8.34. Express B8.41 at the normalized factorial N = n!/4.
We prove the central branch criterion for every positive N.
-/

namespace Brocard.Upper

open Descent PadicInt

variable {p N n : ℕ} [Fact p.Prime]

def NormalRoot (N : ℕ) (x : ℤ_[p]) := x^2*(x^2-1) = N

theorem normal_iff (x : ℤ_[p]) : NormalRoot N x ↔ LocalRoot (4*N) x := by
  rw [LocalRoot,NormalRoot,Nat.cast_mul,Nat.cast_ofNat,mul_assoc]
  exact (mul_right_inj' (by norm_num : (4 : ℤ_[p]) ≠ 0)).symm

theorem two_normal (hn : N ≠ 0) (hd : 2 ∣ N) :
    (∃ x : ℤ_[2], NormalRoot N x ∧ (2 : ℤ_[2]) ∣ x) ↔
      Even (N.factorization 2) ∧
        ordCompl[2] N ≡ 2^(N.factorization 2)-1 [MOD 8] := by
  obtain ⟨y,w,hb⟩ := small_branch hn hd
  have he : (∃ x : ℤ_[2], NormalRoot N x ∧ (2 : ℤ_[2]) ∣ x) ↔ IsSquare y := by
    rw [isSquare_iff_exists_sq]
    apply exists_congr
    intro x
    rw [normal_iff,show (2 : ℤ_[2]) = ((2 : ℕ) : ℤ_[2]) from rfl,
      ← norm_lt_one_iff_dvd,small_iff,(classify hb (show 4*N = 4*N from rfl) x).2.1,eq_comm]
  rw [he,dyadic_small hb hd hn]
  apply and_congr_right
  intro hv
  have hl := Nat.prime_two.factorization_pos_of_dvd hn hd
  rw [Nat.even_iff] at hv
  by_cases h₂ : N.factorization 2 = 2
  · rw [h₂,Nat.ModEq]
    norm_num
  have h₄ : 4 ≤ N.factorization 2 := by omega
  have h₈ : 8 ∣ 2^N.factorization 2 := pow_dvd_pow 2 (by omega : 3 ≤ N.factorization 2)
  have h₁ := pow_pos (by decide : 0 < (2 : ℕ)) (N.factorization 2)
  rw [Nat.ModEq]
  omega

theorem normalized_central (hn : N ≠ 0) (hd : p ∣ N) :
    (∃ x : ℤ_[p], NormalRoot N x ∧ (p : ℤ_[p]) ∣ x) ↔
    Even (N.factorization p) ∧
      (if p = 2 then ordCompl[2] N ≡ 2^(N.factorization 2)-1 [MOD 8]
       else IsSquare (-(↑(ordCompl[p] N) : ZMod p))) := by
  have hp : p.Prime := Fact.out
  split_ifs with ho
  · subst p
    exact two_normal hn hd
  obtain ⟨y,w,hb⟩ := small_branch hn hd
  have he : (∃ x : ℤ_[p], NormalRoot N x ∧ (p : ℤ_[p]) ∣ x) ↔ IsSquare y := by
    rw [isSquare_iff_exists_sq]
    apply exists_congr
    intro x
    rw [normal_iff,← norm_lt_one_iff_dvd,small_iff,
      (classify hb (show 4*N = 4*N from rfl) x).2.1,eq_comm]
  have hF : 4*N ≠ 0 := by positivity
  have hr : firstRow (4*N) p ↔ firstRow N p := by
    rw [mul_comm,show 4 = (2 : ℕ)^2 by decide]
    exact firstRow_mul_sq_iff hp hn (by decide)
  have h₁ : p ∣ 4*N := dvd_mul_of_dvd_right hd _
  rw [he,small_square ho hb (show 4*N = 4*N from rfl) hn hd,mem_eligible hF,hr,unforced_iff]
  tauto

theorem normalized_unit (hn : N ≠ 0) (h₈ : 8 ∣ N) (hd : p ∣ N) :
    ∃ x : ℤ_[p], NormalRoot N x ∧ IsUnit x := by
  obtain ⟨y,w,hb⟩ := small_branch hn hd
  have hs : IsSquare (1-y) := by
    by_cases ho : p = 2
    · subst p
      exact (dyadic_outer hb).mpr ((Nat.prime_two.pow_dvd_iff_le_factorization hn).mp h₈)
    have hu : IsUnit (1-y) := by rw [unit_iff]; simp [hb.small]
    exact (odd_unit_square ho hu).mpr (by simp [hb.small])
  obtain ⟨x,hx⟩ := (isSquare_iff_exists_sq _).mp hs
  exact ⟨x,by rw [normal_iff,unit_iff]; exact (classify hb rfl x).2.2.mpr hx.symm⟩

theorem normalized_branches (hn : 8 ≤ n) (hd : p ∣ n.factorial/4) :
    let N := n.factorial / 4
    ((∃ x : ℤ_[p], NormalRoot N x ∧ (p : ℤ_[p]) ∣ x) ↔
      Even (N.factorization p) ∧
        (if p = 2 then ordCompl[2] N ≡ 2^(N.factorization 2)-1 [MOD 8]
         else IsSquare (-(↑(ordCompl[p] N) : ZMod p)))) ∧
    ∃ x : ℤ_[p], NormalRoot N x ∧ IsUnit x := by
  have h₃ := (by decide : 32 ∣ Nat.factorial 8).trans (Nat.factorial_dvd_factorial hn)
  have h₄ := (by decide : 4 ∣ 32).trans h₃
  have he := Nat.mul_div_cancel' h₄
  have hN : n.factorial/4 ≠ 0 := by
    intro h
    rw [h,mul_zero] at he
    exact Nat.factorial_ne_zero n he.symm
  have h₈ : 8 ∣ n.factorial/4 := Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 4)
    (by rw [he]; exact h₃)
  exact ⟨normalized_central hN hd,normalized_unit hN h₈ hd⟩

end Brocard.Upper
