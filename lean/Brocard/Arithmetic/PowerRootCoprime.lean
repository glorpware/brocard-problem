import Mathlib

/-!
Claim A8.22: exponentiation by an exponent coprime to Euler's totient
has no nontrivial root of unity in ZMod M. Draft, not built or axiom-audited.
-/

namespace Brocard.LargeExponent

theorem pow_eq_one_of_totient_coprime {M q : ℕ} (hM : M ≠ 0) (hq : q ≠ 0)
    (hc : q.Coprime M.totient) (a : ZMod M) (h : a ^ q = 1) : a = 1 := by
  letI : NeZero M := ⟨hM⟩
  have hm : a ^ (q - 1) * a = 1 := by
    rw [← pow_succ, show q - 1 + 1 = q by omega, h]
  let w : (ZMod M)ˣ := ⟨a, a ^ (q - 1), by simpa [mul_comm] using hm, hm⟩
  have hwq : w ^ q = 1 := by
    apply Units.ext
    simpa [w] using h
  have hcard : (Nat.card (ZMod M)ˣ).Coprime q := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient]
    exact hc.symm
  have hb : Function.Bijective (fun z : (ZMod M)ˣ => z ^ q) :=
    Nat.Coprime.pow_left_bijective hcard
  have hw : w = 1 := hb.injective (by simpa using hwq)
  simpa [w] using congrArg (fun z : (ZMod M)ˣ => (z : ZMod M)) hw

end Brocard.LargeExponent
