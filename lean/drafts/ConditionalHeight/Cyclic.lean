-- --- Imports --- --

import drafts.ConditionalHeight.Signs
import drafts.ConditionalHeight.LogBounds
import OAI.NumberTheory.Beal.Cyclic.Global
import OAI.NumberTheory.Beal.Cyclic.Local

/-!
Claim E8.2. The cyclic global inequality with its local rules implies H.

Uncompiled cross-project draft. The OAI imports refer to openai/math at
d8a83e95f2784780115951f4e26343f0de305676, not a dependency of Brocard.
Version compatibility has not been tested. This file is optional. It assumes
the exact external proposition G and never imports a proof of G.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight

open OAI.NumberTheory.Beal.Cyclic Real
open Shape (hex)

namespace CyclicProof

-- --- Local tests --- --

----------------------------------------------------------------
/-- Restrict the two stronger source rules to integral inputs. -/
private def restrictJet {p : ℕ} [Fact p.Prime] (j : OAI.NumberTheory.Beal.Jet p) :
    Jet p where
  D := j.D
  add x y hx hy := (j.add x y).trans (max_le hx hy)
  mul x y _ _ := j.mul x y

----------------------------------------------------------------
/-- A successful universal test supplies the source's jet estimates. -/
private theorem bound {p : ℕ} [Fact p.Prime] {x : PadicAlgCl p} {c d : ℝ}
    (h : J x c d) : OAI.NumberTheory.Beal.JBound x c d :=
  ⟨h.2.1, fun j => h.2.2 (restrictJet j)⟩

----------------------------------------------------------------
/-- Take exact valuation and derivative loss both zero away from the support. -/
private theorem inactive_gain {p : Nat.Primes} {x : PadicAlgCl p.val}
    (hp : p.val ≠ 3) (hu : ‖x‖ = 1) (hx : J x 0 0) : hex.Local p 3 x 0 := by
  have hj : OAI.NumberTheory.Beal.JExact x 0 (0 - 0) := by
    rw [sub_zero]
    refine ⟨?_, (bound hx).der⟩
    change ‖x‖ = scale p.val 0
    rw [hu, scale_zero]
  refine .inactive hj le_rfl ?_
  norm_num [Shape.vd, Shape.wild, Shape.n, hp, le_min_iff]

----------------------------------------------------------------
/-- At equal nonnegative depths the square root is the depth itself. -/
private theorem score_lower {b : Bool} {u : ℝ} (hu : 0 ≤ u) :
    rate b * u ≤ Shape.score 3 (hex.weightLog b) u u := by
  have hw : hex.weightLog b = flagLog b := by cases b <;> rfl
  have hs : sqrt (u * (2 * u - u)) = u := by
    rw [show 2 * u - u = u by ring, Real.sqrt_mul_self hu]
  rw [Shape.score, hw, hs]
  linarith only [mul_le_mul_of_nonneg_right (rate_lt b).le hu]

----------------------------------------------------------------
/-- Use the light rule at exponent one and the active rule at higher exponents. -/
private theorem positive_gain {p : Nat.Primes} {x : PadicAlgCl p.val} {e : ℕ}
    (he : e ≠ 0) (h₃ : p.val = 3 → 5 ≤ e) (b : Bool)
    (hx : J (x - Shape.ε b) ((e : ℝ) / 2) ((e : ℝ) / 2 - 1)) :
    hex.Local p 3 x (credit p.val e b) := by
  have he' : 1 ≤ (e : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero he
  have hm : hex.vd p.val < (e : ℝ) / 2 - hex.wild p.val := by
    by_cases hp : p.val = 3
    · have h : 5 ≤ (e : ℝ) := by exact_mod_cast h₃ hp
      norm_num [Shape.vd, Shape.wild, Shape.n, hp]
      linarith
    · norm_num [Shape.vd, Shape.wild, Shape.n, hp]
      linarith
  by_cases he₁ : e = 1
  · subst e
    have hp : p.val ≠ 3 := fun h => by have := h₃ h; omega
    refine .light b (bound hx) hm ?_
    cases b <;>
      norm_num [credit, Shape.depth, Shape.vd, Shape.wild, Shape.n, Shape.vf, hp, le_min_iff]
  let u := creditDepth p.val e
  have hu : 0 ≤ u := by
    unfold u creditDepth
    split
    next hp =>
      have h : 5 ≤ (e : ℝ) := by exact_mod_cast h₃ hp
      linarith
    next =>
      have h : 2 ≤ (e : ℝ) := by exact_mod_cast (show 2 ≤ e by omega)
      linarith
  have hd : u ≤ hex.depth p.val b ((e : ℝ) / 2) - 1 := by
    by_cases hp : p.val = 3 <;> cases b <;>
      norm_num [u, creditDepth, Shape.depth, Shape.vd, Shape.vf, Shape.wild, Shape.n, hp] <;>
      linarith
  have hv : 0 ≤ hex.vf p.val b := by
    by_cases hp : p.val = 3 <;> cases b <;>
      norm_num [Shape.vf, Shape.vd, Shape.wild, Shape.n, hp]
  refine .active b u u (bound hx) hm (by linarith) hd hu le_rfl ?_
  rw [credit, ite_eq_right he₁]
  exact (score_lower (b := b) hu).trans (le_add_of_nonneg_left (by positivity))

