import Mathlib
import Brocard.Probability.WilsonSquareTest

/-!
Claim I3.4: modulo a prime p ≥ 8, at least one of (p−4)!+1, (p−6)!+1, (p−8)!+1 is a square.
-/

namespace Brocard.LocalProbability

/-- Three Wilson squareclasses have a square product, so they cannot all
be nonresidues, even at a ramified prime. -/
theorem triple_residue (p : ℕ) [Fact p.Prime] :
    IsSquare (42 : ZMod p) ∨ IsSquare (30 : ZMod p) ∨ IsSquare (35 : ZMod p) := by
  by_contra! h
  obtain ⟨h₁,h₂,h₃⟩ := h
  have a := (legendreSym.eq_neg_one_iff (p:=p) (a:=42)).2 (by norm_num at *; exact h₁)
  have b := (legendreSym.eq_neg_one_iff (p:=p) (a:=30)).2 (by norm_num at *; exact h₂)
  have c := (legendreSym.eq_neg_one_iff (p:=p) (a:=35)).2 (by norm_num at *; exact h₃)
  have hs : legendreSym p (210^2) = -1 := by
    rw [show (210:ℤ)^2 = 42*30*35 by decide, legendreSym.mul, legendreSym.mul, a, b, c]
    decide
  have hn := (legendreSym.eq_neg_one_iff _).1 hs
  apply hn
  exact ⟨210, by push_cast; ring⟩

/-- The single prime p cannot exclude all three indices p-4, p-6, and p-8. -/
theorem one_of_three_neighbors {p : ℕ} [Fact p.Prime] (hp : 8 ≤ p) :
    IsSquare (((p-4).factorial : ZMod p)+1) ∨
    IsSquare (((p-6).factorial : ZMod p)+1) ∨
    IsSquare (((p-8).factorial : ZMod p)+1) := by
  have h₄ := wilson_square_iff (p:=p) (j:=3) (k:=p-4) (by omega)
  have h₆ := wilson_square_iff (p:=p) (j:=5) (k:=p-6) (by omega)
  have h₈ := wilson_square_iff (p:=p) (j:=7) (k:=p-8) (by omega)
  norm_num [Nat.factorial] at h₄ h₆ h₈
  rw [h₄, h₆, h₈]
  rcases triple_residue p with h | h | h
  · exact Or.inl h
  · obtain ⟨w,hw⟩ := h
    exact Or.inr (Or.inl ⟨22*w, by linear_combination 484*hw⟩)
  · obtain ⟨w,hw⟩ := h
    exact Or.inr (Or.inr ⟨852*w, by linear_combination 725904*hw⟩)

end Brocard.LocalProbability
