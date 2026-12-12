import Brocard.Modular.FirstRowSquareClass
import Mathlib.Order.Iterate
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Claim B5.25. Let f(x) = 4x(x+1) and let W′ be the product of the full odd prime powers
selected in B5.24 for F. If F > 0 comes from applying f to a exactly j times and a+1 is a
square, then W′ divides a. Applying f to W′ the same number of times gives a lower bound
for F, with equality exactly when a = W′.
-/

namespace Brocard.Descent

/-- Odd prime divisors selected by the test in B5.24. -/
def firstPrimes (F : ℕ) : Finset ℕ :=
  F.primeFactors.filter fun p => p ≠ 2 ∧ firstRow F p

/-- W′ includes each selected prime to its full exponent in F. -/
def firstModulus (F : ℕ) : ℕ :=
  ∏ p ∈ firstPrimes F, ordProj[p] F

/-- A lower factor x gives square root 2x+1 of f(x)+1. -/
def ladderStep (x : ℕ) : ℕ := 4 * x * (x + 1)

/-- The formula for one step supplies a square at the next step. -/
lemma ladderStep_add_one (a : ℕ) : ladderStep a + 1 = (2 * a + 1) ^ 2 := by
  unfold ladderStep
  ring

/-- The order on lower factors is preserved strictly. -/
lemma ladderStep_strictMono : StrictMono ladderStep := by
  intro a b hab
  unfold ladderStep
  nlinarith [Nat.pow_lt_pow_left hab (by decide : 2 ≠ 0)]

/-- A selected prime cannot divide the successor of the tested integer. -/
lemma not_dvd_succ_of_firstRow {a p : ℕ} (hp : p.Prime) (hr : firstRow a p) :
    ¬p ∣ a + 1 := by
  intro hd
  have hn : ¬p ∣ a := fun h => hp.not_dvd_one ((Nat.dvd_add_iff_right h).mpr hd)
  have hz := (ZMod.natCast_eq_zero_iff _ _).mpr hd
  rw [Nat.cast_add, Nat.cast_one] at hz
  have hneg : -(a : ZMod p) = 1 := neg_eq_of_add_eq_zero_right hz
  simp [firstRow, Nat.factorization_eq_zero_of_not_dvd hn, hneg] at hr

/-- When the successor is square, one step preserves the selected prime and its exponent. -/
private lemma descend_one_step {a p : ℕ} (hp : p.Prime) (ho : p ≠ 2) (ha : a ≠ 0)
    (hs : IsSquare (a + 1)) (hr : firstRow (ladderStep a) p) :
    firstRow a p ∧ (ladderStep a).factorization p = a.factorization p := by
  obtain ⟨t, ht⟩ := hs.exists_sq
  have ht0 : t ≠ 0 := by rintro rfl; simp at ht
  have hk : 2 * t ≠ 0 := mul_ne_zero (by decide) ht0
  have he : ladderStep a = a * (2 * t) ^ 2 := by
    unfold ladderStep
    rw [ht]
    ring
  rw [he, firstRow_mul_sq_iff hp ha hk] at hr
  have h2 := (Nat.coprime_primes hp Nat.prime_two).mpr ho
  have hs' := hp.coprime_iff_not_dvd.mpr (not_dvd_succ_of_firstRow hp hr)
  have hn : ¬p ∣ 4 * (a + 1) := by
    apply hp.coprime_iff_not_dvd.mp
    exact (h2.pow_right 2).mul_right hs'
  have he' : ladderStep a = a * (4 * (a + 1)) := by unfold ladderStep; ring
  refine ⟨hr, ?_⟩
  rw [he', Nat.factorization_mul ha (by positivity), Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd hn, add_zero]

/-- Every intervening successor is square, so the selected exponent survives all steps. -/
private lemma descend_exponent {a p : ℕ} (hp : p.Prime) (ho : p ≠ 2)
    (hs : IsSquare (a + 1)) (j : ℕ) (hF : ladderStep^[j] a ≠ 0)
    (hr : firstRow (ladderStep^[j] a) p) :
    (ladderStep^[j] a).factorization p = a.factorization p := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply'] at hF hr ⊢
    have hn : ladderStep^[j] a ≠ 0 := by
      intro hz
      simp [hz, ladderStep] at hF
    have hs' : IsSquare (ladderStep^[j] a + 1) := by
      cases j with
      | zero => exact hs
      | succ j => rw [Function.iterate_succ_apply', ladderStep_add_one]; exact IsSquare.sq _
    obtain ⟨hr', he⟩ := descend_one_step hp ho hn hs' hr
    exact he.trans (ih hn hr')

/-- Let f(x) = 4x(x+1) and let W′ be the product of the full odd prime powers selected
in B5.24 for F. If F > 0 comes from applying f to a exactly j times and a+1 is a square,
then W′ divides a. Applying f to W′ the same number of times gives a lower bound for F,
with equality exactly when a = W′. -/
theorem firstModulus_dvd_and_bound {F a j : ℕ} (hF : 0 < F) (he : F = ladderStep^[j] a)
    (hs : IsSquare (a + 1)) :
    firstModulus F ∣ a ∧ ladderStep^[j] (firstModulus F) ≤ F ∧
      (ladderStep^[j] (firstModulus F) = F ↔ a = firstModulus F) := by
  have ha : 0 < a := by
    by_contra! hz
    have hzero := Function.iterate_fixed (show ladderStep 0 = 0 by rfl) j
    rw [he, Nat.eq_zero_of_le_zero hz, hzero] at hF
    exact Nat.lt_irrefl 0 hF
  have hd : firstModulus F ∣ a := by
    unfold firstModulus
    apply Finset.prod_dvd_of_isRelPrime
    · intro p hp q hq hne
      exact Nat.coprime_iff_isRelPrime.mp (Nat.coprime_pow_primes _ _
        (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1)
        (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hq).1) hne)
    · intro p hp
      obtain ⟨hpF, ho, hr⟩ := Finset.mem_filter.mp hp
      have hp' := Nat.prime_of_mem_primeFactors hpF
      rw [he] at hF hr ⊢
      rw [descend_exponent hp' ho hs j hF.ne' hr]
      exact Nat.ordProj_dvd a p
  have hm := ladderStep_strictMono.iterate j
  refine ⟨hd, (hm.monotone (Nat.le_of_dvd ha hd)).trans_eq he.symm, ?_⟩
  exact ⟨fun h => hm.injective (he.symm.trans h.symm), fun h => by rw [← h, ← he]⟩

end Brocard.Descent
