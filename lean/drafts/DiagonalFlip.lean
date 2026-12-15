import Mathlib

/-!
Claim E3.99. If a null vector of a symmetric form is nonzero
at an adjustable coordinate, flipping the corresponding binary
diagonal bit raises rank by one.

Uncompiled draft. The functional c reads that coordinate. The same
one-step statement holds over any field when c v = 1.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Module LinearMap

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

theorem flip_kernel (B : V →ₗ[K] V →ₗ[K] K) (c : V →ₗ[K] K) (v : V)
    (hs : ∀ x y, B x y = B y x) (hv : B v = 0) (hc : c v = 1) :
    ker (B + c.smulRight c) = ker B ⊓ ker c := by
  ext x
  rw [Submodule.mem_inf, mem_ker, mem_ker, mem_ker, add_apply, smulRight_apply]
  constructor
  · intro hx
    have h : B x v + c x * c v = 0 :=
      congrArg (fun f : V →ₗ[K] K => f v) hx
    rw [hs x v, hv, zero_apply, zero_add, hc, mul_one] at h
    rw [h, zero_smul, add_zero] at hx
    exact ⟨hx, h⟩
  · rintro ⟨hb, hl⟩
    rw [hb, hl, zero_smul, add_zero]

theorem flip_rank [FiniteDimensional K V] (B : V →ₗ[K] V →ₗ[K] K)
    (c : V →ₗ[K] K) (v : V)
    (hs : ∀ x y, B x y = B y x) (hv : B v = 0) (hc : c v = 1) :
    finrank K (LinearMap.range (B + c.smulRight c)) =
      finrank K (LinearMap.range B) + 1 := by
  have ht : LinearMap.range c = ⊤ := by
    apply top_unique
    intro a _
    exact ⟨a • v, by rw [map_smul, hc, smul_eq_mul, mul_one]⟩
  have hu : ker B ⊔ ker c = ⊤ := by
    apply top_unique
    intro x _
    refine Submodule.mem_sup.mpr ⟨c x • v, ?_, x - c x • v, ?_, ?_⟩
    · rw [mem_ker, map_smul, hv, smul_zero]
    · rw [mem_ker, map_sub, map_smul, hc, smul_eq_mul, mul_one, sub_self]
    · abel
  have hdim := (ker B).finrank_sup_add_finrank_inf_eq (ker c)
  rw [hu, finrank_top] at hdim
  have hb := B.finrank_range_add_finrank_ker
  have hc' := c.finrank_range_add_finrank_ker
  rw [ht, finrank_top, finrank_self] at hc'
  have hm := (B + c.smulRight c).finrank_range_add_finrank_ker
  rw [flip_kernel B c v hs hv hc] at hm
  omega

end Brocard.Draft.Frey
