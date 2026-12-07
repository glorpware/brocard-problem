import Mathlib

/-!
Claim A8.38: for q in {5,7,11,13}, the exact rational sum over the primes p≤1024 with p=q or
p≡1 (mod q) of 7(floor(log₂ p)+1)/(10(p−1)) is less than 9/5.

The kernel evaluates the sum (`decide +kernel`, no extra axioms) after two rewrites it can
compute: `Nat.log 2` becomes a structural halving count, and primality becomes trial
division by the primes up to 31, which is exact below 1024 because every composite number
below 1024 has a prime factor at most 31.
-/

namespace Brocard.OddCapacity

def smallPrimeWeight (p : ℕ) : ℚ :=
  (7 : ℚ) * (↑(Nat.log 2 p + 1) : ℚ) / (10 * (↑(p - 1) : ℚ))

/-- `Nat.log 2 p` by halving at most `fuel` times; structural, so the kernel evaluates it. -/
def log2Halving : ℕ → ℕ → ℕ
  | 0, _ => 0
  | fuel + 1, p => if 2 ≤ p then log2Halving fuel (p / 2) + 1 else 0

theorem log2Halving_eq (fuel p : ℕ) (h : p < 2 ^ fuel) :
    log2Halving fuel p = Nat.log 2 p := by
  induction fuel generalizing p with
  | zero =>
    have hp : p = 0 := by simpa using h
    simp [log2Halving, hp]
  | succ fuel ih =>
    by_cases hp : 2 ≤ p
    · have hdiv : p / 2 < 2 ^ fuel := by
        rw [pow_succ] at h
        omega
      rw [log2Halving, if_pos hp, ih _ hdiv, Nat.log_div_base]
      have := Nat.log_pos (by norm_num : 1 < 2) hp
      omega
    · rw [log2Halving, if_neg hp, Nat.log_of_lt (by omega)]

/-- Trial division by the primes up to 31, which decides primality below 1024. -/
def smallSieve (p : ℕ) : Prop :=
  2 ≤ p ∧ ∀ d ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31] : List ℕ), d ∣ p → d = p

instance : DecidablePred smallSieve := fun p => by
  unfold smallSieve
  infer_instance

theorem smallSieve_of_prime {p : ℕ} (hp : p.Prime) : smallSieve p := by
  refine ⟨hp.two_le, fun d hd hdp => ?_⟩
  rcases hp.eq_one_or_self_of_dvd d hdp with h | h
  · simp only [List.mem_cons, List.not_mem_nil, or_false] at hd
    omega
  · exact h

/-- The weight with `Nat.log 2` replaced by `log2Halving 11`. -/
def smallPrimeWeightHalving (p : ℕ) : ℚ :=
  (7 : ℚ) * (↑(log2Halving 11 p + 1) : ℚ) / (10 * (↑(p - 1) : ℚ))

theorem low_prime_rational_certificate (q : ℕ)
    (hq : q = 5 ∨ q = 7 ∨ q = 11 ∨ q = 13) :
    (∑ p ∈ (Finset.range 1025).filter
        (fun p => p.Prime ∧ (p = q ∨ q ∣ p - 1)), smallPrimeWeight p) < (9 : ℚ) / 5 := by
  have hweight (p : ℕ) (hp : p ∈ (Finset.range 1025).filter
      (fun p => p.Prime ∧ (p = q ∨ q ∣ p - 1))) :
      smallPrimeWeight p = smallPrimeWeightHalving p := by
    have hlt : p < 2 ^ 11 := by
      have := Finset.mem_range.mp (Finset.mem_filter.mp hp).1
      omega
    rw [smallPrimeWeight, smallPrimeWeightHalving, log2Halving_eq 11 p hlt]
  calc
    _ = ∑ p ∈ (Finset.range 1025).filter (fun p => p.Prime ∧ (p = q ∨ q ∣ p - 1)),
          smallPrimeWeightHalving p := Finset.sum_congr rfl hweight
    _ ≤ ∑ p ∈ (Finset.range 1025).filter (fun p => smallSieve p ∧ (p = q ∨ q ∣ p - 1)),
          smallPrimeWeightHalving p := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro p hp
        simp only [Finset.mem_filter] at hp ⊢
        exact ⟨hp.1, smallSieve_of_prime hp.2.1, hp.2.2⟩
      · intro p _ _
        unfold smallPrimeWeightHalving
        positivity
    _ < 9 / 5 := by
      rcases hq with rfl | rfl | rfl | rfl <;> decide +kernel

end Brocard.OddCapacity

