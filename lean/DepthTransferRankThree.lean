import Mathlib

/-!
# Draft: rank-three dual certificate

Not compiled or audited in the research session. The integer linear-algebra
implication is intentionally separate from logarithmic maps and finite sweeps.
-/

namespace Brocard

theorem rankThreeDualKernelDraft
    (a b c d e f g h i x y z : ℤ)
    (h1 : a*x+b*y+c*z=0)
    (h2 : d*x+e*y+f*z=0)
    (h3 : g*x+h*y+i*z=0)
    (hd : a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g) ≠ 0) :
    x=0 ∧ y=0 ∧ z=0 := by
  have hx : (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))*x = 0 := by
    linear_combination (e*i-f*h)*h1 + (c*h-b*i)*h2 + (b*f-c*e)*h3
  have hy : (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))*y = 0 := by
    linear_combination (f*g-d*i)*h1 + (a*i-c*g)*h2 + (c*d-a*f)*h3
  have hz : (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))*z = 0 := by
    linear_combination (d*h-e*g)*h1 + (b*g-a*h)*h2 + (a*e-b*d)*h3
  exact ⟨(mul_eq_zero.mp hx).resolve_left hd,
    (mul_eq_zero.mp hy).resolve_left hd, (mul_eq_zero.mp hz).resolve_left hd⟩

end Brocard
