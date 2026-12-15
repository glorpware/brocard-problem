import Mathlib

/-!
Claim W1.19. A common bound for excess hits at each prime, summed
over levels and windows, pays for the product of the missing factors
in the corresponding least common multiple divisibilities.

Uncompiled draft. This treats an arbitrary finite family. For factorial
successors take f i = (i!)^m + 1 and use the bound for the unit residue
−1 from W1.17 as the budget. The windows may overlap.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset

variable {ι : Type*}

private theorem count_levels (S : Finset ι) (f : ι → ℕ) (hf : ∀ i ∈ S, f i ≠ 0)
    {p : ℕ} (hp : p.Prime) :
    (S.prod f).factorization p =
      ∑ j ∈ Icc 1 ((S.lcm f).factorization p), (S.filter fun i => p ^ j ∣ f i).card := by
  let v := (S.lcm f).factorization p
  have hs (j : ℕ) : (S.filter fun i => p ^ j ∣ f i).card =
      ∑ i ∈ S, if p ^ j ∣ f i then 1 else 0 := by simp
  rw [Nat.factorization_prod_apply hf]
  simp_rw [hs]
  rw [sum_comm]
  refine sum_congr rfl fun i hi => ?_
  have hl : (f i).factorization p ≤ v :=
    (Nat.factorization_le_iff_dvd (hf i hi) (lcm_ne_zero_iff.mpr hf)).mpr
      (dvd_lcm hi) p
  have he : ((Icc 1 v).filter fun j => p ^ j ∣ f i) = Icc 1 ((f i).factorization p) := by
    ext j
    simp only [mem_filter, mem_Icc, hp.pow_dvd_iff_le_factorization (hf i hi)]
    omega
  simp only [sum_boole, Nat.cast_id, he, Nat.card_Icc, Nat.add_sub_cancel]

private theorem correction_le (S : Finset ι) (f : ι → ℕ) (u : ℕ) (hf : ∀ i ∈ S, f i ≠ 0)
    {p : ℕ} (hp : p.Prime) :
    (S.prod f / Nat.gcd (S.prod f) (S.lcm f ^ u)).factorization p ≤
      ∑ j ∈ Icc 1 ((S.lcm f).factorization p),
        ((S.filter fun i => p ^ j ∣ f i).card - u) := by
  have hn := prod_ne_zero_iff.mpr hf
  have hl := pow_ne_zero u (lcm_ne_zero_iff.mpr hf)
  let v := (S.lcm f).factorization p
  let r := fun j : ℕ => (S.filter fun i => p ^ j ∣ f i).card
  have hb : (S.prod f).factorization p ≤ (∑ j ∈ Icc 1 v, (r j - u)) + u * v := by
    calc
      _ = ∑ j ∈ Icc 1 v, r j := count_levels S f hf hp
      _ ≤ ∑ j ∈ Icc 1 v, (r j - u + u) := sum_le_sum fun _ _ => by omega
      _ = _ := by rw [sum_add_distrib, sum_const, smul_eq_mul, Nat.card_Icc,
        Nat.add_sub_cancel, mul_comm v u]
  rw [Nat.factorization_div (Nat.gcd_dvd_left _ _), Finsupp.tsub_apply,
    Nat.factorization_gcd hn hl, Finsupp.inf_apply, Nat.factorization_pow,
    Finsupp.smul_apply, smul_eq_mul, inf_eq_min]
  change (S.prod f).factorization p - min ((S.prod f).factorization p) (u * v) ≤
    ∑ j ∈ Icc 1 v, (r j - u)
  omega

/-- A simultaneous bound for all corrections, expressed by finite divisibility. -/
theorem product_corrections {α : Type*} (T : Finset α) (S : α → Finset ι)
    (f : ι → ℕ) (u : ℕ) (hf : ∀ n ∈ T, ∀ i ∈ S n, f i ≠ 0)
    {C : ℕ} (hC : C ≠ 0)
    (budget : ∀ p : ℕ, p.Prime →
      (∑ n ∈ T, ∑ j ∈ Icc 1 (((S n).lcm f).factorization p),
        (((S n).filter fun i => p ^ j ∣ f i).card - u)) ≤ C.factorization p) :
    (∏ n ∈ T, (S n).prod f / Nat.gcd ((S n).prod f) ((S n).lcm f ^ u)) ∣ C := by
  let g := fun n => (S n).prod f / Nat.gcd ((S n).prod f) ((S n).lcm f ^ u)
  have hg : ∀ n ∈ T, g n ≠ 0 := by
    intro n hn
    have hp := Nat.pos_of_ne_zero (prod_ne_zero_iff.mpr (hf n hn))
    exact (Nat.div_pos (Nat.le_of_dvd hp (Nat.gcd_dvd_left _ _))
      (Nat.gcd_pos_of_pos_left _ hp)).ne'
  change T.prod g ∣ C
  rw [← Nat.factorization_le_iff_dvd (prod_ne_zero_iff.mpr hg) hC]
  intro p
  by_cases hp : p.Prime
  · rw [Nat.factorization_prod_apply hg]
    exact le_trans (sum_le_sum fun n hn => correction_le (S n) f u (hf n hn) hp) (budget p hp)
  · rw [Nat.factorization_eq_zero_of_non_prime _ hp]
    exact Nat.zero_le _

end Brocard.Draft.FactorialGaps
