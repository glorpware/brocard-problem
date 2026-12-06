import Mathlib

/-!
Claim R3.15: (p−1)! = 4M gives 4M = −1 modulo p.
-/

namespace Brocard.RootTransport

/-- Mathlib's Wilson theorem supplies the prime-step relation at a factorial anchor. -/
theorem wilson_relation {p M : ℕ} [Fact p.Prime] (h : (p-1).factorial = 4*M) :
    4*(M : ZMod p) = -1 := by
  have z := congrArg (fun a : ℕ => (a : ZMod p)) h
  push_cast at z
  rw [ZMod.wilsons_lemma] at z
  exact z.symm

end Brocard.RootTransport
