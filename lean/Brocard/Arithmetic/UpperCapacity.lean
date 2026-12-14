import Brocard.Arithmetic.ConsecutiveFactors
import Brocard.Modular.UpperLabels
import Brocard.Arithmetic.FactorialKernel
import Brocard.Arithmetic.InternalValuation

/-!
Claim A9.38. The eligible odd primes are exactly the complement of
B5.24 among odd divisors. We retain their entire half-blocks and
the additional power of two when its unit test permits it.
-/

namespace Brocard.Upper

open Descent Finset

variable {F t p n m : ℕ}

/-- Odd eligible primes. -/
def eligible (F : ℕ) := F.primeFactors.filter fun p => p ≠ 2 ∧ ¬firstRow F p

theorem mem_eligible (hF : F ≠ 0) :
    p ∈ eligible F ↔ p.Prime ∧ p ∣ F ∧ p ≠ 2 ∧ ¬firstRow F p := by
  simp [eligible,Nat.mem_primeFactors,hF,and_assoc]

theorem eligible_spec (hF : F ≠ 0) :
    p ∈ eligible F ↔ p.Prime ∧ p ∣ F ∧ p ≠ 2 ∧ Even (F.factorization p) ∧
      IsSquare (-(↑(ordCompl[p] F) : ZMod p)) := by
  rw [mem_eligible hF,unforced_iff]

theorem eligible_iff_digits (n : ℕ) (hp : p.Prime) (ho : p ≠ 2) (hl : p ≤ n)
    (he : Even (n.factorial.factorization p)) :
    p ∈ eligible n.factorial ↔ IsSquare (-(↑(digitProd p n) : ZMod p)) := by
  letI : Fact p.Prime := ⟨hp⟩
  rw [eligible_spec (Nat.factorial_ne_zero _),unit_digits,he.neg_one_pow,one_mul]
  exact ⟨fun h => h.2.2.2.2,fun h => ⟨hp,hp.dvd_factorial.mpr hl,ho,he,h⟩⟩

theorem odd_center (ht : 2 ≤ t) (hp : p.Prime) (ho : p ≠ 2) (hd : p ∣ t) :
    p ∈ eligible (phi t) ∧ (phi t).factorization p = 2*t.factorization p := by
  have h := (phi_pos ht).ne'
  have h₁ : p ∣ phi t := by
    rw [central_form]
    exact dvd_mul_of_dvd_right (dvd_pow (dvd_mul_of_dvd_right hd 2) (by decide : 2 ≠ 0)) _
  have hn : ¬p ∣ t^2-1 := by
    have h₂ : p ∣ t^2 := dvd_pow hd (by decide)
    intro h₃
    have h₄ : p ∣ t^2-1+1 := by rwa [Nat.sub_add_cancel (by nlinarith)]
    exact hp.not_dvd_one ((Nat.dvd_add_right h₃).mp h₄)
  rw [mem_eligible h, firstRow_iff_of_not_dvd hp h (central_form t) hn]
  have hu : IsSquare (-((↑(t^2-1 : ℕ)) : ZMod p)) := by
    rw [Nat.cast_sub (by nlinarith : 1 ≤ t^2),Nat.cast_pow,Nat.cast_one,
      (ZMod.natCast_eq_zero_iff t p).mpr hd]
    simp
  refine ⟨⟨hp,h₁,ho,not_not.mpr hu⟩,?_⟩
  rcases odd_allocation ht hp ho with h|h|h
  · exact (h.2.1 hd).elim
  · exact (h.2.1 hd).elim
  exact h.2.1

def TwoEligible (F : ℕ) : Prop :=
  (F.factorization 2 = 4 ∧ Kernel.sf F % 8 = 3) ∨
  (6 ≤ F.factorization 2 ∧ Even (F.factorization 2) ∧ Kernel.sf F % 8 = 7)

