import drafts.AmplifiedRank

/-!
Claim E3.117. The two logarithmic density losses cancel with
harmonic weights. With a two-unit margin in the sieve exponent,
the binary rank times log 2 is at least H/T.

Uncompiled draft. X,Y are the logarithms x log n, y log n and
T is t log n. Take g = 2l - 2w + log (a/c), and use u,v for
log (δ/d), log (η/d) respectively.
The prime supply bounds after inserting these parameters, the sieve
bound and the floor budget are explicit hypotheses.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Real

theorem endpoint_rank {P Q : Finset ℕ}
    (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime) (hd : Disjoint P Q)
    {X Y T H g u v E : ℝ} (hx : 0 < X) (hy : 0 < Y) (ht : 0 < T)
    (hh : 0 ≤ H) (htot : T / X + T / Y = 1) (hdens : u / X + v / Y = 0)
    (ha : 0 ≤ T - g - u) (hb : 0 ≤ T - g - v)
    (hax : T - g - u ≤ X) (hby : T - g - v ≤ Y)
    (hm : (⌊H / X⌋₊ : ℝ) * exp (X - (T - g - u)) ≤ P.card)
    (hn : (⌊H / Y⌋₊ : ℝ) * exp (Y - (T - g - v)) ≤ Q.card)
    (hfloor : X + Y ≤ H / T) (hcost : E ≤ (g - 2) * (H / T))
    (hs : SieveAt P Q ⌊H / X⌋₊ ⌊H / Y⌋₊ (exp (H + E))) :
    H / T ≤ (Module.finrank (ZMod 2) (rowSpace P Q) : ℝ) * log 2 := by
  have h := logarithmic_rank_unequal hp hq hd hx hy ha hb hh hax hby hm hn hs
  have he : g / X + g / Y = g / T := by
    calc
      _ = (g / T) * (T / X + T / Y) := by field_simp <;> ring
      _ = _ := by rw [htot, mul_one]
  have hsave : 1 - (T - g - u) / X - (T - g - v) / Y = g / T := by
    simp only [sub_div]
    linarith only [htot, hdens, he]
  rw [hsave, show g / T * H = g * (H / T) by ring] at h
  linarith only [h, hfloor, hcost]

end Brocard.Draft.CrossResidue
