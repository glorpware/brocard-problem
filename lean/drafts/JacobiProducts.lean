import drafts.CrossResidueSieve

/-!
Claim E3.77, prime products. Given a quadratic sieve inequality on
products of distinct primes on two disjoint sides, the number of row
and column subsets is bounded by the sieve constant times two raised
to the binary rank of the prime rectangle.

Uncompiled draft. The only analytic input is the stated second moment.
The signs, their product law, rank and cardinalities use the actual
Jacobi symbols of the prime products.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Finset

/-- All products of exactly k distinct primes from P. -/
def products (P : Finset ℕ) (k : ℕ) : Finset ℕ :=
  (P.powersetCard k).image fun s => ∏ p ∈ s, p

/-- A binary row has a zero where the Jacobi symbol is one.
We use it only on prime pairs from different sides. -/
def code (Q : Finset ℕ) (p : ℕ) : Q → ZMod 2 :=
  fun q => if jacobiSym (q.val : ℤ) p = 1 then 0 else 1

/-- Rank will be the dimension of this span, using the prime columns in Q. -/
def rowSpace (P Q : Finset ℕ) : Submodule (ZMod 2) (Q → ZMod 2) :=
  Submodule.span (ZMod 2) (code Q '' (P : Set ℕ))

variable {P Q : Finset ℕ}

