import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.RingTheory.Polynomial.DegreeLT
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.RingTheory.Valuation.Basic

/-!
Claim C5.82. In a nonzero determinant with rows indexed by pairs `(k,e)` with
`k < M` and `e < m`, suppose `r` selected rows are polynomial on each of `G`
column groups, with degree at most `k + d` on each row. Then the sum of their
`d` values is at least `r²/(2G) + r²/(2m) - rM`.

For `m,G > 0`, `0 < δ ≤ 1` and `g ≥ G / δ`, suppose each selected entry has
valuation at least `δ * d` and each other entry has valuation at least `P`.
Then `determinant_term_valuation` gives valuation at least
`(mM - r)P + r²/(2g) + r²/(2m) - rM` for the determinant, even if it is zero.
-/

set_option autoImplicit false

namespace Brocard.Distances

open Finset Polynomial

variable {ι : Type*} {s : Finset ι} {M m G : ℕ}

/-- The deficit at a cutoff counts the levels above a value through the cutoff. -/
private lemma deficit_eq_sum (q t : ℕ) :
    q - t = ∑ j ∈ range (q + 1), if t < j then 1 else 0 := by
  have heq : (range (q + 1)).filter (fun j => t < j) = Ioc t q := by
    ext j
    simp only [mem_filter, mem_range, mem_Ioc]
    omega
  rw [← card_filter, heq, Nat.card_Ioc]

/-- At most `b * j` values below each level `j` bounds the total deficit. -/
private lemma sum_cutoff_le {b : ℕ} (f : ι → ℕ)
    (h : ∀ j, (s.filter fun i => f i < j).card ≤ b * j) (q : ℕ) :
    2 * s.card * q ≤ 2 * (∑ i ∈ s, f i) + b * ((q + 1) * q) := by
  have hdef : (∑ i ∈ s, (q - f i)) ≤ b * ∑ j ∈ range (q + 1), j := by
    simp_rw [deficit_eq_sum q]
    rw [sum_comm, mul_sum]
    exact sum_le_sum fun j _ => by simpa only [card_filter] using h j
  have hsum : s.card * q ≤ (∑ i ∈ s, f i) + ∑ i ∈ s, (q - f i) := by
    rw [← sum_add_distrib, ← Nat.nsmul_eq_mul, ← sum_const]
    exact sum_le_sum fun i _ => by omega
  have hgauss := sum_range_id_mul_two (q + 1)
  rw [Nat.add_sub_cancel] at hgauss
  rw [← hgauss]
  nlinarith only [hsum, hdef]

/-- The optimum cutoff is the number of full levels. The remainder term
retains the cost of the partially filled last level. -/
private lemma sum_ge_of_card_lt {b : ℕ} (hb : 0 < b) (f : ι → ℕ)
    (h : ∀ j, (s.filter fun i => f i < j).card ≤ b * j) :
    s.card ^ 2 + s.card % b * (b - s.card % b) ≤
      b * s.card + 2 * b * ∑ i ∈ s, f i := by
  let q := s.card / b
  let u := s.card % b
  have hquot : b * q + u = s.card := Nat.div_add_mod _ _
  have hu : u ≤ b := (Nat.mod_lt _ hb).le
  have he : u * (b - u) + u * u = u * b := by rw [← mul_add, Nat.sub_add_cancel hu]
  have hcut := sum_cutoff_le f h q
  change s.card ^ 2 + u * (b - u) ≤ _
  rw [← hquot] at hcut ⊢
  nlinarith only [Nat.mul_le_mul_left b hcut, he]

