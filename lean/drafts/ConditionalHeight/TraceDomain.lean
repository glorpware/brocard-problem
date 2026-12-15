-- --- Imports --- --

import drafts.ConditionalHeight.JetOrders

/-!
Claim E8.15. For every eligible trace the exponents of A(k) pass the local
tests of H, at both roots and for every jet.

This is the constructive direction of the arithmetic
criterion. No normalized jet, spectral estimate or factorial is needed.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

variable {k p : ℕ}

-- --- Prime exponents of the two neighbors --- --

----------------------------------------------------------------
/-- Maximum ordinary contact, measured in twice the valuation of z minus a sign. -/
def high (k p : ℕ) : ℕ := max ((k - 2).factorization p) ((k + 2).factorization p)

----------------------------------------------------------------
/-- At an odd prime the two neighbors cannot both vanish modulo p. -/
theorem odd_side (hk : 2 < k) (hp : p.Prime) (hne : p ≠ 2) :
    (k - 2).factorization p = 0 ∨ (k + 2).factorization p = 0 := by
  by_contra! h
  have ha := Nat.dvd_of_factorization_pos (show (k - 2).factorization p ≠ 0 by omega)
  have hb := Nat.dvd_of_factorization_pos (show (k + 2).factorization p ≠ 0 by omega)
  have hd : p ∣ 2 ^ 2 := by
    rw [show (2 : ℕ) ^ 2 = (k + 2) - (k - 2) by omega]
    exact Nat.dvd_sub hb ha
  exact hne ((Nat.dvd_prime Nat.prime_two).mp (hp.dvd_of_dvd_pow hd) |>.resolve_left hp.ne_one)

----------------------------------------------------------------
/-- Away from two, the larger exponent is the entire discriminant exponent. -/
theorem odd_high (hk : 2 < k) (hp : p.Prime) (hne : p ≠ 2) :
    (disc k).factorization p = high k p := by
  rw [disc_order hk, high]
  have := odd_side hk hp hne
  omega

----------------------------------------------------------------
/-- At odd traces neither neighbor is even. -/
theorem odd_trace (hk : 2 < k) (ho : ¬2 ∣ k) :
    (disc k).factorization 2 = 0 := by
  rw [disc_order hk, Nat.factorization_eq_zero_of_not_dvd (by omega : ¬2 ∣ k - 2),
    Nat.factorization_eq_zero_of_not_dvd (by omega : ¬2 ∣ k + 2), zero_add]

