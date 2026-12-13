import Brocard.Modular.ComplementaryFactorialDefect
import Brocard.Modular.UnitSquareTransport
import Brocard.Modular.SmoothLocalSquares

/-!
Claim U1.3. The valuation of the defect D and the unit of T D
determine every local decision for n!+1 at the external prime p.
In fact the test at one depth for each prime divisor suffices globally.
-/

namespace Brocard.PrimeJets

open LocalSquares

variable {n p k A : ℕ}

/-- Only one finite precision at each prime divisor is needed to certify
squarehood. This implication uses valuation parity, even for p = 2. -/
theorem square_at_divisors_iff (hA : A ≠ 0) :
    IsSquare A ↔ ∀ p ∈ A.primeFactors, IsSquare (A : ZMod (p ^ (A.factorization p + 1))) := by
  constructor
  · intro hs p _
    exact hs.map (Nat.castRingHom _)
  · intro h
    have he : ∀ p ∈ A.primeFactors, Even (A.factorization p) := by
      intro p hp
      have hpr := (Nat.mem_primeFactors.mp hp).1
      exact (square_after_zero hpr (Nat.ordProj_mul_ordCompl_eq_self A p).symm
        (Nat.not_dvd_ordCompl hpr hA) (h p hp)).1
    have hprod := Nat.factorization_prod_pow_eq_self hA
    rw [Nat.prod_factorization_eq_prod_primeFactors] at hprod
    refine (isSquare_iff_exists_sq _).mpr ⟨∏ p ∈ A.primeFactors, p ^ (A.factorization p / 2), ?_⟩
    rw [← Finset.prod_pow]
    refine hprod.symm.trans (Finset.prod_congr rfl ?_)
    intro p hp
    obtain ⟨a, ha⟩ := he p hp
    rw [← pow_mul, show A.factorization p / 2 * 2 = A.factorization p by omega]

/-- Every prime divisor of the successor lies above the index. -/
theorem external_squares_iff (n : ℕ) :
    IsSquare (n.factorial + 1) ↔
      ∀ p : ℕ, p.Prime → n < p → ∀ j : ℕ, IsSquare ((n.factorial + 1 : ℕ) : ZMod (p ^ j)) := by
  constructor
  · exact fun hs _ _ _ _ => hs.map (Nat.castRingHom _)
  · intro h
    apply (square_at_divisors_iff (by omega : n.factorial + 1 ≠ 0)).mpr
    intro p hp
    obtain ⟨hpr, hd, _⟩ := Nat.mem_primeFactors.mp hp
    exact h p hpr (lt_of_not_ge (fun hle => old_prime_unit hpr hle hd)) _

/-- At every depth the transported square test uses T times the
unit of D. The valuation of D is exactly that of F. -/
theorem transported_square_depth (hn : 4 ≤ n) (hp : p.Prime) (hsize : n + k + 1 = p) :
    let T := complementaryTail p k
    let F := n.factorial + 1
    let D := F * T
    let v := D.factorization p
    (D : ℤ) = (T : ℤ) - 1 + (p : ℤ) * wilsonQuotient p ∧
    v = F.factorization p ∧
    (∀ j : ℕ, IsSquare (F : ZMod (p ^ j)) ↔ j ≤ v ∨
      (Even v ∧ IsSquare ((T * ordCompl[p] D : ℕ) : ZMod p))) ∧
    (IsSquare F ↔ ∀ q : ℕ, q.Prime → n < q → ∀ j : ℕ, IsSquare (F : ZMod (q ^ j))) := by
  intro T F D v
  obtain ⟨hd, ht⟩ := complementary_factorial_defect hp hsize
  change ¬ p ∣ T at ht
  have ht0 : T ≠ 0 := fun h => ht (h.symm ▸ dvd_zero _)
  have hf0 : F ≠ 0 := Nat.succ_ne_zero _
  have hD0 : D ≠ 0 := mul_ne_zero hf0 ht0
  have hU : ¬ p ∣ T * ordCompl[p] D :=
    fun h => (hp.dvd_mul.mp h).elim ht (Nat.not_dvd_ordCompl hp hD0)
  have hTD : T * D = p ^ v * (T * ordCompl[p] D) := by
    calc
      T * D = T * (p ^ v * ordCompl[p] D) :=
        congrArg (T * ·) (Nat.ordProj_mul_ordCompl_eq_self D p).symm
      _ = _ := by ring
  refine ⟨?_, ?_, ?_, external_squares_iff n⟩
  · rw [show D = F * T by rfl, Nat.cast_mul]
    exact hd
  · change (F * T).factorization p = F.factorization p
    rw [Nat.factorization_mul hf0 ht0, Finsupp.add_apply, Nat.factorization_eq_zero_of_not_dvd ht,
      add_zero]
  · intro j
    have hu : IsUnit (T : ZMod (p ^ j)) := (ZMod.isUnit_iff_coprime _ _).mpr
      ((hp.coprime_iff_not_dvd.mpr ht).symm.pow_right j)
    have htr := unit_square_transport (F : ZMod (p ^ j)) (D : ZMod (p ^ j)) hu.unit
      (by rw [hu.unit_spec]; exact Nat.cast_mul _ _)
    rw [htr, hu.unit_spec, ← Nat.cast_mul]
    exact square_depth_iff hp (by omega) hTD hU j

end Brocard.PrimeJets
