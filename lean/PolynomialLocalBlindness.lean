import Mathlib.Algebra.Polynomial.Div
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# Algebraic helpers for the R1 polynomial local-blindness argument

Verification scope: six auxiliary declarations only. The attempted pinned
build, its exit status, and any axiom output are recorded separately in
`docs/reviews/R1-lean-auxiliary-build.txt`. These declarations are not
registered as `formalized`, and this file is not imported by Brocard.lean.

The main classification is an informal, separately refereed p-adic proof.
The statements here cover polynomial congruence transport, construction of
admissible integer roots, removal of an even vanishing order, and the
finite-modulus consequence of the normal form. They do not formalize
Hensel lifting or the classification theorem.

Pinned source inspected before writing:
Mathlib/Algebra/Polynomial/Div.lean at v4.24.0,
`Polynomial.sub_dvd_eval_sub`.

Reproduction, once the pinned project is available:
  cd lean && lake env lean PolynomialLocalBlindness.lean
The commands at the end print all helper dependencies for an axiom audit.
-/

namespace Brocard.PolynomialLocalBlindness

/-- Congruent integer inputs give congruent values of an integer polynomial. -/
theorem polynomial_congruence_transport
    (F : Polynomial ℤ) (M x s : ℤ) (h : M ∣ x - s) :
    M ∣ F.eval x - F.eval s := by
  exact dvd_trans h (Polynomial.sub_dvd_eval_sub x s F)

/-- Every translate of a sign by a multiple of M remains an admissible root. -/
theorem translated_sign_factorization
    (M t s : ℤ) (hs : s ^ 2 = 1) :
    (s + M * t) ^ 2 - 1 = M * (2 * s * t + M * t ^ 2) := by
  nlinarith [hs]

/-- The factorization supplies the exact divisibility needed in the converse. -/
theorem translated_sign_is_admissible
    (M t s : ℤ) (hs : s ^ 2 = 1) :
    M ∣ (s + M * t) ^ 2 - 1 := by
  exact ⟨2 * s * t + M * t ^ 2, translated_sign_factorization M t s hs⟩

/-- An even vanishing order contributes an explicit square factor. -/
theorem even_order_square_witness
    (x s a : ℤ) (r : ℕ) :
    (x - s) ^ (2 * r) * a ^ 2 = ((x - s) ^ r * a) ^ 2 := by
  rw [Nat.mul_comm 2 r, pow_mul]
  ring

/-- The same witness applies to the value of the stripped polynomial. -/
theorem stripped_square_gives_square
    (G : Polynomial ℤ) (x s a : ℤ) (r : ℕ)
    (h : G.eval x = a ^ 2) :
    ∃ z : ℤ, (x - s) ^ (2 * r) * G.eval x = z ^ 2 := by
  refine ⟨(x - s) ^ r * a, ?_⟩
  rw [h]
  exact even_order_square_witness x s a r

/-- The constructive normal form is a square modulo any divisor of m² - 1. -/
theorem normal_form_square_congruence
    (E L Q : Polynomial ℤ) (M m : ℤ) (h : M ∣ m ^ 2 - 1) :
    M ∣ (E ^ 2 * (L ^ 2 + (Polynomial.X ^ 2 - 1) * Q)).eval m -
      (E.eval m * L.eval m) ^ 2 := by
  have hfactor :
      (E ^ 2 * (L ^ 2 + (Polynomial.X ^ 2 - 1) * Q)).eval m -
        (E.eval m * L.eval m) ^ 2 =
      (m ^ 2 - 1) * ((E.eval m) ^ 2 * Q.eval m) := by
    simp only [Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_add,
      Polynomial.eval_sub, Polynomial.eval_X, Polynomial.eval_one]
    ring
  rw [hfactor]
  exact dvd_mul_of_dvd_left h _

end Brocard.PolynomialLocalBlindness

#print axioms Brocard.PolynomialLocalBlindness.polynomial_congruence_transport
#print axioms Brocard.PolynomialLocalBlindness.translated_sign_factorization
#print axioms Brocard.PolynomialLocalBlindness.translated_sign_is_admissible
#print axioms Brocard.PolynomialLocalBlindness.even_order_square_witness
#print axioms Brocard.PolynomialLocalBlindness.stripped_square_gives_square
#print axioms Brocard.PolynomialLocalBlindness.normal_form_square_congruence
