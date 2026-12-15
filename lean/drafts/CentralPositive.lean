import drafts.CentralWeight
import drafts.PrefixFloor

/-!
Claim E3.142. The finite floor test and lower bound on
the normalized coefficients imply positive central value
given the normalized Mellin expansion at this conductor.

Uncompiled draft. Here c i = a_(i+1)/(i+1) and L is the
central value. The series identity, arithmetic input and
rank theorem are not formalized here.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

open Real Finset

theorem weighted_positive {q s : ℝ} (c : ℕ → ℝ) (H : ℕ)
    (hq : 0 ≤ q) (hlt : q < 1) (ht : q^H < 1-q)
    (hc : ∀ i, -1 ≤ c i) (hw : 1 ≤ ∑ i ∈ range H, c i * q^i)
    (hs : HasSum (fun i => c i * q^i) s) :
    0 < s := by
  have ha := (hasSum_nat_add_iff' H).mpr hs
  have hg := (hasSum_geometric_of_lt_one hq hlt).mul_left (-(q^H))
  have hb : ∀ i : ℕ, -(q^H) * q^i ≤ c (i+H) * q^(i+H) := by
    intro i
    calc
      _ = (-1) * q^(i+H) := by rw [pow_add]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_right (hc _) (pow_nonneg hq _)
  have hh := hasSum_le hb hg ha
  have ht' : q^H / (1-q) < 1 :=
    (div_lt_iff₀ (sub_pos.mpr hlt)).mpr (by rw [one_mul]; exact ht)
  rw [div_eq_mul_inv] at ht'
  linarith only [hh, hw, ht']

theorem central_positive (c : ℕ → ℝ) (L : ℝ) (hc : ∀ i, -1 ≤ c i)
    (hf : ∀ n : ℕ, 0 < n → n ≤ 12800 → 4096 ≤ ∑ i ∈ range n, ⌊4096 * c i⌋)
    (hs : let q := exp (-(2 * π / √89478480))
          HasSum (fun i => c i * q^i) (L / (2*q))) :
    0 < L := by
  let q := exp (-(2 * π / √89478480))
  obtain ⟨hq, hlt, ht⟩ : 0 < q ∧ q < 1 ∧ q^12800 < 1-q := central_weight
  have hw := weighted_prefix c hq.le hlt.le (by decide : 0 < 12800) hf
  have h : 0 < L / (2*q) := weighted_positive c 12800 hq.le hlt ht hc hw hs
  simpa only [zero_mul] using (lt_div_iff₀ (by positivity : 0 < 2*q)).mp h

end Brocard.Draft.Frey
