import Brocard.Modular.FirstModulusLadder
import Mathlib.Data.Nat.ChineseRemainder

/-!
Claim B5.27. Let F = D s² be positive and divisible by 4, with D squarefree and
F < 4W′(W′+1). For each divisor d > 1 of D passing the projected square tests, take the
least Chinese remainder a modulo W′, using −1 at primes dividing d or where d is a
nonsquare, and 0 elsewhere. Then F+1 is a square exactly when some such d gives
F = 4a(a+1).
-/

namespace Brocard.Descent

open scoped Function

/-- At the ramified primes use divisibility, and elsewhere use the square class. -/
def upperBit (d p : ℕ) : Prop := p ∣ d ∨ ¬ IsSquare (d : ZMod p)

/-- Decide which sign to use at each selected prime. -/
scoped instance decidableUpperBit (d p : ℕ) : Decidable (upperBit d p) := by
  unfold upperBit
  infer_instance

/-- If p divides the lower factor, the upper factor is a nonzero square modulo p. -/
lemma not_upperBit_of_dvd_lower {a c d y p : ℕ} (hp : p.Prime) (hc : ¬p ∣ c)
    (hg : a + c ^ 2 = d * y ^ 2) (ha : p ∣ a) : ¬ upperBit d p := by
  letI : Fact p.Prime := ⟨hp⟩
  have hc' : (c : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff _ _).mp hc
  have he : (d : ZMod p) * y ^ 2 = (c : ZMod p) ^ 2 := by
    have hz := (ZMod.natCast_eq_zero_iff _ _).mpr ha
    simpa [hz] using congrArg (Nat.castRingHom (ZMod p)) hg.symm
  have hd : ¬p ∣ d := by
    intro h
    rw [(ZMod.natCast_eq_zero_iff _ _).mpr h, zero_mul] at he
    exact pow_ne_zero 2 hc' he.symm
  have hy : (y : ZMod p) ≠ 0 := by
    intro h
    simp [h] at he
    exact pow_ne_zero 2 hc' he.symm
  rintro (h | h)
  · exact hd h
  · exact h ((isSquare_mul_sq_iff hy).mp (he.symm ▸ IsSquare.sq (c : ZMod p)))

