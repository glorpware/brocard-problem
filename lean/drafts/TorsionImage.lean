import Mathlib

/-!
Claim E3.102. Under injectivity of the first isogeny on the
Tate–Shafarevich groups and surjectivity of its dual, the
image of two-torsion is the doubles of four-torsion.

Uncompiled draft. This proves equality of the two image subgroups
in an abstract additive setting, also for infinite groups. All
descent inputs are hypotheses.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem torsion_image {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (f : A →+ B) (g : B →+ A) (hf : Function.Injective f) (hg : Function.Surjective g)
    (hfg : ∀ y, f (g y) = (2 : ℕ) • y) :
    (AddSubgroup.torsionBy A ((2 : ℕ) : ℤ)).map f =
      (AddSubgroup.torsionBy B ((4 : ℕ) : ℤ)).map ((2 : ℕ) • AddMonoidHom.id B) := by
  have hdouble (y : B) : ((2 : ℕ) • AddMonoidHom.id B) y = (2 : ℕ) • y := by
    simp [two_nsmul]
  ext z
  constructor
  · rintro ⟨x, hx, rfl⟩
    obtain ⟨y, rfl⟩ := hg x
    refine ⟨y, ?_, (hdouble y).trans (hfg y).symm⟩
    have he := congrArg f ((AddSubgroup.torsionBy.nsmul_iff (n := 2)).mp hx)
    rw [map_nsmul, map_zero, hfg, smul_smul] at he
    exact (AddSubgroup.torsionBy.nsmul_iff (n := 4)).mpr he
  · rintro ⟨y, hy, rfl⟩
    refine ⟨g y, ?_, (hfg y).trans (hdouble y).symm⟩
    apply (AddSubgroup.torsionBy.nsmul_iff (n := 2)).mpr
    apply hf
    rw [map_nsmul, map_zero, hfg, smul_smul]
    exact (AddSubgroup.torsionBy.nsmul_iff (n := 4)).mp hy

end Brocard.Draft.Frey
