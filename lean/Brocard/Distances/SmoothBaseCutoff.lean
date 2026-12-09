import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Brocard.Distances.IndexSpan
import Brocard.Distances.CoprimeDivisorBound
import Brocard.Generalized.FactorialIndexCap

/-!
Claim M4.6: let P ≥ 2, q a prime above P, every prime of b at most P, and n, t, p > 0 with
n! + p = b^i and (n+t)! + p = b^(i+d). Then n < 4·P·q.
-/

namespace Brocard.CommonBase

private theorem exponential_majorant {q a : ℕ} (hq : 3 ≤ q) (ha : 4 ≤ a) :
    (a+1)*q^2 ≤ q^a := by
  obtain ⟨l,hl⟩ := Nat.exists_eq_add_of_le ha
  subst a
  clear ha
  induction l with
  | zero =>
    simp only [Nat.add_zero]
    have hh : 5 ≤ q^2 := by nlinarith
    calc (4+1)*q^2 ≤ (q^2)*q^2 := Nat.mul_le_mul_right _ hh
         _ = q^4 := by ring
  | succ l ih =>
    rw [← Nat.add_assoc] at *
    have hstep : 4+l+1+1 ≤ (4+l+1)*q := by nlinarith
    calc (4+l+1+1)*q^2 ≤ ((4+l+1)*q)*q^2 := Nat.mul_le_mul_right _ hstep
         _ = ((4+l+1)*q^2)*q := by ring
         _ ≤ q^(4+l)*q := Nat.mul_le_mul_right _ ih
         _ = q^(4+l+1) := by rw [pow_succ]

/-- A quantitative bound uniform over all positive shifts and all bases with
prime support at most P, using any auxiliary prime above P. -/
theorem smooth_base_pair_cutoff {b i d n t p P q : ℕ} (hP : 2≤P) (hq : q.Prime)
    (hPq : P<q) (hs : ∀ r, r.Prime → r ∣ b → r≤P) (ht : 0<t) (hn : 0<n)
    (hp : 0<p) (h₁ : n.factorial+p=b^i) (h₂ : (n+t).factorial+p=b^(i+d)) :
    n<4*(P*q) := by
  obtain ⟨r,hr,hrb,htr⟩ := factorial_pair_span hp h₁ h₂
  have htP := htr.trans_le (hs r hr hrb)
  by_contra! hlarge
  let a := n/(P*q)
  have hPqpos : 0<P*q := Nat.mul_pos (by omega) hq.pos
  have ha : 4≤a := (Nat.le_div_iff_mul_le hPqpos).2 hlarge
  have hbelow : n<(a+1)*(P*q) :=
    (Nat.div_lt_iff_lt_mul hPqpos).1 (Nat.lt_succ_self _)
  have hN : n+P≤(a+1)*q^2 := by
    have h1 := Nat.mul_le_mul_left ((a+1)*q) (show P+1≤q by omega)
    have h2 : P ≤ (a+1)*q := by nlinarith
    nlinarith
  have hN' := hN.trans (exponential_majorant (by omega) ha)
  have hfac : q^(a*P) ∣ n.factorial := by
    apply Brocard.PowerShift.prime_power_in_factorial hq
    calc q*(a*P) = (n/(P*q))*(P*q) := by dsimp [a]; ring
         _ ≤ n := Nat.div_mul_le_self _ _
  have hcop : q.Coprime b := hq.coprime_iff_not_dvd.2 (fun hh => (hs q hq hh).not_gt hPq)
  let R := (n+1).ascFactorial t
  have hR : 1<R := by
    obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero ht.ne'
    dsimp [R]
    rw [Nat.ascFactorial_succ]
    have hprod := Nat.ascFactorial_pos n k
    nlinarith
  rw [← Nat.factorial_mul_ascFactorial] at h₂
  have hlower := coprime_divisor_lt hR hp (Nat.factorial_pos n) hfac (hcop.pow_left _) h₁ h₂
  have hupper : R≤q^(a*P) := calc
    R ≤ (n+t)^t := Nat.ascFactorial_le_pow_add _ _
    _ ≤ (n+P)^t := Nat.pow_le_pow_left (by omega) _
    _ ≤ (n+P)^P := Nat.pow_le_pow_right (by omega) htP.le
    _ ≤ (q^a)^P := Nat.pow_le_pow_left hN' _
    _ = q^(a*P) := (pow_mul _ _ _).symm
  omega

end Brocard.CommonBase
