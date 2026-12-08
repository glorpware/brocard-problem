import Mathlib.NumberTheory.Primorial
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic

/-!
Claim E1.14. The ratio of the factorial to the cube of its primorial
strictly increases over each step of length thirty, starting at index thirty.
-/

namespace Brocard

open Finset

private theorem prime_block_card {n : ℕ} (hn : 30 ≤ n) :
    ((Ico (n + 1) (n + 30 + 1)).filter Nat.Prime).card ≤ 8 := by
  let residues := (range 30).filter (fun r => r.Coprime 30)
  have hcard : residues.card = 8 := by decide
  rw [← hcard]
  apply card_le_card_of_injOn (fun p => p % 30)
  · intro p hp
    obtain ⟨hpI, hpPrime⟩ := mem_filter.mp hp
    have hgt := (mem_Ico.mp hpI).1
    have hcop : p.Coprime 30 :=
      hpPrime.coprime_iff_not_dvd.mpr (fun hd => by
        have := Nat.le_of_dvd (by decide : 0 < 30) hd
        omega)
    apply mem_filter.mpr
    refine ⟨mem_range.mpr (Nat.mod_lt _ (by decide)), ?_⟩
    change Nat.gcd (p % 30) 30 = 1
    rw [← Nat.gcd_rec, Nat.gcd_comm]
    exact hcop
  · intro p hp q hq heq
    have h1 := mem_Ico.mp (mem_filter.mp hp).1
    have h2 := mem_Ico.mp (mem_filter.mp hq).1
    change p % 30 = q % 30 at heq
    omega

/-- Cross-multiplied form, so no integer division or rounding is involved. -/
theorem factorial_primorial_block_growth {n : ℕ} (hn : 30 ≤ n) :
    n.factorial * primorial (n + 30) ^ 3 <
      (n + 30).factorial * primorial n ^ 3 := by
  let S := (Ico (n + 1) (n + 30 + 1)).filter Nat.Prime
  have hprod : S.prod id ≤ (n + 30) ^ 8 :=
    (prod_le_pow_card S id (n + 30)
      (fun p hp => by have := (mem_Ico.mp (mem_filter.mp hp).1).2; exact Nat.lt_succ_iff.mp this)).trans
      (Nat.pow_le_pow_right (by omega) (prime_block_card hn))
  have hbase : S.prod id ^ 3 < (n + 1).ascFactorial 30 := calc
    S.prod id ^ 3 ≤ ((n + 30) ^ 8) ^ 3 := Nat.pow_le_pow_left hprod 3
    _ = (n + 30) ^ 24 := by ring
    _ ≤ (2 * (n + 1)) ^ 24 := Nat.pow_le_pow_left (by omega) 24
    _ = (n + 1) ^ 24 * 16 ^ 6 := by rw [mul_pow, mul_comm]; norm_num
    _ < (n + 1) ^ 24 * (n + 1) ^ 6 :=
      Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left (by omega) (by decide)) (by positivity)
    _ = (n + 1) ^ 30 := by rw [← pow_add]
    _ ≤ (n + 1).ascFactorial 30 := Nat.pow_succ_le_ascFactorial _ _
  have hp : primorial (n + 30) = primorial n * S.prod id := primorial_add n 30
  rw [hp, ← Nat.factorial_mul_ascFactorial]
  calc
    _ = (n.factorial * primorial n ^ 3) * (S.prod id ^ 3) := by ring
    _ < (n.factorial * primorial n ^ 3) * (n + 1).ascFactorial 30 :=
      Nat.mul_lt_mul_of_pos_left hbase (Nat.mul_pos (Nat.factorial_pos _) (pow_pos (primorial_pos _) _))
    _ = _ := by ring

/-- Any strict lower bound on the first thirty ratios propagates along the tail. -/
theorem primorial_tail_of_window {B W : ℕ} (hB : 30 ≤ B)
    (hwin : ∀ j, B ≤ j → j < B + 30 → W * primorial j ^ 3 < j.factorial)
    (n : ℕ) (hn : B ≤ n) : W * primorial n ^ 3 < n.factorial := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hsmall : n < B + 30
    · exact hwin n hn hsmall
    · let k := n - 30
      have heq : k + 30 = n := by dsimp [k]; omega
      have hk : B ≤ k := by omega
      have hprev := ih k (by omega) hk
      have hstep := factorial_primorial_block_growth (hB.trans hk)
      rw [heq] at hstep
      apply Nat.lt_of_mul_lt_mul_right (a := primorial k ^ 3)
      calc
        W * primorial n ^ 3 * primorial k ^ 3 =
            (W * primorial k ^ 3) * primorial n ^ 3 := by ring
        _ < k.factorial * primorial n ^ 3 :=
          Nat.mul_lt_mul_of_pos_right hprev (pow_pos (primorial_pos n) _)
        _ < n.factorial * primorial k ^ 3 := hstep

end Brocard
