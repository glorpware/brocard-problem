import drafts.MaximumDiagonal

/-!
Claim E3.99. For a form on the product of a fixed row space W
and binary coordinates indexed by J, allow all diagonal changes
on J. The maximum rank is the rank of the fixed whole rows plus
the cardinality of J.

Uncompiled draft. The concrete family also supplies the symmetry
and maximum hypotheses of max_restricted. The local arithmetic
realizing the allowed diagonals is separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap Finset

variable {W J : Type*} [AddCommGroup W] [Module (ZMod 2) W] [Fintype J]

def completions (A : BilinForm (ZMod 2) (W × (J → ZMod 2))) :
    Set (BilinForm (ZMod 2) (W × (J → ZMod 2))) :=
  {B | ∃ d : J → ZMod 2, ∀ x y, B x y = A x y + ∑ j, d j * x.2 j * y.2 j}

theorem completions_symm {A : BilinForm (ZMod 2) (W × (J → ZMod 2))} (ha : A.IsSymm) :
    ∀ B ∈ completions A, B.IsSymm := by
  rintro B ⟨d, hd⟩
  refine ⟨fun x y => ?_⟩
  rw [hd, hd y x, ha.eq x y]
  apply congrArg (A y x + ·)
  exact sum_congr rfl fun _ _ => by ring

theorem coordinate_max [FiniteDimensional (ZMod 2) W]
    (A : BilinForm (ZMod 2) (W × (J → ZMod 2))) (ha : A.IsSymm) :
    IsGreatest (ambientRank '' completions A)
      (finrank (ZMod 2) (LinearMap.range
        (A.domRestrict (ker (LinearMap.snd (ZMod 2) W (J → ZMod 2))))) + Fintype.card J) := by
  classical
  let f := LinearMap.snd (ZMod 2) W (J → ZMod 2)
  let c : J → Module.Dual (ZMod 2) (W × (J → ZMod 2)) :=
    fun j => (LinearMap.proj j).comp f
  have hc : ∀ B ∈ completions A, ∀ j, B + (c j).smulRight (c j) ∈ completions A := by
    rintro B ⟨d, hd⟩ j
    refine ⟨fun i => d i + if i = j then 1 else 0, ?_⟩
    intro x y
    change B x y + x.2 j * y.2 j = _
    rw [hd x y]
    simp only [add_mul, sum_add_distrib, ite_mul, one_mul, zero_mul,
      sum_ite_eq', mem_univ, if_true, add_assoc]
  have hA : A ∈ completions A := ⟨0, by intros; simp⟩
  have hu : ∀ x, x ∈ ker f ↔ ∀ j, c j x = 0 := by
    intro x
    rw [mem_ker]
    exact funext_iff
  have hf : ∀ B ∈ completions A, ∀ x ∈ ker f, B x = A x := by
    rintro B ⟨d, hd⟩ x hx
    have hx' : x.2 = 0 := mem_ker.mp hx
    apply LinearMap.ext
    intro y
    simp [hd x y, hx']
  have he := max_ambient (completions A) c (completions_symm ha) hc A hA (ker f) hu hf
  have hs : LinearMap.range f = ⊤ := range_eq_top.mpr fun y => ⟨(0, y), rfl⟩
  have hr := f.finrank_range_add_finrank_ker
  rw [hs, finrank_top, finrank_pi] at hr
  have hdim : finrank (ZMod 2) (W × (J → ZMod 2)) - finrank (ZMod 2) (ker f) =
      Fintype.card J := by omega
  rw [hdim] at he
  exact he

end Brocard.Draft.Frey
