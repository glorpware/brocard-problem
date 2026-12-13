import Brocard.Modular.MinimumTail

/-!
Claim U1.6. For a fixed offset, every singular prime divides a single
signed factorial difference. Summing over the offsets gives an explicit
incidence bound. With the Wilson offset included, deeper precision affects
a vanishing proportion of indices in every window of length o(√X).
-/

namespace Brocard.PrimeJets

open Filter Finset Real Asymptotics
open scoped Topology

variable {X k H n : ℕ}

def singularRows (X k : ℕ) : Finset ℕ :=
  (Icc X (2 * X)).filter fun n => (n + k + 1).Prime ∧ n + k + 1 ∣ n.factorial + 1

def incidenceCount (X H : ℕ) : ℕ := ∑ i ∈ range H, (singularRows X (i + 1)).card

def deeperReject (n k : ℕ) : Prop :=
  let p := n + k + 1
  p.Prime ∧ IsSquare ((n.factorial + 1 : ℕ) : ZMod p) ∧
    ∃ j : ℕ, ¬ IsSquare ((n.factorial + 1 : ℕ) : ZMod (p ^ j))

noncomputable def improvedIndices (X H : ℕ) : Finset ℕ := by
  classical
  exact (Icc X (2 * X)).filter fun n => ∃ k ≤ H, deeperReject n k

/-- Distinct indices give distinct prime divisors at a fixed offset. -/
theorem row_divisor_bound {A : ℕ} (hA : 0 < A)
    (hd : ∀ n ∈ singularRows X k, n + k + 1 ∣ A) :
    ((singularRows X k).card : ℝ) * log (X + 1 : ℝ) ≤ log A := by
  let S := (singularRows X k).image (fun n => n + k + 1)
  have hc : S.card = (singularRows X k).card :=
    card_image_of_injective _ (fun x y h => by omega)
  have hdiv : (∏ p ∈ S, p) ∣ A := by
    apply prod_primes_dvd
    · intro p hp
      obtain ⟨n, hn, rfl⟩ := mem_image.mp hp
      exact (mem_filter.mp hn).2.1.prime
    · intro p hp
      obtain ⟨n, hn, rfl⟩ := mem_image.mp hp
      exact hd n hn
  have hh : (X + 1) ^ S.card ≤ A := by
    refine le_trans ?_ (Nat.le_of_dvd hA hdiv)
    rw [← prod_const]
    apply prod_le_prod' (s := S)
    intro p hp
    obtain ⟨n, hn, rfl⟩ := mem_image.mp hp
    have := (mem_Icc.mp (mem_filter.mp hn).1).1
    omega
  rw [← hc, ← Real.log_pow]
  exact Real.log_le_log (by positivity) (by exact_mod_cast hh)

theorem row_estimate (X : ℕ) (hk : 1 ≤ k) (hH : k ≤ H) :
    ((singularRows X k).card : ℝ) * log (X + 1 : ℝ) ≤ log 2 + k * log H := by
  let A := (signedFactorial k - 1).natAbs
  have ha : 0 < A ∧ A ≤ 2 * k.factorial := by
    have hpos := k.factorial_pos
    unfold A signedFactorial
    rcases Nat.even_or_odd k with he | ho
    · have h2 : 1 < k := by obtain ⟨x, hx⟩ := he; omega
      have hh := Nat.one_lt_factorial.mpr h2
      rw [he.neg_one_pow, one_mul]
      omega
    · rw [ho.neg_one_pow, neg_one_mul]
      omega
  have hd : ∀ n ∈ singularRows X k, n + k + 1 ∣ A := by
    intro n h
    obtain ⟨hp, hs⟩ := (mem_filter.mp h).2
    simpa only [A, Int.natAbs_natCast] using Int.natAbs_dvd_natAbs.mpr ((singular_iff hp rfl).mp hs)
  have hh := ha.2.trans (Nat.mul_le_mul_left 2
    ((Nat.factorial_le_pow k).trans (Nat.pow_le_pow_left hH k)))
  refine (row_divisor_bound ha.1 hd).trans ?_
  have hH' : 0 < H := by omega
  rw [← Real.log_pow, ← Real.log_mul (by norm_num) (by positivity)]
  exact Real.log_le_log (by exact_mod_cast ha.1) (by exact_mod_cast hh)

