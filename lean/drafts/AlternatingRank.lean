import drafts.DiagonalRestriction

/-!
Claim E3.99. An alternating form has even rank. If a symmetric
binary form is not alternating, restricting to zero diagonal
loses one rank in odd rank and two in even rank.

Uncompiled draft. This treats the hyperplane cost for a given
completion. The maximal ambient rank is a separate step.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap

universe u

variable {K : Type*} [Field K]

/-- Passing to the kernel of a nonzero row of an alternating form
increases nullity by exactly one. -/
private theorem drop_pair {V : Type u} [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (B : BilinForm K V) (hb : B.IsAlt) (x : V) (hx : B x ≠ 0) :
    finrank K (LinearMap.range B) =
      finrank K (LinearMap.range (B.restrict (ker (B x)))) + 2 := by
  let U := ker (B x)
  have hu : ker B ≤ U := by
    intro y hy
    apply mem_ker.mpr
    exact hb.isRefl y x (LinearMap.congr_fun (mem_ker.mp hy) x)
  have ho := BilinForm.finrank_add_finrank_orthogonal hb.isRefl U
  rw [BilinForm.orthogonal_top_eq_ker hb.isRefl, inf_eq_right.mpr hu] at ho
  have hk : ker B ≤ B.orthogonal U := by
    rw [← BilinForm.orthogonal_top_eq_ker hb.isRefl]
    exact BilinForm.orthogonal_le le_top
  have hlt : ker B < U ⊓ B.orthogonal U := by
    refine lt_of_le_not_ge (le_inf hu hk) ?_
    intro h
    have ht : x ∈ U ⊓ B.orthogonal U :=
      ⟨mem_ker.mpr (hb.self_eq_zero x), fun y hy => hb.isRefl x y (mem_ker.mp hy)⟩
    exact hx (mem_ker.mp (h ht))
  have h₁ := Submodule.finrank_lt_finrank_of_lt hlt
  have h₂ : finrank K (U ⊓ B.orthogonal U : Submodule K V) ≤
      finrank K (B.orthogonal U) := Submodule.finrank_mono inf_le_right
  rw [← map_radical B hb.isRefl U, Submodule.finrank_map_subtype_eq] at h₁ h₂
  have h₃ := B.finrank_range_add_finrank_ker
  have h₄ := (B.restrict U).finrank_range_add_finrank_ker
  have hc : finrank K U + 1 = finrank K V :=
    Module.Dual.finrank_ker_add_one_of_ne_zero hx
  change finrank K (LinearMap.range B) = finrank K (LinearMap.range (B.restrict U)) + 2
  omega

theorem alternating_even {V : Type u} [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (B : BilinForm K V) (hb : B.IsAlt) :
    Even (finrank K (LinearMap.range B)) := by
  suffices h : ∀ n : ℕ, ∀ (W : Type u) [AddCommGroup W] [Module K W]
      [FiniteDimensional K W] (F : BilinForm K W), F.IsAlt →
      finrank K W < n → Even (finrank K (LinearMap.range F)) from
    h _ V B hb (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero =>
    intro W _ _ _ F _ hn
    exact (Nat.not_lt_zero _ hn).elim
  | succ n ih =>
    intro W _ _ _ F hf hn
    by_cases hz : ∀ x, F x = 0
    · have he : F = 0 := LinearMap.ext hz
      rw [he, range_zero, finrank_bot]
      exact even_zero
    push_neg at hz
    obtain ⟨x, hx⟩ := hz
    have hu := Module.Dual.finrank_ker_add_one_of_ne_zero hx
    have hlt : finrank K (ker (F x)) < n := by omega
    obtain ⟨k, hk⟩ := ih (ker (F x)) (F.restrict (ker (F x)))
      (fun y => hf.self_eq_zero y.val) hlt
    rw [drop_pair F hf x hx, hk]
    exact ⟨k + 1, by omega⟩

theorem exact_diagonal_loss {V : Type u} [AddCommGroup V] [Module (ZMod 2) V]
    [FiniteDimensional (ZMod 2) V] (B : BilinForm (ZMod 2) V) (hs : B.IsSymm)
    (hna : ¬B.IsAlt) :
    let r := finrank (ZMod 2) (LinearMap.range B)
    let U := ker (diagonalBit B hs)
    r = finrank (ZMod 2) (LinearMap.range (B.restrict U)) + (if r % 2 = 1 then 1 else 2) := by
  obtain ⟨ha, hl⟩ := diagonal_restriction B hs hna
  obtain ⟨k, hk⟩ := alternating_even _ ha
  dsimp only
  split <;> omega

end Brocard.Draft.Frey
