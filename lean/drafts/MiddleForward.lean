import drafts.MiddleBest
import drafts.MiddleColumns
import drafts.MiddleDigit
import drafts.MiddleNeighbors

/-!
Claim B8.109, cutoff search for all positive inputs.
Claim B8.111, forward implication in either order. A split into positive
neighbors forces a denominator hit on Mathlib's continued fraction.

Uncompiled draft. The cutoff search uses growth of the sum of two
consecutive denominators so that an initial repetition poses no problem.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

open GenContFract

/-- Stop on the last eligible column, or on a terminating expansion. -/
theorem last_or_final {V : ℕ} {R : ℝ} (hV : 1 < V) (hR : 0 < R) :
    ∃ (i : ℕ) (f : IntFractPair ℝ) (C : Columns R i),
      IntFractPair.stream R i = some f ∧ C.z ^ 2 < (V : ℤ) ∧
      (f.fr = 0 ∨ (V : ℤ) ≤ (⌊f.fr⁻¹⌋ * C.z + C.d) ^ 2) := by
  by_contra hn
  have grow (i : ℕ) : ∃ (f : IntFractPair ℝ) (C : Columns R i),
      IntFractPair.stream R i = some f ∧ C.z ^ 2 < (V : ℤ) ∧
      (i : ℤ) + 1 ≤ C.z + C.d := by
    induction i with
    | zero =>
      obtain ⟨C, hz, hd⟩ := Columns.start hR
      refine ⟨IntFractPair.of R, C, IntFractPair.stream_zero R, ?_, ?_⟩
      · rw [hz, one_pow]
        exact_mod_cast hV
      · rw [hz, hd]
        norm_num
    | succ i ih =>
      obtain ⟨f, C, hs, hlt, hg⟩ := ih
      have hf : f.fr ≠ 0 := fun h => hn ⟨i, f, C, hs, hlt, Or.inl h⟩
      have hs' := IntFractPair.stream_succ_of_some hs hf
      obtain ⟨Q, _, hq, hd⟩ := C.advance hs hf
      refine ⟨_, Q, hs', ?_, ?_⟩
      · by_contra! h
        rw [hq] at h
        exact hn ⟨i, f, C, hs, hlt, Or.inr h⟩
      · have hA : 1 ≤ ⌊f.fr⁻¹⌋ := IntFractPair.one_le_succ_nth_stream_b hs'
        have hstep := le_mul_of_one_le_left C.pos.le hA
        have hz := C.pos
        omega
  obtain ⟨_, C, _, hlt, hg⟩ := grow (2 * V)
  have hh := C.mono
  have hz := C.pos
  have hzz : C.z ≤ C.z ^ 2 := by
    rw [pow_two]
    exact le_mul_of_one_le_left hz.le (by omega)
  omega

theorem located {V : ℕ} {R : ℝ} {i : ℕ} {f : IntFractPair ℝ}
    {a z r q : ℤ} (hz : 0 < z) (hzq : z < q)
    (hv : (V : ℤ) = z * q) (hg : (a * q - r * z) ^ 2 = 1)
    (hn : ((a : ℝ) - R * z) * (r - R * q) < 0)
    (C : Columns R i) (hs : IntFractPair.stream R i = some f)
    (hlt : C.z ^ 2 < (V : ℤ))
    (hnext : f.fr = 0 ∨ (V : ℤ) ≤ (⌊f.fr⁻¹⌋ * C.z + C.d) ^ 2) :
    C.a = a ∧ C.z = z := by
  rw [hv] at hlt hnext
  apply last_eligible hz hzq hg hn C.pos C.nonneg hlt C.det
  by_cases hf : f.fr = 0
  · exact Or.inl (C.final_error hs hf)
  have hA : 1 ≤ ⌊f.fr⁻¹⌋ :=
    IntFractPair.one_le_succ_nth_stream_b (IntFractPair.stream_succ_of_some hs hf)
  refine Or.inr ⟨⌊f.fr⁻¹⌋, f.fr⁻¹, hA, Int.floor_le _, hnext.resolve_left hf, ?_⟩
  linarith only [(C.equation hs hf).2]

theorem hit_of_neighbors {U V h : ℕ} {R : ℝ} (hV : 1 < V)
    (hh : 0 < h) (hN : U * V = h * (h + 1)) (hR : 0 < R)
    (hR₂ : R ^ 2 * V = (U : ℝ)) : HasMiddleHit R V := by
  obtain ⟨a, z, r, q, ha, hz, hzq, hv, hg, hn, hsq⟩ :=
    neighbor_columns hV hh hN hR hR₂
  obtain ⟨i, f, C, hs, hlt, hnext⟩ := last_or_final hV hR
  obtain ⟨hca, hcz⟩ := located hz hzq hv hg hn C hs hlt hnext
  subst a
  subst z
  have hf : f.fr ≠ 0 := by
    intro h
    rw [C.final_error hs h, sub_self, zero_mul] at hn
    exact lt_irrefl _ hn
  have hw := hnext.resolve_left hf
  obtain ⟨ht, he⟩ := C.equation hs hf
  have hq := hz.trans hzq
  have herr : (C.a * (q : ℝ) - R * (C.z * (q : ℝ))) * (C.z * f.fr⁻¹ + C.d) =
      ((C.a : ℝ) * C.d - (C.b : ℝ) * C.z) * q := by
    calc
      _ = C.a * (q : ℝ) * (f.fr⁻¹ * C.z + C.d) -
          (R * (f.fr⁻¹ * C.z + C.d)) * (C.z * (q : ℝ)) := by ring
      _ = _ := by rw [he]; ring
  have hfirst : C.d = 0 → C.a * C.d - C.b * C.z = -1 := by
    intro h
    obtain ⟨h₁, _, h₃⟩ := C.first h
    rw [h, h₁, h₃]
    ring
  obtain ⟨_, _, _, _, _, hden, _⟩ := next_digit ha hz C.nonneg C.mono hzq ht
    (by positivity : 0 < R * (C.z * (q : ℝ))) C.det hg hfirst C.tie hsq herr
  obtain ⟨Q, _, hQ, _⟩ := C.advance hs hf
  refine ⟨i, ?_, ?_, ?_⟩
  · rw [C.den]
    exact_mod_cast hlt
  · rw [Q.den, hQ]
    exact_mod_cast hw
  · rw [C.den, Q.den, C.prev]
    change (C.z : ℝ) * ((Q.z : ℝ) + C.d) = 2 * (V : ℝ)
    rw [hQ]
    rw [← hv] at hden
    exact_mod_cast hden

end Brocard.Draft.Middle
