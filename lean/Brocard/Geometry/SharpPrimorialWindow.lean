import Brocard.Geometry.FactorialAbcThreshold
import Mathlib.NumberTheory.Primorial
import Mathlib.Tactic

/-!
Claim E1.15. An exact primorial certificate for the first thirty indices
above the kernel-verified factorial search.
-/

namespace Brocard

-- The product of primes through 316. Soundness only needs divisibility by 316!.
private def sieveModulus : ℕ :=
  61076929465933196099278943388997855150356143888238371488665496574810764573680243467182799164806563626522181311132959748531230210

private theorem sieveModulus_dvd : sieveModulus ∣ (316 : ℕ).factorial := by decide +kernel

/-- Keep small primes, then all integers coprime to the sieve modulus. -/
private def weight (x : ℕ) : ℕ :=
  if x ≤ 316 then (if x.Prime then x else 1) else
    (if x.gcd sieveModulus = 1 then x else 1)

private theorem primeFactor_le_weight (x : ℕ) :
    (if x.Prime then x else 1) ≤ weight x := by
  by_cases hsmall : x ≤ 316
  · simp [weight, hsmall]
  · by_cases hp : x.Prime
    · have hg : x.gcd sieveModulus = 1 := hp.coprime_iff_not_dvd.mpr
        (fun h ↦ hsmall (hp.dvd_factorial.mp (h.trans sieveModulus_dvd)))
      simp [weight, hsmall, hp, hg]
    · simp only [weight, if_neg hsmall, if_neg hp]
      split <;> omega

private def weightProduct (a : ℕ) : ℕ → ℕ
  | 0 => 1
  | k + 1 => weightProduct a k * weight (a + k)

private theorem weightProduct_add (a j k : ℕ) :
    weightProduct a (j + k) = weightProduct a j * weightProduct (a + j) k := by
  induction k with
  | zero => simp [weightProduct]
  | succ k ih =>
    change weightProduct a (j + k) * weight (a + (j + k)) =
      weightProduct a j * (weightProduct (a + j) k * weight ((a + j) + k))
    rw [ih, Nat.mul_assoc, Nat.add_assoc]

private def weightBlock : (depth a k : ℕ) → ℕ
  | 0, a, k => weightProduct a k
  | d + 1, a, k =>
    let j := k / 2
    weightBlock d a j * weightBlock d (a + j) (k - j)

private theorem weightBlock_eq (d a k : ℕ) : weightBlock d a k = weightProduct a k := by
  induction d generalizing a k with
  | zero => rfl
  | succ d ih =>
    simp only [weightBlock, ih, ← weightProduct_add]
    congr 1
    omega

private theorem primorial_le_weightProduct (n : ℕ) :
    primorial n ≤ weightProduct 1 n := by
  induction n with
  | zero => decide
  | succ n ih =>
    have step : primorial (n + 1) =
        primorial n * (if (n + 1).Prime then n + 1 else 1) := by
      simp only [primorial, Finset.prod_filter, Finset.prod_range_succ]
    rw [step, weightProduct, Nat.add_comm 1 n]
    exact Nat.mul_le_mul ih (primeFactor_le_weight _)

private theorem extendCertificate {a k C : ℕ}
    (hbase : 2 * (C * weightProduct 1 a ^ 3) < a.factorial)
    (hshort : weightProduct (a + 1) k ^ 3 ≤ 2 * (a + 1).ascFactorial k) :
    C * primorial (a + k) ^ 3 < (a + k).factorial := by
  calc
    C * primorial (a + k) ^ 3 ≤ C * weightProduct 1 (a + k) ^ 3 :=
      Nat.mul_le_mul_left C (Nat.pow_le_pow_left (primorial_le_weightProduct _) 3)
    _ = (C * weightProduct 1 a ^ 3) * weightProduct (a + 1) k ^ 3 := by
      rw [weightProduct_add, Nat.mul_pow, Nat.add_comm 1 a, Nat.mul_assoc]
    _ ≤ (C * weightProduct 1 a ^ 3) * (2 * (a + 1).ascFactorial k) :=
      Nat.mul_le_mul_left _ hshort
    _ = (2 * (C * weightProduct 1 a ^ 3)) * (a + 1).ascFactorial k := by ac_rfl
    _ < a.factorial * (a + 1).ascFactorial k :=
      Nat.mul_lt_mul_of_pos_right hbase (Nat.ascFactorial_pos a k)
    _ = (a + k).factorial := Nat.factorial_mul_ascFactorial a k

set_option maxRecDepth 2000 in
set_option maxHeartbeats 8000000 in
private theorem baseCertificate :
    2 * (4 * (10 ^ 163347) ^ 2 * weightProduct 1 100000 ^ 3) <
      (100000 : ℕ).factorial := by
  rw [← Nat.one_ascFactorial, ← balancedAscendingProduct_eq 10, ← weightBlock_eq 10]
  decide +kernel

set_option maxRecDepth 1000 in
private theorem relativeCertificate : ∀ i : Fin 31,
    weightProduct 100001 i.val ^ 3 ≤ 2 * (100001 : ℕ).ascFactorial i.val := by
  decide +kernel

theorem sharp_primorial_window {n : ℕ} (hn : 100001 ≤ n) (hu : n ≤ 100030) :
    4 * (10 ^ 163347 : ℕ) ^ 2 * (primorial n) ^ 3 < n.factorial := by
  let i : Fin 31 := ⟨n - 100000, by omega⟩
  have he : n = 100000 + i.val := by dsimp [i]; omega
  rw [he]
  exact extendCertificate (a := 100000) (k := i.val) baseCertificate (relativeCertificate i)

end Brocard