/-- If p divides the upper factor but avoids d, its test reduces to the class of d.
The complementary factor k may itself be divisible by p. -/
lemma firstRow_iff_of_dvd_upper {F a b c d k y p : ℕ} (hp : p.Prime) (hc : ¬p ∣ c)
    (hF : F ≠ 0) (he : F = a * b * k ^ 2) (hg : a + c ^ 2 = b)
    (hy : b = d * y ^ 2) (hb : p ∣ b) (hd : ¬p ∣ d) :
    firstRow F p ↔ ¬ IsSquare (d : ZMod p) := by
  letI : Fact p.Prime := ⟨hp⟩
  have hc' : (c : ZMod p) ≠ 0 := mt (ZMod.natCast_eq_zero_iff _ _).mp hc
  have ha : ¬p ∣ a := by
    intro h
    have hsum : p ∣ a + c ^ 2 := hg.symm ▸ hb
    exact hc (hp.dvd_of_dvd_pow ((Nat.dvd_add_iff_right h).mpr hsum))
  have hn : ¬p ∣ a * d := fun h => (hp.dvd_mul.mp h).elim ha hd
  have hprod : F = (a * d) * (y * k) ^ 2 := by rw [he, hy]; ring
  have hz : (a : ZMod p) + (c : ZMod p) ^ 2 = 0 := by
    simpa [(ZMod.natCast_eq_zero_iff _ _).mpr hb] using congrArg (Nat.castRingHom (ZMod p)) hg
  rw [firstRow_iff_of_not_dvd hp hF hprod hn, Nat.cast_mul, ← neg_mul,
    neg_eq_of_add_eq_zero_right hz, mul_comm, isSquare_mul_sq_iff hc']

/-- The selected odd row sends the whole prime power to one prescribed neighbor. -/
lemma firstRow_placement {F a b c d k y p : ℕ} (hp : p.Prime) (hc : ¬p ∣ c)
    (hF : F ≠ 0) (he : F = a * b * k ^ 2) (hg : a + c ^ 2 = b)
    (hy : b = d * y ^ 2) (hk : ¬p ∣ k) (hr : firstRow F p) :
    if upperBit d p then ordProj[p] F ∣ b else ordProj[p] F ∣ a := by
  have hdiv : ordProj[p] F ∣ a * b := by
    apply ((hp.coprime_iff_not_dvd.mpr hk).pow (F.factorization p) 2).dvd_of_dvd_mul_right
    rw [← he]
    exact Nat.ordProj_dvd F p
  split
  · rename_i h
    have ha : ¬p ∣ a := fun hpa => not_upperBit_of_dvd_lower hp hc (hg.trans hy) hpa h
    exact ((hp.coprime_iff_not_dvd.mpr ha).pow_left _).dvd_of_dvd_mul_left hdiv
  · rename_i h
    have hd : ¬p ∣ d := fun hpd => h (Or.inl hpd)
    have hb : ¬p ∣ b := fun hpb =>
      h (Or.inr ((firstRow_iff_of_dvd_upper hp hc hF he hg hy hpb hd).mp hr))
    exact ((hp.coprime_iff_not_dvd.mpr hb).pow_left _).dvd_of_dvd_mul_right hdiv

/-- Convert divisibility of a successor into the nonnegative representative of −1. -/
lemma modEq_pred_of_dvd_succ {q x : ℕ} (hq : 0 < q) (h : q ∣ x + 1) :
    x ≡ q - 1 [MOD q] := by
  apply Nat.ModEq.add_right_cancel' 1
  rw [Nat.sub_add_cancel hq]
  exact h.modEq_zero_nat.trans (dvd_refl q).zero_modEq_nat

/-- The least Chinese remainder for prime powers indexed by a finite set of primes. -/
def primePowerCRT (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime) (e r : ℕ → ℕ) : ℕ :=
  (Nat.chineseRemainderOfFinset r (fun p => p ^ e p) S
    (fun p h => pow_ne_zero _ (hS p h).ne_zero)
    (fun p hp q hq hne => Nat.coprime_pow_primes _ _ (hS p hp) (hS q hq) hne)).val

/-- A candidate below the product is determined by the individual prime-power residues. -/
lemma eq_primePowerCRT {x : ℕ} (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime) (e r : ℕ → ℕ)
    (hx : x < ∏ p ∈ S, p ^ e p) (hr : ∀ p ∈ S, x ≡ r p [MOD p ^ e p]) :
    x = primePowerCRT S hS e r := by
  let q := fun p => p ^ e p
  have hn : ∀ p ∈ S, q p ≠ 0 := fun p h => pow_ne_zero _ (hS p h).ne_zero
  have hc : Set.Pairwise S (Nat.Coprime on q) :=
    fun p hp l hl hne => Nat.coprime_pow_primes _ _ (hS p hp) (hS l hl) hne
  let C := Nat.chineseRemainderOfFinset r q S hn hc
  have hmod : x ≡ C.val [MOD ∏ p ∈ S, q p] := by
    rw [Nat.modEq_iff_dvd, Nat.cast_prod]
    exact Finset.prod_dvd_of_coprime (fun p hp l hl hne => (hc hp hl hne).isCoprime)
      (fun p hp => ((hr p hp).trans (C.prop p hp).symm).dvd)
  exact hmod.eq_of_lt_of_lt hx (Nat.chineseRemainderOfFinset_lt_prod r q hn hc)

/-- The predicted lower factor from the full blocks in W′. -/
def lowerCandidate (F d : ℕ) : ℕ :=
  primePowerCRT (firstPrimes F)
    (fun _ hp => Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1)
    F.factorization (fun p => if upperBit d p then ordProj[p] F - 1 else 0)

/-- Let F = 4a(a+1) > 0 and a+1 = d y². At each prime power in W′, prescribe −1 if p
divides d or d is a nonsquare modulo p, and 0 otherwise. If F < 4W′(W′+1), then d ≠ 1
and a is the least nonnegative Chinese remainder of these residues. -/
lemma lower_factor_eq_crt {F a d y : ℕ} (hF : 0 < F) (he : F = 4 * a * (a + 1))
    (hy : a + 1 = d * y ^ 2) (hsize : F < 4 * firstModulus F * (firstModulus F + 1)) :
    d ≠ 1 ∧ a = lowerCandidate F d := by
  have hstep : F = ladderStep a := he
  have hlt : a < firstModulus F :=
    ladderStep_strictMono.lt_iff_lt.mp (hstep.symm.trans_lt hsize)
  constructor
  · intro hd
    rw [hd, one_mul] at hy
    have hs := (isSquare_iff_exists_sq _).mpr ⟨y, hy⟩
    exact (not_le_of_gt hsize) (firstModulus_dvd_and_bound (a := a) (j := 1) hF hstep hs).2.1
  · unfold lowerCandidate
    apply eq_primePowerCRT _ _ _ _ hlt
    intro p hp
    obtain ⟨hpF, ho, hr⟩ := Finset.mem_filter.mp hp
    have hprime := Nat.prime_of_mem_primeFactors hpF
    have h2 := hprime.coprime_iff_not_dvd.mp ((Nat.coprime_primes hprime Nat.prime_two).mpr ho)
    have hp' : F = a * (a + 1) * 2 ^ 2 := by rw [he]; ring
    have h := firstRow_placement hprime hprime.not_dvd_one hF.ne' hp' (by simp) hy h2 hr
    by_cases hbit : upperBit d p
    · rw [if_pos hbit] at h ⊢
      exact modEq_pred_of_dvd_succ (Nat.ordProj_pos F p) h
    · rw [if_neg hbit] at h ⊢
      exact h.modEq_zero_nat

/-- The projected square tests at the odd primes dividing F. At a prime dividing d
the complementary part D/d supplies the test with a minus sign. -/
def passesRows (F D d : ℕ) : Prop :=
  ∀ p ∈ F.primeFactors, p ≠ 2 →
    (p ∣ d → IsSquare (-(↑(D / d) : ZMod p))) ∧
    (p ∣ D / d ∨ ¬ firstRow F p → IsSquare (d : ZMod p))

/-- Check only the odd prime divisors of F. -/
scoped instance decidablePassesRows (F D d : ℕ) : Decidable (passesRows F D d) := by
  unfold passesRows
  infer_instance

/-- The parity of every prime exponent determines the squarefree factor uniquely. -/
private lemma squarefree_part_unique {A B x y : ℕ} (hA : Squarefree A) (hB : Squarefree B)
    (hx : x ≠ 0) (hy : y ≠ 0) (he : A * x ^ 2 = B * y ^ 2) : A = B := by
  apply Nat.eq_of_factorization_eq hA.ne_zero hB.ne_zero
  intro p
  have ha := hA.natFactorization_le_one p
  have hb := hB.natFactorization_le_one p
  have h := congrArg (fun z : ℕ => z.factorization p) he
  simp only [Nat.factorization_mul hA.ne_zero (pow_ne_zero 2 hx),
    Nat.factorization_mul hB.ne_zero (pow_ne_zero 2 hy), Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul] at h
  omega

/-- Split the squarefree part along two coprime factors. The extra square may share
primes with either factor. -/
lemma coprime_squarefree_parts {F D s a b k : ℕ} (hF : 0 < F)
    (hs : F = D * s ^ 2) (hD : Squarefree D) (he : F = a * b * k ^ 2)
    (hcop : a.Coprime b) :
    ∃ c d x y : ℕ, D = c * d ∧ d ≠ 0 ∧ a = c * x ^ 2 ∧ b = d * y ^ 2 := by
  have ha : 0 < a := Nat.pos_of_ne_zero (by rintro rfl; simp [he] at hF)
  have hb : 0 < b := Nat.pos_of_ne_zero (by rintro rfl; simp [he] at hF)
  have hk : 0 < k := Nat.pos_of_ne_zero (by rintro rfl; simp [he] at hF)
  have hs0 : s ≠ 0 := by rintro rfl; simp [hs] at hF
  obtain ⟨c, x, _, hx, hc, hcf⟩ := Nat.sq_mul_squarefree_of_pos ha
  obtain ⟨d, y, hd, hy, hd', hdf⟩ := Nat.sq_mul_squarefree_of_pos hb
  have hx' : a = c * x ^ 2 := by rw [mul_comm, hc]
  have hy' : b = d * y ^ 2 := by rw [mul_comm, hd']
  have hcd : c.Coprime d :=
    (hcop.of_dvd_left (show c ∣ a from ⟨_, hx'⟩)).of_dvd_right (show d ∣ b from ⟨_, hy'⟩)
  refine ⟨c, d, x, y, ?_, hd.ne', hx', hy'⟩
  apply squarefree_part_unique hD ((Nat.squarefree_mul hcd).mpr ⟨hcf, hdf⟩) hs0
    (show k * x * y ≠ 0 by positivity)
  rw [← hs, he, hy', hx']
  ring

/-- With D = cd and a = cx², reduction at p dividing d forces −c to be square. -/
private lemma negative_complement_square {a c d x y p : ℕ} (hp : p.Prime)
    (hx : a = c * x ^ 2) (hy : a + 1 = d * y ^ 2) (hd : p ∣ d) :
    IsSquare (-(c : ZMod p)) := by
  letI : Fact p.Prime := ⟨hp⟩
  have hz : (c : ZMod p) * x ^ 2 + 1 = 0 := by
    rw [hx] at hy
    simpa [(ZMod.natCast_eq_zero_iff _ _).mpr hd] using congrArg (Nat.castRingHom (ZMod p)) hy
  have hn : (x : ZMod p) ≠ 0 := by intro h; simp [h] at hz
  apply (isSquare_mul_sq_iff hn).mp
  rw [neg_mul, neg_eq_of_add_eq_zero_right hz]
  exact IsSquare.one

/-- The split of a genuine solution passes every projected row. -/
private lemma split_passesRows {F a c d x y : ℕ} (hF : 0 < F) (he : F = 4 * a * (a + 1))
    (hd : d ≠ 0) (hx : a = c * x ^ 2) (hy : a + 1 = d * y ^ 2) :
    passesRows F (c * d) d := by
  intro p hp ho
  rw [Nat.mul_div_cancel _ (Nat.pos_of_ne_zero hd)]
  have hprime := Nat.prime_of_mem_primeFactors hp
  refine ⟨negative_complement_square hprime hx hy, ?_⟩
  intro h
  by_contra hn
  have hlow : ¬p ∣ a := fun hpa =>
    not_upperBit_of_dvd_lower hprime hprime.not_dvd_one (by simpa using hy) hpa (Or.inr hn)
  have hnc : ¬p ∣ c := fun hpc => hlow (dvd_trans hpc (show c ∣ a from ⟨_, hx⟩))
  have hnd : ¬p ∣ d := by
    intro hpd
    exact hn (by rw [(ZMod.natCast_eq_zero_iff _ _).mpr hpd]; exact IsSquare.zero)
  have h2 := (Nat.coprime_primes hprime Nat.prime_two).mpr ho
  have hb : p ∣ a + 1 := by
    have hdiv := Nat.dvd_of_mem_primeFactors hp
    rw [he] at hdiv
    exact ((h2.pow_right 2).mul_right (hprime.coprime_iff_not_dvd.mpr hlow)).dvd_of_dvd_mul_left
      hdiv
  have hprod : F = a * (a + 1) * 2 ^ 2 := by rw [he]; ring
  exact (h.resolve_left hnc)
    ((firstRow_iff_of_dvd_upper hprime hprime.not_dvd_one hF.ne' hprod (by simp) hy hb hnd).mpr hn)

/-- Let F = D s² be positive and divisible by 4, with D squarefree and
F < 4W′(W′+1). For each divisor d > 1 of D passing the projected square tests, take the
least Chinese remainder a modulo W′, using −1 at primes dividing d or where d is a
nonsquare, and 0 elsewhere. Then F+1 is a square exactly when some such d gives
F = 4a(a+1). -/
theorem square_iff_projected_crt {F D s : ℕ} (hF : 0 < F) (h4 : 4 ∣ F)
    (hs : F = D * s ^ 2) (hD : Squarefree D)
    (hsize : F < 4 * firstModulus F * (firstModulus F + 1)) :
    IsSquare (F + 1) ↔ ∃ d ∈ D.divisors, 1 < d ∧ passesRows F D d ∧
      F = 4 * lowerCandidate F d * (lowerCandidate F d + 1) := by
  constructor
  · intro h
    obtain ⟨m, hm⟩ := h.exists_sq
    have heven : Even F := even_iff_two_dvd.mpr (dvd_trans (by decide : 2 ∣ 4) h4)
    have hodd : Odd (m ^ 2) := hm ▸ heven.add_one
    obtain ⟨a, ha⟩ := (Nat.odd_pow_iff (by decide : 2 ≠ 0)).mp hodd
    have he : F = ladderStep a := Nat.add_right_cancel (hm.trans (by rw [ha, ladderStep_add_one]))
    have he' : F = a * (a + 1) * 2 ^ 2 := by rw [he]; unfold ladderStep; ring
    obtain ⟨c, d, x, y, hcd, hd, hx, hy⟩ := coprime_squarefree_parts hF hs hD he' (by simp)
    obtain ⟨hne, hcrt⟩ := lower_factor_eq_crt hF he hy hsize
    have hdD : d ∣ D := by rw [hcd]; exact dvd_mul_left _ _
    refine ⟨d, Nat.mem_divisors.mpr ⟨hdD, hD.ne_zero⟩, by omega, ?_, ?_⟩
    · rw [hcd]
      exact split_passesRows hF he hd hx hy
    · rw [← hcrt]
      exact he
  · rintro ⟨d, _, _, _, he⟩
    exact (isSquare_iff_exists_sq _).mpr
      ⟨2 * lowerCandidate F d + 1, (congrArg (· + 1) he).trans (ladderStep_add_one _)⟩

end Brocard.Descent
