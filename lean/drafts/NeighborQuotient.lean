import Mathlib

/-!
Claims E3.139, E3.143 and E3.146. The quotient of the curve
with roots 0, V², D² has the two shifted factors with
parameters V-D and V+D. On the return, both differences
from the nonzero roots are squares divided by 4x.

Uncompiled draft. Cleared coordinate identities on each
edge, using (V,D) = (B,1) or (4097,128). Rationality,
Kummer functoriality and local conditions are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem neighbor_quotient {K : Type*} [CommRing K] (t V D : K) :
    let s := (t-V^2)*(t-D^2)
    (s + (V-D)^2*t)*(s + (V+D)^2*t) = (t^2-(V*D)^2)^2 := by
  dsimp only
  ring

theorem neighbor_return {K : Type*} [Field K] (x y V D : K) (hx : x ≠ 0)
    (h : y^2 = x*(x+(V-D)^2)*(x+(V+D)^2)) :
    let t := (y / (2*x))^2
    (2 : K) ≠ 0 →
    t-V^2 = (x-(V^2-D^2))^2 / (4*x) ∧
    t-D^2 = (x+(V^2-D^2))^2 / (4*x) := by
  dsimp only
  intro h₂
  have h₄ : (4 : K) ≠ 0 := by
    rw [show (4 : K) = 2 * 2 by ring]
    exact mul_ne_zero h₂ h₂
  have hn := mul_ne_zero h₄ hx
  have he : (y / (2*x))^2 = ((x+(V-D)^2)*(x+(V+D)^2))/(4*x) := by
    rw [div_pow, div_eq_div_iff (pow_ne_zero 2 (mul_ne_zero h₂ hx)) hn, h]
    ring
  rw [he]
  constructor <;> rw [eq_div_iff hn, sub_mul, div_mul_cancel₀ _ hn] <;> ring

end Brocard.Draft.Frey
