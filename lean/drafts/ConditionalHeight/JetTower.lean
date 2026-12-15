-- --- Imports --- --

import drafts.ConditionalHeight.JetOrders

/-!
Claim E8.19. A compatible sequence of finite-extension estimates
supplies a jet with value one at the prime.

Partial formalization of docs/research/height-jets.md. The input states the
finite-level rules and (18) for neighboring levels. The construction of these
data from local fields is still a written proof. Normalized.lean provides a
separate route using the upstream library.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

variable {p : ℕ} [hp : Fact p.Prime]

-- --- Finite-level input --- --

----------------------------------------------------------------
/-- Level is the first finite extension containing an element. The raw operators
are extended arbitrarily outside their integral domains. Linearization compares
both levels using the same uniformizer and the same polynomial derivative. -/
structure JetTower (p : ℕ) [Fact p.Prime] where
  level : PadicAlgCl p → ℕ
  first : level p = 0
  raw : ℕ → PadicAlgCl p → ℂ_[p]
  at_prime : ∀ i, raw i p = 1
  add : ∀ i x y, ‖x‖ ≤ 1 → ‖y‖ ≤ 1 → level x ≤ i → level y ≤ i →
    ‖raw i (x + y) - raw i x - raw i y‖ ≤ 1
  mul : ∀ i x y, ‖x‖ ≤ 1 → ‖y‖ ≤ 1 → level x ≤ i → level y ≤ i →
    ‖raw i (x * y) - (x : ℂ_[p]) * raw i y - (y : ℂ_[p]) * raw i x‖ ≤ ‖x‖ * ‖y‖
  uniformizer : ℕ → PadicAlgCl p
  slope : ℕ → PadicAlgCl p → ℂ_[p]
  linearize : ∀ n i, (i = n ∨ i = n + 1) → ∀ x, ‖x‖ ≤ 1 → level x ≤ n →
    ‖raw i x - slope n x * raw i (uniformizer n)‖ ≤ ‖x‖

namespace JetTower

variable (T : JetTower p)

-- --- Scaling at the uniformizer --- --

----------------------------------------------------------------
/-- Modulo p, the leading term differs from one by a strictly smaller error. -/
private theorem leading (n i : ℕ) (hi : i = n ∨ i = n + 1) :
    ‖T.slope n p * T.raw i (T.uniformizer n)‖ = 1 := by
  have hlt : ‖(p : PadicAlgCl p)‖ < 1 := by
    rw [norm_nat hp.out.ne_zero, hp.out.factorization_self, Nat.cast_one]
    exact (scale_strict p zero_lt_one).trans_eq (scale_zero p)
  have h := T.linearize n i hi p hlt.le (by rw [T.first]; omega)
  rw [T.at_prime, norm_sub_rev] at h
  have hu : ‖(1 : ℂ_[p])‖ = 1 := norm_one
  have h' := close_norm (h.trans_lt (hlt.trans_eq hu.symm))
  rwa [norm_one] at h'

----------------------------------------------------------------
/-- The multiplier matching the next operator to the present one. -/
private def ratio (n : ℕ) : ℂ_[p] :=
  T.raw n (T.uniformizer n) / T.raw (n + 1) (T.uniformizer n)

----------------------------------------------------------------
/-- No norm is lost in a change of level, even at wild ramification. -/
private theorem ratio_norm (n : ℕ) : ‖T.ratio n‖ = 1 := by
  have ha := T.leading n n (Or.inl rfl)
  have hb := T.leading n (n + 1) (Or.inr rfl)
  rw [norm_mul] at ha hb
  have he := mul_left_cancel₀ (left_ne_zero_of_mul (ha.trans_ne one_ne_zero)) (ha.trans hb.symm)
  rw [ratio, norm_div, he, div_self (right_ne_zero_of_mul (hb.trans_ne one_ne_zero))]

----------------------------------------------------------------
/-- The two uniformizer values now match exactly. -/
private theorem ratio_mul (n : ℕ) :
    T.ratio n * T.raw (n + 1) (T.uniformizer n) = T.raw n (T.uniformizer n) := by
  have hn : T.raw (n + 1) (T.uniformizer n) ≠ 0 := by
    intro h
    have he := T.leading n (n + 1) (Or.inr rfl)
    simp [h] at he
  exact div_mul_cancel₀ _ hn

----------------------------------------------------------------
/-- Multipliers accumulated from the base level, where p has value one. -/
private def unitAt (n : ℕ) : ℂ_[p] := ∏ i ∈ Finset.range n, T.ratio i

----------------------------------------------------------------
/-- The accumulated multiplier is always a unit. -/
private theorem unit_norm (n : ℕ) : ‖T.unitAt n‖ = 1 := by
  rw [unitAt, norm_prod]
  simp [T.ratio_norm]

----------------------------------------------------------------
/-- The scaled operator on the nth field. -/
private def op (n : ℕ) (x : PadicAlgCl p) : ℂ_[p] := T.unitAt n * T.raw n x

----------------------------------------------------------------
/-- Multiplication by the chosen scalar preserves all error bounds. -/
private theorem scale_error (n : ℕ) {x : ℂ_[p]} {r : ℝ} (h : ‖x‖ ≤ r) :
    ‖T.unitAt n * x‖ ≤ r := by
  rwa [norm_mul, T.unit_norm, one_mul]

