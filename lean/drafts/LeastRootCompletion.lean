import Brocard.Models.PlateauQuotient

/-!
Claim R3.104. $C(M)$ is the least positive multiple of $M$ of the form $x(x+1)$. It is
idempotent and numerically increasing under divisibility, and a multiple $N$ of $M$
with $N>0$ preserves the root exactly when $N\mid C(M)$.

# Least consecutive-product completions and simultaneous plateaus

Standalone proof-source draft, 2026-12-14. Not compiled or axiom-audited:
the user requested more Lean sources while retaining the no-compilation rule.

The completion of a positive modulus M is M times its least-root height,
equivalently r(M) * (r(M) + 1). It is the least positive consecutive product
divisible by M. Intermediate multiples preserve the root exactly when they
divide this completion. The completion is idempotent, and simultaneous
root preservation is controlled by least common multiples of multipliers.

Monotonicity below is in the ordinary numerical order under a divisibility
hypothesis on the inputs. No divisibility-monotonicity claim about the
completions themselves is made. All mathematical statements are unconditional.
-/

set_option autoImplicit false

namespace Brocard.RootTransport.CompletionDraft

/-- The least positive consecutive product divisible by a positive modulus. -/
noncomputable def completion (M : ℕ) (hM : 0 < M) : ℕ :=
  M * height M hM

theorem completion_pos {M : ℕ} (hM : 0 < M) : 0 < completion M hM :=
  Nat.mul_pos hM (height_pos hM)

theorem dvd_completion {M : ℕ} (hM : 0 < M) : M ∣ completion M hM :=
  dvd_mul_right M (height M hM)

/-- The completion is the minimum of all positive consecutive-product multiples. -/
theorem completion_isLeast {M : ℕ} (hM : 0 < M) :
    IsLeast {T : ℕ | 0 < T ∧ M ∣ T ∧ ∃ x : ℕ, x * (x + 1) = T}
      (completion M hM) := by
  refine ⟨⟨completion_pos hM, dvd_completion hM,
    ⟨firstRoot M hM, (height_eq hM).symm⟩⟩, ?_⟩
  rintro T ⟨hT, hMT, x, hx⟩
  have hxpos : 0 < x := by
    by_contra! hz
    have hxzero : x = 0 := by omega
    simp [hxzero] at hx
    omega
  have hroot : M ∣ x * (x + 1) := by
    rw [hx]
    exact hMT
  have hle := first_le hM hxpos hroot
  change M * height M hM ≤ T
  calc
    M * height M hM = firstRoot M hM * (firstRoot M hM + 1) := height_eq hM
    _ ≤ x * (x + 1) := Nat.mul_le_mul hle (Nat.succ_le_succ hle)
    _ = T := hx

/-- Least-root monotonicity for positive moduli related by divisibility. -/
theorem first_mono_of_dvd {M N : ℕ} (hM : 0 < M) (hN : 0 < N)
    (hMN : M ∣ N) : firstRoot M hM ≤ firstRoot N hN := by
  exact first_le hM (first_spec hN).1 (hMN.trans (first_spec hN).2)

/-- Divisibility of moduli gives a numerical order on their completions. -/
theorem completion_le_of_dvd {M N : ℕ} (hM : 0 < M) (hN : 0 < N)
    (hMN : M ∣ N) : completion M hM ≤ completion N hN := by
  have hle := first_mono_of_dvd hM hN hMN
  change M * height M hM ≤ N * height N hN
  rw [height_eq hM, height_eq hN]
  exact Nat.mul_le_mul hle (Nat.succ_le_succ hle)

/-- Above M in the divisibility order, its root persists exactly at the
divisors of its completion. -/
theorem first_eq_iff_dvd_completion {M N : ℕ} (hM : 0 < M) (hN : 0 < N)
    (hMN : M ∣ N) :
    firstRoot N hN = firstRoot M hM ↔ N ∣ completion M hM := by
  constructor
  · intro heq
    have hd := (first_spec hN).2
    rw [heq, ← height_eq hM] at hd
    exact hd
  · intro hd
    apply Nat.le_antisymm
    · apply first_le hN (first_spec hM).1
      rw [← height_eq hM]
      exact hd
    · exact first_mono_of_dvd hM hN hMN

/-- The fixed points are exactly the positive consecutive products. -/
theorem completion_eq_self_iff {M : ℕ} (hM : 0 < M) :
    completion M hM = M ↔ ∃ x : ℕ, x * (x + 1) = M := by
  constructor
  · intro heq
    exact ⟨firstRoot M hM, (height_eq hM).symm.trans heq⟩
  · intro hhit
    have hh := (hit_iff_height_one hM).mp hhit
    simp [completion, hh]

/-- Passing to the least consecutive-product multiple preserves the root. -/
theorem first_completion {M : ℕ} (hM : 0 < M) :
    firstRoot (completion M hM) (completion_pos hM) = firstRoot M hM := by
  exact (first_eq_iff_dvd_completion hM (completion_pos hM) (dvd_completion hM)).mpr
    (dvd_refl _)

/-- Completing an already completed modulus has no further effect. -/
theorem completion_idempotent {M : ℕ} (hM : 0 < M) :
    completion (completion M hM) (completion_pos hM) = completion M hM := by
  apply (completion_eq_self_iff (completion_pos hM)).mpr
  exact ⟨firstRoot M hM, (height_eq hM).symm⟩

/-- Two multiplier conditions combine exactly by their least common multiple. -/
theorem first_lcm_eq_iff {M a b : ℕ} (hM : 0 < M) (ha : 0 < a) (hb : 0 < b) :
    firstRoot (M * Nat.lcm a b) (Nat.mul_pos hM (Nat.lcm_pos ha hb)) =
        firstRoot M hM ↔
      firstRoot (M * a) (Nat.mul_pos hM ha) = firstRoot M hM ∧
      firstRoot (M * b) (Nat.mul_pos hM hb) = firstRoot M hM := by
  rw [plateau_iff hM (Nat.lcm_pos ha hb), Nat.lcm_dvd_iff,
    plateau_iff hM ha, plateau_iff hM hb]

/-- For coprime multipliers, simultaneous preservation is equivalent to
preservation under their product. -/
theorem first_coprime_mul_eq_iff {M a b : ℕ} (hM : 0 < M)
    (ha : 0 < a) (hb : 0 < b) (hab : a.Coprime b) :
    firstRoot (M * (a * b)) (Nat.mul_pos hM (Nat.mul_pos ha hb)) =
        firstRoot M hM ↔
      firstRoot (M * a) (Nat.mul_pos hM ha) = firstRoot M hM ∧
      firstRoot (M * b) (Nat.mul_pos hM hb) = firstRoot M hM := by
  simpa only [hab.lcm_eq_mul] using first_lcm_eq_iff hM ha hb

end Brocard.RootTransport.CompletionDraft
