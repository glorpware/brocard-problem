import Mathlib
import Brocard.Models.LeastRoot

/-!
Claim R3.4: a large least root excludes every small multiple of M.
-/

namespace Brocard.RootTransport

/-- A first-root lower bound at M excludes all target multiples in its reach. -/
theorem exclude_multiples {M Y : ℕ} (hM : 0 < M)
    (hy : Y < firstRoot M hM * (firstRoot M hM+1)) :
    ∀ T : ℕ, 0 < T → M ∣ T → T ≤ Y → ¬∃ x : ℕ, x*(x+1)=T := by
  rintro T hT hd hle ⟨x,hx⟩
  have hp : 0 < x := by
    by_contra! hz
    obtain rfl : x=0 := by omega
    simp at hx
    omega
  have hxmin := first_le hM hp (hx ▸ hd)
  have h : firstRoot M hM*(firstRoot M hM+1) ≤ x*(x+1) :=
    Nat.mul_le_mul hxmin (Nat.succ_le_succ hxmin)
  omega

end Brocard.RootTransport