/-- The closed-form sum counts pairs (n,k), not just distinct indices. -/
theorem incidence_bound (hX : 4 ≤ X) (H : ℕ) :
    (incidenceCount X H : ℝ) ≤
      (H * log 2 + (H : ℝ) * (H + 1) * log H / 2) / log (X + 1 : ℝ) := by
  have hx : 0 < (X : ℝ) := by exact_mod_cast (show 0 < X by omega)
  rw [le_div_iff₀ (Real.log_pos (by linarith : 1 < (X + 1 : ℝ))), incidenceCount,
    Nat.cast_sum, sum_mul]
  have hi : (∑ i ∈ range H, ((i + 1 : ℕ) : ℝ)) * 2 = (H : ℝ) * (H + 1) := by
    have he := sum_range_id_mul_two (H + 1)
    rw [Nat.add_sub_cancel, sum_range_succ', add_zero] at he
    rw [← Nat.cast_sum, mul_comm (H : ℝ)]
    exact_mod_cast he
  calc
    _ ≤ ∑ i ∈ range H, (log 2 + ((i + 1 : ℕ) : ℝ) * log H) := by
      exact sum_le_sum fun i hi => row_estimate X (Nat.succ_pos i) (mem_range.mp hi)
    _ = _ := by
      rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, ← sum_mul]
      linear_combination log (H : ℝ) / 2 * hi

theorem wilson_row_bound (hX : 4 ≤ X) :
    ((singularRows X 0).card : ℝ) ≤ (3 * X) * log 4 / log (X + 1 : ℝ) := by
  have hx : 0 < (X : ℝ) := by exact_mod_cast (show 0 < X by omega)
  rw [le_div_iff₀ (Real.log_pos (by linarith : 1 < (X + 1 : ℝ)))]
  have hd : ∀ n ∈ singularRows X 0, n + 0 + 1 ∣ primorial (3 * X) := by
    intro n hn
    obtain ⟨h, hp, _⟩ := mem_filter.mp hn
    have := (mem_Icc.mp h).2
    unfold primorial
    exact dvd_prod_of_mem _ (mem_filter.mpr ⟨mem_range.mpr (by omega), hp⟩)
  refine (row_divisor_bound (primorial_pos _) hd).trans ?_
  have hh := Real.log_le_log (by exact_mod_cast primorial_pos (3 * X) :
    (0 : ℝ) < primorial (3*X)) (show (primorial (3*X) : ℝ) ≤ 4 ^ (3*X) by
      exact_mod_cast primorial_le_4_pow (3*X))
  rw [Real.log_pow] at hh
  push_cast at hh
  exact hh

theorem deeper_reject_is_singular (hn : 4 ≤ n) (h : deeperReject n k) :
    n + k + 1 ∣ n.factorial + 1 := by
  obtain ⟨hp, ht, j, hj⟩ := h
  letI : Fact (n + k + 1).Prime := ⟨hp⟩
  by_contra hf
  exact hj (LocalSquares.square_at_power
    (LocalSquares.lift_unit_square (by omega : n + k + 1 ≠ 2) hf ht) j)