----------------------------------------------------------------
/-- For one embedding, distribute the signs between the ratio and its negative. -/
private theorem two_gains {p : Nat.Primes} {e : ℕ} {z : PadicAlgCl p.val} {k : ℕ}
    (h₃ : p.val = 3 → 5 ≤ e) (ht : LocalTest p.val k e)
    (hz : z ^ 2 + 1 = (k : PadicAlgCl p.val) * z) :
    ∃ d₁ d₂ : ℝ, hex.Local p 3 z d₁ ∧ hex.Local p 3 (-z) d₂ ∧
      2 * gain p.val e ≤ d₁ + d₂ := by
  have hj := ht z hz
  by_cases he : e = 0
  · rw [ite_eq_left he] at hj
    have hp : p.val ≠ 3 := fun h => by have := h₃ h; omega
    have hu := root_unit hz
    refine ⟨0, 0, inactive_gain hp hu hj, inactive_gain hp (by rwa [norm_neg])
      (hj.neg le_rfl), ?_⟩
    simp [gain, he]
  rw [ite_eq_right he] at hj
  obtain ⟨ε, hε, hJ⟩ := hj
  obtain ⟨b, hb⟩ : ∃ b : Bool, ε = Shape.ε b := by
    rcases hε with rfl | rfl
    · exact ⟨true, rfl⟩
    · exact ⟨false, rfl⟩
  rw [hb] at hJ
  have heq : -z - Shape.ε (!b) = -(z - Shape.ε b) := by
    cases b <;> simp [Shape.ε] <;> ring
  refine ⟨credit p.val e b, credit p.val e (!b), positive_gain he h₃ b hJ,
    positive_gain he h₃ (!b) ?_, (credit_pair he h₃ b).symm.le⟩
  rw [heq]
  exact hJ.neg (by linarith)

-- --- Algebraic points and the frame --- --

----------------------------------------------------------------
/-- The equation defining the trace roots. -/
private def traceRoot {K : Type*} [Field K] (k : ℕ) (x : K) : Prop :=
  x ^ 2 + 1 = (k : K) * x

----------------------------------------------------------------
/-- The constant term rules out zero. -/
private theorem root_ne {K : Type*} [Field K] {k : ℕ} {x : K}
    (h : traceRoot k x) : x ≠ 0 := by
  intro h₀
  simp [traceRoot, h₀] at h

----------------------------------------------------------------
/-- Inversion preserves the quadratic. -/
private theorem root_inv {K : Type*} [Field K] {k : ℕ} {x : K}
    (h : traceRoot k x) : traceRoot k x⁻¹ := by
  have hx := root_ne h
  unfold traceRoot at h ⊢
  field_simp
  linear_combination h

----------------------------------------------------------------
/-- Send a root through a field homomorphism. -/
private theorem root_map {K : Type*} [Field K] {k : ℕ} {t : Qbar}
    (h : traceRoot k t) (σ : Qbar →+* K) : traceRoot k (σ t) := by
  unfold traceRoot at h ⊢
  simpa only [map_pow, map_add, map_one, map_mul, map_natCast] using congrArg σ h

