import Brocard.V.ExponentDivisibility

/-!
Claim A6.65. Exact valuations at all factorial primes for powers
of an arbitrary positive Pell unit. The ramification at 3 at n = 5
is treated separately. At four the fundamental unit exhibits the
additional triadic digit.
-/

namespace Brocard.Orders

open Pell Finset

variable {x D : ℤ} {u : Solution₁ D} {n p i : ℕ}

theorem ramified_x_unit (u : Solution₁ D) (hp : p.Prime) (hd : (p : ℤ) ∣ D) :
    ¬ (p : ℤ) ∣ u.x := by
  intro he
  have hg : (p : ℤ) ∣ u.x^2-1 := by rw [← u.prop_y]; exact dvd_mul_of_dvd_left hd _
  have h : (p : ℤ) ∣ 1 := by
    convert dvd_sub (he.trans (dvd_pow_self _ (by decide : 2 ≠ 0))) hg using 1
    ring
  exact (Nat.prime_iff_prime_int.mp hp).not_unit (isUnit_of_dvd_one h)

theorem multiplier_two_depth (hd : (2 : ℤ) ∣ x^2-1) : ¬(2 : ℤ)^2 ∣ multiplier x 2 := by
  intro h
  rw [multiplier,square_y] at h
  change (2 : ℤ)^2 ∣ 2*x*1 at h
  have hx : 2 ∣ x := by norm_num at h; omega
  have hh := hx.trans (dvd_pow_self x (by decide : 2 ≠ 0))
  omega

theorem multiplier_three (x : ℤ) : multiplier x 3 = 4*(x^2-1)+3 := by
  rw [multiplier_recurrence x 1]
  simp [multiplier,sq,pellBase]
  ring

theorem multiplier_three_five (u : Solution₁ (Nat.factorial 5 : ℤ)) :
    ¬(3 : ℤ)^2 ∣ multiplier u.x 3 := by
  rw [multiplier_three,← u.prop_y]
  norm_num [Nat.factorial]
  intro h
  have ht : 3 ∣ 1+u.y^2 := by omega
  have hz := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mpr (by simpa using ht : ((3 : ℕ) : ℤ) ∣ 1+u.y^2)
  push_cast at hz
  exact (by decide : ∀ t : ZMod 3, 1+t^2 ≠ 0) _ hz