theorem improved_le_incidence (hX : 4 ≤ X) (H : ℕ) :
    (improvedIndices X H).card ≤ (singularRows X 0).card + incidenceCount X H := by
  classical
  have hs : improvedIndices X H ⊆ singularRows X 0 ∪
      (range H).biUnion (fun i => singularRows X (i + 1)) := by
    intro n hn
    obtain ⟨h, k, hk, hr⟩ := mem_filter.mp hn
    have hh := deeper_reject_is_singular (hX.trans (mem_Icc.mp h).1) hr
    have hn' : n ∈ singularRows X k := mem_filter.mpr ⟨h, hr.1, hh⟩
    cases k with
    | zero => exact mem_union_left _ hn'
    | succ k => exact mem_union_right _ (mem_biUnion.mpr ⟨k, mem_range.mpr hk, hn'⟩)
  exact (card_le_card hs).trans ((card_union_le _ _).trans (Nat.add_le_add_left card_biUnion_le _))

private theorem small_window (hX : 4 ≤ X) (hu : H ≤ X) :
    (incidenceCount X H : ℝ) ≤ 2 * (H : ℝ) ^ 2 := by
  by_cases hh : H = 0
  · simp [hh, incidenceCount]
  have hx : (4 : ℝ) ≤ X := by exact_mod_cast hX
  have hp : (1 : ℝ) ≤ H := by exact_mod_cast (show 1 ≤ H by omega)
  have he : (H : ℝ) ≤ X := by exact_mod_cast hu
  have hl := Real.log_pos (by linarith : 1 < (X + 1 : ℝ))
  have hl2 := Real.log_le_log (by norm_num : (0 : ℝ) < 2) (by linarith : (2 : ℝ) ≤ X + 1)
  have hlH := Real.log_le_log (by linarith : 0 < (H : ℝ)) (by linarith : (H : ℝ) ≤ X + 1)
  apply (incidence_bound hX H).trans
  rw [div_le_iff₀ hl]
  calc
    _ ≤ (H : ℝ) * log (X + 1 : ℝ) + H * (H + 1 : ℝ) * log (X + 1 : ℝ) / 2 := by gcongr
    _ = ((H : ℝ) + H * (H + 1 : ℝ) / 2) * log (X + 1 : ℝ) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (by nlinarith) hl.le

theorem improved_density {h : ℕ → ℕ}
    (hh : (fun X => (h X : ℝ)) =o[atTop] (fun X => Real.sqrt (X : ℝ))) :
    (fun X => ((improvedIndices X (h X)).card : ℝ)) =o[atTop] (fun X => (X : ℝ)) := by
  have hn : Tendsto (fun X : ℕ => (X : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hl : Tendsto (fun X : ℕ => log (X + 1 : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp (hn.atTop_add (tendsto_const_nhds (x := (1 : ℝ))))
  have hdiv := hh.tendsto_div_nhds_zero
  have h2 : Tendsto (fun X => (h X : ℝ) ^ 2 / X) atTop (𝓝 0) := by
    have hh2 := hdiv.pow 2
    simpa only [div_pow, Real.sq_sqrt (Nat.cast_nonneg _), zero_pow (by decide : 2 ≠ 0)] using hh2
  have hup : Tendsto (fun X : ℕ => 3 * log 4 / log (X + 1 : ℝ) + 2 * ((h X : ℝ) ^ 2 / X))
      atTop (𝓝 0) := by
    simpa using ((tendsto_const_nhds (x := 3 * log 4)).div_atTop hl).add (h2.const_mul 2)
  rw [isLittleO_iff_tendsto' (by
    filter_upwards [hn.eventually_gt_atTop 0] with X hx using fun h => (hx.ne' h).elim)]
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup
  · exact Eventually.of_forall fun X => by positivity
  filter_upwards [eventually_ge_atTop 4, h2.eventually (gt_mem_nhds (by norm_num : (0 : ℝ) < 1))]
    with X hx hs
  have hx' : 0 < (X : ℝ) := by exact_mod_cast (show 0 < X by omega)
  have hhx : h X ≤ X := by
    have hlt : (h X : ℝ) ^ 2 < (X : ℝ) := by
      simpa only [one_mul] using (div_lt_iff₀ hx').mp hs
    have hlt' : h X ^ 2 < X := by exact_mod_cast hlt
    nlinarith
  have hbound : ((improvedIndices X (h X)).card : ℝ) ≤
      ((singularRows X 0).card : ℝ) + (incidenceCount X (h X) : ℝ) :=
    by exact_mod_cast improved_le_incidence hx (h X)
  apply (div_le_div_of_nonneg_right
    (hbound.trans (add_le_add (wilson_row_bound hx) (small_window hx hhx))) hx'.le).trans
  rw [add_div, ← mul_div_assoc]
  apply le_of_eq
  ring_nf
  field_simp

theorem singular_incidence_bound :
    (∀ X H : ℕ, 4 ≤ X → (incidenceCount X H : ℝ) ≤
      (H * log 2 + (H : ℝ) * (H + 1) * log H / 2) / log (X + 1 : ℝ)) ∧
    (∀ h : ℕ → ℕ, (fun X => (h X : ℝ)) =o[atTop] (fun X => Real.sqrt (X : ℝ)) →
      (fun X => ((improvedIndices X (h X)).card : ℝ)) =o[atTop] (fun X => (X : ℝ))) :=
  ⟨fun _ H hX => incidence_bound hX H, fun _ => improved_density⟩

end Brocard.PrimeJets