lemma odd_sq_eight (h : ¬2 ∣ t) : t^2 % 8 = 1 := by
  rw [Nat.pow_mod]
  have : t%8 = 1 ∨ t%8 = 3 ∨ t%8 = 5 ∨ t%8 = 7 := by omega
  rcases this with e|e|e|e <;> rw [e]

theorem sf_odd_mod (ho : ¬2 ∣ F) : Kernel.sf F % 8 = F % 8 := by
  obtain ⟨_,he,_⟩ := Kernel.decomposition (show F ≠ 0 by omega)
  have hc : ¬2 ∣ Kernel.coeff F := fun h =>
    ho (he.symm ▸ dvd_mul_of_dvd_right (dvd_pow h (by decide : 2 ≠ 0)) (Kernel.sf F))
  have h := congrArg (fun a => a % 8) he
  dsimp at h
  rw [Nat.mul_mod,odd_sq_eight hc,mul_one,Nat.mod_mod] at h
  exact h.symm

theorem two_eligible (ht : 2 ≤ t) (hd : 2 ∣ t) : TwoEligible (phi t) := by
  have hs : Kernel.sf (phi t) % 8 = (t^2-1)%8 := by
    have h₂ : 2 ∣ t^2 := dvd_pow hd (by decide)
    have h₁ : 1 < t^2 := by nlinarith
    rw [central_form,Kernel.sf_square_mul (by omega) (by positivity),sf_odd_mod (by omega)]
  have h₁ := Nat.prime_two.factorization_pos_of_dvd (show t ≠ 0 by omega) hd
  have h₂ := Nat.prime_two.pow_dvd_iff_le_factorization (k := 2) (show t ≠ 0 by omega)
  have h₃ : 1 < t^2 := by nlinarith
  unfold TwoEligible
  rw [two_center ht hd,hs,Nat.even_iff]
  have hm := Nat.pow_mod t 2 8
  norm_num at h₂
  have : t%8 = 0 ∨ t%8 = 2 ∨ t%8 = 4 ∨ t%8 = 6 := by omega
  rcases this with e|e|e|e <;> rw [e] at hm <;> norm_num at hm <;> omega

def halfBlocks (F : ℕ) (S : Finset ℕ) := ∏ p ∈ S, p^(F.factorization p/2)

lemma half_pos {S : Finset ℕ} (hS : ∀ p ∈ S, Nat.Prime p) (F : ℕ) : 0 < halfBlocks F S :=
  Finset.prod_pos fun p hp => pow_pos (hS p hp).pos _

theorem half_val {S : Finset ℕ} (hS : ∀ q ∈ S, Nat.Prime q) (hp : p.Prime) (F : ℕ) :
    (halfBlocks F S).factorization p = if p ∈ S then F.factorization p/2 else 0 := by
  unfold halfBlocks
  split_ifs with h
  · exact Orders.prime_product_val hS (fun r => F.factorization r / 2) h
  rw [Nat.factorization_prod_apply (fun q hq => pow_ne_zero _ (hS q hq).ne_zero)]
  exact Finset.sum_eq_zero fun q hq => Nat.factorization_eq_zero_of_not_dvd fun hd =>
    h (((Nat.prime_dvd_prime_iff_eq hp (hS q hq)).mp (hp.dvd_of_dvd_pow hd)).symm ▸ hq)

def V (F : ℕ) := halfBlocks F (eligible F)

lemma primes (F : ℕ) : ∀ q ∈ eligible F, Nat.Prime q := fun _ h =>
  (Nat.mem_primeFactors.mp (Finset.mem_filter.mp h).1).1

theorem V_pos (F : ℕ) : 0 < V F := half_pos (primes F) F

theorem V_val (hp : p.Prime) (F : ℕ) :
    (V F).factorization p = if p ∈ eligible F then F.factorization p/2 else 0 :=
  half_val (primes F) hp F

