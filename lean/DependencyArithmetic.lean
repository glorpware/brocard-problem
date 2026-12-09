import Lean

/-! Auxiliary implications for claims I3.7, R3.19 and A6.37.

Plain statements: a common divisor of two signed shifts divides the signed product
between them (`shared_signed_factor`, used for the Wilson rows of I3.7); a partial
modulus with no root inside the height window excludes an exact hit
(`partial_root_excludes`, the certificate of R3.19); a divisor forced into a positive
Pell index cannot exceed the bound on that index (`index_witness_excludes`, A6.37).
They use no assumption about abc or Dirichlet L-functions.

This file is a standalone check of auxiliary implications. It is not imported by
`Brocard.lean`, so it is outside `lake build`, `Audit.lean`, `AuditAll.lean` and the
project check, and no claim's `formalized` status rests on it. To compile it by
hand, run `lake env lean DependencyArithmetic.lean` in the `lean` folder. The theorems are
elementary steps; the claims named above have written proofs that use them. -/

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
