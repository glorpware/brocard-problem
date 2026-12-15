import drafts.CompleteDiagonal
import drafts.AlternatingRank

/-!
Claim E3.99. The maximum ambient rank of a diagonal completion
is the rank of the fixed rows plus the number of independent
adjustable coordinates. The maximum rank on the kernel of the
diagonal is R if some alternating form attains this ambient
maximum R, and otherwise R - 1 for odd R or R - 2 for even R.

Uncompiled draft. The form family is closed under the coordinate
flips and all its forms have the same fixed rows on U. The
codimension of U counts the independent adjustable coordinates.
This includes dependencies among the coordinate functionals.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap

variable {V J : Type*} [AddCommGroup V] [Module (ZMod 2) V]
    [FiniteDimensional (ZMod 2) V]

noncomputable def ambientRank (B : BilinForm (ZMod 2) V) : ℕ :=
  finrank (ZMod 2) (LinearMap.range B)

noncomputable def diagonalRank (B : BilinForm (ZMod 2) V) (hs : B.IsSymm) : ℕ :=
  ambientRank (B.restrict (ker (diagonalBit B hs)))

theorem max_ambient (S : Set (BilinForm (ZMod 2) V)) (c : J → Module.Dual (ZMod 2) V)
    (hs : ∀ B ∈ S, B.IsSymm)
    (hc : ∀ B ∈ S, ∀ j, B + (c j).smulRight (c j) ∈ S)
    (A : BilinForm (ZMod 2) V) (ha : A ∈ S) (U : Submodule (ZMod 2) V)
    (hu : ∀ x, x ∈ U ↔ ∀ j, c j x = 0)
    (hf : ∀ B ∈ S, ∀ x ∈ U, B x = A x) :
    IsGreatest (ambientRank '' S)
      (finrank (ZMod 2) (LinearMap.range (A.domRestrict U)) +
        (finrank (ZMod 2) V - finrank (ZMod 2) U)) := by
  obtain ⟨C, hcS, hk⟩ := complete_diagonal S c (fun B hb => (hs B hb).eq) hc A ha
  have he : ker C = U ⊓ ker A := by
    ext x
    rw [Submodule.mem_inf, mem_ker, mem_ker, hk, hu, and_comm]
  have hmap := BilinForm.toLin_restrict_ker_eq_inf_orthogonal A U (hs A ha).isRefl
  rw [BilinForm.orthogonal_top_eq_ker (hs A ha).isRefl, ← he] at hmap
  have hdim := congrArg (fun W : Submodule (ZMod 2) V => finrank (ZMod 2) W) hmap
  dsimp only at hdim
  rw [Submodule.finrank_map_subtype_eq] at hdim
  have h₁ := (A.domRestrict U).finrank_range_add_finrank_ker
  have h₂ := C.finrank_range_add_finrank_ker
  have h₃ := U.finrank_le
  constructor
  · refine ⟨C, hcS, ?_⟩
    unfold ambientRank
    omega
  · rintro _ ⟨B, hb, rfl⟩
    have hle : ker C ≤ ker B := by
      rw [he]
      intro x hx
      rw [mem_ker, hf B hb x hx.1]
      exact mem_ker.mp hx.2
    have h₄ := Submodule.finrank_mono hle
    have h₅ := B.finrank_range_add_finrank_ker
    unfold ambientRank
    omega

private lemma alternating_rank (B : BilinForm (ZMod 2) V)
    (hs : B.IsSymm) (ha : B.IsAlt) : diagonalRank B hs = ambientRank B := by
  have hd : diagonalBit B hs = 0 := LinearMap.ext fun x => ha.self_eq_zero x
  have he := map_radical B hs.isRefl ⊤
  rw [BilinForm.orthogonal_top_eq_ker hs.isRefl, top_inf_eq] at he
  have hdim := congrArg (fun W : Submodule (ZMod 2) V => finrank (ZMod 2) W) he
  dsimp only at hdim
  rw [Submodule.finrank_map_subtype_eq] at hdim
  have h₁ := B.finrank_range_add_finrank_ker
  have h₂ := (B.restrict ⊤).finrank_range_add_finrank_ker
  rw [finrank_top] at h₂
  unfold diagonalRank ambientRank
  rw [hd, ker_zero]
  omega

private lemma restriction_facts (B : BilinForm (ZMod 2) V) (hs : B.IsSymm) :
    Even (diagonalRank B hs) ∧ diagonalRank B hs ≤ ambientRank B ∧
      (diagonalRank B hs = ambientRank B → B.IsAlt) := by
  by_cases ha : B.IsAlt
  · rw [alternating_rank B hs ha]
    exact ⟨alternating_even B ha, le_rfl, fun _ => ha⟩
  have h := diagonal_restriction B hs ha
  obtain ⟨halt, hl⟩ := h
  refine ⟨alternating_even _ halt, ?_, ?_⟩
  · unfold diagonalRank ambientRank
    omega
  · intro he
    unfold diagonalRank ambientRank at he
    exfalso
    omega

theorem max_restricted (S : Set (BilinForm (ZMod 2) V)) (hs : ∀ B ∈ S, B.IsSymm)
    (R : ℕ) (hm : IsGreatest (ambientRank '' S) R) :
    ∃ B, ∃ hb : B ∈ S,
      (∀ C, ∀ hc : C ∈ S, diagonalRank C (hs C hc) ≤ diagonalRank B (hs B hb)) ∧
      ((diagonalRank B (hs B hb) = R ∧ B.IsAlt) ∨
       (¬(∃ C ∈ S, C.IsAlt ∧ ambientRank C = R) ∧
        diagonalRank B (hs B hb) = R - (if R % 2 = 1 then 1 else 2))) := by
  have bound (C) (hc : C ∈ S) : ambientRank C ≤ R := hm.2 ⟨C, hc, rfl⟩
  by_cases h : ∃ C ∈ S, C.IsAlt ∧ ambientRank C = R
  · obtain ⟨B, hb, halt, he⟩ := h
    have hr := (alternating_rank B (hs B hb) halt).trans he
    refine ⟨B, hb, ?_, Or.inl ⟨hr, halt⟩⟩
    intro C hc
    rw [hr]
    exact (restriction_facts C (hs C hc)).2.1.trans (bound C hc)
  obtain ⟨B, hb, he⟩ := hm.1
  have hn : ¬B.IsAlt := fun ha => h ⟨B, hb, ha, he⟩
  have hl : ambientRank B =
      diagonalRank B (hs B hb) + (if ambientRank B % 2 = 1 then 1 else 2) :=
    exact_diagonal_loss B (hs B hb) hn
  rw [he] at hl
  refine ⟨B, hb, ?_, Or.inr ⟨h, by omega⟩⟩
  intro C hc
  obtain ⟨⟨k, hk⟩, hle, hca⟩ := restriction_facts C (hs C hc)
  have hlt : diagonalRank C (hs C hc) < R := by
    have hcR := bound C hc
    by_contra hge
    exact h ⟨C, hc, hca (by omega), by omega⟩
  split at hl <;> omega

end Brocard.Draft.Frey
