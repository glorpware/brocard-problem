import Mathlib

/-!
Claim A9.6: 10! = s²(x² − 1) with s ≥ 1 and x ≥ 2 holds exactly for (s, x) = (15, 127) or
(240, 8).
-/

namespace Brocard.Stability

private def proposedTenRoot : ℕ → ℕ
  | 1 => 1904
  | 2 => 952
  | 3 => 634
  | 4 => 476
  | 5 => 380
  | 6 => 317
  | 8 => 238
  | 9 => 211
  | 10 => 190
  | 12 => 158
  | 15 => 127
  | 16 => 119
  | 18 => 105
  | 20 => 95
  | 24 => 79
  | 30 => 63
  | 36 => 52
  | 40 => 47
  | 45 => 42
  | 48 => 39
  | 60 => 31
  | 72 => 26
  | 80 => 23
  | 90 => 21
  | 120 => 15
  | 144 => 13
  | 180 => 10
  | 240 => 8
  | 360 => 5
  | 720 => 2
  | _ => 0

private def tenCheck (s : ℕ) : Bool :=
  let v := 3628800 / s^2 + 1
  let q := proposedTenRoot s
  decide (¬ s^2 ∣ 3628800 ∨ (q^2 < v ∧ v < (q+1)^2) ∨ s = 15 ∨ s = 240)

private def tenSweep : ℕ → Bool
  | 0 => true
  | n+1 => tenCheck (n+1) && tenSweep n

private theorem tenSweep_sound {s N : ℕ} (hs : 0 < s) (h : s ≤ N) (ok : tenSweep N = true) :
    tenCheck s = true := by
  induction N with
  | zero => omega
  | succ N ih =>
    simp only [tenSweep, Bool.and_eq_true] at ok
    rcases Nat.eq_or_lt_of_le h with he | hl
    · simpa [he] using ok.1
    · exact ih (by omega) ok.2

set_option maxRecDepth 10000 in
set_option maxHeartbeats 10000000 in
private theorem tenCertificate : tenSweep 1100 = true := by decide +kernel

/-- Complete normalized-square classification at n=10, for unrestricted natural s,x>=1,2. -/
theorem normalized_ten {s x : ℕ} (hs : 0 < s) (hx : 2 ≤ x) :
    (10 : ℕ).factorial = s^2*(x^2-1) ↔ (s = 15 ∧ x = 127) ∨ (s = 240 ∧ x = 8) := by
  change 3628800 = s^2*(x^2-1) ↔ _
  constructor
  · intro he
    have hx2 : 4 ≤ x^2 := by nlinarith
    have hbound : s < 1101 := by
      by_contra! hb
      have hs2 : 1101^2 ≤ s^2 := Nat.pow_le_pow_left hb 2
      have hprod := Nat.mul_le_mul hs2 (show 3 ≤ x^2-1 by omega)
      omega
    have hdiv : s^2 ∣ 3628800 := ⟨x^2-1,he⟩
    have hval : 3628800 / s^2 + 1 = x^2 := by
      rw [he, Nat.mul_div_cancel_left _ (pow_pos hs _)]
      omega
    have checked := tenSweep_sound hs (show s ≤ 1100 by omega) tenCertificate
    simp only [tenCheck,decide_eq_true_eq,hdiv,not_true_eq_false,false_or,hval] at checked
    rcases checked with ⟨hl,hu⟩ | rfl | rfl
    · have hv := Nat.eq_sqrt'.mpr ⟨hl.le,hu⟩
      rw [Nat.sqrt_eq'] at hv
      rw [hv] at hl
      exact (Nat.lt_irrefl _ hl).elim
    · left
      have hh : 127^2 = x^2 := by simpa only [show 3628800 / 15^2 + 1 = 127^2 by decide] using hval
      exact ⟨rfl, by simpa only [Nat.sqrt_eq'] using (congrArg Nat.sqrt hh).symm⟩
    · right
      have hh : 8^2 = x^2 := by simpa only [show 3628800 / 240^2 + 1 = 8^2 by decide] using hval
      exact ⟨rfl, by simpa only [Nat.sqrt_eq'] using (congrArg Nat.sqrt hh).symm⟩
  · rintro (⟨rfl,rfl⟩ | ⟨rfl,rfl⟩) <;> decide

end Brocard.Stability
