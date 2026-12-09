import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.NormNum.Prime
import Brocard.Arithmetic.DyadicDigits

/-!
Claim A11.2: each of the 32 parity patterns of v_p at 160000!, 80000!, …, 10000! occurs at
some prime p in (2500, 5000].
-/

namespace Brocard.Dyadic

private def cellWitness : ℕ → ℕ
  | 0 => 4999
  | 1 => 4831
  | 2 => 4703
  | 3 => 4567
  | 4 => 4441
  | 5 => 4297
  | 6 => 4201
  | 7 => 4099
  | 8 => 3989
  | 9 => 3889
  | 10 => 3803
  | 11 => 3719
  | 12 => 3631
  | 13 => 3547
  | 14 => 3469
  | 15 => 3391
  | 16 => 3331
  | 17 => 3259
  | 18 => 3191
  | 19 => 3137
  | 20 => 3067
  | 21 => 3011
  | 22 => 2957
  | 23 => 2909
  | 24 => 2857
  | 25 => 2803
  | 26 => 2753
  | 27 => 2711
  | 28 => 2663
  | 29 => 2621
  | 30 => 2579
  | 31 => 2539
  | _ => 0

private theorem certify_cells (r : Fin 32) :
    let p := cellWitness r.val
    p.Prime ∧ 2500 < p ∧ p ≤ 5000 ∧ 160000 < p^2 ∧
      (32+r.val)*p ≤ 160000 ∧ 160000 < (32+r.val+1)*p := by
  fin_cases r <;> norm_num [cellWitness]

/-- Every one of 32 bit patterns occurs among primes below the smallest
factorial index, for the five factorials 10,000!,...,160,000!. -/
theorem all_32_profiles (r : Fin 32) :
    ∃ p : ℕ, p.Prime ∧ 2500 < p ∧ p ≤ 5000 ∧ ∀ i : Fin 5,
      ((160000 / 2^i.val).factorial.factorization p)%2 = (r.val / 2^i.val)%2 := by
  obtain ⟨hp,hlo,hhi,h2,hl,hh⟩ := certify_cells r
  refine ⟨cellWitness r.val,hp,hlo,hhi,?_⟩
  intro i
  rw [digits_in_cell hp h2 hl hh]
  have hr : r.val < 32 := r.isLt
  fin_cases i <;> simp <;> omega

end Brocard.Dyadic
