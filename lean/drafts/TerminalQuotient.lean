import Mathlib

/-!
Claim B8.145. A correction of residue r can be obtained in reverse
by moving orderOf r − 1 terms of residue r. In either direction
the remaining target lies in the kernel of the reduction map.

Uncompiled draft. The prime supply and joint local law in this
application assume Dirichlet GRH and are separate inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

theorem reverse_correction {G Q : Type*} [CommGroup G] [CommGroup Q] [Finite Q]
    (π : G →* Q) (w u : G)
    (hu : π u = π w ∨ π u = ((π w) ^ (orderOf (π w) - 1))⁻¹) :
    w / u ∈ π.ker ∧ u * (w / u) = w := by
  have hr : (π w) ^ (orderOf (π w) - 1) = (π w)⁻¹ := by
    refine (inv_eq_of_mul_eq_one_right ?_).symm
    rw [← pow_succ', Nat.sub_one_add_one_eq_of_pos (orderOf_pos _), pow_orderOf_eq_one]
  have he : π u = π w := by
    rcases hu with h | h
    · exact h
    · rwa [hr, inv_inv] at h
  refine ⟨MonoidHom.mem_ker.mpr ?_, mul_div_cancel _ _⟩
  rw [map_div, he, div_self']

end Brocard.Draft.Support