theorem products_card (hp : ∀ p ∈ P, p.Prime) (k : ℕ) :
    (products P k).card = P.card.choose k := by
  have hi : Set.InjOn (fun s : Finset ℕ => ∏ p ∈ s, p) ↑(P.powersetCard k) := by
    intro s hs t ht he
    have hs' := (mem_powersetCard.mp hs).1
    have ht' := (mem_powersetCard.mp ht).1
    have h := congrArg Nat.primeFactors he
    change (∏ p ∈ s, p).primeFactors = (∏ p ∈ t, p).primeFactors at h
    rwa [Nat.primeFactors_prod (fun p h => hp p (hs' h)),
      Nat.primeFactors_prod (fun p h => hp p (ht' h))] at h
  rw [products, card_image_of_injOn hi, card_powersetCard]

private def phase (x : ZMod 2) : ℝ := if x = 0 then 1 else -1

private theorem phase_add (x y : ZMod 2) : phase (x + y) = phase x * phase y := by
  have cases_two : ∀ z : ZMod 2, z = 0 ∨ z = 1 := by decide
  rcases cases_two x with rfl | rfl <;> rcases cases_two y with rfl | rfl <;>
    norm_num [phase, show (1 : ZMod 2) + 1 = 0 by decide]

private theorem phase_prime (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime)
    (hd : Disjoint P Q) {p : ℕ} (hm : p ∈ P) (q : Q) :
    phase (code Q p q) = (jacobiSym (q.val : ℤ) p : ℝ) := by
  have hqp : q.val.Coprime p := by
    apply (hq _ q.property).coprime_iff_not_dvd.mpr
    intro h
    have hne := disjoint_left.mp hd hm
    have he := (Nat.prime_dvd_prime_iff_eq (hq _ q.property) (hp _ hm)).mp h
    exact hne (he ▸ q.property)
  have hc : Int.gcd (q.val : ℤ) p = 1 := by rw [Int.gcd_natCast_natCast]; exact hqp.gcd_eq_one
  rcases jacobiSym.eq_one_or_neg_one hc with h | h <;> norm_num [phase, code, h]

private theorem phase_rows (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime)
    (hd : Disjoint P Q) (q : Q) {s : Finset ℕ} (hs : s ⊆ P) :
    phase ((∑ p ∈ s, code Q p) q) = (jacobiSym (q.val : ℤ) (∏ p ∈ s, p) : ℝ) := by
  induction s using Finset.induction_on with
  | empty => simp [phase]
  | @insert p s hn ih =>
    have hm := hs (mem_insert_self p s)
    have ht : s ⊆ P := fun _ h => hs (mem_insert_of_mem h)
    have he : (∏ x ∈ s, x) ≠ 0 := prod_ne_zero_iff.mpr fun x hx => (hp x (ht hx)).ne_zero
    rw [sum_insert hn, Pi.add_apply, phase_add, phase_prime hp hq hd hm, ih ht, prod_insert hn,
      jacobiSym.mul_right' _ (hp p hm).ne_zero he, Int.cast_mul]

private def colSign (b : Q → ZMod 2) (q : ℕ) : ℝ :=
  if h : q ∈ Q then phase (b ⟨q, h⟩) else 1

private theorem product_signs (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime)
    (hd : Disjoint P Q) {s t : Finset ℕ} (hs : s ⊆ P) (ht : t ⊆ Q) :
    ∏ q ∈ t, colSign (∑ p ∈ s, code Q p) q =
      (jacobiSym ((∏ q ∈ t, q : ℕ) : ℤ) (∏ p ∈ s, p) : ℝ) := by
  induction t using Finset.induction_on with
  | empty => simp
  | @insert q t hn ih =>
    have hm := ht (mem_insert_self q t)
    have hr : t ⊆ Q := fun _ h => ht (mem_insert_of_mem h)
    have hf : colSign (∑ p ∈ s, code Q p) q =
        (jacobiSym (q : ℤ) (∏ p ∈ s, p) : ℝ) := by
      rw [colSign, dif_pos hm]
      exact phase_rows hp hq hd ⟨q, hm⟩ hs
    rw [prod_insert hn, prod_insert hn, Nat.cast_mul, jacobiSym.mul_left, Int.cast_mul,
      hf, ih hr]

/-- The sieve bound is on squarefree integers. The dimension in the
conclusion is computed before forming any composite rows or columns. -/
theorem prime_product_rank (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime)
    (hd : Disjoint P Q) (k l : ℕ) (hl : l ≤ Q.card) {B : ℝ}
    (hsieve : ∀ c : ℕ → ℝ,
      ∑ d ∈ products P k, (∑ t ∈ products Q l, c t * (jacobiSym (t : ℤ) d : ℝ)) ^ 2 ≤
        B * ∑ t ∈ products Q l, (c t) ^ 2) :
    (P.card.choose k : ℝ) * Q.card.choose l ≤
      2 ^ Module.finrank (ZMod 2) (rowSpace P Q) * B := by
  classical
  let V := rowSpace P Q
  letI : Fintype V := Fintype.ofFinite V
  let pattern (d : ℕ) := ∑ p ∈ d.primeFactors, code Q p
  let row (d : ℕ) : V := if h : pattern d ∈ V then ⟨pattern d, h⟩ else 0
  let sign (b : V) (t : ℕ) := ∏ q ∈ t.primeFactors, colSign b.val q
  have hunit (b : V) (t : ℕ) : sign b t * sign b t = 1 := by
    dsimp only [sign]
    rw [← prod_mul_distrib]
    apply prod_eq_one
    intro q _
    by_cases h : q ∈ Q
    · rw [colSign, dif_pos h]
      unfold phase
      split <;> norm_num
    · simp [colSign, h]
  have hsign (d : ℕ) (hm : d ∈ products P k) (t : ℕ) (ht : t ∈ products Q l) :
      sign (row d) t = (jacobiSym (t : ℤ) d : ℝ) := by
    obtain ⟨s, hs, rfl⟩ := mem_image.mp hm
    obtain ⟨w, hw, rfl⟩ := mem_image.mp ht
    have hs' := (mem_powersetCard.mp hs).1
    have hw' := (mem_powersetCard.mp hw).1
    have hu : (∏ p ∈ s, p).primeFactors = s :=
      Nat.primeFactors_prod fun p h => hp p (hs' h)
    have hv : (∏ q ∈ w, q).primeFactors = w :=
      Nat.primeFactors_prod fun q h => hq q (hw' h)
    have hpat : pattern (∏ p ∈ s, p) = ∑ p ∈ s, code Q p := by
      simp only [pattern, hu]
    have hr : pattern (∏ p ∈ s, p) ∈ V := by
      rw [hpat]
      apply Submodule.sum_mem
      intro p h
      exact Submodule.subset_span ⟨p, hs' h, rfl⟩
    have he : (row (∏ p ∈ s, p)).val = ∑ p ∈ s, code Q p := by
      dsimp only [row]
      rw [dif_pos hr]
      exact hpat
    dsimp only [sign]
    rw [hv, he]
    exact product_signs hp hq hd hs' hw'
  have ht : (products Q l).Nonempty := by
    rw [← card_pos, products_card hq]
    exact Nat.choose_pos hl
  rw [← products_card hp, ← products_card hq]
  apply rank_of_sieve (products P k) (products Q l) ht row sign hunit
  intro c
  apply le_of_eq_of_le _ (hsieve c)
  apply sum_congr rfl
  intro d hm
  apply congrArg (fun x : ℝ => x ^ 2)
  apply sum_congr rfl
  intro t ht
  rw [hsign d hm t ht]

end Brocard.Draft.CrossResidue
