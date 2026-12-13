import Brocard.Analytic.ExplicitDyadicSum
import Brocard.Arithmetic.UpperHalfPrime
import Mathlib

/-!
Claim C5.46. A fixed integer polynomial of degree at least two
represents a fixed nonzero multiple of n! at O((1+log X)³) indices
through X. The proof uses a single earlier hit to limit how many
deep residue classes later hits can occupy, and a polynomial change
of basis in a Vandermonde determinant. It allows arbitrary multiplicities.
-/

namespace Brocard.PolynomialCount

open Polynomial Finset Filter Asymptotics
open scoped Topology

variable {P : ℤ[X]} {s x y : ℤ} {n p e t d E N H k : ℕ}

def Hit (P : ℤ[X]) (s : ℤ) (n : ℕ) : Prop := ∃ x : ℤ, P.eval x = s * n.factorial

/-- A fixed value divisible exactly once by p, with a leading unit. -/
def Anchor (P : ℤ[X]) (p : ℕ) : Prop :=
  p.Prime ∧ ¬ (p : ℤ) ∣ P.leadingCoeff ∧
  ∃ x : ℤ, (p : ℤ) ∣ P.eval x ∧ ¬ (p : ℤ) ^ 2 ∣ P.eval x

theorem factorial_prime_once (hn : 2 ≤ n) (hs : s ≠ 0) (hsize : 2 * s.natAbs ≤ n) :
    ∃ p : ℕ, p.Prime ∧ n < 2 * p ∧ p ≤ n ∧ (p : ℤ) ∣ s * n.factorial ∧
      ¬ (p : ℤ) ^ 2 ∣ s * n.factorial := by
  obtain ⟨q,hq,hlo,hhi⟩ := Nat.exists_prime_lt_and_le_two_mul (n/2) (by omega)
  have hq' := Nat.prime_iff_prime_int.mp hq
  have hqs : ¬ (q : ℤ) ∣ s := by
    intro hd
    have := Nat.le_of_dvd (Int.natAbs_pos.mpr hs) (Int.natCast_dvd.mp hd)
    omega
  have hu : q ≤ n := by omega
  refine ⟨q, hq, by omega, hu, dvd_mul_of_dvd_right
    (Int.natCast_dvd_natCast.mpr (hq.dvd_factorial.mpr hu)) _, ?_⟩
  intro hd
  have hh : q^2 ∣ n.factorial := by
    exact_mod_cast hq'.pow_dvd_of_dvd_mul_left 2 hqs hd
  rw [hq.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero _),
    factorial_valuation_one_upper_half hq hu (by omega)] at hh
  omega

