import Brocard.Modular.FirstRowSquareClass
import Mathlib.Data.Nat.Digits.Lemmas
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.NumberTheory.LegendreSymbol.Basic
import Mathlib.NumberTheory.Wilson

/-!
Claim N4.26. The digit test, including the factor of four in the
affine system. We prove the valuation and the unit recursions together.
-/

namespace Brocard.Upper

open Descent

variable {p n k r a : ℕ}

lemma strip_of_not_dvd (h : ¬p ∣ a) : ordCompl[p] a = a := by
  simp [Nat.factorization_eq_zero_of_not_dvd h]

lemma strip_prime (hp : p.Prime) : ordCompl[p] p = 1 := by
  rw [hp.factorization_self,pow_one,Nat.div_self hp.pos]

private theorem tail (k : ℕ) (hr : r < p) :
    (p*k+r).factorial.factorization p = (p*k).factorial.factorization p ∧
    ((ordCompl[p] (p*k+r).factorial : ℕ) : ZMod p) =
      (ordCompl[p] (p*k).factorial : ℕ) * (r.factorial : ZMod p) := by
  induction r with
  | zero => simp
  | succ r ih =>
    obtain ⟨hv,hu⟩ := ih (by omega)
    have hd : ¬p ∣ p*k+r+1 := by
      rw [add_assoc,Nat.dvd_add_right (dvd_mul_right _ _)]
      exact Nat.not_dvd_of_pos_of_lt (Nat.succ_pos _) hr
    rw [← add_assoc,Nat.factorial_succ,Nat.factorial_succ r]
    constructor
    · rw [Nat.factorization_mul (by omega) (Nat.factorial_ne_zero _), Finsupp.add_apply,
        Nat.factorization_eq_zero_of_not_dvd hd, zero_add,hv]
    · rw [Nat.ordCompl_mul,strip_of_not_dvd hd,Nat.cast_mul,hu]
      push_cast
      rw [ZMod.natCast_self]
      ring

variable [Fact p.Prime]

private theorem full (k : ℕ) :
    (p*k).factorial.factorization p = k + k.factorial.factorization p ∧
    ((ordCompl[p] (p*k).factorial : ℕ) : ZMod p) =
      (-1 : ZMod p)^k * (ordCompl[p] k.factorial : ℕ) := by
  have hp : p.Prime := Fact.out
  induction k with
  | zero => simp
  | succ k ih =>
    have hl := hp.two_le
    obtain ⟨hv,hu⟩ := tail k (p := p) (show p-1 < p by omega)
    have hh : p * (k+1) = p*k+(p-1)+1 := by rw [mul_add,mul_one]; omega
    rw [hh,Nat.factorial_succ,Nat.factorial_succ k,← hh]
    constructor
    · rw [Nat.factorization_mul (mul_ne_zero hp.ne_zero (by omega)) (Nat.factorial_ne_zero _),
        Nat.factorization_mul hp.ne_zero (Nat.succ_ne_zero _),
        Nat.factorization_mul (Nat.succ_ne_zero _) (Nat.factorial_ne_zero _)]
      simp only [Finsupp.add_apply,hp.factorization_self,hv,ih.1]
      omega
    · rw [Nat.ordCompl_mul,Nat.ordCompl_mul,strip_prime hp,one_mul,
        Nat.ordCompl_mul,Nat.cast_mul,hu,ih.2,ZMod.wilsons_lemma,Nat.cast_mul,pow_succ]
      ring

theorem split_factorial (n : ℕ) :
    n.factorial.factorization p = n / p + (n / p).factorial.factorization p ∧
    ((ordCompl[p] n.factorial : ℕ) : ZMod p) = (-1 : ZMod p)^(n/p) *
      (ordCompl[p] (n/p).factorial : ℕ) * (n%p).factorial := by
  have hp : p.Prime := Fact.out
  obtain ⟨hv,hu⟩ := tail (n / p) (Nat.mod_lt n hp.pos)
  rw [add_comm, Nat.mod_add_div] at hv hu
  obtain ⟨hv',hu'⟩ := full (p := p) (n/p)
  exact ⟨hv.trans hv',by rw [hu,hu']⟩

/-- Product of factorials of all base-p digits, including the empty case. -/
def digitProd (p n : ℕ) := ((p.digits n).map Nat.factorial).prod

