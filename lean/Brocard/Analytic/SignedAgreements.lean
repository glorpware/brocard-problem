import Brocard.Analytic.FactorialPairGcdR3
import Mathlib

/-!
Claim C5.20. For distinct indices at least N ≥ 4, every signed choice
of consecutive factors assigns each full block of T = N! / 4 to one
of the two factors. The agreement product is gcd(T, |x−y|), and the
disagreement product is gcd(T, |x+y+1|). Both arguments are nonzero.
For increasing indices the squared gcd divides the nonzero scaled difference.
-/

namespace Brocard.Analytic

open Finset

/-- Either orientation of the consecutive factors. -/
def FactorRoot (i : ℕ) (x : ℤ) : Prop :=
  x * (x + 1) = ((i.factorial / 4 : ℕ) : ℤ)

/-- The complete prime-power block in a positive modulus. -/
def fullBlock (T p : ℕ) := p ^ T.factorization p

/-- Test the block itself, even when the exponent is greater than one. -/
abbrev agrees (T : ℕ) (x y : ℤ) (p : ℕ) : Prop :=
  ((fullBlock T p : ℤ) ∣ x ↔ (fullBlock T p : ℤ) ∣ y)

/-- Weight in ordinary integer units before taking logarithms. -/
def agreementProduct (T : ℕ) (x y : ℤ) : ℕ :=
  ∏ p ∈ T.primeFactors with agrees T x y p, fullBlock T p

/-- Complementary blocks, with the orientation of exactly one factor changed. -/
def disagreementProduct (T : ℕ) (x y : ℤ) : ℕ :=
  ∏ p ∈ T.primeFactors with ¬ agrees T x y p, fullBlock T p

variable {N i j T p : ℕ} {x y : ℤ}

theorem four_mul_quarter_factorial (hN : 4 ≤ N) :
    4 * (N.factorial / 4) = N.factorial :=
  Nat.mul_div_cancel' (Nat.dvd_factorial (by decide) hN)

theorem quarter_factorial_pos (hN : 4 ≤ N) : 0 < N.factorial / 4 := by
  have := four_mul_quarter_factorial hN
  have := Nat.factorial_pos N
  omega

theorem FactorRoot.factorial (h : FactorRoot i x) (hi : 4 ≤ i) :
    (i.factorial : ℤ) = 4 * (x * (x + 1)) := by
  rw [show x * (x + 1) = _ from h]
  exact_mod_cast (four_mul_quarter_factorial hi).symm

theorem FactorRoot.of_factorial (hi : 4 ≤ i)
    (h : (i.factorial : ℤ) = 4 * (x * (x + 1))) : FactorRoot i x := by
  unfold FactorRoot
  apply mul_left_cancel₀ (by norm_num : (4 : ℤ) ≠ 0)
  rw [← h]
  exact_mod_cast (four_mul_quarter_factorial hi).symm

theorem FactorRoot.ne_zero (h : FactorRoot i x) (hi : 4 ≤ i) : x ≠ 0 := by
  intro hx
  have hf := h.factorial hi
  simp [hx, Nat.factorial_ne_zero] at hf

theorem FactorRoot.flip (h : FactorRoot i x) : FactorRoot i (-(x + 1)) := by
  unfold FactorRoot at *
  rw [← h]
  ring

theorem FactorRoot.base_dvd (h : FactorRoot i x) (hN : 4 ≤ N) (hi : N ≤ i) :
    ((N.factorial / 4 : ℕ) : ℤ) ∣ x * (x + 1) := by
  rw [show x * (x + 1) = _ from h]
  apply Int.natCast_dvd_natCast.mpr
  rw [Nat.dvd_div_iff_mul_dvd (Nat.dvd_factorial (by decide) (hN.trans hi)),
    four_mul_quarter_factorial hN]
  exact Nat.factorial_dvd_factorial hi

theorem FactorRoot.index_eq (hx : FactorRoot i x) (hy : FactorRoot j x)
    (hi : 4 ≤ i) (hj : 4 ≤ j) : i = j := by
  have h : i.factorial = j.factorial := by
    exact_mod_cast (hx.factorial hi).trans (hy.factorial hj).symm
  rcases lt_trichotomy i j with hij | hij | hij
  · exact False.elim (((Nat.factorial_lt (by omega)).mpr hij).ne h)
  · exact hij
  · exact False.elim (((Nat.factorial_lt (by omega)).mpr hij).ne h.symm)

