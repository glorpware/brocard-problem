import drafts.JacobiProducts

/-!
Claim E3.78, quantitative step. For rows and columns on two prime
intervals, form products with log budget H. If the intervals are
sufficiently dense and the restricted quadratic sieve has the stated
constant, the rank is at least the indicated power of n.

Uncompiled draft. X and Y here are logarithms of the two interval
endpoints, A is the logarithmic loss per chosen prime and E the extra
logarithmic cost of the sieve. The two losses A, B may be distinct
in the helper lemma used in E3.117. Prime distribution, the sieve estimate
and their asymptotic onsets are required inputs.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Finset Real

/-- If there are at least k exp(a) choices, there are at least exp(ka)
unordered k-subsets. This includes k = 0. -/
private theorem choose_exp (D k : ℕ) {a : ℝ} (ha : 0 ≤ a)
    (h : (k : ℝ) * exp a ≤ D) : exp ((k : ℝ) * a) ≤ D.choose k := by
  rw [exp_nat_mul]
  induction k generalizing D with
  | zero => simp
  | succ k ih =>
    have he := one_le_exp ha
    cases D with
    | zero =>
      have hp : (0 : ℝ) < ((k + 1 : ℕ) : ℝ) * exp a := by positivity
      rw [Nat.cast_zero] at h
      exact (not_le_of_gt hp h).elim
    | succ D =>
      rw [Nat.cast_succ, Nat.cast_succ] at h
      have hh := ih D (by linarith)
      have hd : ((D : ℝ) + 1) * D.choose k =
          ((D + 1).choose (k + 1) : ℝ) * ((k : ℝ) + 1) := by
        exact_mod_cast Nat.succ_mul_choose_eq D k
      have hm := mul_le_mul h hh (pow_nonneg (exp_pos a).le k) (by positivity)
      rw [hd] at hm
      apply le_of_mul_le_mul_right _ (show (0 : ℝ) < (k : ℝ) + 1 by positivity)
      rw [pow_succ]
      linarith only [hm]

/-- At most one endpoint logarithm is lost by taking an integer number of primes. -/
private theorem floor_loss {X A H : ℝ} (hx : 0 < X) (ha : 0 ≤ A) (hh : 0 ≤ H) :
    H - X - A / X * H ≤ (⌊H / X⌋₊ : ℝ) * (X - A) := by
  have hlo := (div_lt_iff₀ hx).mp (Nat.lt_floor_add_one (H / X))
  have hhi := mul_le_mul_of_nonneg_right (Nat.floor_le (div_nonneg hh hx.le)) ha
  rw [show H / X * A = A / X * H by ring] at hhi
  linarith

variable {P Q : Finset ℕ}

/-- The restriction of the real character second moment to the two product sets. -/
def SieveAt (P Q : Finset ℕ) (k l : ℕ) (B : ℝ) : Prop :=
  ∀ c : ℕ → ℝ,
    ∑ d ∈ products P k, (∑ t ∈ products Q l, c t * (jacobiSym (t : ℤ) d : ℝ)) ^ 2 ≤
      B * ∑ t ∈ products Q l, (c t) ^ 2

