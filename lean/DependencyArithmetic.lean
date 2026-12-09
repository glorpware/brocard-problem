import Lean

/-! Integer implications used in the dependency tree. These declarations are
standalone and use no assumption about abc or Dirichlet L-functions. -/

namespace Brocard.DependencyArithmetic

/-- Any shared factor of two signed shifts divides the signed intervening product. -/
theorem shared_signed_factor (d u t s z : Int)
    (hi : d ∣ u - s) (hj : d ∣ t * u - z) : d ∣ t * s - z := by
  obtain ⟨a, ha⟩ := hi
  obtain ⟨b, hb⟩ := hj
  exact ⟨b - t * a, by grind⟩

/-- A partial modulus with no root inside the height window excludes an exact hit. -/
theorem partial_root_excludes (M N H : Nat) (hdiv : M ∣ N)
    (hheight : ∀ x, x * (x + 1) = N → x ≤ H)
    (hprefix : ∀ x, 0 < x → x ≤ H → ¬ M ∣ x * (x + 1)) :
    ∀ x, 0 < x → x * (x + 1) ≠ N := by
  intro x hx heq
  exact hprefix x hx (hheight x heq) (heq ▸ hdiv)

/-- A divisor forced into a positive Pell index cannot exceed its height bound. -/
theorem index_witness_excludes (d K : Nat) (h : K < d) :
    ¬ ∃ k, 0 < k ∧ k ≤ K ∧ d ∣ k := by
  intro ⟨k, hk, hK, hd⟩
  have := Nat.le_of_dvd hk hd
  omega

end Brocard.DependencyArithmetic

#print axioms Brocard.DependencyArithmetic.shared_signed_factor
#print axioms Brocard.DependencyArithmetic.partial_root_excludes
#print axioms Brocard.DependencyArithmetic.index_witness_excludes
