import Mathlib
import Brocard.Arithmetic.WilsonEdges

/-!
Claim I3.2: for a prime p = j + k + 1, k! + 1 is a square mod p exactly when j!·(j! −
(−1)^j) is, an integer whose formula does not involve p.
-/

namespace Brocard.LocalProbability

/-- A Wilson reflection turns a test on an index below a prime into a
fixed signed factorial coefficient, up to a square factor. -/
theorem wilson_scaled {p j k : ℕ} [Fact p.Prime] (h : j+k+1=p) :
    ((k.factorial : ZMod p)+1)*(j.factorial : ZMod p)^2 =
      (j.factorial : ZMod p)*((j.factorial : ZMod p)-(-1)^j) := by
  have hr := WilsonEdges.reflect_factorials h
  rcases Nat.even_or_odd j with he | ho
  · rw [he.neg_one_pow, one_mul] at hr
    rw [he.neg_one_pow]
    linear_combination (j.factorial : ZMod p)*hr
  · rw [ho.neg_one_pow, neg_one_mul] at hr
    rw [ho.neg_one_pow]
    linear_combination -(j.factorial : ZMod p)*hr

/-- Multiplication by a nonzero square preserves the local square test. -/
theorem square_test_scaled {K : Type*} [Field K] {a b : K} (hb : b ≠ 0) :
    IsSquare (a*b^2) ↔ IsSquare a := by
  constructor
  · rintro ⟨x,hx⟩
    refine ⟨x/b, ?_⟩
    field_simp
    linear_combination hx
  · rintro ⟨x,hx⟩
    exact ⟨x*b, by rw [hx]; ring⟩

/-- At one prime, a test at a neighboring index is exactly a test of a fixed coefficient. -/
theorem wilson_square_iff {p j k : ℕ} [Fact p.Prime] (h : j+k+1=p) :
    IsSquare ((k.factorial : ZMod p)+1) ↔
      IsSquare ((j.factorial : ZMod p)*((j.factorial : ZMod p)-(-1)^j)) := by
  have hu : (j.factorial : ZMod p) ≠ 0 := by
    intro hzero
    have hr := WilsonEdges.reflect_factorials h
    simp [hzero] at hr
  rw [← square_test_scaled (a:=((k.factorial : ZMod p)+1)) hu, wilson_scaled h]

end Brocard.LocalProbability
