import Brocard.Arithmetic.QuarticForm
import Brocard.Modular.FactorialUnitDigits

/-!
Claim B8.40. Each prime power of a quartic solution has a unique
allocation, with separate labels for the two outer neighbors.
-/

namespace Brocard.Upper

variable {n t p F m : ℕ}

def phi (t : ℕ) := 4 * t^2 * (t^2-1)

theorem phi_mono : Monotone phi := by
  intro a b h
  have h₂ := Nat.pow_le_pow_left h 2
  exact Nat.mul_le_mul (Nat.mul_le_mul_left 4 h₂) (Nat.sub_le_sub_right h₂ _)

theorem central_form (t : ℕ) : phi t = (t^2-1)*(2*t)^2 := by
  unfold phi
  ring

theorem phi_pos (ht : 2 ≤ t) : 0 < phi t :=
  lt_of_lt_of_le (by decide : 0 < phi 2) (phi_mono ht)

theorem phi_ge_two (h : 0 < phi t) : 2 ≤ t := by
  by_contra! h'
  interval_cases t <;> simp [phi] at h

theorem split_outer (ht : 2 ≤ t) : t^2-1 = (t-1)*(t+1) := by
  have he : (t - 1)*(t+1)+1 = t^2 := by
    rw [Nat.sub_mul,one_mul,Nat.mul_add,mul_one,sq]
    have := Nat.mul_le_mul ht ht
    omega
  omega

theorem phi_of_upper_square (hm : n.factorial+1 = m^2) (hs : m+1 = 2*t^2) :
    n.factorial = phi t := by
  have ht : 1 ≤ t^2 := by omega
  have hi : (m : ℤ)+1 = 2*(t : ℤ)^2 := by exact_mod_cast hs
  have he : (n.factorial : ℤ)+1 = (m : ℤ)^2 := by exact_mod_cast hm
  rw [show (m : ℤ) = 2*(t : ℤ)^2-1 by omega] at he
  have h := (Brocard.quartic_iff n t).mpr he
  unfold phi
  exact_mod_cast h

theorem label_sum (ht : 2 ≤ t) (p : ℕ) :
    (phi t).factorization p =
      (t-1).factorization p + (t+1).factorization p +
      2*(Nat.factorization 2 p + t.factorization p) := by
  rw [central_form,split_outer ht,
    Nat.factorization_mul (by exact mul_ne_zero (by omega) (by omega)) (by positivity),
    Nat.factorization_mul (by omega) (by omega),Nat.factorization_pow,
    Nat.factorization_mul (by decide) (by omega)]
  simp only [Finsupp.add_apply,Finsupp.smul_apply,smul_eq_mul]

theorem central_coprime (ht : 2 ≤ t) (hp : p.Prime) (hd : p ∣ t) :
    ¬p ∣ t-1 ∧ ¬p ∣ t+1 := by
  constructor
  · intro h
    have h' : p ∣ t-1+1 := by rwa [Nat.sub_add_cancel (by omega)]
    exact hp.not_dvd_one ((Nat.dvd_add_right h).mp h')
  · exact mt (Nat.dvd_add_right hd).mp hp.not_dvd_one

theorem odd_allocation (ht : 2 ≤ t) (hp : p.Prime) (ho : p ≠ 2) :
    ((t-1).factorization p = (phi t).factorization p ∧ ¬p ∣ t ∧ ¬p ∣ t+1) ∨
    ((t+1).factorization p = (phi t).factorization p ∧ ¬p ∣ t ∧ ¬p ∣ t-1) ∨
    (p ∣ t ∧ (phi t).factorization p = 2*t.factorization p ∧ ¬p ∣ t-1 ∧ ¬p ∣ t+1) := by
  have h₂ := mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ho
  have he := label_sum ht p
  rw [Nat.factorization_eq_zero_of_not_dvd h₂] at he
  by_cases hc : p ∣ t
  · obtain ⟨hl,hr⟩ := central_coprime ht hp hc
    rw [Nat.factorization_eq_zero_of_not_dvd hl,Nat.factorization_eq_zero_of_not_dvd hr] at he
    exact Or.inr (Or.inr ⟨hc, by omega,hl,hr⟩)
  rw [Nat.factorization_eq_zero_of_not_dvd hc] at he
  by_cases hl : p ∣ t-1
  · have hr : ¬p ∣ t+1 := by
      intro hr
      apply h₂
      rw [show 2 = t+1-(t-1) by omega]
      exact Nat.dvd_sub hr hl
    rw [Nat.factorization_eq_zero_of_not_dvd hr] at he
    exact Or.inl ⟨by omega,hc,hr⟩
  rw [Nat.factorization_eq_zero_of_not_dvd hl] at he
  exact Or.inr (Or.inl ⟨by omega,hc,hl⟩)

theorem two_center (ht : 2 ≤ t) (he : 2 ∣ t) :
    (phi t).factorization 2 = 2+2*t.factorization 2 := by
  obtain ⟨hl,hr⟩ := central_coprime ht Nat.prime_two he
  rw [label_sum ht,Nat.factorization_eq_zero_of_not_dvd hl,
    Nat.factorization_eq_zero_of_not_dvd hr,Nat.prime_two.factorization_self]
  omega

theorem two_outer (ht : 2 ≤ t) (ho : ¬2 ∣ t) :
    5 ≤ (phi t).factorization 2 ∧
    (((t-1).factorization 2 = 1 ∧ (t+1).factorization 2 = (phi t).factorization 2-3) ∨
     ((t+1).factorization 2 = 1 ∧ (t-1).factorization 2 = (phi t).factorization 2-3)) := by
  have he := label_sum ht 2
  rw [Nat.factorization_eq_zero_of_not_dvd ho,Nat.prime_two.factorization_self] at he
  have hl := Nat.prime_two.factorization_pos_of_dvd (show t-1 ≠ 0 by omega) (by omega)
  have hr := Nat.prime_two.factorization_pos_of_dvd (show t+1 ≠ 0 by omega) (by omega)
  have h₁ := Nat.prime_two.pow_dvd_iff_le_factorization (k := 2) (show t-1 ≠ 0 by omega)
  have h₂ := Nat.prime_two.pow_dvd_iff_le_factorization (k := 2) (show t+1 ≠ 0 by omega)
  norm_num at h₁ h₂
  omega

theorem three_labels (ht : 2 ≤ t) :
    (∀ p : ℕ, p.Prime → p ≠ 2 → p ∣ phi t →
      ((t-1).factorization p = (phi t).factorization p ∧ ¬p ∣ t ∧ ¬p ∣ t+1) ∨
      ((t+1).factorization p = (phi t).factorization p ∧ ¬p ∣ t ∧ ¬p ∣ t-1) ∨
      (p ∣ t ∧ (phi t).factorization p = 2*t.factorization p ∧ ¬p ∣ t-1 ∧ ¬p ∣ t+1)) ∧
    (2 ∣ t → (phi t).factorization 2 = 2+2*t.factorization 2) ∧
    (¬2 ∣ t → 5 ≤ (phi t).factorization 2 ∧
      (((t-1).factorization 2 = 1 ∧ (t+1).factorization 2 = (phi t).factorization 2-3) ∨
       ((t+1).factorization 2 = 1 ∧ (t-1).factorization 2 = (phi t).factorization 2-3))) :=
  ⟨fun _ hp ho _ => odd_allocation ht hp ho,two_center ht,two_outer ht⟩

end Brocard.Upper