/-- At a prime of T, divisibility by the prime already specifies the whole block. -/
theorem full_block_placement (hp : p ∈ T.primeFactors) (hx : (T : ℤ) ∣ x * (x + 1)) :
    ((fullBlock T p : ℤ) ∣ x ↔ (p : ℤ) ∣ x) ∧
      ((fullBlock T p : ℤ) ∣ x + 1 ↔ ¬ (p : ℤ) ∣ x) := by
  obtain ⟨hpr, hd, ht⟩ := Nat.mem_primeFactors.mp hp
  have hpow : (p : ℤ) ∣ (fullBlock T p : ℤ) :=
    Int.natCast_dvd_natCast.mpr (Nat.dvd_ordProj_of_dvd ht hpr hd)
  have he : fullBlock T p ∣ x.natAbs * (x + 1).natAbs := by
    rw [← Int.natAbs_mul]
    exact (Nat.ordProj_dvd T p).trans (Int.natCast_dvd.mp hx)
  have hno : (p : ℤ) ∣ x → ¬ (p : ℤ) ∣ x + 1 := by
    intro h h'
    have h1 : (p : ℤ) ∣ 1 := by simpa using dvd_sub h' h
    exact hpr.not_dvd_one (by exact_mod_cast h1)
  refine ⟨⟨fun h => hpow.trans h, ?_⟩, ⟨fun h h' => hno h' (hpow.trans h), ?_⟩⟩
  · intro h
    have hc : p.Coprime (x + 1).natAbs :=
      hpr.coprime_iff_not_dvd.mpr fun h' => hno h (Int.natCast_dvd.mpr h')
    exact Int.natCast_dvd.mpr ((hc.pow_left _).dvd_of_dvd_mul_right he)
  · intro h
    have hc : p.Coprime x.natAbs :=
      hpr.coprime_iff_not_dvd.mpr fun h' => h (Int.natCast_dvd.mpr h')
    exact Int.natCast_dvd.mpr ((hc.pow_left _).dvd_of_dvd_mul_left he)

theorem block_partition (hT : T ≠ 0) (x y : ℤ) :
    agreementProduct T x y * disagreementProduct T x y = T := by
  unfold agreementProduct disagreementProduct
  rw [prod_filter_mul_prod_filter_not]
  simpa only [Nat.prod_factorization_eq_prod_primeFactors, fullBlock] using
    Nat.factorization_prod_pow_eq_self hT

