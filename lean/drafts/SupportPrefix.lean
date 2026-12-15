import drafts.SupportLattice
import drafts.SupportConvergent

/-!
Claim B8.92 (JVR.17), finite reconstruction. When M > 2(GH)² a
signed reduced correction of height at most H with an omitted factor
at most G has a unique reduced pair (a,b). The omitted factor need
not be unique. The slope is recovered from a convergent even
when its denominator is not invertible modulo M.

Uncompiled draft. The prefix estimates producing M, G and H from the
factorial support are separate inputs. In this file b means σ z.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

/-- Adjacency supplies the scaled congruence with g = gcd(M,a). -/
theorem prefix_congruence {M U V a z D E σ : ℤ}
    (hm : M ∣ U) (hd : a * D = U * z) (he : E * z = V * a) (hs : E - D = σ) :
    M ∣ (Int.gcd M a : ℤ) * (σ * z - V * a) := by
  have h : M ∣ a * D := hd.symm ▸ dvd_mul_of_dvd_left hm z
  have hg : M ∣ (Int.gcd M a : ℤ) * D := by
    rw [Int.gcd_eq_gcd_ab, add_mul, show a * Int.gcdB M a * D = a * D * Int.gcdB M a by ring]
    exact dvd_add (dvd_mul_of_dvd_left (dvd_mul_right _ _) _) (dvd_mul_of_dvd_left h _)
  rw [← hs, ← he, show (E - D) * z - E * z = D * (-z) by ring, ← mul_assoc]
  exact dvd_mul_of_dvd_left hg _

structure Correction (M V G H : ℤ) where
  a : ℤ
  b : ℤ
  g : ℤ
  ha : 0 < a
  hg : 0 < g
  haH : a ≤ H
  hbH : |b| ≤ H
  hgG : g ≤ G
  hred : IsCoprime a b
  htest : M ∣ g * (b - V * a)

namespace Correction

variable {M V G H : ℤ} (P Q : Correction M V G H)

private theorem test : M ∣ P.g * P.b - V * (P.g * P.a) := by
  rw [show P.g * P.b - V * (P.g * P.a) = P.g * (P.b - V * P.a) by ring]
  exact P.htest

private theorem left_bound : |P.g * P.a| ≤ G * H := by
  rw [abs_of_pos (mul_pos P.hg P.ha)]
  exact mul_le_mul P.hgG P.haH P.ha.le (P.hg.le.trans P.hgG)

private theorem right_bound : |P.g * P.b| ≤ G * H := by
  rw [abs_mul, abs_of_pos P.hg]
  exact mul_le_mul P.hgG P.hbH (abs_nonneg _) (P.hg.le.trans P.hgG)

theorem unique (h : 2 * (G * H) ^ 2 < M) : P.a = Q.a ∧ P.b = Q.b := by
  have ht := rectangle_unique (show 2 * (G * H) * (G * H) < M by
    rw [mul_assoc, ← pow_two]; exact h) P.left_bound Q.left_bound
    P.right_bound Q.right_bound P.test Q.test
  have he : P.a * Q.b = Q.a * P.b := by
    apply mul_left_cancel₀ (mul_pos P.hg Q.hg).ne'
    linear_combination ht
  have h₁ : P.a ∣ Q.a := P.hred.dvd_of_dvd_mul_right ⟨Q.b, he.symm⟩
  have h₂ : Q.a ∣ P.a := Q.hred.dvd_of_dvd_mul_right ⟨P.b, he⟩
  have h₃ := Int.dvd_antisymm P.ha.le Q.ha.le h₁ h₂
  rw [← h₃] at he
  exact ⟨h₃, (mul_left_cancel₀ P.ha.ne' he).symm⟩

theorem recover (h : 2 * (G * H) ^ 2 < M) :
    ∃ i : ℕ, (V : ℚ) - M * ((V : ℝ) / M).convergent i = (P.b : ℚ) / P.a := by
  have hp := mul_pos P.hg P.ha
  have hsize : 2 * (P.g * P.a) * |P.g * P.b| < M := by
    have hl := P.left_bound
    rw [abs_of_pos hp] at hl
    have hmul := mul_le_mul hl P.right_bound (abs_nonneg _) (hp.le.trans hl)
    nlinarith only [hmul, h]
  obtain ⟨i, hi⟩ := recover_slope hp hsize P.test
  refine ⟨i, hi.trans ?_⟩
  push_cast
  have hg : (P.g : ℚ) ≠ 0 := by exact_mod_cast P.hg.ne'
  exact mul_div_mul_left _ _ hg

end Correction

end Brocard.Draft.Support