theorem V_odd (F : ℕ) : ¬2 ∣ V F := by
  rw [Nat.prime_two.dvd_iff_one_le_factorization (V_pos F).ne',V_val Nat.prime_two]
  simp [eligible]

def capacity (F h : ℕ) := 2^h * V F

theorem capacity_pos (F h : ℕ) : 0 < capacity F h :=
  mul_pos (by positivity) (V_pos F)

theorem cap_val (hp : p.Prime) (F h : ℕ) :
    (capacity F h).factorization p =
      if p = 2 then h else if p ∈ eligible F then F.factorization p/2 else 0 := by
  rw [capacity,Nat.factorization_mul (by positivity) (V_pos F).ne',Finsupp.add_apply]
  by_cases he : p = 2
  · subst p
    rw [Nat.factorization_eq_zero_of_not_dvd (V_odd F),Nat.factorization_pow,
      Finsupp.smul_apply,smul_eq_mul,Nat.prime_two.factorization_self,if_pos rfl]
    omega
  have hn := mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp he
  rw [if_neg he,Nat.factorization_eq_zero_of_not_dvd (mt hp.dvd_of_dvd_pow hn),zero_add,V_val hp]

open scoped Classical in
noncomputable def twoHeight (F : ℕ) :=
  if TwoEligible F then F.factorization 2/2-1 else 0

noncomputable def K (F : ℕ) := capacity F (twoHeight F)

theorem selected_val (ht : 2 ≤ t) (hp : p.Prime) (hd : p ∣ t) :
    (capacity (phi t) (t.factorization 2)).factorization p = t.factorization p := by
  rw [cap_val hp]
  split_ifs with h h'
  · rw [h]
  · have hv := (odd_center ht hp h hd).2
    omega
  · exact (h' (odd_center ht hp h hd).1).elim

theorem mode_dvd (ht : 2 ≤ t) : t ∣ capacity (phi t) (t.factorization 2) := by
  apply (Nat.factorization_le_iff_dvd (by omega) (capacity_pos _ _).ne').mp
  intro p
  by_cases hp : p.Prime
  · by_cases hd : p ∣ t
    · exact (selected_val ht hp hd).ge
    · rw [Nat.factorization_eq_zero_of_not_dvd hd]; exact Nat.zero_le _
  rw [Nat.factorization_eq_zero_of_non_prime _ hp]
  exact Nat.zero_le _

theorem quartic_capacity (ht : 2 ≤ t) : t ∣ K (phi t) ∧ phi t ≤ phi (K (phi t)) := by
  have he : t.factorization 2 ≤ twoHeight (phi t) := by
    by_cases hd : 2 ∣ t
    · rw [twoHeight,if_pos (two_eligible ht hd),two_center ht hd]
      omega
    rw [Nat.factorization_eq_zero_of_not_dvd hd]
    exact Nat.zero_le _
  have hd : t ∣ K (phi t) := (mode_dvd ht).trans
    (mul_dvd_mul_right (pow_dvd_pow 2 he) _)
  exact ⟨hd,phi_mono (Nat.le_of_dvd (capacity_pos _ _) hd)⟩

theorem upper_capacity (hn : 4 ≤ n) (hm : IsSolution n m) (hs : (m+1)/2 = t^2) :
    (t ∣ K n.factorial ∧ n.factorial ≤ phi (K n.factorial)) ∧
    ∀ p : ℕ, p.Prime → p ≠ 2 → p ≤ n → Even (n.factorial.factorization p) →
      (p ∈ eligible n.factorial ↔ IsSquare (-(↑(digitProd p n) : ZMod p))) := by
  refine ⟨?_,fun _ => eligible_iff_digits n⟩
  obtain ⟨a,ha⟩ := solution_odd (by omega) hm
  have he := phi_of_upper_square (t := t) hm (by omega)
  rw [he]
  exact quartic_capacity (phi_ge_two (he ▸ Nat.factorial_pos n : 0 < phi t))

end Brocard.Upper
