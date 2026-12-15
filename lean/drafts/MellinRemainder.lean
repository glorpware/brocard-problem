import Mathlib

/-!
Claim E3.110. The two growth bounds give convergence at -t for
0 < t < 1. If the Mellin transform is integrable on that line,
inversion gives the separating weight with frequency +iv and
an exact formula for its L¹ norm.

Uncompiled draft. The growth, continuity and vertical integral
estimates for the particular remainder are external.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

open Complex Asymptotics Filter MeasureTheory Set
open scoped Real Topology

theorem remainder_mellin (R : ℝ → ℂ) {t : ℝ} (ht : 0 < t) (ht' : t < 1)
    (hc : ContinuousOn R (Ioi 0)) (htop : R =O[atTop] (fun _ => (1 : ℝ)))
    (h₀ : R =O[𝓝[>] 0] (fun x : ℝ => x))
    (hv : VerticalIntegrable (mellin R) (-t)) :
    ∃ G : ℝ → ℂ, Integrable G ∧
      (∫ v, ‖G v‖) = (1 / (2 * π)) *
        (∫ v : ℝ, ‖mellin R (↑(-t) + v * I)‖) ∧
      ∀ y : ℝ, 0 < y →
        R y = ∫ v : ℝ, G v * (y : ℂ) ^ ((t : ℂ) + v * I) := by
  have hR : MellinConvergent R (↑(-t)) := by
    apply mellinConvergent_of_isBigO_rpow (a := 0) (b := -1)
      (hc.locallyIntegrableOn measurableSet_Ioi)
    · simpa using htop
    · rw [ofReal_re]; linarith
    · simpa using h₀
    · rw [ofReal_re]; linarith
  let F := fun v : ℝ => mellin R (↑(-t) + v * I)
  let c : ℝ := 1 / (2 * π)
  have hF : Integrable F := hv
  have hpos : 0 < c := by unfold c; positivity
  refine ⟨fun v => c • F (-v), hF.comp_neg.fun_smul c, ?_, ?_⟩
  · simp only [norm_smul, Real.norm_eq_abs, abs_of_pos hpos]
    rw [integral_const_mul, integral_neg_eq_self (fun v => ‖F v‖)]
  · intro y hy
    have hcy := hc.continuousAt (isOpen_Ioi.mem_nhds hy)
    rw [← mellin_inversion (-t) R hy hR hv hcy, mellinInv, ← integral_smul]
    rw [← integral_neg_eq_self]
    refine integral_congr_ae (Filter.Eventually.of_forall fun v => ?_)
    change c • ((y : ℂ) ^ (-(↑(-t) + ↑(-v) * I) : ℂ) • F (-v)) =
      (c • F (-v)) * (y : ℂ) ^ ((t : ℂ) + v * I)
    rw [ofReal_neg, ofReal_neg, neg_mul, ← neg_add, neg_neg, smul_eq_mul,
      smul_mul_assoc, mul_comm (F (-v))]

end Brocard.Draft.QuadraticSieve
