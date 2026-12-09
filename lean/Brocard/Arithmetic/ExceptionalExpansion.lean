import Mathlib
import Brocard.Problem.Statement

/-!
Claim A10.23: if n! + 1 = m², m = w² + p + 1, p ≠ 0 and p divides w, then w = p·z for a
natural z with n! = p(p + 2) + p²z²(2(p + 1) + p²z²), and the integer quotient
(n! − p(p + 2)) / p² equals z²(2(p + 1) + p²z²). Primality of p is not needed.
-/

namespace Brocard.ExceptionalPrime

/-- The displacement after removing the two forced factorial digits. Integer
division makes the definition total; the theorem below proves exact divisibility
under the Brown and exceptional-prime hypotheses. -/
def displacement (n p : ℕ) : ℤ :=
  ((n.factorial : ℤ) - (p : ℤ) * ((p : ℤ) + 2)) / (p : ℤ) ^ 2

/-- A Brown root of the form `w²+p+1`, with `p ∣ w`, gives the exact quartic
displacement. In particular, this is an identity of integers, not merely a
congruence or an assumption about a candidate residue. -/
theorem exceptional_factorial_expansion {n m w p : ℕ} (hp : p ≠ 0)
    (hB : Brocard.IsSolution n m) (hroot : m = w ^ 2 + (p + 1))
    (hw : p ∣ w) :
    ∃ z : ℕ, w = p * z ∧
      (n.factorial : ℤ) = (p : ℤ) * ((p : ℤ) + 2) +
        (p : ℤ) ^ 2 * (z : ℤ) ^ 2 *
          (2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * (z : ℤ) ^ 2) ∧
      displacement n p = (z : ℤ) ^ 2 *
        (2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * (z : ℤ) ^ 2) := by
  obtain ⟨z, hz⟩ := hw
  have hBz : (n.factorial : ℤ) + 1 =
      (((p : ℤ) * (z : ℤ)) ^ 2 + ((p : ℤ) + 1)) ^ 2 := by
    have h := hB
    change n.factorial + 1 = m ^ 2 at h
    rw [hroot, hz] at h
    exact_mod_cast h
  have he : (n.factorial : ℤ) = (p : ℤ) * ((p : ℤ) + 2) +
      (p : ℤ) ^ 2 * (z : ℤ) ^ 2 *
        (2 * ((p : ℤ) + 1) + (p : ℤ) ^ 2 * (z : ℤ) ^ 2) := by
    linear_combination hBz
  refine ⟨z, hz, he, ?_⟩
  unfold displacement
  apply Int.ediv_eq_of_eq_mul_left (pow_ne_zero 2 (by exact_mod_cast hp))
  linear_combination he

end Brocard.ExceptionalPrime