/-- Among `r` selected indices less than `M`, each used at most `m` times,
the sum is bounded by the sum of the `r` largest available indices. -/
theorem sum_row_index_le (hm : 0 < m) (k : ι → ℕ) (hk : ∀ i ∈ s, k i < M)
    (hcap : ∀ a, (s.filter fun i => k i = a).card ≤ m) :
    2 * m * (∑ i ∈ s, k i) + m * s.card + s.card ^ 2 + s.card % m * (m - s.card % m) ≤
      2 * m * s.card * M := by
  let f (i : ι) := M - 1 - k i
  have hf (a : ℕ) : (s.filter fun i => f i = a).card ≤ m := by
    apply le_trans _ (hcap (M - 1 - a))
    apply card_le_card
    intro i hi
    obtain ⟨his, hi⟩ := mem_filter.mp hi
    have := hk i his
    dsimp [f] at hi
    exact mem_filter.mpr ⟨his, by omega⟩
  have hlow (j : ℕ) : (s.filter fun i => f i < j).card ≤ m * j := by
    simp_rw [← mem_range]
    rw [← sum_card_fiberwise_eq_card_filter]
    exact (sum_le_sum fun a _ => hf a).trans_eq (by simp [mul_comm])
  have hsum : (∑ i ∈ s, f i) + (∑ i ∈ s, k i) + s.card = s.card * M := by
    calc
      _ = ∑ i ∈ s, (f i + k i + 1) := by simp [sum_add_distrib]
      _ = _ := by
        apply sum_const_nat
        intro i hi
        have := hk i hi
        dsimp [f]
        omega
  nlinarith only [sum_ge_of_card_lt hm f hlow, congrArg (fun a => 2 * m * a) hsum]

/-- Combine the sharp bound on the row indices with the rank count below each
degree cutoff. The inequality is multiplied by `2 * m * G` to avoid rounding. -/
theorem degree_cost_of_card_lt (hm : 0 < m) (hG : 0 < G) (k d : ι → ℕ)
    (hk : ∀ i ∈ s, k i < M)
    (hcap : ∀ a, (s.filter fun i => k i = a).card ≤ m)
    (hdeg : ∀ j, (s.filter fun i => k i + d i < j).card ≤ G * j) :
    (m + G) * s.card ^ 2 + m * (s.card % G * (G - s.card % G)) +
      G * (s.card % m * (m - s.card % m)) ≤ 2 * m * G * ((∑ i ∈ s, d i) + s.card * M) := by
  have hlo := sum_ge_of_card_lt hG (fun i => k i + d i) hdeg
  rw [sum_add_distrib] at hlo
  have hhi := sum_row_index_le hm k hk hcap
  nlinarith only [Nat.mul_le_mul_left m hlo, Nat.mul_le_mul_left G hhi]

variable {K : Type*} [Field K]

/-- Rows of degree below `q` on each of `G` column groups come from a space
of dimension `G * q`. They are independent if the whole determinant is nonzero. -/
theorem card_low_degree_rows_le [Fintype ι] [DecidableEq ι] {A : Matrix ι ι K}
    (hdet : A.det ≠ 0) (c : ι → Fin G) (x : ι → K) (p : ι → Fin G → K[X]) (b : ι → ℕ)
    (hrow : ∀ i ∈ s, ∀ j, A i j = (p i (c j)).eval (x j))
    (hdeg : ∀ i ∈ s, ∀ a, (p i a).natDegree ≤ b i) (q : ℕ) :
    (s.filter fun i => b i < q).card ≤ G * q := by
  let T := s.filter fun i => b i < q
  let u : T → Fin G → degreeLT K q := fun i a => ⟨p i.val a, by
    obtain ⟨hi, hlt⟩ := mem_filter.mp i.property
    apply mem_degreeLT.mpr
    exact degree_le_natDegree.trans_lt (WithBot.coe_lt_coe.mpr ((hdeg i.val hi a).trans_lt hlt))⟩
  let E : (Fin G → degreeLT K q) →ₗ[K] (ι → K) :=
    LinearMap.pi fun j => (Polynomial.leval (x j)).comp
      ((degreeLT K q).subtype.comp (LinearMap.proj (c j)))
  have hcomp : E ∘ u = fun i : T => A i.val := by
    funext i j
    exact (hrow i.val (mem_filter.mp i.property).1 j).symm
  have hu : LinearIndependent K u := by
    apply LinearIndependent.of_comp E
    rw [hcomp]
    exact (Matrix.linearIndependent_rows_of_det_ne_zero hdet).comp _ Subtype.val_injective
  have hdim : Module.finrank K (degreeLT K q) = q := by
    rw [(degreeLTEquiv K q).finrank_eq, Module.finrank_pi, Fintype.card_fin]
  simpa [Module.finrank_pi_fintype, hdim] using hu.fintype_card_le_finrank

variable {A : Matrix (Fin M × Fin m) (Fin M × Fin m) K} {S : Finset (Fin M × Fin m)}

