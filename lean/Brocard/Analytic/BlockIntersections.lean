import Brocard.Analytic.SignedAgreements

/-!
Claim C8.1. For 4 ≤ N ≤ i < j each signed root assigns every block of
N! / 4 to exactly one side. The two gcds are complementary products and
are coprime, even for the block at two. The square of the gcd of the
two roots divides a nonzero scaled difference.
-/

namespace Brocard.Analytic

open Finset

variable {N i j p T : ℕ} {x y : ℤ}

theorem FactorRoot.placement (hx : FactorRoot i x) (hN : 4 ≤ N) (hi : N ≤ i)
    (hp : p ∈ (N.factorial / 4).primeFactors) :
    let q : ℤ := fullBlock (N.factorial / 4) p
    (q ∣ x + 1 ↔ ¬ q ∣ x) := by
  obtain ⟨hl, hr⟩ := full_block_placement hp (hx.base_dvd hN hi)
  dsimp only
  rw [hr, hl]

/-- The factor on either diagonal is a unitary divisor of the base modulus. -/
theorem complementary_blocks_coprime (T : ℕ) (x y : ℤ) :
    (agreementProduct T x y).Coprime (disagreementProduct T x y) := by
  apply Nat.coprime_prod_left_iff.mpr
  intro p hp
  apply Nat.coprime_prod_right_iff.mpr
  intro r hr
  obtain ⟨hp', h⟩ := mem_filter.mp hp
  obtain ⟨hr', h'⟩ := mem_filter.mp hr
  apply Nat.coprime_pow_primes _ _ (Nat.prime_of_mem_primeFactors hp')
    (Nat.prime_of_mem_primeFactors hr')
  exact fun he => h' (he ▸ h)

/-- The complementary gcds are obtained simultaneously, without taking a
new choice of root for the divisibility by the square of the common divisor. -/
theorem block_intersections (hN : 4 ≤ N) (hi : N ≤ i) (hij : i < j)
    (hx : FactorRoot i x) (hy : FactorRoot j y) :
    let T := N.factorial / 4
    let R : ℤ := (j.factorial / i.factorial : ℕ)
    let A := agreementProduct T x y
    let B := disagreementProduct T x y
    (∀ p ∈ T.primeFactors, ((fullBlock T p : ℤ) ∣ x + 1 ↔ ¬ (fullBlock T p : ℤ) ∣ x) ∧
                           ((fullBlock T p : ℤ) ∣ y + 1 ↔ ¬ (fullBlock T p : ℤ) ∣ y)) ∧
    A = T.gcd (x - y).natAbs ∧ B = T.gcd (x + y + 1).natAbs ∧
    A * B = T ∧ A.Coprime B ∧ A ≤ (x - y).natAbs ∧ B ≤ (x + y + 1).natAbs ∧
    (x.natAbs.gcd y.natAbs : ℤ) ^ 2 ∣ R * x - y ∧ R * x - y ≠ 0 := by
  intro T R A B
  have hj := hi.trans hij.le
  obtain ⟨ha, hb, hd, hs, hsq⟩ := signed_agreements hN hi hj hij.ne hx hy
  refine ⟨fun _ hp => ⟨hx.placement hN hi hp, hy.placement hN hj hp⟩, ha, hb,
    block_partition (quarter_factorial_pos hN).ne' x y, complementary_blocks_coprime T x y,
    ?_, ?_, hsq hij⟩
  · exact ha.le.trans (Nat.le_of_dvd (Int.natAbs_pos.mpr hd) (Nat.gcd_dvd_right _ _))
  · exact hb.le.trans (Nat.le_of_dvd (Int.natAbs_pos.mpr hs) (Nat.gcd_dvd_right _ _))

end Brocard.Analytic
