import Brocard.Modular.ComplementaryFactorialDefect
import Brocard.Modular.PrimeSquareSingularObstruction

/-!
Claim B3.4. At a prime q = n + 1 a square n!+1 forces the
Wilson congruence modulo q², including the case q = 2.
-/

namespace Brocard.PrimeJets

theorem wilson_divisor {p : ℕ} (hp : p.Prime) : p ∣ (p - 1).factorial + 1 := by
  letI : Fact p.Prime := ⟨hp⟩
  apply (ZMod.natCast_eq_zero_iff _ _).mp
  simp only [Nat.cast_add, Nat.cast_one, ZMod.wilsons_lemma, neg_add_cancel]

theorem wilson_necessity {n q : ℕ} (hq : q.Prime) (he : q = n + 1)
    (hs : IsSquare (n.factorial + 1)) :
    q ^ 2 ∣ (q - 1).factorial + 1 := by
  have hn : q - 1 = n := by omega
  rw [← hn] at hs
  by_contra hf
  exact prime_square_singular_obstruction hq (wilson_divisor hq) hf hs

end Brocard.PrimeJets