----------------------------------------------------------------
/-- Obtain a root using a square root of the discriminant. -/
private theorem root_exists (k : ℕ) : ∃ t : Qbar, traceRoot k t := by
  obtain ⟨u, hu⟩ := IsAlgClosed.exists_pow_nat_eq ((k : Qbar) ^ 2 - 4) (show 0 < 2 by decide)
  refine ⟨((k : Qbar) + u) / 2, ?_⟩
  unfold traceRoot
  linear_combination hu / 4

----------------------------------------------------------------
/-- Use the quadratic formula for the third cyclotomic polynomial. -/
private theorem hex_root : ∃ w : Qbar, hex.Root w := by
  obtain ⟨u, hu⟩ := IsAlgClosed.exists_pow_nat_eq (-3 : Qbar) (show 0 < 2 by decide)
  refine ⟨(u - 1) / 2, ?_⟩
  norm_num [Shape.Root, Shape.e]
  linear_combination hu / 4

open scoped Classical

----------------------------------------------------------------
/-- The ratios and their inverses form the finite set required by G. -/
private def frame (t : Qbar) : Finset Qbar := {t, t⁻¹, -t, -(t⁻¹)}

----------------------------------------------------------------
/-- The set is closed under inversion. -/
private theorem frame_inv {x t : Qbar} (h : x ∈ frame t) : x⁻¹ ∈ frame t := by
  simp only [frame, Finset.mem_insert, Finset.mem_singleton] at h
  rcases h with rfl | rfl | rfl | rfl <;> simp [frame, inv_neg]

