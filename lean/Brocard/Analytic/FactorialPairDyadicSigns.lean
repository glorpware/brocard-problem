import Brocard.Problem.Statement

/-! Claim C5.7. Dyadic signs for the roots of two square factorial successors. -/

namespace Brocard.Analytic

private theorem dyadic_one {x : ℤ} {k : ℕ} (hx : x % 4 = 1)
    (hd : (2 : ℤ) ^ (k + 1) ∣ x ^ 2 - 1) : x ≡ 1 [ZMOD (2 : ℤ) ^ k] := by
  let v := x / 4
  have hv : x = 4 * v + 1 := by dsimp [v]; omega
  obtain ⟨q, hq⟩ := hd
  have hprod : (2 : ℤ) ^ k ∣ (2 * v + 1) * (x - 1) := by
    refine ⟨q, ?_⟩
    rw [hv, pow_succ (2 : ℤ) k] at hq
    rw [hv]
    nlinarith only [hq]
  apply Int.ModEq.symm
  exact Int.modEq_iff_dvd.mpr (Int.prime_two.pow_dvd_of_dvd_mul_left k (by omega) hprod)

private theorem dyadic_sign {x : ℤ} {k : ℕ} (hd : (2 : ℤ) ^ (k + 1) ∣ x ^ 2 - 1) :
    x ≡ 1 [ZMOD (2 : ℤ) ^ k] ∨ x ≡ -1 [ZMOD (2 : ℤ) ^ k] := by
  have ht : (2 : ℤ) ∣ x ^ 2 - 1 := (dvd_pow_self 2 (by omega : k + 1 ≠ 0)).trans hd
  have hodd : x % 2 = 1 := by
    obtain ⟨s, hs⟩ := ht
    have hsq : x ^ 2 % 2 = 1 := by omega
    rw [pow_two, Int.mul_emod] at hsq
    by_contra h
    have he : x % 2 = 0 := by omega
    simp [he] at hsq
  by_cases h : x % 4 = 1
  · exact Or.inl (dyadic_one h hd)
  · have hm : -x % 4 = 1 := by omega
    have hneg := dyadic_one hm (by simpa only [neg_sq] using hd)
    exact Or.inr (by simpa only [neg_neg] using hneg.neg)

private theorem solution_sign {n m k : ℕ} (hs : Brocard.IsSolution n m)
    (hd : 2 ^ (k + 1) ∣ n.factorial) :
    (m : ℤ) ≡ 1 [ZMOD (2 : ℤ) ^ k] ∨ (m : ℤ) ≡ -1 [ZMOD (2 : ℤ) ^ k] := by
  have heq : (n.factorial : ℤ) + 1 = (m : ℤ) ^ 2 := by
    exact_mod_cast (show n.factorial + 1 = m ^ 2 from hs)
  have hz : (2 : ℤ) ^ (k + 1) ∣ (n.factorial : ℤ) := by exact_mod_cast hd
  apply dyadic_sign
  rwa [show (m : ℤ) ^ 2 - 1 = n.factorial by omega]

/-- Every power of two dividing the earlier factorial controls both roots,
with the loss of one binary digit. The signs can differ. -/
theorem factorial_pair_dyadic_signs {n d m r k : ℕ}
    (hs : Brocard.IsSolution n m) (ht : Brocard.IsSolution (n + d) r)
    (hd : 2 ^ (k + 1) ∣ n.factorial) :
    ((m : ℤ) ≡ 1 [ZMOD (2 : ℤ) ^ k] ∨ (m : ℤ) ≡ -1 [ZMOD (2 : ℤ) ^ k]) ∧
    ((r : ℤ) ≡ 1 [ZMOD (2 : ℤ) ^ k] ∨ (r : ℤ) ≡ -1 [ZMOD (2 : ℤ) ^ k]) :=
  ⟨solution_sign hs hd, solution_sign ht (hd.trans (Nat.factorial_dvd_factorial (by omega)))⟩

end Brocard.Analytic
