import drafts.SupportBinary

/-!
Claim B8.128. For an exact assignment the signed error is b(-qb)^k.
Even for a false placement, testing the error modulo a q^k tests the
signed gap modulo q^k, with no restriction on the primes shared by a,q.

Uncompiled draft. The inputs use b = σ a and q b² - b - U z = a G.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

/-- The integral signed error before taking any residues. -/
def splitError (U q z b : ℤ) (k : ℕ) : ℤ :=
  b * (liftPair U (q * z) k).2 - (liftPair U (q * z) k).1 * z

private theorem error_step {U q z b a G : ℤ}
    (h : q * b ^ 2 - b - U * z = a * G) (k : ℕ) :
    splitError U q z b (k + 1) =
      -(q * b) * splitError U q z b k + a * G * (liftPair U (q * z) k).2 := by
  simp only [splitError, liftPair, combine]
  linarith only [congrArg (fun t => t * (liftPair U (q * z) k).2) h]

theorem splitError_exact {U q z b : ℤ} (he : q * b ^ 2 - b = U * z) (k : ℕ) :
    splitError U q z b k = b * (-(q * b)) ^ k := by
  induction k with
  | zero => simp [splitError, liftPair]
  | succ k ih =>
    have h : q * b ^ 2 - b - U * z = 0 * 0 := by rw [he]; ring
    rw [error_step h, ih, pow_succ]
    ring

private theorem error_expansion {U q z b a G : ℤ}
    (h : q * b ^ 2 - b - U * z = a * G) (k : ℕ) :
    ∃ C : ℤ, splitError U q z b k = b * (-(q * b)) ^ k + a * G * C ∧
      (k ≠ 0 → IsCoprime q C) := by
  induction k with
  | zero => exact ⟨0, by simp [splitError, liftPair], fun h₀ => (h₀ rfl).elim⟩
  | succ k ih =>
    obtain ⟨C, hc, _⟩ := ih
    refine ⟨(liftPair U (q * z) k).2 - q * b * C, ?_, fun _ => ?_⟩
    · rw [error_step h, hc, pow_succ]
      ring
    · obtain ⟨r, s, hs⟩ := liftPair_unit U (q * z) k
      exact ⟨r * z + s * b * C, s, by linarith only [hs]⟩

theorem splitError_iff {U q z b a G : ℤ} {k : ℕ}
    (ha : a ≠ 0) (hd : a ∣ b) (hk : k ≠ 0)
    (h : q * b ^ 2 - b - U * z = a * G) :
    a * q ^ k ∣ splitError U q z b k ↔ q ^ k ∣ G := by
  obtain ⟨C, he, hc⟩ := error_expansion h k
  have hf : a * q ^ k ∣ b * (-(q * b)) ^ k :=
    mul_dvd_mul hd (pow_dvd_pow_of_dvd (dvd_neg.mpr (dvd_mul_right _ _)) _)
  rw [he, dvd_add_right hf, mul_assoc a G C, mul_dvd_mul_iff_left ha]
  have hq : IsCoprime (q ^ k) C := (hc hk).pow_left
  exact ⟨hq.dvd_of_dvd_mul_right, fun h' => dvd_mul_of_dvd_left h' _⟩

end Brocard.Draft.Support