/-- Either there are no large hits, or one of them supplies the fixed
prime for the subsequent packing argument. -/
theorem Hit.anchor (hs : s ≠ 0) (hP : P ≠ 0) (h : Hit P s n)
    (hn : 2 ≤ n) (hsize : 2 * s.natAbs ≤ n) (hl : 2 * P.leadingCoeff.natAbs ≤ n) :
    ∃ p, Anchor P p := by
  obtain ⟨p,hp,hpn,_,hd,he⟩ := factorial_prime_once hn hs hsize
  obtain ⟨x,hx⟩ := h
  refine ⟨p,hp,?_,x,by rw [hx]; exact hd, by rw [hx]; exact he⟩
  intro hd'
  have := Nat.le_of_dvd (Int.natAbs_pos.mpr (leadingCoeff_ne_zero.mpr hP)) (Int.natCast_dvd.mp hd')
  omega

/-- Cancelling a nonzero difference costs at most e digits. -/
theorem cancel_depth (hp : p.Prime) (h : ¬ (p : ℤ) ^ (e+1) ∣ x)
    (hd : (p : ℤ) ^ (t+e) ∣ x*y) : (p : ℤ) ^ t ∣ y := by
  by_cases hy : y = 0
  · rw [hy]; exact dvd_zero _
  have hx : x ≠ 0 := by intro hz; rw [hz] at h; exact h (dvd_zero _)
  have hx0 := (Int.natAbs_pos.mpr hx).ne'
  have hy0 := (Int.natAbs_pos.mpr hy).ne'
  rw [← Int.natAbs_dvd_natAbs, Int.natAbs_pow, Int.natAbs_natCast,
    hp.pow_dvd_iff_le_factorization hx0] at h
  rw [← Int.natAbs_dvd_natAbs, Int.natAbs_pow, Int.natAbs_natCast, Int.natAbs_mul,
    hp.pow_dvd_iff_le_factorization (mul_ne_zero hx0 hy0), Nat.factorization_mul hx0 hy0,
    Finsupp.add_apply] at hd
  rw [← Int.natAbs_dvd_natAbs, Int.natAbs_pow, Int.natAbs_natCast,
    hp.pow_dvd_iff_le_factorization hy0]
  omega

/-- Divide successively by the monic linear factors at the selected
nodes. The remaining evaluations retain two digits at the final step. -/
theorem interpolate_mod_square {ι : Type*} [DecidableEq ι] (hp : p.Prime)
    (S : Finset ι) (f : ι → ℤ)
    (hdeg : P.natDegree = S.card)
    (hsep : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → ¬ (p : ℤ) ^ (e+1) ∣ f i - f j)
    (hv : ∀ i ∈ S, (p : ℤ) ^ ((S.card-1)*e+2) ∣ P.eval (f i)) (w : ℤ) :
    (p : ℤ) ^ 2 ∣ P.eval w - P.leadingCoeff * ∏ i ∈ S, (w-f i) := by
  induction S using Finset.induction_on generalizing P with
  | empty =>
    rw [card_empty] at hdeg
    rw [eq_C_of_natDegree_eq_zero hdeg, eval_C, leadingCoeff_C, prod_empty, mul_one, sub_self]
    exact dvd_zero _
  | @insert i S hi ih =>
    rw [card_insert_of_notMem hi] at hdeg
    simp only [card_insert_of_notMem hi, Nat.add_sub_cancel] at hv
    let Q := P /ₘ (X - C (f i))
    have hQ : Q.natDegree = S.card := by
      unfold Q
      rw [natDegree_divByMonic _ (monic_X_sub_C _),
        natDegree_X_sub_C, hdeg, Nat.add_sub_cancel]
    have hlead : Q.leadingCoeff = P.leadingCoeff :=
      leadingCoeff_divByMonic_X_sub_C P (natDegree_pos_iff_degree_pos.mp (by omega)).ne' (f i)
    have hev (x : ℤ) : P.eval (f i) + (x - f i) * Q.eval x = P.eval x := by
      have hh := P.modByMonic_add_div (monic_X_sub_C (f i))
      rw [modByMonic_X_sub_C_eq_C_eval] at hh
      simpa only [eval_add, eval_mul, eval_C, eval_sub, eval_X, Q] using
        congrArg (Polynomial.eval x) hh
    have hsub := subset_insert i S
    have hvi := hv i (mem_insert_self _ _)
    have hvQ : ∀ j ∈ S, (p : ℤ) ^ ((S.card-1)*e+2) ∣ Q.eval (f j) := by
      intro j hj
      have hji : j ≠ i := fun h => hi (h ▸ hj)
      have hh := dvd_sub (hv j (hsub hj)) hvi
      rw [← hev (f j), add_sub_cancel_left] at hh
      have he : (S.card-1)*e+2+e = S.card*e+2 := by
        have hpos := card_pos.mpr ⟨j,hj⟩
        rw [add_right_comm, ← Nat.succ_mul, show (S.card-1).succ = S.card by omega]
      apply cancel_depth hp (hsep j (hsub hj) i (mem_insert_self _ _) hji)
      rw [he]; exact hh
    have hh := ih hQ (fun a ha b hb => hsep a (hsub ha) b (hsub hb)) hvQ
    rw [hlead] at hh
    rw [prod_insert hi, ← hev w, show P.eval (f i) + (w - f i) * Q.eval w -
        P.leadingCoeff * ((w - f i) * ∏ j ∈ S, (w - f j)) =
        P.eval (f i) + (w - f i) * (Q.eval w - P.leadingCoeff * ∏ j ∈ S, (w-f j)) by ring]
    exact dvd_add ((pow_dvd_pow _ (by omega : 2 ≤ S.card*e+2)).trans hvi)
      (dvd_mul_of_dvd_right hh _)

/-- With d nodes in a common class at p, a product vanishing modulo
p must vanish modulo p². This contradicts the earlier simple divisor. -/
theorem Anchor.no_separated {ι : Type*} [DecidableEq ι] (hA : Anchor P p)
    (S : Finset ι) (f : ι → ℤ) (hd : 2 ≤ P.natDegree) (hc : P.natDegree = S.card)
    (hsame : ∀ i ∈ S, ∀ j ∈ S, (p : ℤ) ∣ f i - f j)
    (hv : ∀ i ∈ S, (p : ℤ) ^ ((P.natDegree-1)*e+2) ∣ P.eval (f i))
    (hsep : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → ¬ (p : ℤ) ^ (e+1) ∣ f i - f j) : False := by
  obtain ⟨hp, hl, w, hw, hw'⟩ := hA
  have hpi := Nat.prime_iff_prime_int.mp hp
  rw [hc] at hv
  have hh := interpolate_mod_square hp S f hc hsep hv w
  have hdvd := (dvd_pow_self (p : ℤ) (by decide : 2 ≠ 0)).trans hh
  have hprod : (p : ℤ) ∣ P.leadingCoeff * ∏ i ∈ S, (w-f i) := by
    simpa only [sub_sub_cancel] using dvd_sub hw hdvd
  obtain ⟨i, hi, hwi⟩ := (hpi.dvd_finset_prod_iff _).mp ((hpi.dvd_or_dvd hprod).resolve_left hl)
  have hall : (p : ℤ) ^ S.card ∣ ∏ j ∈ S, (w-f j) := by
    rw [← prod_const]
    apply prod_dvd_prod_of_dvd
    intro j hj
    simpa only [sub_add_sub_cancel] using dvd_add hwi (hsame i hi j hj)
  have h2 := (pow_dvd_pow _ (show 2 ≤ S.card by omega)).trans hall
  exact hw' (by simpa using dvd_add hh (dvd_mul_of_dvd_right h2 P.leadingCoeff))

/-- The witness at each residue is chosen from the finite set of
indices. The power e+1 is the full gained depth, including e=0. -/
theorem Anchor.residues (hA : Anchor P p) (S : Finset ℕ) (f : ℕ → ℤ)
    (hd : 2 ≤ P.natDegree)
    (hv : ∀ i ∈ S, (p : ℤ) ^ ((P.natDegree-1)*e+2) ∣ P.eval (f i)) :
    (S.image (fun i => (f i : ZMod (p ^ (e+1))))).card ≤ p * (P.natDegree-1) := by
  classical
  letI : Fact p.Prime := ⟨hA.1⟩
  let c := fun i => (f i : ZMod (p ^ (e+1)))
  let R (r : ZMod p) := (S.filter fun i => (f i : ZMod p) = r).image c
  have hb (r : ZMod p) : (R r).card ≤ P.natDegree-1 := by
    by_contra! h
    obtain ⟨U, hU, hcard⟩ := exists_subset_card_eq (show P.natDegree ≤ (R r).card by omega)
    have hpre : ∀ u ∈ U, ∃ i ∈ S, (f i : ZMod p) = r ∧ c i = u := by
      intro u hu
      obtain ⟨i, hi, hi'⟩ := mem_image.mp (hU hu)
      exact ⟨i, (mem_filter.mp hi).1, (mem_filter.mp hi).2, hi'⟩
    choose! g hg hg' he using hpre
    apply hA.no_separated U (fun u => f (g u)) hd hcard.symm ?_
      (fun u hu => hv _ (hg u hu))
    · intro u hu v hv' hne hdv
      have hh : c (g v) = c (g u) := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mpr
        (by rw [Nat.cast_pow]; exact hdv)
      exact hne ((he u hu).symm.trans (hh.symm.trans (he v hv')))
    · intro u hu v hv'
      exact (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mp ((hg' v hv').trans (hg' u hu).symm)
  have hsub : S.image c ⊆ univ.biUnion R := by
    intro u hu
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hu
    exact mem_biUnion.mpr ⟨f i, mem_univ _, mem_image.mpr ⟨i, mem_filter.mpr ⟨hi, rfl⟩, rfl⟩⟩
  apply (card_le_card hsub).trans
  apply card_biUnion_le.trans
  simpa [ZMod.card] using (sum_le_sum (s := univ) (fun r _ => hb r))

/-- The exponents in the change of basis and the ordinary Vandermonde. -/
def columns (k d : ℕ) := ∑ i : Fin k, i.val / d
def pairs (k : ℕ) := ∑ i : Fin k, (Ioi i).card

theorem pair_count (k : ℕ) : 2 * pairs k + k = k ^ 2 := by
  have he : pairs k + ∑ i : Fin k, i.val = k * (k - 1) := by
    rw [pairs, ← sum_add_distrib]
    calc
      _ = ∑ _i : Fin k, (k - 1) := by
        apply sum_congr rfl
        intro i _
        rw [Fin.card_Ioi]
        omega
      _ = _ := by simp
  rw [Fin.sum_univ_eq_sum_range (fun i => i)] at he
  have hh := sum_range_id_mul_two k
  have h : k * (k-1) + k = k^2 := by
    cases k <;> simp
    ring
  omega

theorem column_count (k : ℕ) (hd : 0 < d) :
    d * columns k d ≤ pairs k ∧ pairs k ≤ d * columns k d + k*d := by
  have he : (∑ i : Fin k, i.val) = pairs k := by
    have hh := pair_count k
    rw [Fin.sum_univ_eq_sum_range (fun i => i)]
    have ht := sum_range_id_mul_two k
    have h : k * (k-1) + k = k^2 := by
      cases k <;> simp
      ring
    omega
  unfold columns
  rw [← he, mul_sum]
  refine ⟨sum_le_sum (fun i _ => Nat.mul_div_le _ _), ?_⟩
  have hx : k*d = ∑ _i : Fin k, d := by simp
  rw [hx, ← sum_add_distrib]
  exact sum_le_sum fun i _ => by
    have := Nat.mod_add_div i.val d
    have := Nat.mod_lt i.val hd
    omega

/-- All columns of the evaluation matrix have the claimed common
factor. The triangular basis change has exactly the displayed determinant. -/
theorem evaluation_divisor (P : ℤ[X]) (hP : P ≠ 0) (v : Fin k → ℤ)
    (F : ℕ) (hF : ∀ i, (F : ℤ) ∣ P.eval (v i)) :
    (F : ℤ) ^ columns k P.natDegree ∣
      (Matrix.vandermonde v).det * P.leadingCoeff ^ columns k P.natDegree := by
  let d := P.natDegree
  let B (i : Fin k) := P ^ (i.val / d) * X ^ (i.val % d)
  have hdeg (i : Fin k) : (B i).natDegree = i.val := by
    unfold B
    rw [natDegree_mul_X_pow _ (pow_ne_zero _ hP), natDegree_pow]
    exact Nat.div_add_mod' _ _
  have hdiag : (Matrix.of fun i j : Fin k => (B j).coeff i.val).det =
      P.leadingCoeff ^ columns k d := by
    rw [Matrix.det_of_upperTriangular
      (Matrix.matrixOfPolynomials_blockTriangular B (fun i => (hdeg i).le)), columns,
      ← prod_pow_eq_pow_sum]
    apply prod_congr rfl
    intro i _
    rw [Matrix.of_apply]
    have hh : (B i).coeff i.val = (B i).leadingCoeff := by rw [leadingCoeff, hdeg]
    rw [hh]
    unfold B
    rw [leadingCoeff_mul, leadingCoeff_X_pow, mul_one, leadingCoeff_pow]
  have hb : (F : ℤ) ^ columns k d ∣
      (Matrix.of fun i j : Fin k => (B j).eval (v i)).det := by
    rw [Matrix.det_apply']
    apply Finset.dvd_sum
    intro σ _
    apply dvd_mul_of_dvd_right
    rw [columns, ← prod_pow_eq_pow_sum]
    apply prod_dvd_prod_of_dvd
    intro i _
    rw [Matrix.of_apply]
    unfold B
    rw [eval_mul, eval_pow]
    exact dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd (hF _) _) _
  rw [Matrix.eval_matrixOfPolynomials_eq_vandermonde_mul_matrixOfPolynomials v B
    (fun i => (hdeg i).le), Matrix.det_mul, hdiag] at hb
  exact hb

theorem aligned_divisor (v : Fin k → ℤ) (q : ℕ) (hq : ∀ i j, (q : ℤ) ∣ v j - v i) :
    (q : ℤ) ^ pairs k ∣ (Matrix.vandermonde v).det := by
  rw [Matrix.det_vandermonde, pairs, ← prod_pow_eq_pow_sum]
  apply prod_dvd_prod_of_dvd
  intro i _
  rw [← prod_const]
  exact prod_dvd_prod_of_dvd _ _ (fun j _ => hq i j)

/-- Combine the ordinary basis bound away from p with the full
contribution of each aligned pair at p, without double counting. -/
theorem determinant_divisor (hP : P ≠ 0) (hp : p.Prime)
    (v : Fin k → ℤ) (hF : ∀ i, (N.factorial : ℤ) ∣ P.eval (v i))
    (hq : ∀ i j, (p : ℤ) ^ (e+1) ∣ v j - v i) :
    (ordCompl[p] N.factorial) ^ columns k P.natDegree * (p ^ (e+1)) ^ pairs k ∣
      (Matrix.vandermonde v).det.natAbs * P.leadingCoeff.natAbs ^ columns k P.natDegree := by
  have hcop := hp.coprime_pow_of_not_dvd (m := e+1)
    (Nat.not_dvd_ordCompl hp (Nat.factorial_ne_zero N))
  apply ((hcop.pow_left _).pow_right _).mul_dvd_of_dvd_of_dvd
  · have hh := Int.natAbs_dvd_natAbs.mpr (evaluation_divisor P hP v N.factorial hF)
    rw [Int.natAbs_pow, Int.natAbs_natCast, Int.natAbs_mul, Int.natAbs_pow] at hh
    exact (pow_dvd_pow_of_dvd (Nat.ordCompl_dvd N.factorial p) _).trans hh
  · have hh := Int.natAbs_dvd_natAbs.mpr (aligned_divisor v (p ^ (e+1))
      (by intro i j; rw [Nat.cast_pow]; exact hq i j))
    rw [Int.natAbs_pow, Int.natAbs_natCast] at hh
    exact dvd_mul_of_dvd_left hh _

/-- The factor out front is independent of every witness and index. -/
def lowMass (P : ℤ[X]) := ∑ i ∈ range P.natDegree, (P.coeff i).natAbs
def heightFactor (P : ℤ[X]) := (2 * lowMass P + 1) ^ P.natDegree + 2

theorem eval_height (hd : 0 < P.natDegree) (hx : P.eval x ≠ 0) :
    x.natAbs ^ P.natDegree ≤ heightFactor P * (P.eval x).natAbs := by
  have hP : P ≠ 0 := by intro h; simp [h] at hx
  have hpos := Int.natAbs_pos.mpr hx
  unfold heightFactor
  by_cases hs : x.natAbs ≤ 2 * lowMass P + 1
  · have hh := Nat.pow_le_pow_left hs P.natDegree
    exact (hh.trans (Nat.le_add_right _ _)).trans (Nat.le_mul_of_pos_right _ hpos)
  have hx1 : 1 ≤ x.natAbs := by omega
  let L := ∑ i ∈ range P.natDegree, P.coeff i * x ^ i
  have hL : L.natAbs ≤ lowMass P * x.natAbs ^ (P.natDegree-1) := by
    have hh : L.natAbs ≤ ∑ i ∈ range P.natDegree, (P.coeff i * x ^ i).natAbs := by
      rw [← Nat.cast_le (α := ℤ), Int.natCast_natAbs, Nat.cast_sum]
      simp only [Int.natCast_natAbs]
      exact Finset.abs_sum_le_sum_abs _ _
    apply hh.trans
    unfold lowMass
    rw [sum_mul]
    apply sum_le_sum
    intro i hi
    rw [Int.natAbs_mul, Int.natAbs_pow]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right hx1 (by have := mem_range.mp hi; omega))
  have he : P.eval x = L + P.leadingCoeff * x ^ P.natDegree := by
    rw [eval_eq_sum_range, sum_range_succ]; rfl
  have hb : x.natAbs ^ P.natDegree ≤ (P.eval x).natAbs + L.natAbs := by
    have hh := Int.natAbs_sub_le (P.eval x) L
    rw [show P.eval x - L = P.leadingCoeff * x ^ P.natDegree by rw [he]; ring,
      Int.natAbs_mul, Int.natAbs_pow] at hh
    exact (Nat.le_mul_of_pos_left _ (Int.natAbs_pos.mpr (leadingCoeff_ne_zero.mpr hP))).trans hh
  have h2 : 2 * L.natAbs ≤ x.natAbs ^ P.natDegree := by
    apply (Nat.mul_le_mul_left 2 hL).trans
    rw [← mul_assoc, show x.natAbs ^ P.natDegree = x.natAbs * x.natAbs ^ (P.natDegree-1) from
      by rw [← pow_succ', Nat.sub_add_cancel hd]]
    exact Nat.mul_le_mul_right _ (by omega)
  rw [add_mul]
  omega

def diffFactor (P : ℤ[X]) (s : ℤ) := 2 ^ P.natDegree * heightFactor P * s.natAbs

theorem difference_bound (hd : 0 < P.natDegree) (hs : s ≠ 0) (hH : H ≤ N)
    (hx : ∃ i ≤ N+H, P.eval x = s * i.factorial)
    (hy : ∃ j ≤ N+H, P.eval y = s * j.factorial) :
    (x - y).natAbs ^ P.natDegree ≤ diffFactor P s * N.factorial * (2*N)^H := by
  have hw (z : ℤ) (hz : ∃ i ≤ N+H, P.eval z = s * i.factorial) :
      z.natAbs ^ P.natDegree ≤ heightFactor P * (s.natAbs * (N.factorial * (2*N)^H)) := by
    obtain ⟨i, hi, he⟩ := hz
    have hh := eval_height hd (show P.eval z ≠ 0 by rw [he]; exact mul_ne_zero hs (by exact_mod_cast Nat.factorial_ne_zero i))
    rw [he, Int.natAbs_mul, Int.natAbs_natCast] at hh
    have hf : i.factorial ≤ N.factorial * (2*N)^H := by
      apply (Nat.factorial_le hi).trans
      rw [← Nat.factorial_mul_ascFactorial]
      exact Nat.mul_le_mul_left _ ((Nat.ascFactorial_le_pow_add N H).trans
        (Nat.pow_le_pow_left (by omega) _))
    exact hh.trans (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hf))
  have hu : (x-y).natAbs ≤ 2 * max x.natAbs y.natAbs :=
    (Int.natAbs_sub_le _ _).trans (by omega)
  apply (Nat.pow_le_pow_left hu P.natDegree).trans
  have hm : (max x.natAbs y.natAbs) ^ P.natDegree ≤
      heightFactor P * (s.natAbs * (N.factorial * (2*N)^H)) := by
    rcases le_total x.natAbs y.natAbs with h | h
    · rw [max_eq_right h]; exact hw _ hy
    rw [max_eq_left h]; exact hw _ hx
  rw [mul_pow, diffFactor, mul_assoc, mul_assoc, mul_assoc]
  exact Nat.mul_le_mul_left _ hm

theorem determinant_upper {B : ℕ} (v : Fin k → ℤ)
    (h : ∀ i j, (v j - v i).natAbs ^ d ≤ B) :
    (Matrix.vandermonde v).det.natAbs ^ d ≤ B ^ pairs k := by
  rw [Matrix.det_vandermonde, pairs, ← prod_pow_eq_pow_sum]
  change Int.natAbsHom (∏ i : Fin k, ∏ j ∈ Ioi i, (v j - v i)) ^ d ≤ _
  rw [map_prod, ← Finset.prod_pow]
  apply prod_le_prod (fun _ _ => Nat.zero_le _)
  intro i _
  rw [map_prod, ← Finset.prod_pow, ← prod_const]
  exact prod_le_prod (fun _ _ => Nat.zero_le _) (fun j _ => h i j)

/-- Comparison in logarithms, separated from the arithmetic of the
distinguished prime. D is the number of pairs, c the column exponent. -/
private theorem scalar_balance {d k D c V R M W F A B : ℝ}
    (hd : 0 ≤ d) (hk : 0 ≤ k) (hR : 0 ≤ R) (hA : 0 ≤ A)
    (hlo : d*c ≤ D) (hhi : D ≤ d*c + k*d)
    (hl : c*R + D*W ≤ V + c*A) (hu : d*V ≤ D*(F+B))
    (hm : R ≤ M) :
    D * (R + d*W - F - A - B) ≤ k*d*M := by
  linarith only [mul_le_mul_of_nonneg_right hhi hR, mul_le_mul_of_nonneg_right hlo hA,
    mul_le_mul_of_nonneg_left hl hd, hu, mul_le_mul_of_nonneg_left hm (mul_nonneg hk hd)]

/-- A comparison valid for any k distinct witnesses in the short window
aligned at p. The logarithm of the p-free part is bounded by N log N. -/
theorem determinant_comparison (hP : P ≠ 0) (hp : p.Prime) (hs : s ≠ 0)
    (hn : 2 ≤ N) (hd : d = P.natDegree) (hd' : 0 < d) (hH : H ≤ N)
    (v : Fin k → ℤ) (hv : Function.Injective v)
    (hF : ∀ i, ∃ n, N ≤ n ∧ n ≤ N + H ∧ P.eval (v i) = s * n.factorial)
    (hq : ∀ i j, (p : ℤ) ^ (e+1) ∣ v j - v i) :
    (pairs k : ℝ) *
      (((d : ℝ) * (e+1) - (N.factorial.factorization p : ℝ)) * Real.log p -
        Real.log P.leadingCoeff.natAbs - Real.log (diffFactor P s) - H * Real.log (2 * N)) ≤
      k * (d : ℝ) * (N * Real.log N) := by
  subst d
  let R := ordCompl[p] N.factorial
  let A := P.leadingCoeff.natAbs
  let B := diffFactor P s
  let c := columns k P.natDegree
  let D := pairs k
  let V := (Matrix.vandermonde v).det.natAbs
  have hp0 := hp.pos
  have hv0 : 0 < V := Int.natAbs_pos.mpr (Matrix.det_vandermonde_ne_zero_iff.mpr hv)
  have ha0 : 0 < A := Int.natAbs_pos.mpr (leadingCoeff_ne_zero.mpr hP)
  have hf0 := Nat.factorial_pos N
  have hb0 : 0 < B := by
    have := Int.natAbs_pos.mpr hs
    unfold B diffFactor heightFactor
    positivity
  have hn0 : 0 < N := by omega
  have hR : p ^ N.factorial.factorization p * R = N.factorial :=
    Nat.ordProj_mul_ordCompl_eq_self N.factorial p
  have hr0 : 0 < R := Nat.pos_of_ne_zero (fun he => by rw [he, mul_zero] at hR; omega)
  have ht : ∀ i, (N.factorial : ℤ) ∣ P.eval (v i) := by
    intro i
    obtain ⟨n,hl,_,he⟩ := hF i
    rw [he]
    exact dvd_mul_of_dvd_right (Int.natCast_dvd_natCast.mpr (Nat.factorial_dvd_factorial hl)) _
  have hlow : R ^ c * (p ^ (e+1)) ^ D ≤ V * A ^ c :=
    Nat.le_of_dvd (by positivity) (determinant_divisor hP hp v ht hq)
  have hlow' := Real.log_le_log (by positivity : 0 < (R : ℝ)^c * ((p : ℝ)^(e+1))^D)
    (show (R : ℝ)^c * ((p : ℝ)^(e+1))^D ≤ (V : ℝ) * (A : ℝ)^c by exact_mod_cast hlow)
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow, Real.log_pow, Real.log_pow] at hlow'
  push_cast at hlow'
  have hu : V ^ P.natDegree ≤ (B * N.factorial * (2 * N)^H) ^ D := by
    have hw (i) : ∃ n ≤ N + H, P.eval (v i) = s * n.factorial := by
      obtain ⟨n,_,h,h'⟩ := hF i
      exact ⟨n,h,h'⟩
    exact determinant_upper v (fun i j => difference_bound hd' hs hH (hw j) (hw i))
  have hu' := Real.log_le_log (by positivity : 0 < (V : ℝ)^P.natDegree)
    (show (V : ℝ)^P.natDegree ≤ ((B : ℝ) * N.factorial * (2 * N : ℝ)^H)^D by exact_mod_cast hu)
  rw [Real.log_pow, Real.log_pow, Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity), Real.log_pow] at hu'
  have he : Real.log N.factorial =
      (N.factorial.factorization p : ℝ) * Real.log p + Real.log R := by
    calc
      _ = Real.log ((p : ℝ)^N.factorial.factorization p * R) := by
        congr 1; exact_mod_cast hR.symm
      _ = _ := by rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
  have hm : Real.log R ≤ (N : ℝ) * Real.log N := by
    rw [← Real.log_pow]
    have hr : R ≤ N.factorial := Nat.div_le_self _ _
    exact Real.log_le_log (by positivity) (by exact_mod_cast hr.trans (Nat.factorial_le_pow N))
  obtain ⟨hlc,huc⟩ := column_count k hd'
  have hh := scalar_balance (d := (P.natDegree : ℝ)) (k := (k : ℝ))
    (D := (D : ℝ)) (c := (c : ℝ)) (R := Real.log R) (A := Real.log A)
    (F := Real.log N.factorial) (B := Real.log B + H * Real.log (2 * N))
    (by positivity) (by positivity) (Real.log_natCast_nonneg R)
    (Real.log_natCast_nonneg A) (by exact_mod_cast hlc) (by exact_mod_cast huc)
    hlow' (by linarith only [hu']) hm
  change (D : ℝ) * (_ - Real.log A - Real.log B - _) ≤ _
  rw [he] at hh
  linarith only [hh]

/-- Only the first term of Legendre's formula is needed for the gain. -/
theorem first_valuation (hp : p.Prime) (N : ℕ) : N / p ≤ N.factorial.factorization p := by
  rw [Nat.factorization_factorial hp (show Nat.log p N < Nat.log p N + 2 by omega)]
  have hmem : 1 ∈ Finset.Ico 1 (Nat.log p N + 2) := by simp
  simpa only [pow_one] using Finset.single_le_sum (f := fun i : ℕ => N / p ^ i)
    (fun _ _ => Nat.zero_le _) hmem

/-- Take the largest separation exponent compatible with the
interpolation argument. Its gain over the determinant baseline
is linear in the window origin. -/
theorem select_depth (hp : p.Prime) (hd : 2 ≤ d) (hn : 2 * p * (d+2) ≤ N) :
    ∃ e : ℕ, (d-1)*e+2 ≤ N.factorial.factorization p ∧
      4 * (N : ℝ) ≤ (16 * p * d : ℝ) *
        (((d : ℝ) * (e+1) - (N.factorial.factorization p : ℝ)) * Real.log p) := by
  let E := N.factorial.factorization p
  let e := (E-2)/(d-1)
  have hlow : N / p ≤ E := first_valuation hp N
  have hp0 := hp.pos
  have hl : 2 ≤ E := ((Nat.le_div_iff_mul_le hp0).mpr (by nlinarith : 2*p ≤ N)).trans hlow
  have hlo : (d-1) * e ≤ E-2 := Nat.mul_div_le _ _
  have hup : E-2 < (d-1)*(e+1) := by
    rw [mul_comm]
    exact (Nat.div_lt_iff_lt_mul (by omega : 0 < d-1)).mp (Nat.lt_succ_self e)
  have he : (d-1)*(e+1) = d*e+d-(e+1) := by
    rw [Nat.sub_mul, one_mul, Nat.mul_add, Nat.mul_one]
  have hg : E + e ≤ d * (e+1) := by
    have := Nat.mul_le_mul_right (e+1) (show 1 ≤ d by omega)
    rw [one_mul, Nat.mul_add, Nat.mul_one] at this
    rw [Nat.mul_add, Nat.mul_one]
    omega
  have hE : N < p * (E+1) := by
    rw [mul_comm]; exact (Nat.div_lt_iff_lt_mul hp0).mp (by omega)
  have he' : N ≤ 2*p*d*e := by
    have h : E+1 ≤ d*e + (d+2) := by nlinarith only [hg]
    nlinarith only [hE, Nat.mul_le_mul_left p h, hn]
  have hlog : (1 : ℝ) / 2 ≤ Real.log p := by
    have h := Real.log_le_log (by norm_num : (0 : ℝ) < 2)
      (by exact_mod_cast hp.two_le : (2 : ℝ) ≤ p)
    linarith [Real.log_two_gt_d9]
  have hg' : (E : ℝ) + e ≤ (d : ℝ) * (e+1) := by exact_mod_cast hg
  have he'' : (N : ℝ) ≤ 2*p*d*(e : ℝ) := by exact_mod_cast he'
  have ht : (e : ℝ) / 2 ≤ ((d : ℝ)*(e+1)-E) * Real.log p := by
    apply le_trans (b := (e : ℝ) * Real.log p)
    · nlinarith [Nat.cast_nonneg (α := ℝ) e]
    exact mul_le_mul_of_nonneg_right (by linarith) (by linarith)
  refine ⟨e, by omega, ?_⟩
  change _ ≤ (16 * p * d : ℝ) * (((d : ℝ) * (e+1) - E) * Real.log p)
  linarith only [he'', mul_le_mul_of_nonneg_left ht (by positivity : 0 ≤ (16 * p * d : ℝ))]

/-- The extra contribution of the chosen prime wins against the
growth of the factorial in the window. -/
private theorem solve_pair_bound {L Z k D u G A B J : ℝ} (hL : 0 < L)
    (hZ : 0 < Z) (hk : 0 < k) (hD : 0 ≤ D)
    (hpair : 2*D+k = k^2)
    (hg : 4*Z ≤ L*G) (ha : L*(A+B) ≤ Z) (hj : L*J ≤ Z)
    (hm : D * (G-A-B-J) ≤ k*u*Z) :
    k ≤ 1 + 2 * u * L := by
  have hh : Z ≤ L * (G-A-B-J) := by linarith
  have hd : D * Z ≤ k * u * Z * L := by
    linarith only [mul_le_mul_of_nonneg_left hh hD, mul_le_mul_of_nonneg_right hm hL.le]
  have hdk : D ≤ k*u*L := (mul_le_mul_iff_left₀ hZ).mp (by linarith only [hd])
  apply (mul_le_mul_iff_right₀ hk).mp
  linarith only [hdk, hpair]

theorem class_count {L : ℕ} (hP : P ≠ 0) (hp : p.Prime) (hs : s ≠ 0)
    (hn : 64 ≤ N) (hd : d = P.natDegree) (hd' : 0 < d) (hL : 0 < L)
    (hH : H ≤ N) (hj : (L : ℝ) * (H * Real.log (2*N)) ≤ N)
    (ha : (L : ℝ) * (Real.log P.leadingCoeff.natAbs + Real.log (diffFactor P s)) ≤ N)
    (hg : 4 * (N : ℝ) ≤ L *
      (((d : ℝ) * (e+1) - (N.factorial.factorization p : ℝ)) * Real.log p))
    (S : Finset ℕ) (f : ℕ → ℤ)
    (hF : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ P.eval (f i) = s * i.factorial)
    (hq : ∀ i ∈ S, ∀ j ∈ S, (p : ℤ) ^ (e+1) ∣ f j - f i) :
    (S.card : ℝ) ≤ (1 + 2*(d : ℝ)*L) * Real.log N := by
  have hl := Brocard.Analytic.log_four_le_log_index hn
  by_cases hk : S.card = 0
  · rw [hk, Nat.cast_zero]; have : 0 < Real.log N := by linarith
    positivity
  let g := S.orderEmbOfFin rfl
  have hmem (i : Fin S.card) : g i ∈ S := S.orderEmbOfFin_mem rfl i
  let v (i : Fin S.card) := f (g i)
  have hinj : Function.Injective v := by
    intro i j hh
    have hi := hF _ (hmem i)
    have hj' := hF _ (hmem j)
    have he : s * (g i).factorial = s * ((g j).factorial : ℤ) :=
      hi.2.2.symm.trans ((congrArg (fun x => P.eval x) hh).trans hj'.2.2)
    apply g.injective
    exact (Nat.factorial_inj (by have := hi.1; omega : 1 < g i)).mp
      (by exact_mod_cast mul_left_cancel₀ hs he)
  have hh := determinant_comparison hP hp hs (by omega : 2 ≤ N) hd hd' hH v hinj
    (fun i => ⟨g i, hF _ (hmem i)⟩) (fun i j => hq _ (hmem i) _ (hmem j))
  have hnr : 0 < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hc : (S.card : ℝ) ≤ 1 + 2 * (d * Real.log N) * L := by
    apply solve_pair_bound (D := (pairs S.card : ℝ)) (by positivity) hnr (by positivity)
      (by positivity) (by exact_mod_cast pair_count S.card) hg ha hj
    linarith only [hh]
  linarith only [hc, hl]
open Brocard.Analytic

theorem admissible {L : ℕ} (hL : 0 < L) (hn : 64 ≤ N)
    (hw : (H : ℝ) ≤ N / (L * Real.log (2 * N))) :
    H ≤ N ∧ (L : ℝ) * (H * Real.log (2*N)) ≤ N := by
  have hn0 : 0 < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hl := (Brocard.Analytic.log_four_le_log_index hn).trans
    (Real.log_le_log hn0 (by linarith : (N : ℝ) ≤ 2*N))
  have hl' : 1 ≤ (L : ℝ) := by exact_mod_cast hL
  have hg : (1 : ℝ) ≤ L * Real.log (2 * N) := one_le_mul_of_one_le_of_one_le hl' (by linarith)
  have h := (le_div_iff₀ (by linarith : (0 : ℝ) < L * Real.log (2*N))).mp hw
  have ht : (H : ℝ) ≤ N := by linarith [mul_le_mul_of_nonneg_left hg (Nat.cast_nonneg H)]
  exact ⟨by exact_mod_cast ht, by linarith only [h]⟩

theorem Anchor.count (ha : Anchor P p) (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    ∃ L C : ℕ, 0 < L ∧ 0 < C ∧ WindowCount (Hit P s) L C := by
  classical
  let d := P.natDegree
  let L := 16 * p * d
  let C := (p * (d-1)) * (1+2*d*L)
  have hp := ha.1
  have hp0 := hp.pos
  have hd' : 2 ≤ d := hd
  have hd0 : 0 < d := by omega
  have hL : 0 < L := by unfold L; positivity
  have hP : P ≠ 0 := by intro h; simp [h] at hd
  obtain ⟨B,hB⟩ := exists_nat_gt
    ((L : ℝ)*(Real.log P.leadingCoeff.natAbs + Real.log (diffFactor P s)))
  let Y := B + 2 * p * (d+2)
  refine ⟨L, C + Y + 1, hL, Nat.succ_pos _, ?_⟩
  intro N H hn hw S hS
  have hl := Brocard.Analytic.log_four_le_log_index hn
  have hl0 : 0 < Real.log N := by linarith
  obtain ⟨hH, hj⟩ := admissible hL hn hw
  by_cases hN : Y ≤ N
  · have hsize : 2*p*(d+2) ≤ N := by unfold Y at hN; omega
    have hc : (L : ℝ)*(Real.log P.leadingCoeff.natAbs + Real.log (diffFactor P s)) ≤ N :=
      hB.le.trans (by exact_mod_cast (show B ≤ N by unfold Y at hN; omega))
    obtain ⟨e, he, hg⟩ := select_depth hp hd' hsize
    have hg' : 4 * (N : ℝ) ≤ (L : ℝ) *
        (((d : ℝ) * (e+1) - (N.factorial.factorization p : ℝ)) * Real.log p) := by
      simpa only [L, Nat.cast_mul, Nat.cast_ofNat] using hg
    have hx : ∀ i ∈ S, ∃ x : ℤ, P.eval x = s * i.factorial := fun i hi => (hS i hi).2.2
    choose! f hf using hx
    have hv (i : ℕ) (hi : i ∈ S) : (p : ℤ) ^ ((P.natDegree-1)*e+2) ∣ P.eval (f i) := by
      rw [hf i hi]
      apply dvd_mul_of_dvd_right
      have hh := (hp.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero N)).mpr he
      exact_mod_cast hh.trans (Nat.factorial_dvd_factorial (hS i hi).1)
    let c (i : ℕ) := (f i : ZMod (p ^ (e+1)))
    let R := S.image c
    have hcR : R.card ≤ p * (d - 1) := ha.residues S f hd hv
    have hmap : S.toSet.MapsTo c R := fun i hi => mem_image_of_mem c hi
    have hrow (r : ZMod (p ^ (e+1))) :
        ((S.filter fun i => c i = r).card : ℝ) ≤ (1+2*(d : ℝ)*L)*Real.log N := by
      apply class_count hP hp hs hn rfl hd0 hL hH hj hc hg' _ f
      · intro i hi
        have h := (mem_filter.mp hi).1
        exact ⟨(hS i h).1, (hS i h).2.1, hf i h⟩
      intro i hi j hj'
      have h : c i = c j := (mem_filter.mp hi).2.trans (mem_filter.mp hj').2.symm
      simpa only [Nat.cast_pow] using (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mp h
    calc
      _ = ∑ r ∈ R, ((S.filter fun i => c i = r).card : ℝ) := by
        rw [card_eq_sum_card_fiberwise hmap, Nat.cast_sum]
      _ ≤ ∑ _r ∈ R, (1+2*(d : ℝ)*L)*Real.log N := sum_le_sum (fun r _ => hrow r)
      _ = ((R.card * (1+2*d*L) : ℕ) : ℝ)*Real.log N := by
        rw [sum_const, nsmul_eq_mul]; push_cast; ring
      _ ≤ _ := by
        have hcc : R.card * (1+2*d*L) ≤ C := Nat.mul_le_mul_right _ hcR
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast (by omega : R.card * (1+2*d*L) ≤ C+Y+1))
          hl0.le
  · have hsub : S ⊆ Icc N (N+H) := fun i hi => mem_Icc.mpr ⟨(hS i hi).1, (hS i hi).2.1⟩
    have hh := card_le_card hsub
    rw [Nat.card_Icc] at hh
    exact (show (S.card : ℝ) ≤ ((C+Y+1 : ℕ) : ℝ) by exact_mod_cast (by omega : S.card ≤ C+Y+1)).trans
      (le_mul_of_one_le_right (by positivity) (by linarith))

theorem polynomial_local_count (P : ℤ[X]) (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    ∃ L C : ℕ, 0 < L ∧ 0 < C ∧ WindowCount (Hit P s) L C := by
  by_cases ha : ∃ p, Anchor P p
  · obtain ⟨p,hp⟩ := ha
    exact hp.count hd hs
  have hP : P ≠ 0 := by intro h; simp [h] at hd
  let B := 2*s.natAbs + 2*P.leadingCoeff.natAbs + 2
  refine ⟨1, B, by decide, by unfold B; omega, ?_⟩
  intro N H hn _ S hS
  have hsub : S ⊆ range B := by
    intro i hi
    by_contra h
    rw [mem_range] at h
    unfold B at h
    exact ha ((hS i hi).2.2.anchor hs hP (by omega) (by omega) (by omega))
  have hh := card_le_card hsub
  rw [card_range] at hh
  exact (show (S.card : ℝ) ≤ B by exact_mod_cast hh).trans (le_mul_of_one_le_right
    (by positivity) (by linarith [Brocard.Analytic.log_four_le_log_index hn]))

/-- Count successful positive indices, each with weight one regardless
of the number of witnesses. -/
noncomputable def indexCount (Q : ℕ → Prop) (X : ℝ) : ℝ := by
  classical
  exact (((Icc 1 ⌊X⌋₊).filter Q).card : ℝ)

variable {Q : ℕ → Prop} {K C : ℕ}

/-- One estimate per dyadic slab, including an arbitrary truncated last slab. -/
theorem window_prefix (hw : WindowCount Q K C) (hK : 0 < K) (ht : 6 ≤ t)
    (S : Finset ℕ) (hS : ∀ i ∈ S, i < 2 ^ t ∧ Q i) :
    (S.card : ℝ) ≤ 64 + ((K : ℝ) + 1) * C * (t : ℝ)^3 := by
  induction t, ht using Nat.le_induction generalizing S with
  | base =>
    have hsub : S ⊆ range 64 := fun i hi => mem_range.mpr (hS i hi).1
    exact (show (S.card : ℝ) ≤ 64 by
      exact_mod_cast (card_le_card hsub).trans (card_range _).le).trans
        (le_add_of_nonneg_right (by positivity))
  | succ k hk ih =>
    let U := S.filter fun n => n < 2 ^ k
    let V := S.filter fun n => ¬n < 2 ^ k
    have hU := ih U (fun n hn => ⟨(mem_filter.mp hn).2, (hS n (mem_filter.mp hn).1).2⟩)
    have hV := hw.slab hK (A := 2 ^ k) (Nat.pow_le_pow_right (by decide : 0 < 2) hk) V
      (fun i hi => by
        obtain ⟨hiS, hne⟩ := mem_filter.mp hi
        obtain ⟨hu, hm⟩ := hS i hiS
        rw [pow_succ'] at hu
        exact ⟨le_of_not_gt hne, hu, hm⟩)
    rw [slab_log_eq] at hV
    have hlog : slabLog k ≤ (k : ℝ) + 1 :=
      mul_le_of_le_one_right (by positivity) (by linarith [Real.log_two_lt_d9])
    have hlog' : 0 ≤ slabLog k := by unfold slabLog; positivity
    have hV' : (V.card : ℝ) ≤ ((K : ℝ)+1)*C*((k : ℝ)+1)^2 := by
      apply hV.trans
      calc
        _ ≤ (K*((k : ℝ)+1) + ((k : ℝ)+1)) * (C*((k : ℝ)+1)) := by
          gcongr
          exact le_add_of_nonneg_left (by positivity)
        _ = _ := by ring
    have hsplit : U.card + V.card = S.card := filter_card_add_filter_neg_card_eq_card _
    rw [← hsplit, Nat.cast_add, Nat.cast_succ]
    apply (add_le_add hU hV').trans
    have hcube : (k : ℝ)^3 + ((k : ℝ)+1)^2 ≤ ((k : ℝ)+1)^3 := by
      linarith [Nat.cast_nonneg (α := ℝ) k, sq_nonneg (k : ℝ)]
    linarith only [mul_le_mul_of_nonneg_left hcube
      (by positivity : 0 ≤ ((K : ℝ)+1)*C)]

theorem window_global (hw : WindowCount Q K C) (hK : 0 < K) :
    indexCount Q =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) := by
  classical
  apply IsBigO.of_bound (64 + 8 * ((K : ℝ)+1)*C)
  filter_upwards [eventually_ge_atTop (64 : ℝ)] with X hX
  have hx : 0 < X := by linarith
  have hl := Real.log_nonneg (by linarith : 1 ≤ X)
  obtain ⟨ht,hpow⟩ := real_dyadic_cutoff hX
  let t := ⌊Real.logb 2 X⌋₊ + 1
  have hle : ((t : ℕ) : ℝ) ≤ 2 * (1 + Real.log X) := by
    have hfl : (⌊Real.logb 2 X⌋₊ : ℝ) ≤ Real.logb 2 X :=
      Nat.floor_le (by rw [Real.logb]; positivity)
    conv_rhs at hfl => rw [Real.logb]
    rw [le_div_iff₀ (by positivity : 0 < Real.log 2)] at hfl
    unfold t
    rw [Nat.cast_add, Nat.cast_one]
    linarith [mul_le_mul_of_nonneg_left
      (show (1 : ℝ)/2 ≤ Real.log 2 by linarith [Real.log_two_gt_d9])
      (Nat.cast_nonneg ⌊Real.logb 2 X⌋₊)]
  rw [Real.norm_of_nonneg (by unfold indexCount; positivity : 0 ≤ indexCount Q X),
    Real.norm_of_nonneg (by positivity : 0 ≤ (1 + Real.log X)^3)]
  have hc : (1 : ℝ) ≤ (1 + Real.log X)^3 := one_le_pow₀ (by linarith)
  calc
    _ ≤ 64 + ((K : ℝ)+1)*C*(t : ℝ)^3 := by
      unfold indexCount
      apply window_prefix hw hK (by unfold t; omega)
      intro i hi
      obtain ⟨h, hq⟩ := mem_filter.mp hi
      have hu := (Nat.le_floor_iff hx.le).mp (mem_Icc.mp h).2
      exact ⟨by unfold t; exact_mod_cast hu.trans_lt hpow,hq⟩
    _ ≤ 64 + ((K : ℝ)+1)*C*(2 * (1 + Real.log X))^3 := by gcongr
    _ ≤ _ := by linarith only [hc]

/-- No assumption on the factorization, root multiplicities or bad primes of P. -/
theorem integral_polynomial_count (P : ℤ[X]) (hd : 2 ≤ P.natDegree) (hs : s ≠ 0) :
    indexCount (Hit P s) =O[atTop] (fun X : ℝ => (1 + Real.log X) ^ 3) := by
  obtain ⟨_,_,hK,_,hw⟩ := polynomial_local_count P hd hs
  exact window_global hw hK

end Brocard.PolynomialCount