theorem unit_digits (n : ℕ) :
    ((ordCompl[p] n.factorial : ℕ) : ZMod p) =
    (-1 : ZMod p)^(n.factorial.factorization p) * digitProd p n := by
  have hp : p.Prime := Fact.out
  induction n using Nat.strong_induction_on with
  | h n ih =>
    rcases eq_or_ne n 0 with rfl|hn
    · simp [digitProd]
    have hd : digitProd p n = (n%p).factorial * digitProd p (n/p) := by
      simp [digitProd, Nat.digits_eq_cons_digits_div hp.one_lt hn]
    obtain ⟨hv,hu⟩ := split_factorial (p := p) n
    rw [hu,ih _ (Nat.div_lt_self (Nat.pos_of_ne_zero hn) hp.one_lt),hv,pow_add,hd,Nat.cast_mul]
    ring

lemma unforced_iff (F p : ℕ) :
    ¬firstRow F p ↔ Even (F.factorization p) ∧
      IsSquare (-(↑(ordCompl[p] F) : ZMod p)) := by
  simp [firstRow,not_or]

theorem unforced_digits (n : ℕ) :
    ¬firstRow n.factorial p ↔ Even (n.factorial.factorization p) ∧
      legendreSym p (-(digitProd p n : ℤ)) = 1 := by
  have hp : p.Prime := Fact.out
  rw [unforced_iff]
  apply and_congr_right
  intro he
  have hu := unit_digits (p := p) n
  rw [he.neg_one_pow,one_mul] at hu
  have hn : (↑(ordCompl[p] n.factorial) : ZMod p) ≠ 0 :=
    mt (ZMod.natCast_eq_zero_iff _ _).mp (Nat.not_dvd_ordCompl hp (Nat.factorial_ne_zero _))
  rw [legendreSym.eq_one_iff p (by push_cast; rw [← hu]; exact neg_ne_zero.mpr hn),hu]
  push_cast
  rfl

theorem quarter_row (hn : 4 ≤ n) :
    firstRow (n.factorial / 4) p ↔ firstRow n.factorial p := by
  have hp : p.Prime := Fact.out
  have hd := (show 4 ∣ Nat.factorial 4 by decide).trans (Nat.factorial_dvd_factorial hn)
  have he : n.factorial / 4 * 2^2 = n.factorial := Nat.div_mul_cancel hd
  have h : n.factorial / 4 ≠ 0 := by
    intro hz
    rw [hz,zero_mul] at he
    exact Nat.factorial_ne_zero n he.symm
  simpa only [he] using (firstRow_mul_sq_iff (s := 2) hp h (by decide)).symm

/-- The even-exponent free columns use the cofactor of H = n!/4.
The two-digit test also gives the exact valuation k = n/p. -/
theorem free_column_digits (hn : 4 ≤ n) :
    (¬firstRow (n.factorial / 4) p ↔ Even (n.factorial.factorization p) ∧
      legendreSym p (-(digitProd p n : ℤ)) = 1) ∧
    (n < p^2 → n.factorial.factorization p = n / p ∧
      (¬firstRow (n.factorial / 4) p ↔ Even (n/p) ∧
        legendreSym p (-((n/p).factorial * (n%p).factorial : ℕ) : ℤ) = 1)) := by
  have hp : p.Prime := Fact.out
  rw [quarter_row hn,unforced_digits]
  refine ⟨Iff.rfl, fun h => ?_⟩
  have hk := (Nat.div_lt_iff_lt_mul hp.pos).mpr (show n < p * p by rwa [← sq])
  have he := (split_factorial (p := p) n).1
  rw [Nat.factorization_eq_zero_of_not_dvd (mt hp.dvd_factorial.mp (not_le.mpr hk)),
    add_zero] at he
  have hd : digitProd p n = (n/p).factorial * (n%p).factorial := by
    unfold digitProd
    rw [Nat.digits_of_two_le_of_pos hp.two_le (show 0 < n by omega)]
    rcases eq_or_ne (n/p) 0 with hz|hz
    · simp [hz]
    · simp [Nat.digits_of_lt p _ hz hk, mul_comm]
  exact ⟨he, by rw [he,hd]⟩

end Brocard.Upper
