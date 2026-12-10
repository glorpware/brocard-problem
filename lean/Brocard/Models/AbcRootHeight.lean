import Brocard.Geometry.AbcFiniteness

/-!
Claim R3.27. The ordinary abc hypothesis gives a uniform family of lower bounds for every
positive root of `M ∣ r * (r + 1)`.  The integer parameter `k` represents the
choice `ε = 1 / k`; no effective numerical abc constant is assumed.
-/

namespace Brocard.RootTransport

open UniqueFactorizationMonoid

private theorem consecutive_power_bound_of_abc (habc : Brocard.AbcBound)
    {k : ℕ} (hk : 0 < k) :
    ∃ K : ℕ, ∀ r : ℕ, 0 < r →
      (r + 1) ^ k ≤ K ^ k * radical (r * (r + 1)) ^ (k + 1) := by
  have hkreal : (0 : ℝ) < k := by exact_mod_cast hk
  obtain ⟨C, hC⟩ := habc (1 / k) (by positivity)
  obtain ⟨K, hK⟩ := exists_nat_ge C
  refine ⟨K, ?_⟩
  intro r hr
  have hcop : r.Coprime (r + 1) := by simp
  have hpair : ({r, 1, r + 1} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hxy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hxy rfl).elim | exact hcop | exact hcop.symm | simp
  let R := radical (r * (r + 1))
  have hraw := hC r 1 (r + 1) hr (by decide) (by omega) hpair rfl
  have hreal : ((r + 1 : ℕ) : ℝ) ≤ (K : ℝ) * (R : ℝ) ^ (1 + 1 / k : ℝ) := by
    simp only [mul_one] at hraw
    exact hraw.le.trans (mul_le_mul_of_nonneg_right hK
      (Real.rpow_nonneg (Nat.cast_nonneg R) _))
  have hpow : ((R : ℝ) ^ (1 + 1 / k : ℝ)) ^ k = (R : ℝ) ^ (k + 1 : ℕ) := by
    rw [← Real.rpow_mul_natCast (by positivity)]
    have he : (1 + 1 / (k : ℝ)) * k = ((k + 1 : ℕ) : ℝ) := by
      push_cast
      field_simp
    rw [he, Real.rpow_natCast]
  have hraised := pow_le_pow_left₀ (Nat.cast_nonneg (α := ℝ) (r + 1)) hreal k
  rw [mul_pow, hpow] at hraised
  exact_mod_cast hraised

/-- For each positive `k`, ordinary abc supplies one constant working for all
moduli and positive roots.  The inequality uses only natural-number powers. -/
theorem root_height_bound_of_abc (habc : Brocard.AbcBound)
    {k : ℕ} (hk : 0 < k) :
    ∃ K : ℕ, ∀ M r : ℕ, 0 < r → M ∣ r * (r + 1) →
      M ^ (k + 1) ≤
        K ^ k * radical M ^ (k + 1) * r ^ (k + 1) * (r + 1) := by
  obtain ⟨K, hK⟩ := consecutive_power_bound_of_abc habc hk
  refine ⟨K, ?_⟩
  intro M r hr hd
  obtain ⟨J, hJ⟩ := hd
  have hJpos : 0 < J := by
    by_contra! hz
    have hzero : J = 0 := by omega
    rw [hzero, mul_zero] at hJ
    exact (Nat.mul_pos hr (Nat.succ_pos r)).ne' hJ
  have hrad : radical (r * (r + 1)) ≤ radical M * J := by
    rw [hJ]
    calc
      radical (M * J) ≤ radical M * radical J :=
        Nat.le_of_dvd (Nat.mul_pos (Nat.radical_pos _) (Nat.radical_pos _))
          radical_mul_dvd
      _ ≤ radical M * J :=
        Nat.mul_le_mul_left _ (Nat.radical_le_self_iff.mpr hJpos.ne')
  have hbound : (r + 1) ^ k ≤ K ^ k * (radical M * J) ^ (k + 1) :=
    (hK r hr).trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hrad _))
  apply Nat.le_of_mul_le_mul_right (c := (r + 1) ^ k) _ (by positivity)
  calc
    M ^ (k + 1) * (r + 1) ^ k ≤
        M ^ (k + 1) * (K ^ k * (radical M * J) ^ (k + 1)) :=
      Nat.mul_le_mul_left _ hbound
    _ = K ^ k * radical M ^ (k + 1) * (M * J) ^ (k + 1) := by ring
    _ = K ^ k * radical M ^ (k + 1) * (r * (r + 1)) ^ (k + 1) := by rw [← hJ]
    _ = (K ^ k * radical M ^ (k + 1) * r ^ (k + 1) * (r + 1)) *
        (r + 1) ^ k := by rw [mul_pow, pow_succ (r + 1) k]; ring

end Brocard.RootTransport
