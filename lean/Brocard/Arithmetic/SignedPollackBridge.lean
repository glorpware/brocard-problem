import Brocard.Arithmetic.ShiftPrimeTest

/-!
Claim A10.96. If a prime through the factorial index sees both c − 1
and c + 1 as nonsquares, then m + c is not an integer square. Existence
of the witnessing prime is an explicit hypothesis.
-/

namespace Brocard.RootShift

theorem signed_square_excluded_of_witness {n m : ℕ} (h : Brocard.IsSolution n m)
    (c : ℤ)
    (hwitness : ∃ q : ℕ, q.Prime ∧ q ≤ n ∧
      ¬ IsSquare ((c : ZMod q) - 1) ∧
      ¬ IsSquare ((c : ZMod q) + 1)) :
    ¬ IsSquare ((m : ℤ) + c) := by
  obtain ⟨q, hq, hqn, ha, hb⟩ := hwitness
  letI : Fact q.Prime := ⟨hq⟩
  exact prime_excludes hqn h c ha hb

end Brocard.RootShift
