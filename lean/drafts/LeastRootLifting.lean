import Brocard.Models.LeastRootMonotone
import Brocard.Arithmetic.ConsecutiveFactors

/-!
# Exact lifting of the least consecutive-product root

Standalone proof-source draft, 2026-12-14. Not compiled or kernel-checked:
the user explicitly requested no compilation. No claim status is promoted.

For a positive modulus M, write r for its first positive root of
M ∣ r * (r + 1), and h = r * (r + 1) / M for its height. The same r remains
the first root after multiplying M by a positive a exactly when a ∣ h.
This refines the existing monotonicity statement R3.6 and connects it to
the height-one detector R3.1 and the consecutive-factor equivalence A1.1.

All statements are unconditional. The namespace and file are separate from
the audited library until a future pinned-toolchain build and axiom audit.
-/

set_option autoImplicit false

namespace Brocard.RootTransport.LiftingDraft

/-- A multiplier preserves the first root exactly when it divides its height. -/
theorem first_eq_iff_dvd_height {M a : ℕ} (hM : 0 < M) (ha : 0 < a) :
    firstRoot (M * a) (Nat.mul_pos hM ha) = firstRoot M hM ↔
      a ∣ height M hM := by
  constructor
  · intro heq
    have hd := (first_spec (Nat.mul_pos hM ha)).2
    rw [heq, ← height_eq hM] at hd
    exact (Nat.mul_dvd_mul_iff_left hM).mp hd
  · intro hd
    apply Nat.le_antisymm
    · apply first_le (Nat.mul_pos hM ha) (first_spec hM).1
      rw [← height_eq hM]
      exact Nat.mul_dvd_mul_left M hd
    · exact first_mono hM ha

/-- Failure of that divisibility criterion forces a strict increase. -/
theorem first_lt_iff_not_dvd_height {M a : ℕ} (hM : 0 < M) (ha : 0 < a) :
    firstRoot M hM < firstRoot (M * a) (Nat.mul_pos hM ha) ↔
      ¬ a ∣ height M hM := by
  have hmono := first_mono hM ha
  constructor
  · intro hlt hd
    have heq := (first_eq_iff_dvd_height hM ha).mpr hd
    omega
  · intro hd
    have hne : firstRoot (M * a) (Nat.mul_pos hM ha) ≠ firstRoot M hM := by
      intro heq
      exact hd ((first_eq_iff_dvd_height hM ha).mp heq)
    omega

/-- Scaling the modulus cannot decrease the scaled height. -/
theorem height_le_mul_lifted_height {M a : ℕ} (hM : 0 < M) (ha : 0 < a) :
    height M hM ≤ a * height (M * a) (Nat.mul_pos hM ha) := by
  have hroot := first_mono hM ha
  have hprod := Nat.mul_le_mul hroot (Nat.succ_le_succ hroot)
  rw [← height_eq hM, ← height_eq (Nat.mul_pos hM ha)] at hprod
  have hscaled : M * height M hM ≤
      M * (a * height (M * a) (Nat.mul_pos hM ha)) := by
    simpa [Nat.mul_assoc] using hprod
  exact Nat.le_of_mul_le_mul_left hscaled hM

/-- When the root persists, its height is divided by the multiplier exactly. -/
theorem mul_lifted_height_eq_of_dvd {M a : ℕ} (hM : 0 < M) (ha : 0 < a)
    (hd : a ∣ height M hM) :
    a * height (M * a) (Nat.mul_pos hM ha) = height M hM := by
  have heq := (first_eq_iff_dvd_height hM ha).mpr hd
  apply Nat.mul_left_cancel hM
  calc
    M * (a * height (M * a) (Nat.mul_pos hM ha)) =
        (M * a) * height (M * a) (Nat.mul_pos hM ha) := by ring
    _ = firstRoot (M * a) (Nat.mul_pos hM ha) *
        (firstRoot (M * a) (Nat.mul_pos hM ha) + 1) :=
      height_eq (Nat.mul_pos hM ha)
    _ = firstRoot M hM * (firstRoot M hM + 1) := by rw [heq]
    _ = M * height M hM := (height_eq hM).symm

/-- After an exact consecutive product, every multiplier at least two raises the root. -/
theorem first_lt_of_hit {M a : ℕ} (hM : 0 < M) (ha : 2 ≤ a)
    (hhit : ∃ x : ℕ, x * (x + 1) = M) :
    firstRoot M hM < firstRoot (M * a) (Nat.mul_pos hM (by omega)) := by
  apply (first_lt_iff_not_dvd_height hM (by omega : 0 < a)).mpr
  rw [(hit_iff_height_one hM).mp hhit]
  intro hd
  have hle := Nat.le_of_dvd (by decide : 0 < 1) hd
  omega

/-- Multiplication by the current height always preserves the first root. -/
theorem first_mul_height {M : ℕ} (hM : 0 < M) :
    firstRoot (M * height M hM) (Nat.mul_pos hM (height_pos hM)) =
      firstRoot M hM := by
  exact (first_eq_iff_dvd_height hM (height_pos hM)).mpr (dvd_refl _)

/-- That canonical enlargement is an exact consecutive product. -/
theorem height_mul_height {M : ℕ} (hM : 0 < M) :
    height (M * height M hM) (Nat.mul_pos hM (height_pos hM)) = 1 := by
  apply (hit_iff_height_one (Nat.mul_pos hM (height_pos hM))).mp
  exact ⟨firstRoot M hM, (height_eq hM).symm⟩

/-- The current height is the unique multiplier that preserves the root and ends at height one. -/
theorem terminal_multiplier_iff {M a : ℕ} (hM : 0 < M) (ha : 0 < a) :
    (firstRoot (M * a) (Nat.mul_pos hM ha) = firstRoot M hM ∧
      height (M * a) (Nat.mul_pos hM ha) = 1) ↔ a = height M hM := by
  constructor
  · rintro ⟨hroot, hheight⟩
    have hd := (first_eq_iff_dvd_height hM ha).mp hroot
    have heq := mul_lifted_height_eq_of_dvd hM ha hd
    simpa [hheight] using heq
  · intro heq
    subst a
    exact ⟨first_mul_height hM, height_mul_height hM⟩

/-- The existing Brocard predicate is detected by height one at an exact factorial quarter. -/
theorem solution_exists_iff_height_one {n M : ℕ} (hn : 2 ≤ n) (hM : 0 < M)
    (hfactorial : n.factorial = 4 * M) :
    (∃ m : ℕ, IsSolution n m) ↔ height M hM = 1 := by
  rw [← hit_iff_height_one hM]
  constructor
  · rintro ⟨m, hm⟩
    obtain ⟨a, ha, _⟩ := (solution_iff_consecutive hn).mp hm
    exact ⟨a, by omega⟩
  · rintro ⟨a, ha⟩
    refine ⟨2 * a + 1, (solution_iff_consecutive hn).mpr ?_⟩
    exact ⟨a, by rw [hfactorial, ha], rfl⟩

end Brocard.RootTransport.LiftingDraft

