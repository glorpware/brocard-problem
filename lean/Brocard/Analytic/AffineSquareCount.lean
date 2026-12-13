import Brocard.Analytic.ExplicitDyadicSum
import Brocard.Analytic.WeightedSignPacking
import Brocard.Arithmetic.KernelSize

/-!
Claim C7.4. The number of indices X/2 ≤ i < 2X for which s i!+a²
is a square is uniformly O((log X)²). We also allow an arbitrary
integer constant b and either sign of the nonzero multiplier s. One
actual root supplies a common reference for the entire window.
-/

namespace Brocard.Analytic.Affine

open Finset

variable {N H T i j p M : ℕ} {s b x y z : ℤ}

def Root (s b : ℤ) (i : ℕ) (x : ℤ) : Prop := x ^ 2 = s * i.factorial + b

def label (b z x : ℤ) := 2 * b * (x - z)

/-- The larger of the two valuations absorbs half of the total,
rounded up. This also covers zero factors. -/
theorem square_split (hp : p.Prime) {v : ℕ} (h : (p : ℤ) ^ v ∣ x * y) :
    (p : ℤ) ^ v ∣ x ^ 2 ∨ (p : ℤ) ^ v ∣ y ^ 2 := by
  by_cases hx : x = 0
  · left; simp [hx]
  by_cases hy : y = 0
  · right; simp [hy]
  have hxn := (Int.natAbs_pos.mpr hx).ne'
  have hyn := (Int.natAbs_pos.mpr hy).ne'
  have hv := Int.natAbs_dvd_natAbs.mpr h
  rw [Int.natAbs_pow, Int.natAbs_natCast, Int.natAbs_mul,
    hp.pow_dvd_iff_le_factorization (mul_ne_zero hxn hyn), Nat.factorization_mul hxn hyn,
    Finsupp.add_apply] at hv
  rw [← Int.natAbs_dvd_natAbs, ← Int.natAbs_dvd_natAbs, Int.natAbs_pow, Int.natAbs_natCast,
    Int.natAbs_pow, Int.natAbs_pow, hp.pow_dvd_iff_le_factorization (pow_ne_zero _ hxn),
    hp.pow_dvd_iff_le_factorization (pow_ne_zero _ hyn), Nat.factorization_pow,
    Nat.factorization_pow, Finsupp.smul_apply, Finsupp.smul_apply, smul_eq_mul, smul_eq_mul]
  omega

theorem Root.residue (hN : 4 ≤ N) (hi : N ≤ i) (hx : Root s b i x) :
    ((N.factorial / 4 : ℕ) : ℤ) ∣ x ^ 2 - b := by
  rw [hx, add_sub_cancel_right]
  apply dvd_mul_of_dvd_right
  exact Int.natCast_dvd_natCast.mpr ((Nat.div_dvd_of_dvd (Nat.dvd_factorial (by decide) hN)).trans
    (Nat.factorial_dvd_factorial hi))

/-- If q divides both x²−b and z²−b, either q divides 2b(x−z)
or q divides 2b(x+z), for a prime power q. Division by z is avoided. -/
theorem label_placement (hp : p ∈ T.primeFactors)
    (hx : (T : ℤ) ∣ x ^ 2 - b) (hz : (T : ℤ) ∣ z ^ 2 - b) :
    (fullBlock T p : ℤ) ∣ label b z x ∨ (fullBlock T p : ℤ) ∣ 2 * b * (x + z) := by
  let q := (fullBlock T p : ℤ)
  have hq : q ∣ T := Int.natCast_dvd_natCast.mpr (Nat.ordProj_dvd T p)
  have hdiff : q ∣ (x-z)*(x+z) := by
    rw [show (x-z)*(x+z) = (x^2-b) - (z^2-b) by ring]
    exact hq.trans (dvd_sub hx hz)
  have hh : (p : ℤ) ^ T.factorization p ∣ (x-z)*(x+z) := by
    simpa only [q, fullBlock, Nat.cast_pow] using hdiff
  have hh' : q ∣ (x-z)^2 ∨ q ∣ (x+z)^2 := by
    simpa only [q, fullBlock, Nat.cast_pow] using square_split (Nat.prime_of_mem_primeFactors hp) hh
  have hzb := hq.trans hz
  rcases hh' with h | h
  · left
    rw [show label b z x = z * ((x-z)*(x+z) - (x-z)^2) - 2 * (x-z) * (z^2-b) by
      unfold label; ring]
    exact dvd_sub (dvd_mul_of_dvd_right (dvd_sub hdiff h) _) (dvd_mul_of_dvd_right hzb _)
  · right
    rw [show 2*b*(x+z) = z * ((x+z)^2 - (x-z)*(x+z)) - 2 * (x+z) * (z^2-b) by ring]
    exact dvd_sub (dvd_mul_of_dvd_right (dvd_sub h hdiff) _) (dvd_mul_of_dvd_right hzb _)