/-- Degree cost in a nonzero determinant. The two nonnegative corrections account
for the remainders when the number of selected rows is divided by `G` and `m`. -/
theorem degree_cost_of_det_ne_zero (hm : 0 < m) (hG : 0 < G) (hdet : A.det ≠ 0)
    (c : Fin M × Fin m → Fin G) (x : Fin M × Fin m → K)
    (p : Fin M × Fin m → Fin G → K[X]) (d : Fin M × Fin m → ℕ)
    (hrow : ∀ i ∈ S, ∀ j, A i j = (p i (c j)).eval (x j))
    (hdeg : ∀ i ∈ S, ∀ a, (p i a).natDegree ≤ i.1.val + d i) :
    (m + G) * S.card ^ 2 + m * (S.card % G * (G - S.card % G)) +
      G * (S.card % m * (m - S.card % m)) ≤ 2 * m * G * ((∑ i ∈ S, d i) + S.card * M) := by
  apply degree_cost_of_card_lt hm hG (fun i => i.1.val) d (fun i _ => i.1.isLt)
  · intro a
    calc
      _ ≤ (univ : Finset (Fin m)).card := by
        apply card_le_card_of_injOn Prod.snd
        · exact fun _ _ => mem_univ _
        · intro i hi j hj hij
          exact Prod.ext (Fin.ext ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm)) hij
      _ = m := by simp
  · exact card_low_degree_rows_le hdet c x p (fun i => i.1.val + d i) hrow hdeg

/-- The real form of the degree cost. Any correction for a partially filled
level can only improve this bound. -/
theorem degree_cost_real (hm : 0 < m) (hG : 0 < G) (hdet : A.det ≠ 0)
    (c : Fin M × Fin m → Fin G) (x : Fin M × Fin m → K)
    (p : Fin M × Fin m → Fin G → K[X]) (d : Fin M × Fin m → ℕ)
    (hrow : ∀ i ∈ S, ∀ j, A i j = (p i (c j)).eval (x j))
    (hdeg : ∀ i ∈ S, ∀ a, (p i a).natDegree ≤ i.1.val + d i) :
    (S.card : ℝ) ^ 2 / (2 * G) + (S.card : ℝ) ^ 2 / (2 * m) - S.card * M ≤
      ∑ i ∈ S, (d i : ℝ) := by
  have h := degree_cost_of_det_ne_zero hm hG hdet c x p d hrow hdeg
  have hn : (m + G) * S.card ^ 2 ≤ 2 * m * G * ((∑ i ∈ S, d i) + S.card * M) := by omega
  have hr : ((m : ℝ) + G) * (S.card : ℝ) ^ 2 ≤
      2 * m * G * ((∑ i ∈ S, (d i : ℝ)) + S.card * M) := by exact_mod_cast hn
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have hG' : (0 : ℝ) < G := by exact_mod_cast hG
  field_simp
  linarith only [hr]

