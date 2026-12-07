import Mathlib

/-!
Claim B8.20: the uniqueness part of the residual CRT sieve.
A residue modulo F has at most one representative in [1,V] when V ≤ F.
The derivation of the CRT congruence from factorial prime blocks is not
formalized by this declaration. Draft: pinned toolchain not available.
-/

namespace Brocard.PrimeMatrix

/-- Shift the positive interval to [0,F), where residues are unique. -/
theorem unique_positive_residue {F V k l : ℕ}
    (hk : 0 < k) (hl : 0 < l) (hkV : k ≤ V) (hlV : l ≤ V)
    (hVF : V ≤ F) (h : k ≡ l [MOD F]) : k = l := by
  have hm : (k - 1) ≡ (l - 1) [MOD F] :=
    Nat.ModEq.sub (by omega) (by omega) h (Nat.ModEq.refl 1)
  have hklt : k - 1 < F := by omega
  have hllt : l - 1 < F := by omega
  change (k - 1) % F = (l - 1) % F at hm
  rw [Nat.mod_eq_of_lt hklt, Nat.mod_eq_of_lt hllt] at hm
  omega

end Brocard.PrimeMatrix