theorem agreement_gcd (hT : T ≠ 0) (hx : (T : ℤ) ∣ x * (x + 1))
    (hy : (T : ℤ) ∣ y * (y + 1)) :
    agreementProduct T x y = T.gcd (x - y).natAbs := by
  have hdiv : agreementProduct T x y ∣ (x - y).natAbs := by
    apply Int.natCast_dvd.mp
    unfold agreementProduct
    rw [Nat.cast_prod]
    apply prod_dvd_of_coprime
    · intro p hp r hr hpr
      exact (Nat.coprime_pow_primes _ _ (Nat.prime_of_mem_primeFactors (mem_filter.mp hp).1)
        (Nat.prime_of_mem_primeFactors (mem_filter.mp hr).1) hpr).isCoprime
    intro p hp
    obtain ⟨hp', hxy⟩ := mem_filter.mp hp
    obtain ⟨ha, ha'⟩ := full_block_placement hp' hx
    obtain ⟨hb, hb'⟩ := full_block_placement hp' hy
    by_cases h : (fullBlock T p : ℤ) ∣ x
    · exact dvd_sub h (hxy.mp h)
    have hx' := ha'.mpr (mt ha.mpr h)
    have hy' := hb'.mpr (mt hb.mpr (mt hxy.mpr h))
    simpa only [add_sub_add_right_eq_sub] using dvd_sub hx' hy'
  have hc : (disagreementProduct T x y).Coprime (x - y).natAbs := by
    apply Nat.coprime_prod_left_iff.mpr
    intro p hp
    obtain ⟨hp', hxy⟩ := mem_filter.mp hp
    apply Nat.Coprime.pow_left
    apply (Nat.prime_of_mem_primeFactors hp').coprime_iff_not_dvd.mpr
    intro h
    have hz := Int.natCast_dvd.mpr h
    apply hxy
    rw [agrees, (full_block_placement hp' hx).1, (full_block_placement hp' hy).1]
    constructor
    · intro ha
      simpa using dvd_sub ha hz
    · intro hb
      simpa using dvd_add hz hb
  calc
    _ = (agreementProduct T x y).gcd (x - y).natAbs := (Nat.gcd_eq_left hdiv).symm
    _ = (agreementProduct T x y * disagreementProduct T x y).gcd (x - y).natAbs :=
      (hc.gcd_mul_right_cancel _).symm
    _ = _ := by rw [block_partition hT]

theorem flip_agreement (hy : (T : ℤ) ∣ y * (y + 1)) :
    agreementProduct T x (-(y + 1)) = disagreementProduct T x y := by
  unfold agreementProduct disagreementProduct
  congr 1
  apply filter_congr
  intro p hp
  rw [agrees, agrees, dvd_neg, (full_block_placement hp hy).2, (full_block_placement hp hy).1]
  tauto

theorem disagreement_gcd (hT : T ≠ 0) (hx : (T : ℤ) ∣ x * (x + 1))
    (hy : (T : ℤ) ∣ y * (y + 1)) :
    disagreementProduct T x y = T.gcd (x + y + 1).natAbs := by
  have hflip : (T : ℤ) ∣ -(y + 1) * (-(y + 1) + 1) := by
    rw [show -(y + 1) * (-(y + 1) + 1) = y * (y + 1) by ring]
    exact hy
  rw [← flip_agreement hy, agreement_gcd hT hx hflip, sub_neg_eq_add, add_assoc]

/-- Every pair of oriented factors at different indices has two nonzero
diagonals, including when either factor was chosen negative. -/
theorem signed_agreements (hN : 4 ≤ N) (hi : N ≤ i) (hj : N ≤ j) (hij : i ≠ j)
    (hx : FactorRoot i x) (hy : FactorRoot j y) :
    let T := N.factorial / 4
    let R : ℤ := (j.factorial / i.factorial : ℕ)
    agreementProduct T x y = T.gcd (x - y).natAbs ∧
    disagreementProduct T x y = T.gcd (x + y + 1).natAbs ∧
    x - y ≠ 0 ∧ x + y + 1 ≠ 0 ∧
    (i < j → (Int.gcd x y : ℤ) ^ 2 ∣ R * x - y ∧ R * x - y ≠ 0) := by
  intro T R
  have hi' := hN.trans hi
  have hj' := hN.trans hj
  have ht := (quarter_factorial_pos hN).ne'
  have ha := hx.base_dvd hN hi
  have hb := hy.base_dvd hN hj
  refine ⟨agreement_gcd ht ha hb, disagreement_gcd ht ha hb, ?_, ?_, ?_⟩
  · intro he
    exact hij (hx.index_eq (sub_eq_zero.mp he ▸ hy) hi' hj')
  · intro he
    have h : x = -(y + 1) := by omega
    exact hij (hx.index_eq (h.symm ▸ hy.flip) hi' hj')
  · intro hlt
    have hm : j.factorial / i.factorial * i.factorial = j.factorial :=
      Nat.div_mul_cancel (Nat.factorial_dvd_factorial hlt.le)
    have hgt : 1 < R := by
      have hfac := (Nat.factorial_lt (by omega)).mpr hlt
      have ha' : 1 < j.factorial / i.factorial := by
        by_contra! hle
        have := Nat.mul_le_mul_right i.factorial hle
        omega
      dsimp [R]
      exact_mod_cast ha'
    have hrel : (j.factorial : ℤ) = R * i.factorial := by
      dsimp [R]
      exact_mod_cast hm.symm
    rw [hx.factorial hi', hy.factorial hj'] at hrel
    apply factorial_pair_gcd_core_nonzero _ (Int.gcd_dvd_left x y) (Int.gcd_dvd_right x y)
      hgt (hx.ne_zero hi')
    linarith only [hrel]

end Brocard.Analytic