----------------------------------------------------------------
/-- Divisibility by two but not four determines exponent one. -/
private theorem v_one {a : ℕ} (ha : a ≠ 0) (h : 2 ∣ a) (h' : ¬4 ∣ a) :
    a.factorization 2 = 1 := by
  have hl := Nat.prime_two.factorization_pos_of_dvd ha h
  have hu : ¬2 ≤ a.factorization 2 :=
    mt (Nat.prime_two.pow_dvd_iff_le_factorization ha).mpr h'
  omega

----------------------------------------------------------------
/-- Both exponents are one when four divides the trace. -/
theorem multiple_four (hk : 2 < k) (hd : 4 ∣ k) :
    (k - 2).factorization 2 = 1 ∧ (k + 2).factorization 2 = 1 := by
  constructor <;> apply v_one <;> omega

----------------------------------------------------------------
/-- At any other even trace one exponent is two and the other at least three. -/
theorem even_sides (hk : 2 < k) (he : 2 ∣ k) (hd : ¬4 ∣ k) :
    ((k - 2).factorization 2 = 2 ∧ 3 ≤ (k + 2).factorization 2) ∨
    ((k + 2).factorization 2 = 2 ∧ 3 ≤ (k - 2).factorization 2) := by
  have ha := Nat.prime_two.pow_dvd_iff_le_factorization (k := 2) (by omega : k - 2 ≠ 0)
  have hb := Nat.prime_two.pow_dvd_iff_le_factorization (k := 2) (by omega : k + 2 ≠ 0)
  have hc := Nat.prime_two.pow_dvd_iff_le_factorization (k := 3) (by omega : k - 2 ≠ 0)
  have hf := Nat.prime_two.pow_dvd_iff_le_factorization (k := 3) (by omega : k + 2 ≠ 0)
  rw [show (2 : ℕ) ^ 2 = 4 by decide] at ha hb
  rw [show (2 : ℕ) ^ 3 = 8 by decide] at hc hf
  omega

----------------------------------------------------------------
/-- The second exponent adds exactly two to the discriminant exponent. -/
theorem even_high (hk : 2 < k) (he : 2 ∣ k) (hd : ¬4 ∣ k) :
    3 ≤ high k 2 ∧ (disc k).factorization 2 = high k 2 + 2 := by
  have := even_sides hk he hd
  rw [disc_order hk, high]
  omega

-- --- The integer used in (T) --- --

----------------------------------------------------------------
/-- Divide the discriminant by one, four or sixteen. -/
def discard (k : ℕ) : ℕ := if 2 ∣ k then if 2 ∣ high k 2 then 2 else 4 else 0

----------------------------------------------------------------
/-- The positive integer whose exponents are the candidates in the table. -/
def A (k : ℕ) : ℕ := disc k / 2 ^ discard k

----------------------------------------------------------------
/-- The indicated division is exact on the stated domain. -/
theorem discarded_dvd (hk : 2 < k) (hd : ¬4 ∣ k) : 2 ^ discard k ∣ disc k := by
  apply (Nat.prime_two.pow_dvd_iff_le_factorization (disc_pos hk).ne').mpr
  by_cases he : 2 ∣ k
  · have := even_high hk he hd
    rw [discard, ite_eq_left he]
    split <;> omega
  · rw [discard, ite_eq_right he]
    exact Nat.zero_le _

----------------------------------------------------------------
/-- Recover the discriminant by multiplication. -/
theorem disc_eq (hk : 2 < k) (hd : ¬4 ∣ k) : disc k = 2 ^ discard k * A k :=
  (Nat.mul_div_cancel' (discarded_dvd hk hd)).symm

----------------------------------------------------------------
/-- The canonical exponent assignment is encoded by a positive integer. -/
theorem A_pos (hk : 2 < k) (hd : ¬4 ∣ k) : 0 < A k :=
  Nat.div_pos (Nat.le_of_dvd (disc_pos hk) (discarded_dvd hk hd)) (by positivity)

----------------------------------------------------------------
/-- The odd exponents are unchanged by the division. -/
theorem A_odd (hk : 2 < k) (hd : ¬4 ∣ k) (hp : p ≠ 2) :
    (A k).factorization p = (disc k).factorization p := by
  have h := congrArg (fun a : ℕ => a.factorization p) (disc_eq hk hd)
  -- Fix: 4.36 already reduces the lambda in both congrArg applications.
  rw [Nat.factorization_mul (by positivity) (A_pos hk hd).ne', Finsupp.add_apply,
    Nat.prime_two.factorization_pow, Finsupp.single_eq_of_ne hp, zero_add] at h
  exact h.symm

----------------------------------------------------------------
/-- At two the discarded exponent and the retained exponent add. -/
theorem A_two (hk : 2 < k) (hd : ¬4 ∣ k) :
    (disc k).factorization 2 = discard k + (A k).factorization 2 := by
  have h := congrArg (fun a : ℕ => a.factorization 2) (disc_eq hk hd)
  rwa [Nat.factorization_mul (by positivity) (A_pos hk hd).ne', Finsupp.add_apply,
    Nat.factorization_pow_self Nat.prime_two] at h

----------------------------------------------------------------
/-- The two-adic exponent for even traces in the domain, split by parity. -/
theorem even_top (hk : 2 < k) (he : 2 ∣ k) (hd : ¬4 ∣ k) :
    (2 ∣ high k 2 ∧ (A k).factorization 2 = high k 2) ∨
    (¬2 ∣ high k 2 ∧ (A k).factorization 2 + 2 = high k 2) := by
  have h := A_two hk hd
  have h' := even_high hk he hd
  rw [discard, ite_eq_left he] at h
  split at h <;> omega

-- --- A sign chosen before any jet --- --

variable [hp : Fact p.Prime]

----------------------------------------------------------------
/-- The maximizing sign can be fixed even before choosing the root. -/
theorem preferred (hk : 2 < k) (q : ℕ) [Fact q.Prime] :
    ∃ (c : ℕ) (ε : PadicAlgCl q), (ε = 1 ∨ ε = -1) ∧
      (c : PadicAlgCl q) = (k : PadicAlgCl q) - 2 * ε ∧ c ≠ 0 ∧
      c.factorization q = high k q := by
  rcases le_total ((k - 2).factorization q) ((k + 2).factorization q) with h | h
  · refine ⟨k + 2, -1, Or.inr rfl, ?_, by omega, (max_eq_right h).symm⟩
    push_cast
    ring
  · refine ⟨k - 2, 1, Or.inl rfl, ?_, by omega, (max_eq_left h).symm⟩
    rw [Nat.cast_sub hk.le, Nat.cast_ofNat, mul_one]

----------------------------------------------------------------
/-- A numerical sufficient condition using the larger of the two contact orders. -/
private theorem test_high (hk : 2 < k) {e : ℕ} (he : e ≠ 0) (hm : e ≤ high k p)
    (hj : (e : ℝ) / 2 - 1 ≤ (high k p : ℝ) - loss p (high k p) - radius k p) :
    LocalTest p k e := by
  obtain ⟨c, ε, hε, hc, hc₀, hv⟩ := preferred hk p
  intro z hz
  rw [ite_eq_right he]
  have hs : ‖z - ε‖ ≤ scale p ((e : ℝ) / 2) := by
    rw [contact hz hε hc hc₀, hv]
    exact (scale_strict p).antitone (by gcongr)
  refine ⟨ε, hε, hs.trans (scale_le_one p (by positivity)), hs, fun j => ?_⟩
  exact (root_order j hk hz hε hc hc₀ hv).1.trans ((scale_strict p).antitone hj)

----------------------------------------------------------------
/-- An unramified root passes the test at zero. -/
private theorem test_zero (hk : 2 < k) (hv : (disc k).factorization p = 0) :
    LocalTest p k 0 := by
  intro z hz
  rw [ite_eq_left rfl]
  apply inactive hz
  simp [derivative_norm hk hz, radius, hv]

----------------------------------------------------------------
/-- The table passes the tests at two. The even exponent uses the improved loss. -/
private theorem test_two (hk : 2 < k) (hd : ¬4 ∣ k) : LocalTest 2 k ((A k).factorization 2) := by
  by_cases he : 2 ∣ k
  · obtain ⟨hl, hv⟩ := even_high hk he hd
    rcases even_top hk he hd with ⟨hp, ha⟩ | ⟨hp, ha⟩
    · rw [ha]
      apply test_high hk (by omega) le_rfl
      rw [loss, ite_eq_left hp, radius, hv]
      push_cast
      linarith
    · apply test_high hk (by omega) (by omega)
      rw [loss, ite_eq_right hp, radius, hv, ← ha]
      push_cast
      linarith
  · have hv := odd_trace hk he
    have h₀ := A_two hk hd
    rw [show (A k).factorization 2 = 0 by omega]
    exact test_zero hk hv

----------------------------------------------------------------
/-- Construct all local witnesses for A(k), without the existence of a normalized jet. -/
theorem canonical_tests (hk : 2 < k) (hd : ¬4 ∣ k) : Tests k (A k) := by
  intro q hq
  by_cases hp : q = 2
  · subst q
    exact test_two hk hd
  rw [A_odd hk hd hp]
  by_cases hv : (disc k).factorization q = 0
  · rw [hv]
    exact test_zero hk hv
  have hm := odd_high hk hq.out hp
  apply test_high hk hv hm.le
  rw [radius, hm, loss]
  split <;> linarith

end Brocard.Draft.ConditionalHeight.Traces
