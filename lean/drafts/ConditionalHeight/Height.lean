-- --- Imports --- --

import Mathlib

/-!
Claim E8.1. A quadratic unit of trace at least 2^36 that passes all the local tests
has total weighted gain at most one third of the logarithm of its trace plus three.

Uncompiled draft of the hypothesis H in §1 of docs/research/conditional-height.md.
The external height inequality is an explicit argument to the classification theorem.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

-- --- Norm bounds and jets --- --

----------------------------------------------------------------
/-- A valuation lower bound `r` is an upper bound of `scale p r` on the norm. -/
def scale (p : ℕ) (r : ℝ) : ℝ := (p : ℝ) ^ (-r)

----------------------------------------------------------------
/-- Extend a jet arbitrarily outside the valuation ring. Neither rule tests that extension. -/
structure Jet (p : ℕ) [Fact p.Prime] where
  D : PadicAlgCl p → ℂ_[p]
  add : ∀ x y : PadicAlgCl p, ‖x‖ ≤ 1 → ‖y‖ ≤ 1 →
    ‖D (x + y) - D x - D y‖ ≤ 1
  mul : ∀ x y : PadicAlgCl p, ‖x‖ ≤ 1 → ‖y‖ ≤ 1 →
    ‖D (x * y) - (x : ℂ_[p]) * D y - (y : ℂ_[p]) * D x‖ ≤ ‖x‖ * ‖y‖

----------------------------------------------------------------
/-- Bound the argument and its image under every jet. -/
def J {p : ℕ} [Fact p.Prime] (x : PadicAlgCl p) (c d : ℝ) : Prop :=
  ‖x‖ ≤ 1 ∧ ‖x‖ ≤ scale p c ∧ ∀ j : Jet p, ‖j.D x‖ ≤ scale p d

-- --- Local tests --- --

----------------------------------------------------------------
/-- The sign can vary with the root. It is fixed before the universal jet test. -/
def LocalTest (p k e : ℕ) [Fact p.Prime] : Prop :=
  ∀ z : PadicAlgCl p, z ^ 2 + 1 = (k : PadicAlgCl p) * z →
    if e = 0 then J z 0 0
    else ∃ ε : PadicAlgCl p, (ε = 1 ∨ ε = -1) ∧
      J (z - ε) ((e : ℝ) / 2) ((e : ℝ) / 2 - 1)

-- --- Global inequality --- --

----------------------------------------------------------------
/-- Simple factors have cost eleven. Each other prime on the support costs seven. -/
def weight (e : ℕ) : ℝ := if e = 1 then 11 else 7

----------------------------------------------------------------
/-- Only the support contributes. At 3 the input requires `e ≥ 5`. -/
def gain (p e : ℕ) : ℝ :=
  if e = 0 then 0
  else 7 / 30 * (e : ℝ) - weight e / 15 - (if p = 3 then 7 / 10 else 0)

----------------------------------------------------------------
/-- The sum of seven times the prime logarithms and four more for the simple factors. -/
def cost (N : ℕ) : ℝ :=
  ∑ p ∈ N.primeFactors, weight (N.factorization p) * Real.log p

----------------------------------------------------------------
/-- The positive integer `N` encodes an arbitrary finitely supported assignment of
natural exponents to primes by unique factorization. No relation to `k` is imposed
except through the local tests. -/
def Height : Prop :=
  ∀ k N : ℕ, 2 ^ 36 ≤ k → 0 < N → 5 ≤ N.factorization 3 →
    (∀ (p : ℕ) [Fact p.Prime], LocalTest p k (N.factorization p)) →
    (∑ p ∈ N.primeFactors, gain p (N.factorization p) * Real.log p) ≤
      Real.log k / 3 + 3

end Brocard.Draft.ConditionalHeight
