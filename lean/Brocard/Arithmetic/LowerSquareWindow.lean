import Mathlib
import Brocard.Arithmetic.UpperPrimeFromOddPart
import Brocard.Arithmetic.LowerOddPart
import Brocard.Arithmetic.WilsonEdges
import Brocard.Arithmetic.SpareTwoPower
import Brocard.Arithmetic.InertCompanion

/-!
Claim A10.15: for n ≥ 32, if m = w² + s with 2 ≤ s < n, then s = p + 1 for a prime p > n/2,
p ≡ 5 or 7 (mod 8), with p | w, (n − p)! ≡ −2 (mod p) and further conditions.
-/

namespace Brocard.LowerGap

/-- The exceptional ramified prime, its two Wilson bounds, its square-root divisor,
and all inert-prime parities follow from the Brown equation and the offset range. -/
theorem lower_square_window {n m w s : ℕ} (hn : 32≤n) (hB : Brocard.IsSolution n m)
    (hroot : m=w^2+s) (hs : 2≤s) (hu : s<n) :
    ∃ p j k : ℕ, p.Prime ∧ s=p+1 ∧ n<2*p ∧ (p%8=5 ∨ p%8=7) ∧ p∣w ∧
      n=p+k ∧ j+k+1=p ∧ (k.factorial : ZMod p) = -2 ∧
      p≤2*j.factorial+1 ∧ p≤k.factorial+2 ∧
      ∀ q : ℕ, q.Prime → (q%8=3 ∨ q%8=5) → Even (padicValNat q (p+2)) := by
  have prec {a : ℕ} (ha : 0<a) (h : a≤n) : 2^(a.factorization 2+4)∣n.factorial := by
    rw [Nat.factorization_def a Nat.prime_two]
    exact Brocard.WilsonEdges.factorial_two_precision hn ha h
  have hsign := Brocard.ElementaryGap.brown_lower_oddpart hB hroot hs
    (prec (by omega) (by omega)) (prec (by omega) (by omega))
  obtain ⟨hp,half,classes,hw⟩ := Brocard.RootShift.upper_prime_from_odd_part
    (l:=s-1) (by omega) (by omega) hB (by omega : m=w^2+(s-1+1)) hsign
  let p := s-1
  have he : s=p+1 := by dsimp [p]; omega
  change Nat.Prime p at hp
  change n<2*p at half
  change p%8=5 ∨ p%8=7 at classes
  change p∣w at hw
  letI : Fact p.Prime := ⟨hp⟩
  let k := n-p
  let j := p-1-k
  have hk : n=p+k := by dsimp [k]; omega
  have hj : j+k+1=p := by dsimp [j]; omega
  have hm : m=w^2+(p+1) := he ▸ hroot
  have htail := Brocard.WilsonEdges.brown_wilson hB hw hm hk
  obtain ⟨hleft,hright⟩ := Brocard.WilsonEdges.edge_bounds hj htail
  refine ⟨p,j,k,hp,he,half,classes,hw,hk,hj,htail,hleft,hright,?_⟩
  intro q hq hres
  letI : Fact q.Prime := ⟨hq⟩
  by_cases hd : q ∣ p+2
  · apply Brocard.RootShift.inert_neighbor_parity hB hm hp.pos (by omega) (by omega) hd (by omega)
    rw [ZMod.exists_sq_eq_two_iff (by omega : q≠2)]
    omega
  · rw [padicValNat.eq_zero_of_not_dvd hd]
    exact ⟨0, rfl⟩

end Brocard.LowerGap
