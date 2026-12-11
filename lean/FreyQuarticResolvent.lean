import Mathlib

/-! E7 final continuation: standalone algebraic draft, not built.
No number-field, class-group, Galois or elliptic-curve theorem is
formalized by this file. -/

namespace Brocard.FreyQuartic

theorem signed_sum_product (a b c x : ℚ) :
    (x-(a+b+c))*(x-(a-b-c))*(x-(-a+b-c))*(x-(-a-b+c)) =
      x^4-2*(a^2+b^2+c^2)*x^2-8*a*b*c*x+
      (a^2+b^2+c^2)^2-4*(a^2*b^2+a^2*c^2+b^2*c^2) := by
  ring

theorem quartic_scale (d r x : ℤ) :
    (r*x)^4-6*(d*r^2)*(r*x)^2-8*(d*r^2)^2*(r*x)-3*(d*r^2)^2 =
      r^4*(x^4-6*d*x^2-8*d^2*r*x-3*d^2) := by
  ring

theorem division_resolvent (F W : ℚ) :
    let C := F+1
    let p := -C*(F+4)/6
    let q := C^2*(8-F)/27
    let s := -C^2*(F+4)^2/432
    W^3+2*p*W^2+(p^2-4*s)*W-q^2 =
      (W-C*(F+4)/9)^3+C^3*F^2/27 := by
  dsimp
  ring

end Brocard.FreyQuartic
