import Mathlib

/-!
Claim E3.127. A finite endomorphism with invertible reduction
is invertible when the kernel of reduction equals both the
subgroup of doubles and the subgroup killed by two.

Uncompiled draft. Apply this to the matrix of the pairing
in units of a quarter, with the coordinate reduction to
the binary space. Adjointness is an external input.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem perfect_lift {V W : Type*} [AddCommGroup V] [Finite V] [AddCommGroup W]
    (f : V →+ V) (g : W →+ W) (π : V →+ W)
    (comm : ∀ v, π (f v) = g (π v)) (hg : Function.Injective g)
    (kernel : ∀ v, π v = 0 ↔ ∃ w, w + w = v)
    (two : ∀ v, v + v = 0 ↔ π v = 0) :
    Function.Bijective f := by
  have detects (v : V) (h : f v = 0) : v = 0 := by
    have hp : π v = 0 := hg (by rw [← comm, h, map_zero, map_zero])
    obtain ⟨w, hw⟩ := (kernel v).mp hp
    have hh : f w + f w = 0 := by rw [← map_add, hw, h]
    have hpw : π w = 0 := by
      apply hg
      rw [← comm, map_zero]
      exact (two (f w)).mp hh
    exact hw.symm.trans ((two w).mpr hpw)
  apply Finite.injective_iff_bijective.mp
  intro x y hxy
  apply sub_eq_zero.mp
  exact detects (x - y) (by rw [map_sub, hxy, sub_self])

end Brocard.Draft.Frey
