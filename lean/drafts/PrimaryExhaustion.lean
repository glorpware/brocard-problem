import Mathlib

/-!
Claims E3.138 and E3.149. A subgroup of a two-primary
abelian group containing no nonzero element killed by
two is trivial.

Uncompiled draft. Apply this to the orthogonal complement
after the two-torsion count. No bound on the exponent and
no finiteness assumption are used.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem primary_exhaustion {A : Type*} [AddCommGroup A] (H : AddSubgroup A)
    (primary : ∀ x : A, ∃ k : ℕ, (2^k : ℕ) • x = 0)
    (h : ∀ x ∈ H, (2 : ℕ) • x = 0 → x = 0) :
    H = ⊥ := by
  have aux (k : ℕ) (x : A) (hx : x ∈ H) (hk : (2^k : ℕ) • x = 0) : x = 0 := by
    induction k generalizing x with
    | zero => simpa using hk
    | succ k ih =>
      apply h x hx
      apply ih _ (H.nsmul_mem hx 2)
      rwa [pow_succ, ← smul_smul] at hk
  apply le_antisymm _ bot_le
  intro x hx
  obtain ⟨k, hk⟩ := primary x
  exact AddSubgroup.mem_bot.mpr (aux k x hx hk)

end Brocard.Draft.Frey
