import Mathlib

/-!
Claim A8.32: for f(i) a nonnegative integer with (i+1)f(i)≤n for all i, if m<2^k then sum
over 0≤i<m of f(i)≤nk.
-/

namespace Brocard.OddCapacity

theorem dyadic_sum_bound (f : ℕ → ℕ) (n k m : ℕ)
    (hf : ∀ i, (i + 1) * f i ≤ n) (hm : m < 2 ^ k) :
    (∑ i ∈ Finset.range m, f i) ≤ n * k := by
  induction k generalizing m with
  | zero =>
    have : m = 0 := by simpa using hm
    simp [this]
  | succ k ih =>
    let t : ℕ := 2 ^ k
    have ht : 0 < t := pow_pos (by decide) _
    have hmt : m ≤ (t - 1) + t := by
      rw [pow_succ] at hm
      change m < t * 2 at hm
      omega
    have htail : (∑ i ∈ Finset.range t, f ((t - 1) + i)) ≤ n := calc
      _ ≤ ∑ _i ∈ Finset.range t, n / t := by
        apply Finset.sum_le_sum
        intro i hi
        apply (Nat.le_div_iff_mul_le ht).mpr
        have hh := hf ((t - 1) + i)
        have h := Nat.mul_le_mul_right (f ((t - 1) + i))
          (show t ≤ (t - 1) + i + 1 by omega)
        simpa [Nat.mul_comm] using h.trans hh
      _ = t * (n / t) := by simp
      _ ≤ n := by rw [Nat.mul_comm]; exact Nat.div_mul_le_self _ _
    calc
      _ ≤ ∑ i ∈ Finset.range ((t - 1) + t), f i :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hmt)
          (fun _ _ _ => Nat.zero_le _)
      _ = (∑ i ∈ Finset.range (t - 1), f i) +
          ∑ i ∈ Finset.range t, f ((t - 1) + i) := by
        rw [Finset.sum_range_add]
      _ ≤ n * k + n := Nat.add_le_add (ih _ (by change t - 1 < t; omega)) htail
      _ = n * (k + 1) := by ring

end Brocard.OddCapacity
