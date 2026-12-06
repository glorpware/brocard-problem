import Mathlib

/-!
Claim N2.4: a shift shared by F and a²F factors as (ax−y)(ax+y).
-/

namespace Brocard.RatioGap

/-- At a nonzero common square shift the separation factor is exactly an
    integer multiple of the sum of the two root approximations. -/
theorem square_factorization {F a x y p : ℤ}
    (hx : x^2=F+p) (hy : y^2=a^2*F+p) :
    (a*x-y)*(a*x+y)=(a^2-1)*p := by
  calc
    _ = a^2*x^2-y^2 := by ring
    _ = _ := by rw [hx,hy]; ring

end Brocard.RatioGap