theorem factorial_multiplier_depth (u : Solution₁ (n.factorial : ℤ))
    (hn : 5 ≤ n) (hp : p.Prime) (hl : p ≤ n) :
    ¬(p : ℤ)^2 ∣ multiplier u.x p := by
  have hd : (p : ℤ) ∣ u.x^2-1 := by
    rw [← u.prop_y]
    exact dvd_mul_of_dvd_left (Int.natCast_dvd_natCast.mpr (Nat.dvd_factorial hp.pos hl)) _
  rcases hp.eq_two_or_odd with rfl|ho
  · exact multiplier_two_depth (by simpa using hd)
  by_cases h : p = 3
  · subst p
    rcases hn.eq_or_lt with rfl|h₆
    · exact multiplier_three_five u
    have hd' : ((9 : ℕ) : ℤ) ∣ u.x^2-1 := by
      rw [← u.prop_y]
      have h₁ : 9 ∣ n.factorial := (show 9 ∣ Nat.factorial 6 by decide).trans
        (Nat.factorial_dvd_factorial h₆)
      exact dvd_mul_of_dvd_left (Int.natCast_dvd_natCast.mpr h₁) _
    intro hm
    have := (multiplier_iff hd' 3).mp (by norm_num at hm ⊢; exact hm)
    omega
  have := hp.two_le
  exact multiplier_depth_one hp (by omega) hd

theorem ramified_lift (hx : 0 < u.x) (hy : 0 < u.y) (hp : p.Prime)
    (hd : (p : ℤ) ∣ D) (hm : ¬(p : ℤ)^2 ∣ multiplier u.x p)
    (hi : 0 < i) : yVal (u^i) p = yVal u p + i.factorization p := by
  have ht : (p : ℤ) ∣ u.x^2-1 := by rw [← u.prop_y]; exact dvd_mul_of_dvd_left hd _
  have he : ∀ j : ℕ, 0 < j → yVal (u^j) p =
      yVal u p + (multiplier u.x j).natAbs.factorization p := by
    intro j hj
    unfold yVal
    rw [power_y,Int.natAbs_mul,Nat.factorization_mul (Int.natAbs_ne_zero.mpr hy.ne')
      (Int.natAbs_ne_zero.mpr (multiplier_ne_zero hx hy hj)),Finsupp.add_apply]
  by_cases hb : p ∣ i
  · obtain ⟨k,rfl⟩ := hb
    have hk : 0 < k := Nat.pos_of_ne_zero (by intro h; simp [h] at hi)
    have h₁ := (multiplier_iff ht p).mpr (dvd_refl p)
    have hu : (p : ℤ) ∣ (u^p).y := by rw [power_y]; exact dvd_mul_of_dvd_right h₁ _
    have h₂ := Int.natAbs_ne_zero.mpr (multiplier_ne_zero hx hy hp.pos)
    have hs : (multiplier u.x p).natAbs.factorization p = 1 := by
      have h₃ := hp.factorization_pos_of_dvd h₂ (Int.natCast_dvd.mp h₁)
      rw [← Int.natAbs_dvd_natAbs,Int.natAbs_pow,Int.natAbs_natCast,
        hp.pow_dvd_iff_le_factorization h₂] at hm
      omega
    rw [pow_mul,yVal_lift hp (Solution₁.x_pow_pos hx _) (y_positive hx hy hp.pos) hu hk,
      he p hp.pos,hs,Nat.factorization_mul hp.ne_zero hk.ne',Finsupp.add_apply,
      hp.factorization_self,add_assoc]
  have h₁ := mt ((multiplier_iff ht i).mp ∘ Int.natCast_dvd.mpr) hb
  rw [he i hi,Nat.factorization_eq_zero_of_not_dvd h₁,Nat.factorization_eq_zero_of_not_dvd hb]

theorem internal_lift {u : Solution₁ (n.factorial : ℤ)} (hn : 5 ≤ n)
    (hx : 0 < u.x) (hy : 0 < u.y) (hp : p.Prime) (hl : p ≤ n)
    (hi : 0 < i) : yVal (u^i) p = yVal u p + i.factorization p :=
  ramified_lift hx hy hp (Int.natCast_dvd_natCast.mpr (Nat.dvd_factorial hp.pos hl))
    (factorial_multiplier_depth u hn hp hl) hi

theorem prime_product_val {S : Finset ℕ} (hS : ∀ p ∈ S, Nat.Prime p)
    (e : ℕ → ℕ) (hp : p ∈ S) : (∏ r ∈ S, r ^ e r).factorization p = e p := by
  rw [Nat.factorization_prod_apply (fun r hr => pow_ne_zero _ (hS r hr).ne_zero),
    Finset.sum_eq_single_of_mem p hp]
  · rw [Nat.factorization_pow,Finsupp.smul_apply,(hS p hp).factorization_self,smul_eq_mul,mul_one]
  intro r hr hne
  exact Nat.factorization_eq_zero_of_not_dvd fun h =>
    hne ((Nat.prime_dvd_prime_iff_eq (hS p hp) (hS r hr)).mp
      ((hS p hp).dvd_of_dvd_pow h)).symm

theorem valuation_vectors {u : Solution₁ (n.factorial : ℤ)} (hn : 5 ≤ n)
    (hx : 0 < u.x) (hy : 0 < u.y) (e : ℕ → ℕ) :
    (∃ i : ℕ, 1 ≤ i ∧ ∀ p : ℕ, p.Prime → p ≤ n → yVal (u^i) p = e p) ↔
    ∀ p : ℕ, p.Prime → p ≤ n → yVal u p ≤ e p := by
  constructor
  · rintro ⟨i,hi,he⟩ p hp hl
    rw [← he p hp hl,internal_lift hn hx hy hp hl hi]
    omega
  intro he
  let f (p : ℕ) := e p - yVal u p
  let S := n.factorial.primeFactors
  have hp' : ∀ p ∈ S, Nat.Prime p := fun _ => Nat.prime_of_mem_primeFactors
  refine ⟨∏ p ∈ S, p ^ f p,prod_pos (fun p hp => pow_pos (hp' p hp).pos _),?_⟩
  intro p hp hl
  have hm : p ∈ S := Nat.mem_primeFactors.mpr
    ⟨hp,Nat.dvd_factorial hp.pos hl,Nat.factorial_ne_zero _⟩
  rw [internal_lift hn hx hy hp hl (prod_pos fun r hr => pow_pos (hp' r hr).pos _),
    prime_product_val hp' f hm,Nat.add_sub_of_le (he p hp hl)]

def fourUnit : Solution₁ 24 := Solution₁.mk 5 1 (by decide)

theorem four_generator : IsFundamental fourUnit :=
  fundamental_height (by decide) (by decide) (by decide)

theorem four_lift (hi : 0 < i) :
    yVal (fourUnit^i) 2 = i.factorization 2 ∧
    yVal (fourUnit^i) 3 = if 3 ∣ i then i.factorization 3 + 1 else 0 := by
  have hx := four_generator.x_pos
  have hy := four_generator.2.1
  have hp : Nat.Prime 3 := by decide
  constructor
  · have h₁ : yVal fourUnit 2 = 0 := by change Nat.factorization 1 2 = _; simp
    rw [ramified_lift hx hy Nat.prime_two (by decide) (by decide) hi,h₁,zero_add]
  by_cases hd : 3 ∣ i
  · rw [if_pos hd]
    obtain ⟨k,rfl⟩ := hd
    have hk : 0 < k := by omega
    have hv := y_positive hx hy hp.pos
    have h₁ : yVal (fourUnit^3) 3 = 2 := by
      have hl := (yVal_iff (e := 2) hp hv.ne').mp (by decide)
      have hu := mt (yVal_iff (e := 3) hp hv.ne').mpr (by decide)
      omega
    rw [pow_mul,yVal_lift hp (Solution₁.x_pow_pos hx _) hv (by decide) hk,
      h₁,Nat.factorization_mul hp.ne_zero hk.ne',Finsupp.add_apply,hp.factorization_self]
    omega
  rw [if_neg hd]
  unfold yVal
  apply Nat.factorization_eq_zero_of_not_dvd
  intro hh
  have h := Int.natCast_dvd.mpr hh
  rw [power_y,show fourUnit.y = 1 from rfl,one_mul] at h
  exact hd ((multiplier_iff (by decide : ((3 : ℕ) : ℤ) ∣ fourUnit.x^2-1) i).mp h)

theorem internal_valuation :
    (∀ n : ℕ, 5 ≤ n → ∀ u : Solution₁ (n.factorial : ℤ), 0 < u.x → 0 < u.y →
      (∀ p i : ℕ, p.Prime → p ≤ n → 1 ≤ i → yVal (u^i) p = yVal u p + i.factorization p) ∧
      (∀ e : ℕ → ℕ, (∃ i : ℕ, 1 ≤ i ∧ ∀ p : ℕ, p.Prime → p ≤ n → yVal (u^i) p = e p) ↔
        ∀ p : ℕ, p.Prime → p ≤ n → yVal u p ≤ e p)) ∧
    IsFundamental fourUnit ∧ fourUnit.x = 5 ∧ fourUnit.y = 1 ∧
    (∀ i : ℕ, 1 ≤ i → yVal (fourUnit^i) 2 = i.factorization 2 ∧
      yVal (fourUnit^i) 3 = if 3 ∣ i then i.factorization 3 + 1 else 0) :=
  ⟨fun _ hn _ hx hy => ⟨fun _ _ => internal_lift hn hx hy,valuation_vectors hn hx hy⟩,
    four_generator,rfl,rfl,fun _ => four_lift⟩

end Brocard.Orders