----------------------------------------------------------------
/-- The image of a root is that root or its inverse. -/
private theorem frame_stable {k : ℕ} {t : Qbar} (ht : traceRoot k t) (w : Qbar) :
    inverseStable w (frame t) := by
  intro x hx σ
  have hσ : σ t = t ∨ σ t = t⁻¹ := by
    have h := root_map ht σ
    have hprod : (σ t - t) * (σ t * t - 1) = 0 := by
      unfold traceRoot at h ht
      linear_combination t * h - σ t * ht
    rcases mul_eq_zero.mp hprod with h' | h'
    · exact Or.inl (sub_eq_zero.mp h')
    · exact Or.inr (eq_inv_of_mul_eq_one_left (sub_eq_zero.mp h'))
  have hm : σ x ∈ frame t := by
    simp only [frame, Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl | rfl <;>
      rcases hσ with h | h <;> simp [frame, map_inv₀, h]
  exact ⟨fun _ => hm, fun _ => frame_inv hm⟩

----------------------------------------------------------------
/-- The trace restriction excludes both signs and all four elements are nonzero. -/
private theorem frame_avoid {k : ℕ} {t : Qbar} (hk : 2 < k) (ht : traceRoot k t) :
    ∀ x ∈ frame t, x ≠ 0 ∧ x ≠ 1 ∧ x ≠ -1 := by
  have hpos : (k : Qbar) + 2 ≠ 0 := by exact_mod_cast (by omega : k + 2 ≠ 0)
  have hne : (k : Qbar) ≠ 2 := by exact_mod_cast hk.ne'
  have good (x : Qbar) (h : traceRoot k x) : x ≠ 0 ∧ x ≠ 1 ∧ x ≠ -1 := by
    refine ⟨root_ne h, ?_, ?_⟩
    · rintro rfl
      apply hne
      unfold traceRoot at h
      linear_combination -h
    · rintro rfl
      apply hpos
      unfold traceRoot at h
      linear_combination h
  have hg := good t ht
  have hi := good t⁻¹ (root_inv ht)
  have neg (x : Qbar) (h : x ≠ 0 ∧ x ≠ 1 ∧ x ≠ -1) : -x ≠ 0 ∧ -x ≠ 1 ∧ -x ≠ -1 :=
    ⟨neg_ne_zero.mpr h.1, fun he => h.2.2 (neg_eq_iff_eq_neg.mp he),
      fun he => h.2.1 (neg_inj.mp he)⟩
  intro x hx
  simp only [frame, Finset.mem_insert, Finset.mem_singleton] at hx
  rcases hx with rfl | rfl | rfl | rfl
  · exact hg
  · exact hi
  · exact neg _ hg
  · exact neg _ hi

-- --- Archimedean and finite bounds for the two rows --- --

----------------------------------------------------------------
/-- The weaker complex root bound 2k suffices and avoids choosing a real embedding. -/
private theorem root_large {k : ℕ} (hk : 1 ≤ k) {z : ℂ} (hz : traceRoot k z) :
    ‖z‖ ≤ 2 * (k : ℝ) := by
  have hk' : 1 ≤ (k : ℝ) := by exact_mod_cast hk
  have h₁ : z ^ 2 = (k : ℂ) * z - 1 := eq_sub_of_add_eq hz
  have h₂ := norm_sub_le ((k : ℂ) * z) 1
  rw [← h₁, norm_pow, norm_mul, Complex.norm_natCast, norm_one] at h₂
  by_contra! h
  have h₃ : 1 < ‖z‖ - (k : ℝ) := by linarith
  have h₄ : 1 < ‖z‖ := by linarith
  have h₅ := mul_lt_mul_of_pos_right h₃ (norm_pos_iff.mpr (root_ne hz))
  nlinarith only [h₂, h₄, h₅]

----------------------------------------------------------------
/-- Bound a term of the archimedean sum by the cube root of twice the trace. -/
private theorem arch_piece {k : ℕ} (hk : 1 ≤ k) {A : ℂ} (ha : traceRoot k (A ^ 2)) :
    0 < ‖A‖ ^ ((2 : ℝ) / hex.n) ∧
      ‖A‖ ^ ((2 : ℝ) / hex.n) ≤ (2 * (k : ℝ)) ^ ((1 : ℝ) / 3) := by
  have ha₀ : A ≠ 0 := by
    intro h
    apply root_ne ha
    simp [h]
  have hp := norm_pos_iff.mpr ha₀
  have h₂ : (2 : ℝ) / hex.n = ((2 : ℕ) : ℝ) * (1 / 3) := by norm_num [Shape.n]
  rw [h₂, rpow_natCast_mul hp.le, ← norm_pow]
  exact ⟨rpow_pos_of_pos (norm_pos_iff.mpr (root_ne ha)) _,
    rpow_le_rpow (norm_nonneg _) (root_large hk ha) (by norm_num)⟩

----------------------------------------------------------------
/-- The relaxed root bound still fits the archimedean allowance. -/
private theorem arch {k : ℕ} (hk : 1 ≤ k) {A B : Qbar}
    (ha : traceRoot k (A ^ 2)) (hb : traceRoot k (B ^ 2)) (σ : Qbar →+* ℂ) :
    log (‖σ A‖ ^ ((2 : ℝ) / hex.n) + ‖σ B‖ ^ ((2 : ℝ) / hex.n)) ≤ log k / 3 + 1 := by
  have ha' := root_map ha σ
  have hb' := root_map hb σ
  rw [map_pow] at ha' hb'
  obtain ⟨ha₀, ha₁⟩ := arch_piece hk ha'
  obtain ⟨hb₀, hb₁⟩ := arch_piece hk hb'
  have hl := log_le_log (add_pos ha₀ hb₀) (add_le_add ha₁ hb₁)
  have hk₀ : 0 < (k : ℝ) := by exact_mod_cast hk
  rw [← two_mul, log_mul (by norm_num) (by positivity), log_rpow (by positivity),
    log_mul (by norm_num) hk₀.ne'] at hl
  linarith only [hl, log_two_bounds.2]

----------------------------------------------------------------
/-- A square root of a local unit is a local unit. -/
private theorem pad_unit {p : Nat.Primes} {k : ℕ} {A : Qbar} (ha : traceRoot k (A ^ 2))
    (σ : Qbar →+* PadicAlgCl p.val) : ‖σ A‖ = 1 := by
  have h := root_map ha σ
  rw [map_pow] at h
  have h' := root_unit (p := p.val) (k := k) (z := σ A ^ 2) h
  rw [norm_pow] at h'
  nlinarith [norm_nonneg (σ A)]

----------------------------------------------------------------
/-- Both inputs have valuation zero at every finite embedding. -/
private theorem pad_zero {p : Nat.Primes} {k : ℕ} {A B : Qbar}
    (ha : traceRoot k (A ^ 2)) (hb : traceRoot k (B ^ 2))
    (σ : Qbar →+* PadicAlgCl p.val) : hex.padMin (σ A) (σ B) = 0 := by
  simp [Shape.padMin, padVal, pad_unit (p := p) ha σ, pad_unit (p := p) hb σ]

----------------------------------------------------------------
/-- The numerator stays fixed while the denominator changes sign. -/
private def denom (A : Qbar) (i : Bool) : Qbar := if i then A⁻¹ else -(A⁻¹)

----------------------------------------------------------------
/-- The square of either denominator is the inverse trace root. -/
private theorem denom_root {k : ℕ} {A : Qbar} (ha : traceRoot k (A ^ 2)) (i : Bool) :
    traceRoot k (denom A i ^ 2) := by
  cases i <;> simpa [denom, inv_pow] using root_inv ha

----------------------------------------------------------------
/-- Identify the two quotients before applying the local tests. -/
private theorem ratios {t A : Qbar} (hA : A ^ 2 = t) (i : Bool) :
    A / denom A i = if i then t else -t := by
  cases i <;> simp [denom, div_neg_eq_neg_div, div_inv_eq_mul, ← sq, hA]

----------------------------------------------------------------
/-- Assemble the two admissible gains and the zero cap at each embedding. -/
private theorem finite_places {k N : ℕ} {A : Qbar} (ha : traceRoot k (A ^ 2))
    (h₃ : 5 ≤ N.factorization 3)
    (ht : ∀ (p : ℕ) [Fact p.Prime], LocalTest p k (N.factorization p))
    (p : Nat.Primes) (σ : Qbar →+* PadicAlgCl p.val) :
    ∃ d : Bool → ℝ,
      (∀ i, hex.Local p 3 (σ A / σ (denom A i)) (d i) ∧
        hex.padMin (σ A) (σ (denom A i)) ≤ 0) ∧
      ↑(Fintype.card Bool) * gain p.val (N.factorization p.val) ≤
        ∑ i, (d i + hex.padMin (σ A) (σ (denom A i))) := by
  have h₃' : p.val = 3 → 5 ≤ N.factorization p.val := fun e => e.symm ▸ h₃
  obtain ⟨d₁, d₂, h₁, h₂, hd⟩ :=
    two_gains (p := p) (z := σ (A ^ 2)) h₃' (ht p.val) (root_map ha σ)
  have hzero (i : Bool) := pad_zero (p := p) ha (denom_root ha i) σ
  refine ⟨fun i => if i then d₁ else d₂, ?_, ?_⟩
  · intro i
    refine ⟨?_, (hzero i).le⟩
    rw [← map_div₀, ratios (t := A ^ 2) rfl]
    cases i
    · simpa only [Bool.false_eq_true, if_false, map_neg] using h₂
    · exact h₁
  · simpa [Fintype.sum_bool, hzero] using hd

-- --- Finite support and the global budget --- --

----------------------------------------------------------------
/-- Write the gain as a function on the source's type of primes. -/
private def g (N : ℕ) (p : Nat.Primes) : ℝ := gain p.val (N.factorization p.val)

----------------------------------------------------------------
/-- Reduce the finitely supported sum to precisely the primes of N. -/
private theorem prime_total (N : ℕ) :
    (g N).HasFiniteSupport ∧
      primeSum (g N) = ∑ p ∈ N.primeFactors, gain p (N.factorization p) * log p := by
  let S : Finset Nat.Primes := N.primeFactors.subtype Nat.Prime
  have hm (p : Nat.Primes) (hp : g N p ≠ 0) : p ∈ S := by
    have he : N.factorization p.val ≠ 0 := by
      intro h
      exact hp (by simp [g, gain, h])
    exact Finset.mem_subtype.mpr (Finsupp.mem_support_iff.mpr he)
  constructor
  · exact S.finite_toSet.subset (fun p hp => hm p hp)
  · have hs : Function.support (fun p : Nat.Primes => g N p * log p.val) ⊆ (S : Set _) := by
      intro p hp
      exact hm p (left_ne_zero_of_mul hp)
    rw [primeSum, finsum_eq_sum_of_support_subset _ hs]
    exact Finset.sum_subtype_of_mem (s := N.primeFactors) (p := Nat.Prime)
      (fun p => gain p (N.factorization p) * log p)
      (fun _ hp => Nat.prime_of_mem_primeFactors hp)

----------------------------------------------------------------
/-- The cutoff ensures the minimum archimedean allowance in G. -/
private theorem minimum_height {k : ℕ} (hk : 2 ^ 36 ≤ k) :
    9 ≤ log k / 3 + 1 := by
  have hk' : (2 : ℝ) ^ 36 ≤ k := by exact_mod_cast hk
  have h := log_le_log (by norm_num) hk'
  rw [log_pow] at h
  norm_num at h
  linarith only [h, log_two_bounds.1]

----------------------------------------------------------------
/-- Use the frame size and the budget at parameter three. -/
private theorem overhead (t : Qbar) :
    hex.delta + max 0 (log ((hex.n : ℝ) * (frame t).card / 2) + budget 3) ≤ 2 := by
  have hc : (frame t).card ≤ 4 := Finset.card_le_four
  have hp : 0 < (frame t).card := Finset.card_pos.mpr ⟨t, by simp [frame]⟩
  have hcr : ((frame t).card : ℝ) ≤ 4 := by exact_mod_cast hc
  have he : (hex.n : ℝ) = 3 := by norm_num [Shape.n]
  have hδ : hex.delta = log 3 / 2 := by
    rw [Shape.delta, show 4 - (hex.e : ℝ) ^ 2 = 3 by norm_num [Shape.e],
      log_sqrt (by norm_num)]
  have hb : budget 3 = 5 * log 3 - 2 * log 2 - 4.83 := by
    rw [budget, show (3 : ℝ) - 1 = 2 by norm_num]
    ring
  have hl : log (3 * ((frame t).card : ℝ) / 2) ≤ log 2 + log 3 := by
    rw [← log_mul (by norm_num) (by norm_num)]
    exact log_le_log (by positivity) (by linarith)
  rw [hδ, he, hb]
  rcases le_total 0 (log (3 * ((frame t).card : ℝ) / 2) +
      (5 * log 3 - 2 * log 2 - 4.83)) with h | h
  · rw [max_eq_right h]
    linarith only [hl, log_two_bounds.1, log_three_bounds.2]
  · rw [max_eq_left h]
    linarith only [log_three_bounds.2]

----------------------------------------------------------------
/-- Instantiate the full source proposition with two unit pairs indexed by Bool. -/
theorem apply_global (G : Global Shape.Local) : Height := by
  intro k N hk _ h₃ ht
  have hk₂ : 2 < k := by omega
  obtain ⟨w, hw⟩ := hex_root
  obtain ⟨t, ht'⟩ := root_exists k
  obtain ⟨A, hA⟩ := IsAlgClosed.exists_pow_nat_eq t (show 0 < 2 by decide)
  have ha : traceRoot k (A ^ 2) := by rwa [hA]
  obtain ⟨hg, hsum⟩ := prime_total N
  have hcap : Function.HasFiniteSupport (fun _ : Nat.Primes => (0 : ℝ)) :=
    Function.hasFiniteSupport_zero
  have hm : 9 + primeSum (fun _ => 0) ≤ log k / 3 + 1 := by
    simpa [primeSum] using minimum_height hk
  have hq (i : Bool) : A / denom A i ∈ frame t := by
    rw [ratios hA]
    cases i <;> simp [frame]
  have h := G hex w (frame t) (fun _ : Bool => A) (denom A) 3 (log k / 3 + 1)
    (g N) (fun _ => 0) hw (frame_stable ht' w) (frame_avoid hk₂ ht') hq
    (by norm_num) hg hcap
    (fun i σ => arch (by omega) ha (denom_root ha i) σ)
    (finite_places ha h₃ ht) hm
  rw [hsum] at h
  linarith only [h, overhead t]

end CyclicProof

-- --- Conditional conclusion --- --

----------------------------------------------------------------
/-- G is the proposition in the two external imports above. -/
theorem height_of_cyclic (G : Global Shape.Local) : Height :=
  CyclicProof.apply_global G

end Brocard.Draft.ConditionalHeight