/-- A finite rank inequality with unequal prime costs and both floor losses. -/
theorem logarithmic_rank_unequal (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime)
    (hd : Disjoint P Q) {X Y A B H E : ℝ} (hx : 0 < X) (hy : 0 < Y)
    (ha : 0 ≤ A) (hb : 0 ≤ B) (hh : 0 ≤ H) (hax : A ≤ X) (hby : B ≤ Y)
    (hm : (⌊H / X⌋₊ : ℝ) * exp (X - A) ≤ P.card)
    (ht : (⌊H / Y⌋₊ : ℝ) * exp (Y - B) ≤ Q.card)
    (hs : SieveAt P Q ⌊H / X⌋₊ ⌊H / Y⌋₊ (exp (H + E))) :
    (1 - A / X - B / Y) * H - E - X - Y ≤
      (Module.finrank (ZMod 2) (rowSpace P Q) : ℝ) * log 2 := by
  let k := ⌊H / X⌋₊
  let l := ⌊H / Y⌋₊
  let r := Module.finrank (ZMod 2) (rowSpace P Q)
  have hl : l ≤ Q.card := by
    have hc : (l : ℝ) ≤ Q.card :=
      (le_mul_of_one_le_right (Nat.cast_nonneg _) (one_le_exp (sub_nonneg.mpr hby))).trans ht
    exact_mod_cast hc
  have hu : (k : ℝ) * (X - A) + l * (Y - B) ≤ (r : ℝ) * log 2 + (H + E) := by
    apply exp_le_exp.mp
    calc
      _ = exp ((k : ℝ) * (X - A)) * exp ((l : ℝ) * (Y - B)) := exp_add _ _
      _ ≤ (P.card.choose k : ℝ) * Q.card.choose l :=
        mul_le_mul (choose_exp _ _ (sub_nonneg.mpr hax) hm)
          (choose_exp _ _ (sub_nonneg.mpr hby) ht) (exp_pos _).le (by positivity)
      _ ≤ 2 ^ r * exp (H + E) := prime_product_rank hp hq hd k l hl hs
      _ = _ := by rw [exp_add ((r : ℝ) * log 2), exp_nat_mul, exp_log (by norm_num : (0 : ℝ) < 2)]
  dsimp only [k, l, r] at hu
  linarith only [hu, floor_loss hx ha hh, floor_loss hy hb hh]

/-- A finite rank inequality with both floor losses retained. -/
theorem logarithmic_rank (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime)
    (hd : Disjoint P Q) {X Y A H E : ℝ} (hx : 0 < X) (hy : 0 < Y)
    (ha : 0 ≤ A) (hh : 0 ≤ H) (hax : A ≤ X) (hay : A ≤ Y)
    (hm : (⌊H / X⌋₊ : ℝ) * exp (X - A) ≤ P.card)
    (ht : (⌊H / Y⌋₊ : ℝ) * exp (Y - A) ≤ Q.card)
    (hs : SieveAt P Q ⌊H / X⌋₊ ⌊H / Y⌋₊ (exp (H + E))) :
    (1 - A / X - A / Y) * H - E - X - Y ≤
      (Module.finrank (ZMod 2) (rowSpace P Q) : ℝ) * log 2 :=
  logarithmic_rank_unequal hp hq hd hx hy ha ha hh hax hay hm ht hs

/-- In the power application take τ strictly between zero and one quarter.
The explicit margin packages the fixed choices of density and sieve losses. -/
theorem dyadic_rank (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime)
    (hd : Disjoint P Q) {n X Y A E τ : ℝ} (hn : 1 < n) (hx : 0 < X) (hy : 0 < Y)
    (ha : 0 ≤ A) (hax : A ≤ X) (hay : A ≤ Y)
    (hm : (⌊n ^ τ * log n / X⌋₊ : ℝ) * exp (X - A) ≤ P.card)
    (ht : (⌊n ^ τ * log n / Y⌋₊ : ℝ) * exp (Y - A) ≤ Q.card)
    (hs : SieveAt P Q ⌊n ^ τ * log n / X⌋₊ ⌊n ^ τ * log n / Y⌋₊ (exp (n ^ τ * log n + E)))
    (hcost : X + Y ≤ n ^ τ) (hsieve : E ≤ n ^ τ * ((1 - A / X - A / Y) * log n - 1 - log 2)) :
    n ^ τ ≤ (Module.finrank (ZMod 2) (rowSpace P Q) : ℝ) := by
  have hpos : 0 ≤ n ^ τ * log n :=
    mul_nonneg (rpow_nonneg (by linarith) _) (log_pos hn).le
  have h := logarithmic_rank hp hq hd hx hy ha hpos hax hay hm ht hs
  apply le_of_mul_le_mul_right _ (log_pos (by norm_num : (1 : ℝ) < 2))
  linarith only [hsieve, hcost, h]

end Brocard.Draft.CrossResidue