-- --- Agreement modulo the argument --- --

----------------------------------------------------------------
/-- The scaled operators on adjacent levels agree to the precision of x. -/
private theorem adjacent (n : ℕ) (x : PadicAlgCl p) (hx : ‖x‖ ≤ 1) (hn : T.level x ≤ n) :
    ‖T.op n x - T.op (n + 1) x‖ ≤ ‖x‖ := by
  have ha := T.scale_error n (T.linearize n n (Or.inl rfl) x hx hn)
  have hb := T.scale_error (n + 1) (T.linearize n (n + 1) (Or.inr rfl) x hx hn)
  have h := sub_le ha hb
  have he : T.unitAt (n + 1) = T.unitAt n * T.ratio n := Finset.prod_range_succ _ _
  have hmatch : T.unitAt (n + 1) * (T.slope n x * T.raw (n + 1) (T.uniformizer n)) =
      T.unitAt n * (T.slope n x * T.raw n (T.uniformizer n)) := by
    rw [he, ← T.ratio_mul n]
    ring
  rw [mul_sub, mul_sub, hmatch, sub_sub_sub_cancel_right] at h
  exact h

----------------------------------------------------------------
/-- Choose the value when x first appears. -/
private def select (x : PadicAlgCl p) : ℂ_[p] := T.op (T.level x) x

----------------------------------------------------------------
/-- Finite telescoping suffices. No infinite limit of operators is needed. -/
private theorem compare (x : PadicAlgCl p) (hx : ‖x‖ ≤ 1) {n : ℕ} (hn : T.level x ≤ n) :
    ‖T.select x - T.op n x‖ ≤ ‖x‖ := by
  induction n, hn using Nat.le_induction with
  | base => simp [select]
  | succ n hn ih =>
    have h := add_le ih (T.adjacent n x hx hn)
    rwa [sub_add_sub_cancel] at h

-- --- Gluing on the valuation ring --- --

----------------------------------------------------------------
/-- The three changes in an additive relation are integral. -/
private theorem addition (x y : PadicAlgCl p) (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) :
    ‖T.select (x + y) - T.select x - T.select y‖ ≤ 1 := by
  let n := max (T.level (x + y)) (max (T.level x) (T.level y))
  have hx' : T.level x ≤ n := by unfold n; omega
  have hy' : T.level y ≤ n := by unfold n; omega
  have hz := (PadicAlgCl.isNonarchimedean p x y).trans (max_le hx hy)
  have h₀ := T.scale_error n (T.add n x y hx hy hx' hy')
  have ha := (T.compare x hx hx').trans hx
  have hb := (T.compare y hy hy').trans hy
  have hc := (T.compare (x + y) hz (show T.level (x + y) ≤ n from le_max_left _ _)).trans hz
  have h := sub_le (sub_le (add_le h₀ hc) ha) hb
  unfold op at h
  convert h using 2
  ring

----------------------------------------------------------------
/-- In a product relation the two individual changes carry the opposite scalar. -/
private theorem product (x y : PadicAlgCl p) (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) :
    ‖T.select (x * y) - (x : ℂ_[p]) * T.select y - (y : ℂ_[p]) * T.select x‖ ≤
      ‖x‖ * ‖y‖ := by
  let n := max (T.level (x * y)) (max (T.level x) (T.level y))
  have hx' : T.level x ≤ n := by unfold n; omega
  have hy' : T.level y ≤ n := by unfold n; omega
  have hz : ‖x * y‖ ≤ 1 := by
    rw [norm_mul]
    exact (mul_le_of_le_one_left (norm_nonneg _) hx).trans hy
  have h₀ := T.scale_error n (T.mul n x y hx hy hx' hy')
  have ha := scalar_le (le_refl ‖y‖) (T.compare x hx hx')
  have hb := scalar_le (le_refl ‖x‖) (T.compare y hy hy')
  have hc := T.compare (x * y) hz (show T.level (x * y) ≤ n from le_max_left _ _)
  rw [norm_mul] at hc
  rw [mul_comm ‖y‖] at ha
  have h := sub_le (sub_le (add_le h₀ hc) ha) hb
  unfold op at h
  convert h using 2
  ring

----------------------------------------------------------------
/-- The selected values satisfy the jet rules and send p to one. -/
theorem exists_jet (T : JetTower p) : ∃ j : Jet p, j.D p = 1 := by
  refine ⟨⟨T.select, T.addition, T.product⟩, ?_⟩
  change T.select p = 1
  simp [select, T.first, op, unitAt, T.at_prime]

end JetTower

----------------------------------------------------------------
/-- The tower construction supplies the same premise as the local Fontaine route. -/
theorem normalized_of_towers (h : ∀ (q : ℕ) [Fact q.Prime], Nonempty (JetTower q)) :
    NormalizedJets := by
  intro q hq
  obtain ⟨T⟩ := h q
  obtain ⟨j, hj⟩ := T.exists_jet
  exact ⟨j, by rw [hj, norm_one]⟩

end Brocard.Draft.ConditionalHeight.Traces
