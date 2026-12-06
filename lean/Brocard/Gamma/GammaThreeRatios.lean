import Mathlib

/-!
Claim K5.3: three successive shifted Gamma values have given ratios exactly when a quadratic holds.
-/

namespace Brocard.GammaLog

open Real

/-- Characterize all real translations of three successive Gamma values attaining
two given multiplicative ratios. For rational D and E, the second condition is quadratic in x. -/
theorem gamma_three_ratios {x p D E : ℝ} (hx : 0 < x) (hD : 1 < D) :
    (Gamma (x+1+1)+p = D*(Gamma (x+1)+p) ∧
     Gamma (x+1+1+1)+p = E*(Gamma (x+1+1)+p)) ↔
    (Gamma (x+1)+p = x*Gamma (x+1)/(D-1) ∧
     (D-1)*(x+1)^2=x*D*(E-1)) := by
  have hG : 0 < Gamma (x+1) := Gamma_pos_of_pos (by linarith)
  have hd : D-1 ≠ 0 := by linarith
  rw [Gamma_add_one (s:=x+1+1) (by linarith), Gamma_add_one (s:=x+1) (by linarith)]
  rw [eq_div_iff hd]
  constructor
  · rintro ⟨h1,h2⟩
    constructor
    · linarith only [h1]
    · apply mul_right_cancel₀ (b := Gamma (x+1)) hG.ne'
      linear_combination (1-E)*h1 + (D-1)*h2
  · rintro ⟨h1,h2⟩
    constructor
    · linarith only [h1]
    · apply mul_right_cancel₀ (b := D-1) hd
      linear_combination (Gamma (x+1))*h2 + (1-E)*h1

end Brocard.GammaLog