/-- Passing from `G / δ` to an upper bound `g` weakens the cost. The row-index
part before scaling is nonpositive since at most `m * M` rows were selected. -/
private lemma rescale_degree_cost {δ g r m M G : ℝ}
    (hm : 0 < m) (hG : 0 < G) (hr : 0 ≤ r) (hrM : r ≤ m * M)
    (hδ : 0 < δ) (hδ₁ : δ ≤ 1) (hg : G / δ ≤ g) :
    r ^ 2 / (2 * g) + r ^ 2 / (2 * m) - r * M ≤
      δ * (r ^ 2 / (2 * G) + r ^ 2 / (2 * m) - r * M) := by
  have hg' : 0 < g := (div_pos hG hδ).trans_le hg
  have hfirst : r ^ 2 / (2 * g) ≤ δ * (r ^ 2 / (2 * G)) := by
    have := (div_le_iff₀ hδ).mp hg
    field_simp
    nlinarith only [mul_le_mul_of_nonneg_left this (sq_nonneg r)]
  have hsecond : r ^ 2 / (2 * m) - r * M ≤ 0 := by
    rw [sub_nonpos, div_le_iff₀ (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_left hrM hr, sq_nonneg r]
  linarith only [hfirst, mul_le_mul_of_nonpos_right hδ₁ hsecond]

/-- A lower bound in each row adds across the determinant, even if some entries
or the determinant itself vanish. -/
private lemma valuation_det_ge [Fintype ι] [DecidableEq ι] (A : Matrix ι ι K)
    (v : AddValuation K (WithTop ℝ)) (w : ι → ℝ)
    (hw : ∀ i j, (w i : WithTop ℝ) ≤ v (A i j)) :
    ((∑ i, w i : ℝ) : WithTop ℝ) ≤ v A.det := by
  have hprod (σ : Equiv.Perm ι) (s : Finset ι) :
      ((∑ i ∈ s, w i : ℝ) : WithTop ℝ) ≤ v (∏ i ∈ s, A i (σ i)) := by
    induction s using Finset.induction_on with
    | empty => simp
    | @insert i t hi ih =>
      rw [sum_insert hi, prod_insert hi, WithTop.coe_add, v.map_mul]
      exact add_le_add (hw i (σ i)) ih
  rw [Matrix.det_eq_detp_sub_detp, sub_eq_add_neg]
  apply v.map_le_add
  · exact v.map_le_sum fun σ _ => hprod σ univ
  · rw [v.map_neg]
    exact v.map_le_sum fun σ _ => hprod σ univ

/-- Inequality (7) for a determinant of rows selected in the expansion. An ordinary
row has valuation at least `δ * d` entrywise. Other rows have valuation at least
`P`. The bound includes both the empty selection and a zero determinant. -/
theorem determinant_term_valuation {r : ℕ} (hm : 0 < m) (hG : 0 < G) (hr : S.card = r)
    (c : Fin M × Fin m → Fin G) (x : Fin M × Fin m → K)
    (p : Fin M × Fin m → Fin G → K[X]) (d : Fin M × Fin m → ℕ)
    (hrow : ∀ i ∈ S, ∀ j, A i j = (p i (c j)).eval (x j))
    (hdeg : ∀ i ∈ S, ∀ a, (p i a).natDegree ≤ i.1.val + d i)
    (v : AddValuation K (WithTop ℝ)) {P δ g : ℝ}
    (hδ : 0 < δ) (hδ₁ : δ ≤ 1) (hg : (G : ℝ) / δ ≤ g)
    (hval : ∀ i ∈ S, ∀ j, ((δ * d i : ℝ) : WithTop ℝ) ≤ v (A i j))
    (herr : ∀ i ∉ S, ∀ j, (P : WithTop ℝ) ≤ v (A i j)) :
    (((((m : ℝ) * M - r) * P + (r : ℝ) ^ 2 / (2 * g) + (r : ℝ) ^ 2 / (2 * m) -
      (r : ℝ) * M : ℝ) : WithTop ℝ)) ≤ v A.det := by
  subst r
  by_cases hdet : A.det = 0
  · simp [hdet]
  let w (i : Fin M × Fin m) : ℝ := if i ∈ S then δ * d i else P
  have hw (i j) : (w i : WithTop ℝ) ≤ v (A i j) := by
    by_cases hi : i ∈ S
    · simpa only [w, if_pos hi] using hval i hi j
    · simpa only [w, if_neg hi] using herr i hi j
  have hsum : (∑ i, w i) = ((m : ℝ) * M - S.card) * P + δ * ∑ i ∈ S, (d i : ℝ) := by
    rw [← sum_add_sum_compl S, add_comm, mul_sum]
    congr 1
    · have hc : ((Sᶜ : Finset _).card : ℝ) = (m : ℝ) * M - S.card := by
        rw [card_compl, Nat.cast_sub S.card_le_univ]
        simp [mul_comm]
      rw [← hc, ← nsmul_eq_mul, ← sum_const]
      exact sum_congr rfl fun i hi => if_neg (mem_compl.mp hi)
    · exact sum_congr rfl fun i hi => if_pos hi
  have h := valuation_det_ge A v w hw
  rw [hsum] at h
  refine le_trans (WithTop.coe_le_coe.mpr ?_) h
  have hcost := degree_cost_real hm hG hdet c x p d hrow hdeg
  have hcount : S.card ≤ m * M := by simpa [mul_comm] using S.card_le_univ
  have hweak := rescale_degree_cost (m := (m : ℝ)) (G := (G : ℝ)) (M := (M : ℝ))
    (r := (S.card : ℝ)) (by exact_mod_cast hm) (by exact_mod_cast hG) (by positivity)
    (by exact_mod_cast hcount) hδ hδ₁ hg
  linarith only [hweak, mul_le_mul_of_nonneg_left hcost hδ.le]

end Brocard.Distances
