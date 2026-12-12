import Brocard.Modular.DoubleSquareBound
import Brocard.Modular.LowerFactorCRT

/-!
Claim B5.28. Suppose F > 0, m² = F+1, m+1 = 2t² and 2(t+1) = d y². Use residues −1
and 1 for t on the full blocks in W′, with −1 selected by the test on d in B5.27.
Add residue 0 modulo p^(e/2) for each other odd prime divisor p of F with exponent e
where d is a nonsquare. If the combined modulus M satisfies F ≤ M⁴, then t is the
least nonnegative Chinese remainder.
-/

namespace Brocard.Descent

/-- All the odd prime divisors that determine a residue of t for the given d. -/
def rootPrimes (F d : ℕ) : Finset ℕ :=
  F.primeFactors.filter fun p => p ≠ 2 ∧ (firstRow F p ∨ ¬ IsSquare (d : ZMod p))

/-- The extra primes enter through a square, hence with half their original exponent. -/
def rootExponent (F p : ℕ) : ℕ :=
  if firstRow F p then F.factorization p else F.factorization p / 2

/-- A first row selects one of the two signs. Each extra prime forces zero. -/
def rootResidue (F d p : ℕ) : ℕ :=
  if firstRow F p then (if upperBit d p then ordProj[p] F - 1 else 1) else 0

/-- The product of the moduli used for the upper root. -/
def rootModulus (F d : ℕ) : ℕ :=
  ∏ p ∈ rootPrimes F d, p ^ rootExponent F p

/-- The least nonnegative representative predicted for the upper root. -/
def rootCandidate (F d : ℕ) : ℕ :=
  primePowerCRT (rootPrimes F d)
    (fun _ hp => Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1)
    (rootExponent F) (rootResidue F d)

/-- At an extra prime neither neighbor is possible, so the entire power comes from t². -/
lemma root_extra_exponent {F a b c d t y p : ℕ} (hp : p.Prime) (hc : ¬p ∣ c)
    (hF : F ≠ 0) (he : F = a * b * t ^ 2) (hg : a + c ^ 2 = b)
    (hy : b = d * y ^ 2) (hr : ¬firstRow F p) (hd : ¬ IsSquare (d : ZMod p)) :
    F.factorization p = 2 * t.factorization p := by
  have hn : ¬p ∣ d := by
    intro h
    exact hd (by rw [(ZMod.natCast_eq_zero_iff _ _).mpr h]; exact IsSquare.zero)
  have ha : ¬p ∣ a :=
    fun h => not_upperBit_of_dvd_lower hp hc (hg.trans hy) h (Or.inr hd)
  have hb : ¬p ∣ b :=
    fun h => hr ((firstRow_iff_of_dvd_upper hp hc hF he hg hy h hn).mpr hd)
  have hab : ¬p ∣ a * b := fun h => (hp.dvd_mul.mp h).elim ha hb
  have h0 : a * b ≠ 0 := by intro h; simp [he, h] at hF
  have ht : t ≠ 0 := by rintro rfl; simp [he] at hF
  rw [he, Nat.factorization_mul h0 (pow_ne_zero 2 ht), Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul, Nat.factorization_eq_zero_of_not_dvd hab,
    zero_add]

