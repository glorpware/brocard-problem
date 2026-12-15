import drafts.UnitExchangeValuation

/-!
Claim A4.67. The first lower bound for the new quotient at a prime
also holds when the earlier quotient could have had a denominator.

Uncompiled draft of the case analysis giving (5) at i = 2. All
variables in initial_estimate are valuations. Uppercase U,V,E,F,P,Q
stand for the valuations of u,v,e,f,p,d. The inputs backward and
direct are respectively the estimate from the two-step identity
with valuation loss 2k, and the one-step bound. Interchange the
roles of the two coordinates to get the other inequality.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

/-- Valuations of two terms and their nonzero sum, allowing either sign. -/
structure SumValue (x y z : ℤ) : Prop where
  lower : min x y ≤ z
  exact_of_ne : x ≠ y → z = min x y

theorem sum_value {ℓ : ℕ} [Fact ℓ.Prime] {u v : ℚ}
    (hu : u ≠ 0) (hv : v ≠ 0) (hs : u + v ≠ 0) :
    SumValue (padicValRat ℓ u) (padicValRat ℓ v) (padicValRat ℓ (u + v)) :=
  ⟨padicValRat.min_le_padicValRat_add hs, padicValRat.add_eq_min hs hu hv⟩

private theorem direct_initial {g x m : ℤ} (h : m ≤ x + g) (hx : 2 * x ≤ m) :
    m ≤ 2 * g := by omega

/-- The initial alternatives, with no coprimality assumed between p and d. -/
theorem initial_estimate {k l x y U V E F P Q A B g : ℤ}
    (hk : 0 ≤ k) (hl : 0 ≤ l) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hU : 0 ≤ U) (hV : 0 ≤ V) (hE : 0 ≤ E) (hF : 0 ≤ F)
    (hp : 0 ≤ P) (hq : 0 ≤ Q) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hu : 0 < k → U = 0 ∧ V = 0 ∧ E = 0)
    (hv : 0 < l → U = 0 ∧ V = 0 ∧ F = 0)
    (h₁ : SumValue (E + F + l) (2 * k) (U + x))
    (h₂ : SumValue (E + F + k) (2 * l) (V + y))
    (h₃ : SumValue (x + y) (k + 2 * l) (E + P))
    (h₄ : SumValue (x + y) (2 * k + l) (F + Q))
    (hA : min (x + 4 * y) (P + 2 * Q) ≤ k + A)
    (hB : min (y + 4 * x) (2 * P + Q) ≤ l + B)
    (direct : min (8 * P + 5 * Q) (A + 4 * B) ≤ x + g)
    (backward : 2 * P + Q ≤ 4 * x → 2 * P + Q ≤ P + 2 * Q + 3 * x →
      min (4 * (2 * P + Q)) (8 * P + 5 * Q - 2 * k) ≤ k + 4 * l + g) :
    min (8 * P + 5 * Q) (A + 4 * B) ≤ 2 * g := by
  by_cases hx₀ : x = 0
  · exact direct_initial direct (by omega)
  by_cases hk₀ : k = 0
  · by_cases hl₀ : l = 0
    · have h₅ := h₃.exact_of_ne (by omega)
      have h₆ := h₄.exact_of_ne (by omega)
      have h₇ := backward (by omega) (by omega)
      omega
    · have h₅ := h₁.exact_of_ne (by omega)
      omega
  obtain ⟨hu₀, hv₀, he₀⟩ := hu (by omega)
  by_cases hl₀ : l = 0
  · have h₅ := h₂.exact_of_ne (by omega)
    have hy₀ : y = 0 := by omega
    by_cases hx₂ : x ≤ 2 * k
    · have hlp := h₃.lower
      exact direct_initial direct (by omega)
    · have hf₀ : F = 2 * k := by
        by_contra hn
        have h₆ := h₁.exact_of_ne (by omega)
        omega
      have h₆ := h₃.exact_of_ne (by omega)
      have h₇ := h₄.exact_of_ne (by omega)
      have h₈ := backward (by omega) (by omega)
      omega
  obtain ⟨_, _, hf₀⟩ := hv (by omega)
  have hlp := h₃.lower
  have hlq := h₄.lower
  rcases lt_trichotomy l (2 * k) with hlt | heq | hgt
  · have h₅ := h₁.exact_of_ne (by omega)
    exact direct_initial direct (by omega)
  · have h₅ := h₁.lower
    have h₆ := h₂.exact_of_ne (by omega)
    by_cases hle : x ≤ 5 * k
    · exact direct_initial direct (by omega)
    · have h₇ := h₃.exact_of_ne (by omega)
      have h₈ := h₄.exact_of_ne (by omega)
      have h₉ := backward (by omega) (by omega)
      omega
  · have h₅ := h₁.exact_of_ne (by omega)
    have h₆ := h₂.exact_of_ne (by omega)
    exact direct_initial direct (by omega)

end Brocard.Draft.UnitHeight.Exchange