theorem label_agreement (hx : (T : ℤ) ∣ x ^ 2 - b) (hy : (T : ℤ) ∣ y ^ 2 - b)
    (hz : (T : ℤ) ∣ z ^ 2 - b) :
    agreementProduct T (label b z x) (label b z y) ∣ (2 * b * (x - y)).natAbs := by
  apply Int.natCast_dvd.mp
  unfold agreementProduct
  rw [Nat.cast_prod]
  apply prod_dvd_of_coprime
  · intro p hp r hr hpr
    exact (Nat.coprime_pow_primes _ _ (Nat.prime_of_mem_primeFactors (mem_filter.mp hp).1)
      (Nat.prime_of_mem_primeFactors (mem_filter.mp hr).1) hpr).isCoprime
  intro p hp
  obtain ⟨hp', hxy⟩ := mem_filter.mp hp
  by_cases h : (fullBlock T p : ℤ) ∣ label b z x
  · rw [show 2*b*(x-y) = label b z x - label b z y by unfold label; ring]
    exact dvd_sub h (hxy.mp h)
  rw [show 2*b*(x-y) = 2*b*(x+z) - 2*b*(y+z) by ring]
  exact dvd_sub ((label_placement hp' hx hz).resolve_left h)
    ((label_placement hp' hy hz).resolve_left (mt hxy.mpr h))

theorem Root.align (hN : 4 ≤ N) (hi : N ≤ i) (hx : Root s b i x)
    (hz : ((N.factorial / 4 : ℕ) : ℤ) ∣ z ^ 2 - b) :
    ∃ w : ℤ, Root s b i w ∧ (fullBlock (N.factorial / 4) 2 : ℤ) ∣ label b z w := by
  rcases label_placement (two_mem_quarter hN) (hx.residue hN hi) hz with h | h
  · exact ⟨x, hx, h⟩
  exact ⟨-x, by unfold Root; rw [neg_sq, hx],
    by rw [show label b z (-x) = -(2*b*(x+z)) by unfold label; ring]; exact dvd_neg.mpr h⟩

theorem Root.distinct (hi : 1 < i) (hs : s ≠ 0) (hx : Root s b i x) (hy : Root s b j y)
    (hij : i ≠ j) : x - y ≠ 0 := by
  intro he
  have h : s * (i.factorial : ℤ) + b = s * (j.factorial : ℤ) + b := by
    rw [← hx, ← hy, sub_eq_zero.mp he]
  exact hij ((Nat.factorial_inj hi).mp (by exact_mod_cast mul_left_cancel₀ hs (add_right_cancel h)))

theorem Root.size {B : ℕ} (hm : s.natAbs ≤ M) (hb : b.natAbs ≤ M)
    (hx : Root s b i x) (hi : i.factorial ≤ B) :
    x ^ 2 ≤ 2 * (M : ℤ) * B := by
  have hs : s ≤ (M : ℤ) := by omega
  have hc : b ≤ (M : ℤ) := by omega
  have ht := Nat.factorial_pos i
  have hf : (i.factorial : ℤ) ≤ B := by omega
  have hB : (1 : ℤ) ≤ B := by omega
  rw [hx]
  calc
    _ ≤ (M : ℤ) * i.factorial + M := add_le_add (mul_le_mul_of_nonneg_right hs (by positivity)) hc
    _ ≤ (M : ℤ) * B + M * (B : ℤ) := add_le_add (by gcongr)
      (by simpa using mul_le_mul_of_nonneg_left hB (Int.natCast_nonneg M))
    _ = _ := by ring

theorem label_size (hN : 4 ≤ N) (hH : H ≤ N)
    (hi : N ≤ i) (hi' : i ≤ N + H) (hj : N ≤ j) (hj' : j ≤ N + H)
    (hx : Root s b i x) (hy : Root s b j y) (hm : s.natAbs ≤ M) (hb : b.natAbs ≤ M) :
    (2 * b * (x - y)).natAbs ^ 2 ≤ 128 * M ^ 3 * (N.factorial / 4) * (2 * N) ^ H := by
  let T := N.factorial / 4
  let B := 4 * (T * (2 * N) ^ H)
  have hw (j : ℕ) (hl : N ≤ j) (hu : j ≤ N + H) : j.factorial ≤ B := by
    have := Nat.mul_le_mul_left 4 (quarter_window hN hH hl hu)
    rw [four_mul_quarter_factorial (hN.trans hl)] at this
    exact this
  have hd : (x-y)^2 ≤ 8 * (M : ℤ) * B := by
    nlinarith only [sq_nonneg (x+y), hx.size hm hb (hw i hi hi'), hy.size hm hb (hw j hj hj')]
  have hbs : b^2 ≤ (M : ℤ)^2 := by
    rw [← sq_abs b, ← Int.natCast_natAbs]
    exact_mod_cast Nat.pow_le_pow_left hb 2
  have h : (((2*b*(x-y)).natAbs : ℤ) ^ 2) ≤ 128 * (M : ℤ) ^ 3 * T * (2*N : ℤ) ^ H := by
    rw [Int.natCast_natAbs, sq_abs, mul_pow, mul_pow]
    calc
      _ ≤ (2 : ℤ) ^ 2 * M ^ 2 * (8 * M * (B : ℤ)) := by gcongr
      _ = _ := by unfold B; push_cast; ring
  exact_mod_cast h

theorem affine_correlation (hN : 256 ≤ N)
    (hH : (H : ℝ) ≤ N / (10 * Real.log (2 * N)))
    (hi : N ≤ i) (hi' : i ≤ N + H) (hj : N ≤ j) (hj' : j ≤ N + H)
    (hij : i ≠ j) (hx : Root s b i x) (hy : Root s b j y)
    (hz : ((N.factorial / 4 : ℕ) : ℤ) ∣ z ^ 2 - b)
    (hs : s ≠ 0) (hb : b ≠ 0) (hm : s.natAbs ≤ M) (hm' : b.natAbs ≤ M)
    (hlog : Real.log M ≤ (N : ℝ) / 32) :
    blockCorrelation (N.factorial / 4) (label b z x) (label b z y) ≤ (N : ℝ) / 4 := by
  let T := N.factorial / 4
  let A := agreementProduct T (label b z x) (label b z y)
  have hn : 4 ≤ N := by omega
  obtain ⟨hw, hh⟩ := short_width (by omega : 64 ≤ N) hH
  have ht : 0 < T := quarter_factorial_pos hn
  have ha : 0 < A := Nat.pos_of_ne_zero (fun he => ht.ne' (by
    rw [← block_partition ht.ne' (label b z x) (label b z y)]; exact mul_eq_zero_of_left he _))
  have hd : A ∣ (2 * b * (x - y)).natAbs := label_agreement (hx.residue hn hi) (hy.residue hn hj) hz
  have hne := hx.distinct (by omega : 1 < i) hs hy hij
  have hpos : 0 < (2 * b * (x - y)).natAbs := Int.natAbs_pos.mpr
    (mul_ne_zero (mul_ne_zero (by decide) hb) hne)
  have hA := (Nat.pow_le_pow_left (Nat.le_of_dvd hpos hd) 2).trans
    (label_size hn hw hi hi' hj hj' hx hy hm hm')
  have hAr : (A : ℝ)^2 ≤ (2 : ℝ)^7 * (M : ℝ)^3 * T * (2 * N : ℝ)^H := by
    rw [show (2 : ℝ)^7 = 128 by norm_num]; exact_mod_cast hA
  have hM : 0 < M := (Int.natAbs_pos.mpr hs).trans_le hm
  have hN0 : 0 < N := by omega
  have hL := Real.log_le_log (by positivity) hAr
  rw [Real.log_pow, Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow, Real.log_pow] at hL
  push_cast at hL
  rw [correlation_as_log]
  change 2 * Real.log A - Real.log T ≤ _
  have hn' : 256 ≤ (N : ℝ) := by exact_mod_cast hN
  linarith only [hn', hL, hlog, hh, Real.log_two_lt_d9]

/-- The factor 2b clears all local losses at once. The proof does not
assume b is a square or a unit at any of the internal primes. -/
theorem affine_window (hN : 256 ≤ N) (hH : (H : ℝ) ≤ N / (10 * Real.log (2 * N)))
    (hs : s ≠ 0) (hb : b ≠ 0) (hm : s.natAbs ≤ M) (hm' : b.natAbs ≤ M)
    (hlog : Real.log M ≤ (N : ℝ) / 32) (S : Finset ℕ)
    (hS : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ x, Root s b i x) :
    (S.card : ℝ) ≤ 3 * Real.log N := by
  have hn : 4 ≤ N := by omega
  have hl := log_four_le_log_index (by omega : 64 ≤ N)
  obtain he | ⟨i, hi⟩ := S.eq_empty_or_nonempty
  · rw [he, card_empty, Nat.cast_zero]; linarith
  let T := N.factorial / 4
  obtain ⟨z, hz⟩ := (hS i hi).2.2
  have hr := hz.residue hn (hS i hi).1
  have hw (j : ℕ) : ∃ w : ℤ, j ∈ S → Root s b j w ∧ (fullBlock T 2 : ℤ) ∣ label b z w := by
    by_cases hj : j ∈ S
    · obtain ⟨hl, _, x, hx⟩ := hS j hj
      obtain ⟨w, ho⟩ := hx.align hn hl hr
      exact ⟨w, fun _ => ho⟩
    exact ⟨0, fun h => (hj h).elim⟩
  choose x hx using hw
  have hnr : 0 < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hgap : (N : ℝ) / 3 ≤ blockWeight T 2 - (N : ℝ) / 4 := by
    have := dyadic_weight_large hN
    unfold T
    linarith
  have hpack := weighted_sign_packing S T.primeFactors
    (fun j => blockSign T (label b z (x j))) (blockWeight T) 2 ((N : ℝ) / 4)
    (two_mem_quarter hn) (fun p _ => block_weight_nonneg T p)
    (by intro j _ p _; dsimp only [blockSign]; split <;> norm_num)
    (by intro j hj; exact if_pos (hx j hj).2)
    (by
      intro j hj k hk hjk
      exact affine_correlation hN hH (hS j hj).1 (hS j hj).2.1 (hS k hk).1 (hS k hk).2.1
        hjk (hx j hj).1 (hx k hk).1 hr hs hb hm hm' hlog)
    (by linarith)
  rw [block_mass] at hpack
  apply (mul_le_mul_iff_left₀ hnr).mp
  have hmT : Real.log T ≤ N * Real.log N := quarter_log_mass hn
  linarith only [hmT, hnr, hpack, mul_le_mul_of_nonneg_left hgap (Nat.cast_nonneg S.card)]

/-- Cover a factor-four interval with stride h+1. The hypotheses on S
allow arbitrary subsets of the interval, including open endpoints. -/
theorem affine_slab {A : ℕ} (hA : 256 ≤ A)
    (hs : s ≠ 0) (hb : b ≠ 0) (hm : s.natAbs ≤ M) (hm' : b.natAbs ≤ M)
    (hlog : Real.log M ≤ (A : ℝ) / 32) (S : Finset ℕ)
    (hS : ∀ i ∈ S, A ≤ i ∧ i < 4 * A ∧ ∃ x, Root s b i x) :
    (S.card : ℝ) ≤ 93 * (Real.log (4 * A)) ^ 2 := by
  let L := Real.log (4 * A)
  let h := ⌊(A : ℝ) / (10 * L)⌋₊
  let B := 3 * A / (h + 1) + 1
  let block (n : ℕ) := (n - A) / (h + 1)
  let start (r : ℕ) := A + (h + 1) * r
  have ha : (0 : ℝ) < A := by exact_mod_cast (show 0 < A by omega)
  have hl : 1 ≤ L := by
    have := (log_four_le_log_index (by omega : 64 ≤ A)).trans (Real.log_le_log ha
      (show (A : ℝ) ≤ 4 * A by linarith))
    unfold L; linarith
  have hl0 : 0 < L := by linarith
  have hfloor : (h : ℝ) ≤ A / (10 * L) := Nat.floor_le (by positivity)
  have hwidth : (A : ℝ) < 10 * L * ((h : ℝ) + 1) := by
    rw [mul_comm]
    exact (div_lt_iff₀ (by positivity : 0 < 10 * L)).mp (Nat.lt_floor_add_one _)
  have hB : (B : ℝ) ≤ 30 * L + 1 := by
    have hh : ((3 * A / (h + 1) : ℕ) : ℝ) * ((h : ℝ) + 1) ≤ 3 * A := by
      exact_mod_cast Nat.div_mul_le_self (3 * A) (h + 1)
    have hle := (mul_le_mul_iff_left₀ (show (0 : ℝ) < (h : ℝ) + 1 by positivity)).mp
      (hh.trans (by linarith only [hwidth] : 3 * (A : ℝ) ≤ 30 * L * (h + 1 : ℝ)))
    simpa [B] using add_le_add_left hle 1
  have hblock (n : ℕ) (hn : n ∈ S) :
      start (block n) ≤ n ∧ n ≤ start (block n) + h := by
    have hlo := (hS n hn).1
    have hdiv := Nat.mod_add_div (n - A) (h + 1)
    have hrem : (n - A) % (h + 1) < h + 1 := Nat.mod_lt (n - A) (Nat.succ_pos h)
    unfold start block
    omega
  have hmaps : S.toSet.MapsTo block (range B) := by
    intro n hn
    have hu := (hS n hn).2.1
    exact mem_range.mpr (Nat.lt_succ_iff.mpr (Nat.div_le_div_right (by omega : n - A ≤ 3 * A)))
  have hfiber (r : ℕ) : ((S.filter fun n => block n = r).card : ℝ) ≤ 3 * L := by
    let F := S.filter fun n => block n = r
    by_cases he : F.Nonempty
    · obtain ⟨n, hn⟩ := he
      obtain ⟨hnS, hnr⟩ := mem_filter.mp hn
      have hN : start r < 4 * A := by
        rw [← hnr]
        exact (hblock n hnS).1.trans_lt (hS n hnS).2.1
      have hlow : A ≤ start r := Nat.le_add_right _ _
      have hshort : (h : ℝ) ≤ start r / (10 * Real.log (2 * start r)) := by
        apply le_trans _ (admissible_mono (by omega : 64 ≤ A) hlow)
        apply hfloor.trans
        have h2 := Real.log_le_log (by positivity : 0 < 2 * (A : ℝ))
          (by linarith : 2 * (A : ℝ) ≤ 4 * A)
        have h2pos : 0 < Real.log (2 * A) := Real.log_pos (by
          have : 256 ≤ (A : ℝ) := by exact_mod_cast hA
          linarith)
        exact div_le_div_of_nonneg_left ha.le (by positivity) (by unfold L; linarith)
      have hc := affine_window (hA.trans hlow) hshort hs hb hm hm'
        (hlog.trans (by gcongr)) F (by
          intro j hj
          obtain ⟨hjS, hjr⟩ := mem_filter.mp hj
          rw [← hjr]
          exact ⟨(hblock j hjS).1, (hblock j hjS).2, (hS j hjS).2.2⟩)
      have hl' : Real.log (start r) ≤ L := Real.log_le_log
        (by exact_mod_cast (show 0 < start r by omega)) (by exact_mod_cast hN.le)
      exact hc.trans (mul_le_mul_of_nonneg_left hl' (by norm_num))
    · have hzero := not_nonempty_iff_eq_empty.mp he
      change (F.card : ℝ) ≤ _
      rw [hzero, card_empty, Nat.cast_zero]
      positivity
  calc
    _ = ∑ r ∈ range B, ((S.filter fun n => block n = r).card : ℝ) := by
      rw [card_eq_sum_card_fiberwise hmaps, Nat.cast_sum]
    _ ≤ ∑ _r ∈ range B, 3 * L := sum_le_sum (fun r _ => hfiber r)
    _ = (B : ℝ) * (3 * L) := by simp
    _ ≤ (30 * L + 1) * (3 * L) := mul_le_mul_of_nonneg_right hB (by positivity)
    _ ≤ 93 * L ^ 2 := by nlinarith

/-- A stronger uniform statement for any two nonzero integer coefficients.
The coefficient budget grows exponentially in X. -/
theorem affine_square_count {X : ℝ} (hX : 512 ≤ X)
    (hs : s ≠ 0) (hb : b ≠ 0)
    (hs' : (s.natAbs : ℝ) ≤ Real.exp (X / 64)) (hb' : (b.natAbs : ℝ) ≤ Real.exp (X / 64))
    (S : Finset ℕ) (hS : ∀ i ∈ S, X / 2 ≤ i ∧ (i : ℝ) < 2 * X ∧ ∃ x, Root s b i x) :
    (S.card : ℝ) ≤ 372 * (Real.log X) ^ 2 := by
  let A := ⌈X / 2⌉₊
  let M := max s.natAbs b.natAbs
  have ha : X / 2 ≤ A := Nat.le_ceil _
  have ha' : (A : ℝ) ≤ X := by
    have hu : (A : ℝ) < X / 2 + 1 := Nat.ceil_lt_add_one (by linarith)
    linarith
  have hA : 256 ≤ A := by exact_mod_cast (show 256 ≤ (A : ℝ) by linarith)
  have hM : 0 < M := (Int.natAbs_pos.mpr hs).trans_le (le_max_left _ _)
  have hlog : Real.log M ≤ (A : ℝ) / 32 := by
    apply le_trans _ (by linarith : X / 64 ≤ (A : ℝ) / 32)
    apply (Real.log_le_iff_le_exp (by positivity)).mpr
    simpa [M] using max_le hs' hb'
  apply (affine_slab hA hs hb (le_max_left _ _) (le_max_right _ _) hlog S ?_).trans
  · have hl : Real.log (4 * A) ≤ 2 * Real.log X := by
      have hh := Real.log_le_log (by linarith : (0 : ℝ) < 4 * A)
        (by nlinarith : 4 * (A : ℝ) ≤ X ^ 2)
      rw [Real.log_pow] at hh
      norm_num at hh
      exact hh
    have hh := pow_le_pow_left₀ (Real.log_nonneg (by linarith : 1 ≤ (4 : ℝ) * A)) hl 2
    linarith only [hh]
  · intro i hi
    obtain ⟨hl, hu, hx⟩ := hS i hi
    exact ⟨Nat.ceil_le.mpr hl, by exact_mod_cast (show (i : ℝ) < 4 * A by linarith), hx⟩

/-- In particular, this includes every positive s,a ≤ exp(X/1000).
No constant or onset in the bound depends on s or a. -/
theorem uniform_quadratic_factorial_count {X : ℝ} (hX : 512 ≤ X)
    {s a : ℕ} (hs : 1 ≤ s) (ha : 1 ≤ a)
    (hs' : (s : ℝ) ≤ Real.exp (X / 1000)) (ha' : (a : ℝ) ≤ Real.exp (X / 1000))
    (S : Finset ℕ) (hS : ∀ i ∈ S, X / 2 ≤ i ∧ (i : ℝ) < 2 * X ∧
      IsSquare (s * i.factorial + a ^ 2)) :
    (S.card : ℝ) ≤ 372 * (Real.log X) ^ 2 := by
  apply affine_square_count hX (s := (s : ℤ)) (b := ((a ^ 2 : ℕ) : ℤ)) (by omega)
    (by positivity)
  · rw [Int.natAbs_natCast]
    exact hs'.trans (Real.exp_le_exp.mpr (by linarith))
  · rw [Int.natAbs_natCast, Nat.cast_pow]
    apply (pow_le_pow_left₀ (Nat.cast_nonneg a) ha' 2).trans
    rw [sq, ← Real.exp_add, Real.exp_le_exp]
    linarith
  · intro i hi
    obtain ⟨hl, hu, hm⟩ := hS i hi
    obtain ⟨x, hx⟩ := (isSquare_iff_exists_sq _).mp hm
    exact ⟨hl, hu, x, by unfold Root; exact_mod_cast hx.symm⟩

/-- At zero discriminant the reference label is zero, so use the
factorial kernel itself. In the large range there are no hits. -/
theorem zero_constant_exclusion {X : ℝ} (hX : 2048 ≤ X)
    (hs : s ≠ 0) (hsize : (s.natAbs : ℝ) ≤ Real.exp (X / 64))
    (hi : X / 2 ≤ (i : ℝ)) (hx : Root s 0 i x) : False := by
  have he : IsSquare (s.natAbs * i.factorial) := by
    refine ⟨x.natAbs,?_⟩
    have h := congrArg Int.natAbs (show x^2 = s * i.factorial + 0 from hx)
    simpa only [add_zero,Int.natAbs_pow,Int.natAbs_mul,Int.natAbs_natCast,sq] using h.symm
  have hh := Brocard.Kernel.large_multiplier
    (by exact_mod_cast (show (1024 : ℝ) ≤ i by linarith)) (Int.natAbs_ne_zero.mpr hs) he
  have hs' := (Real.log_le_iff_le_exp (show (0 : ℝ) < s.natAbs by
    exact_mod_cast Int.natAbs_pos.mpr hs)).mpr hsize
  linarith

theorem affine_square_count_all {X : ℝ} (hX : 512 ≤ X) (hs : s ≠ 0)
    (hs' : (s.natAbs : ℝ) ≤ Real.exp (X / 64)) (hb' : (b.natAbs : ℝ) ≤ Real.exp (X / 64))
    (S : Finset ℕ) (hS : ∀ i ∈ S, X / 2 ≤ i ∧ (i : ℝ) < 2 * X ∧ ∃ x, Root s b i x) :
    (S.card : ℝ) ≤ 372 * (Real.log X) ^ 2 := by
  by_cases hb : b ≠ 0
  · exact affine_square_count hX hs hb hs' hb' S hS
  obtain rfl := not_ne_iff.mp hb
  have hsub : S ⊆ range 4096 := by
    intro i h
    obtain ⟨hl,hu,x,hx⟩ := hS i h
    have hsmall : X < 2048 :=
      lt_of_not_ge (fun hg => zero_constant_exclusion hg hs hs' hl hx)
    exact mem_range.mpr (by exact_mod_cast (show (i : ℝ) < 4096 by linarith))
  have hc : (S.card : ℝ) ≤ 4096 := by exact_mod_cast (card_le_card hsub).trans (card_range _).le
  have hl : 4 ≤ Real.log X := by
    have h := Real.log_le_log (by positivity : (0 : ℝ) < 2^9)
      (by norm_num; exact hX : (2 : ℝ)^9 ≤ X)
    rw [Real.log_pow] at h
    norm_num at h
    linarith [Real.log_two_gt_d9]
  nlinarith

/-- The bound for varying quadratics includes zero discriminant. -/
theorem quadratic_count {A B C s : ℤ} {X : ℝ} (hX : 512 ≤ X)
    (hs : 4*A*s ≠ 0)
    (hm : ((4*A*s).natAbs : ℝ) ≤ Real.exp (X / 64))
    (hd' : ((B^2 - 4*A*C).natAbs : ℝ) ≤ Real.exp (X / 64))
    (S : Finset ℕ) (hS : ∀ i ∈ S, X / 2 ≤ i ∧ (i : ℝ) < 2 * X ∧
      ∃ x : ℤ, A*x^2 + B*x + C = s*i.factorial) :
    (S.card : ℝ) ≤ 372 * (Real.log X) ^ 2 := by
  apply affine_square_count_all hX hs hm hd'
  intro i hi
  obtain ⟨hl, hu, x, hx⟩ := hS i hi
  refine ⟨hl, hu, 2*A*x+B, ?_⟩
  unfold Root
  linear_combination 4 * A * hx

end Brocard.Analytic.Affine
