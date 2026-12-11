import Mathlib

/-!
A6.77 auxiliary draft. A return at a certified multiple of an order yields
a return at every multiple of that multiple. The cyclic finite norm-one
group and its quotient still need to be constructed and linked to this
abstract lemma. The pinned project toolchain was not available.
-/

namespace Brocard.ConductorClosure

theorem return_of_dvd {G : Type*} [Monoid G] (g : G) (r k : ℕ)
    (hr : g ^ r = 1) (hk : r ∣ k) : g ^ k = 1 := by
  obtain ⟨a, ha⟩ := hk
  rw [ha, pow_mul, hr, one_pow]

theorem tripleCoefficient (A B F : ℤ) (hn : A^2 - F*B^2 = 1) :
    3*A^2*B + F*B^3 = B*(3+4*F*B^2) := by
  linear_combination 3*B*hn

end Brocard.ConductorClosure
