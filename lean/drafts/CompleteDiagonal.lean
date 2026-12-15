import drafts.DiagonalFlip

/-!
Claim E3.99. In a family of symmetric binary forms closed under
the allowed diagonal flips, there is a form whose only null vectors
are the original null vectors killed by all adjustable coordinates.

Uncompiled draft. The version here allows repeated coordinates.
It treats the ambient kernel, before the hyperplane restriction.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap

/-- Iteratively apply a rank-increasing flip until no null vector
is detected by the adjustable coordinates. -/
theorem complete_diagonal {V J : Type*} [AddCommGroup V] [Module (ZMod 2) V]
    [FiniteDimensional (ZMod 2) V]
    (S : Set (V →ₗ[ZMod 2] V →ₗ[ZMod 2] ZMod 2)) (c : J → V →ₗ[ZMod 2] ZMod 2)
    (hs : ∀ B ∈ S, ∀ x y, B x y = B y x)
    (hc : ∀ B ∈ S, ∀ j, B + (c j).smulRight (c j) ∈ S)
    (A : V →ₗ[ZMod 2] V →ₗ[ZMod 2] ZMod 2) (ha : A ∈ S) :
    ∃ B ∈ S, ∀ x, B x = 0 ↔ A x = 0 ∧ ∀ j, c j x = 0 := by
  suffices h : ∀ n : ℕ, ∀ B ∈ S, finrank (ZMod 2) (ker B) < n →
      ∃ C ∈ S, ∀ x, C x = 0 ↔ B x = 0 ∧ ∀ j, c j x = 0 from
    h _ A ha (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero =>
    intro B _ h
    exact (Nat.not_lt_zero _ h).elim
  | succ n ih =>
    intro B hb h
    by_cases hall : ∀ v, B v = 0 → ∀ j, c j v = 0
    · exact ⟨B, hb, fun x => ⟨fun hx => ⟨hx, hall x hx⟩, And.left⟩⟩
    push_neg at hall
    obtain ⟨v, hv, j, hj⟩ := hall
    have hvj : c j v = 1 :=
      (show ∀ z : ZMod 2, z ≠ 0 → z = 1 by decide) (c j v) hj
    let D := B + (c j).smulRight (c j)
    have hr : finrank (ZMod 2) (LinearMap.range D) =
        finrank (ZMod 2) (LinearMap.range B) + 1 :=
      flip_rank B (c j) v (hs B hb) hv hvj
    have hd : finrank (ZMod 2) (ker D) < n := by
      have h₁ := B.finrank_range_add_finrank_ker
      have h₂ := D.finrank_range_add_finrank_ker
      omega
    obtain ⟨C, hC, he⟩ := ih D (hc B hb j) hd
    refine ⟨C, hC, fun x => ?_⟩
    rw [he x]
    have hfix : (∀ j, c j x = 0) → D x = B x := by
      intro hz
      simp only [D, add_apply, smulRight_apply, hz j, zero_smul, add_zero]
    exact ⟨fun h => ⟨(hfix h.2).symm.trans h.1, h.2⟩,
      fun h => ⟨(hfix h.2).trans h.1, h.2⟩⟩

end Brocard.Draft.Frey
