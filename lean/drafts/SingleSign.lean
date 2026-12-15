import Mathlib

/-!
Claims E3.106, E3.107 and E3.120. A small rank on one sign
forces a large rank and a large radical on the other, provided
large prime rectangles in the given split have the specified
rank lower bound.

Uncompiled draft. The threshold inequalities for the rectangle
are inputs and can be different for each orientation. The proof
also retains the exceptional and regular count errors explicitly.
For a strict target use a slightly higher threshold, for example
n^τ + 1 or c'√n with c < c' < A/(4 log 2), as applicable.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

/-- Finite form of the implication for a sign of small rank.
U is the total exceptional count, F the total regular count and Z
the number of other odd primes. The threshold for a large prime
set is d. R is the desired pairing-rank cutoff. -/
theorem reverse_sign {U F Z ti tj fi fj ci cj ri rj wj R d : ℝ}
    (hu : ti + tj = U) (hf : fi + fj = F)
    (hm : ci ≤ Z + ti + fi) (ht : tj ≤ cj)
    (hei : ti ≤ ri + 2) (hej : tj ≤ rj + 2) (hw : fj ≤ wj + ci + 1)
    (hsupply : R + 2 + d ≤ U)
    (hrect : d ≤ cj → d ≤ fi → R ≤ ri) (hsmall : ri < R) :
    fi < d ∧ U - R - 4 ≤ rj ∧ F - Z - 2 * d - R - 3 ≤ wj := by
  have hc : d ≤ cj := by linarith only [hu, ht, hei, hsupply, hsmall]
  have hlow : fi < d := lt_of_not_ge fun hi => hsmall.not_ge (hrect hc hi)
  exact ⟨hlow, by linarith only [hu, hei, hej, hsmall],
    by linarith only [hf, hm, hw, hei, hlow, hsmall]⟩

/-- Choose the sign on which the two inequalities hold together. -/
theorem select_sign {rp rn wp wn R Z : ℝ} (hw : Z + 2 ≤ wp + wn)
    (hp : rp < R → R ≤ rn ∧ Z / 2 + 1 ≤ wn)
    (hn : rn < R → R ≤ rp ∧ Z / 2 + 1 ≤ wp) :
    R ≤ rp ∧ Z / 2 + 1 ≤ wp ∨ R ≤ rn ∧ Z / 2 + 1 ≤ wn := by
  rcases lt_or_ge rp R with h | h
  · exact Or.inr (hp h)
  rcases lt_or_ge rn R with k | k
  · exact Or.inl (hn k)
  rcases le_total wp wn with hl | hl
  · exact Or.inr ⟨k, by linarith only [hl, hw]⟩
  · exact Or.inl ⟨h, by linarith only [hl, hw]⟩

end Brocard.Draft.Frey
