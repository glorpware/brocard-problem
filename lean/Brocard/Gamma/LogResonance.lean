import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
Claim K4.18: the exact algebraic resonance behind the multiple-base phase law.
The identities hold for arbitrary real inputs using Lean's total logarithm
and division. The analytic application specializes to positive values,
bases greater than one, and integer coefficients.

This file does not formalize Haar convergence, exponential-sum estimates,
or the quantitative distribution theorems.

Plain statement: for a finite index set s, real coefficients c i and real
b i and F, the sum over s of c i * (log F / log (b i)) equals
log F * (the sum over s of c i / log (b i)). In particular, if the second sum
is zero, the first sum is zero.
-/

namespace Brocard.FactorialPhase

open scoped BigOperators

/-- Every finite linear combination of logarithmic phases factors through
the corresponding reciprocal-logarithm linear combination. -/
theorem sum_log_phases_eq_log_mul_sum {ι : Type*} (s : Finset ι)
    (coefficient base : ι → ℝ) (value : ℝ) :
    (∑ i ∈ s, coefficient i * (Real.log value / Real.log (base i))) =
      Real.log value * (∑ i ∈ s, coefficient i / Real.log (base i)) := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← mul_div_assoc, mul_comm (coefficient i) (Real.log value), mul_div_assoc]

/-- An exact reciprocal-log relation forces an exact relation among the
logarithmic phases, before taking values modulo one. -/
theorem reciprocal_log_resonance {ι : Type*} (s : Finset ι)
    (coefficient base : ι → ℝ) (value : ℝ)
    (relation : (∑ i ∈ s, coefficient i / Real.log (base i)) = 0) :
    (∑ i ∈ s, coefficient i * (Real.log value / Real.log (base i))) = 0 := by
  rw [sum_log_phases_eq_log_mul_sum, relation, mul_zero]

end Brocard.FactorialPhase