/-- At first rows t cannot vanish, leaving the two neighboring factors to carry the block. -/
private lemma root_first_residue {F u t d y p : ℕ} (hp : p.Prime) (hc : ¬p ∣ 2)
    (hF : F ≠ 0) (he : F = ladderStep u) (hu : u + 1 = t ^ 2) (ht : 1 ≤ t)
    (hprod : F = 2 * (t - 1) * (2 * (t + 1)) * t ^ 2)
    (hy : 2 * (t + 1) = d * y ^ 2) (hr : firstRow F p) :
    t ≡ (if upperBit d p then ordProj[p] F - 1 else 1) [MOD ordProj[p] F] := by
  have hu0 : u ≠ 0 := by rintro rfl; simp [he, ladderStep] at hF
  have he' : F = u * (2 * t) ^ 2 := by rw [he]; unfold ladderStep; rw [hu]; ring
  have hr' : firstRow u p := by
    rw [he', firstRow_mul_sq_iff hp hu0 (by positivity)] at hr
    exact hr
  have hn : ¬p ∣ t := by
    intro h
    apply not_dvd_succ_of_firstRow hp hr'
    rw [hu, pow_two]
    exact dvd_mul_of_dvd_left h _
  have hg : 2 * (t - 1) + 2 ^ 2 = 2 * (t + 1) := by omega
  have h := firstRow_placement hp hc hF hprod hg hy hn hr
  have h2 := (hp.coprime_iff_not_dvd.mpr hc).pow_left (F.factorization p)
  by_cases hbit : upperBit d p
  · rw [if_pos hbit] at h ⊢
    exact modEq_pred_of_dvd_succ (Nat.ordProj_pos F p) (h2.dvd_of_dvd_mul_left h)
  · rw [if_neg hbit] at h ⊢
    exact ((Nat.modEq_iff_dvd' ht).mpr (h2.dvd_of_dvd_mul_left h)).symm

/-- Factor the difference of squares over the naturals without truncating. -/
lemma root_neighbors {u t : ℕ} (hu : u + 1 = t ^ 2) : u = (t - 1) * (t + 1) := by
  have ht1 : 1 ≤ t := Nat.one_le_iff_ne_zero.mpr (by rintro rfl; simp at hu)
  have hh : (t - 1) * (t + 1) + 1 = t ^ 2 := by
    nth_rw 2 3 [← Nat.sub_add_cancel ht1]
    ring
  exact Nat.add_right_cancel (hu.trans hh.symm)

/-- The neighboring factors with gap four absorb the factor 4 of F. -/
lemma root_product {F u t : ℕ} (he : F = ladderStep u) (hu : u + 1 = t ^ 2) :
    F = 2 * (t - 1) * (2 * (t + 1)) * t ^ 2 := by
  rw [he]
  unfold ladderStep
  rw [hu, root_neighbors hu]
  ring

/-- One step reduces the fourth power of the root strictly below F. -/
private lemma root_fourth_lt {F u t : ℕ} (hF : 0 < F) (he : F = ladderStep u)
    (hu : u + 1 = t ^ 2) : t ^ 4 < F := by
  have hu0 : u ≠ 0 := by rintro rfl; simp [he, ladderStep] at hF
  rw [show t ^ 4 = t ^ 2 * t ^ 2 by ring, ← hu, he]
  exact Nat.mul_lt_mul_of_pos_right (by omega : u + 1 < 4 * u) (by omega)

/-- Suppose F > 0, m² = F+1, m+1 = 2t² and 2(t+1) = d y². Use residues −1 and 1
for t on the full blocks in W′, with −1 selected by the test on d in B5.27. Add residue 0
modulo p^(e/2) for each other odd prime divisor p of F with exponent e where d is a
nonsquare. If the combined modulus M satisfies F ≤ M⁴, then t is the least nonnegative
Chinese remainder. -/
theorem upper_root_eq_crt {F m t d y : ℕ} (hF : 0 < F) (hm : F + 1 = m ^ 2)
    (ht : m + 1 = 2 * t ^ 2) (hy : 2 * (t + 1) = d * y ^ 2)
    (hsize : F ≤ rootModulus F d ^ 4) :
    t = rootCandidate F d := by
  obtain ⟨u, he, _, hu⟩ := square_upper_step hm ht
  have ht1 : 1 ≤ t := Nat.one_le_iff_ne_zero.mpr (by rintro rfl; simp at hu)
  have hprod := root_product he hu
  have hlt : t < rootModulus F d := by
    by_contra! hle
    exact (root_fourth_lt hF he hu).not_ge (hsize.trans (Nat.pow_le_pow_left hle 4))
  unfold rootCandidate
  apply eq_primePowerCRT _ _ _ _ hlt
  intro p hp
  obtain ⟨hpF, ho, hr⟩ := Finset.mem_filter.mp hp
  have hprime := Nat.prime_of_mem_primeFactors hpF
  have hc := hprime.coprime_iff_not_dvd.mp ((Nat.coprime_primes hprime Nat.prime_two).mpr ho)
  by_cases hv : firstRow F p
  · rw [rootResidue, rootExponent, if_pos hv, if_pos hv]
    exact root_first_residue hprime hc hF.ne' he hu ht1 hprod hy hv
  · have hg : 2 * (t - 1) + 2 ^ 2 = 2 * (t + 1) := by omega
    have hx := root_extra_exponent hprime hc hF.ne' hprod hg hy hv (hr.resolve_left hv)
    rw [rootResidue, rootExponent, if_neg hv, if_neg hv, hx, Nat.mul_div_cancel_left _ (by decide)]
    exact (Nat.ordProj_dvd t p).modEq_zero_nat

end Brocard.Descent
