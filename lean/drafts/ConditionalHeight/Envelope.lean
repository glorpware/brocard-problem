-- --- Imports --- --

import drafts.ConditionalHeight.TraceDomain

/-!
Claim E8.15. Assume a normalized jet exists at each prime. A passing
assignment excludes multiples of four and has gain at most that of A(k)
at every prime, even where a simple factor contributes a negative gain.

Uncompiled draft. The normalized jet is used only for necessity.
The choice of sign in a passing test need not be the preferred one.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

variable {k N p e : ℕ}

-- --- Consequences independent of the chosen sign --- --

----------------------------------------------------------------
/-- The weakest derivative threshold after allowing an integral error. -/
private def threshold (e : ℕ) : ℝ := if e = 1 then -1 / 2 else 0

----------------------------------------------------------------
/-- Both translates by a sign satisfy the weakened derivative bound, even off support. -/
private theorem any_sign [Fact p.Prime] (ht : LocalTest p k e)
    {z ε : PadicAlgCl p} (hz : z ^ 2 + 1 = (k : PadicAlgCl p) * z)
    (hε : ε = 1 ∨ ε = -1) (j : Jet p) : ‖j.D (z - ε)‖ ≤ scale p (threshold e) := by
  have h₀ : threshold e ≤ 0 := by unfold threshold; split <;> norm_num
  have h₁ : 1 ≤ scale p (threshold e) := (scale_zero p).symm.le.trans
    ((scale_strict p).antitone h₀)
  have ht' := ht z hz
  have hu := root_unit hz
  have h : ‖j.D z‖ ≤ scale p (threshold e) := by
    by_cases he : e = 0
    · rw [ite_eq_left he] at ht'
      exact (ht'.2.2 j).trans ((scale_strict p).antitone h₀)
    rw [ite_eq_right he] at ht'
    obtain ⟨s, hs, _, _, hd⟩ := ht'
    have hle : threshold e ≤ (e : ℝ) / 2 - 1 := by
      by_cases he' : e = 1
      · norm_num [threshold, he']
      have he₂ : (2 : ℝ) ≤ e := by exact_mod_cast (by omega : 2 ≤ e)
      linarith
    have h := add_le ((shift_error j hu hs).trans h₁)
      ((hd j).trans ((scale_strict p).antitone hle))
    rwa [sub_add_cancel] at h
  have h' := sub_le h ((shift_error j hu hε).trans h₁)
  rwa [sub_sub_cancel] at h'

----------------------------------------------------------------
/-- For a prime not dividing the maximum exponent, the derivative estimate is sharp. -/
private theorem necessary [Fact p.Prime] (hj : NormalizedJets) (hk : 2 < k)
    (ht : LocalTest p k e) (hp : ¬p ∣ high k p) :
    threshold e ≤ (high k p : ℝ) - 1 - radius k p := by
  obtain ⟨j, hu⟩ := hj p
  obtain ⟨z, hz⟩ := local_root k p
  obtain ⟨c, ε, hε, hc, hc₀, hv⟩ := preferred hk p
  have h := any_sign ht hz hε j
  rw [(root_order j hk hz hε hc hc₀ hv).2 hp hu] at h
  exact (scale_strict p).le_iff_ge.mp h

----------------------------------------------------------------
/-- If four divides the trace, the sharp threshold is too low even for exponent one. -/
theorem admissible (hj : NormalizedJets) (hk : 2 < k) (ht : Tests k N) : ¬4 ∣ k := by
  intro hd
  obtain ⟨ha, hb⟩ := multiple_four hk hd
  have hm : high k 2 = 1 := by rw [high, ha, hb, max_self]
  have h := necessary hj hk (ht 2) (by rw [hm]; decide)
  rw [hm, radius, disc_order hk, ha, hb, threshold] at h
  split at h <;> norm_num at h

-- --- The exceptional dyadic case --- --

----------------------------------------------------------------
/-- A large exponent at two has to use the deeper side. If its order is odd,
sharpness at the sign supplied by the test costs two units of exponent. -/
private theorem odd_loss (hj : NormalizedJets) (hk : 2 < k) (he : 2 ∣ k) (hd : ¬4 ∣ k)
    (hm : ¬2 ∣ high k 2) (ht : LocalTest 2 k e) (he' : 2 < e) :
    e + 2 ≤ high k 2 := by
  obtain ⟨j, hu⟩ := hj 2
  obtain ⟨z, hz⟩ := local_root k 2
  have hs := ht z hz
  rw [ite_eq_right (by omega : e ≠ 0)] at hs
  obtain ⟨ε, hε, _, hv, hD⟩ := hs
  have aux (c : ℕ) (hc : (c : PadicAlgCl 2) = (k : PadicAlgCl 2) - 2 * ε)
      (hc₀ : c ≠ 0) (ha : c.factorization 2 = (k - 2).factorization 2 ∨
        c.factorization 2 = (k + 2).factorization 2) : e + 2 ≤ high k 2 := by
    have h := hv
    rw [contact hz hε hc hc₀] at h
    have hle : e ≤ c.factorization 2 := by
      exact_mod_cast (div_le_div_iff_of_pos_right (by norm_num : (0 : ℝ) < 2)).mp
        ((scale_strict 2).le_iff_ge.mp h)
    have hf : c.factorization 2 = high k 2 := by
      have := even_sides hk he hd
      unfold high
      omega
    have h' := hD j
    rw [(root_order j hk hz hε hc hc₀ hf).2 hm hu] at h'
    have hreal := (scale_strict 2).le_iff_ge.mp h'
    rw [radius, (even_high hk he hd).2] at hreal
    push_cast at hreal
    have h'' : (e : ℝ) + 2 ≤ high k 2 := by linarith
    exact_mod_cast h''
  rcases hε with rfl | rfl
  · refine aux (k - 2) ?_ (by omega) (Or.inl rfl)
    rw [Nat.cast_sub hk.le, Nat.cast_ofNat, mul_one]
  · refine aux (k + 2) ?_ (by omega) (Or.inr rfl)
    push_cast
    ring

----------------------------------------------------------------
/-- The exponent ceiling at two, including the forced simple prime when m = 3. -/
private theorem two_limit (hj : NormalizedJets) (hk : 2 < k) (ht : Tests k N) :
    N.factorization 2 ≤ (A k).factorization 2 ∧
    ((A k).factorization 2 = 1 → N.factorization 2 = 1) := by
  have hd := admissible hj hk ht
  have hle : N.factorization 2 ≤ high k 2 := by
    have := side hk ht 2
    unfold high
    omega
  by_cases he : 2 ∣ k
  · obtain ⟨hl, hv⟩ := even_high hk he hd
    rcases even_top hk he hd with ⟨_, ha⟩ | ⟨hp, ha⟩
    · omega
    by_cases hs : (A k).factorization 2 = 1
    · have hm : high k 2 = 3 := by omega
      have h := necessary hj hk (ht 2) hp
      rw [radius, hv, hm, threshold] at h
      split at h
      · omega
      · norm_num at h
    by_cases hb : 2 < N.factorization 2
    · have := odd_loss hj hk he hd hp (ht 2) hb
      omega
    omega
  · have h := odd_trace hk he
    have h' := A_two hk hd
    rw [disc_order hk] at h h'
    unfold high at hle
    omega

-- --- Exponents and gains --- --

----------------------------------------------------------------
/-- Every passing exponent is at most the canonical one. A simple prime of A(k)
must be present, even though its gain is negative. -/
theorem exponent_limit (hj : NormalizedJets) (hk : 2 < k) (ht : Tests k N) (hp : p.Prime) :
    N.factorization p ≤ (A k).factorization p ∧
    ((A k).factorization p = 1 → N.factorization p = 1) := by
  by_cases h₂ : p = 2
  · subst p
    exact two_limit hj hk ht
  letI : Fact p.Prime := ⟨hp⟩
  rw [A_odd hk (admissible hj hk ht) h₂, odd_high hk hp h₂]
  constructor
  · have := side hk ht p
    unfold high
    omega
  intro hm
  have h := necessary hj hk (ht p) (by rw [hm]; exact hp.not_dvd_one)
  rw [radius, odd_high hk hp h₂, hm, threshold] at h
  split at h
  · assumption
  · norm_num at h

----------------------------------------------------------------
/-- The exceptional negative step is from exponent zero to exponent one.
At three the assignment already has exponent at least five. -/
private theorem compare_gain {a : ℕ} (hle : e ≤ a) (hs : a = 1 → e = 1)
    (h₃ : p = 3 → 5 ≤ e) : gain p e ≤ gain p a := by
  by_cases ha : a = 0
  · rw [show e = a by omega]
  by_cases ha' : a = 1
  · rw [hs ha', ha']
  have hreal : (e : ℝ) ≤ a := by exact_mod_cast hle
  have ha₂ : (2 : ℝ) ≤ a := by exact_mod_cast (by omega : 2 ≤ a)
  by_cases he : e = 0
  · have hp : p ≠ 3 := fun h => by have := h₃ h; omega
    rw [gain, ite_eq_left he, gain, ite_eq_right ha, weight, ite_eq_right ha', ite_eq_right hp]
    linarith
  rw [gain, ite_eq_right he, gain, ite_eq_right ha, weight, weight, ite_eq_right ha']
  by_cases he' : e = 1
  · rw [ite_eq_left he']
    linarith
  · rw [ite_eq_right he']
    linarith

----------------------------------------------------------------
/-- The canonical gain dominates the gain of every admissible assignment prime by prime. -/
theorem gain_limit (hj : NormalizedJets) (hk : 2 < k) (ht : Tests k N)
    (h₃ : 5 ≤ N.factorization 3) (hp : p.Prime) :
    gain p (N.factorization p) ≤ gain p ((A k).factorization p) := by
  obtain ⟨hle, hs⟩ := exponent_limit hj hk ht hp
  exact compare_gain hle hs (by rintro rfl; exact h₃)

end Brocard.Draft.ConditionalHeight.Traces
