import Mathlib

/-!
Claim B8.11: suppose the k-element subsets of Q have at most 2^R signatures, each subset x
has W(signature of x, x) equal to the binomial coefficient C(P, j), and for each signature
y the sum of W(y, x)² over all subsets x is at most B. Then C(|Q|, k)·C(P, j)² ≤ 2^R·B.
That R is the binary rank of the symbol matrix and that W obeys these bounds are
assumptions.
-/

namespace Brocard.PrimeMatrix

/-- For one column product, a prescribed pattern of row signs also prescribes
the transposed Jacobi symbol on every squarefree row product. -/
theorem product_pattern (d : ℕ) (hd : Odd d) (s : Finset ℕ) (pattern : ℕ → ℤ)
    (hp : ∀ p ∈ s, p % 4 = 1)
    (hs : ∀ p ∈ s, jacobiSym (d : ℤ) p = pattern p) :
    jacobiSym ((∏ p ∈ s, p : ℕ) : ℤ) d = ∏ p ∈ s, pattern p := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert p s hmem ih =>
    rw [Finset.prod_insert hmem, Finset.prod_insert hmem, Nat.cast_mul, jacobiSym.mul_left]
    rw [jacobiSym.quadratic_reciprocity_one_mod_four (hp p (Finset.mem_insert_self ..)) hd,
      hs p (Finset.mem_insert_self ..)]
    rw [ih (fun q hq => hp q (Finset.mem_insert_of_mem hq))
      (fun q hq => hs q (Finset.mem_insert_of_mem hq))]

/-- Twisting each row product by its predicted sign gives a full-strength
correlation at every member of that signature class. -/
theorem aligned_sum {ι : Type*} (rows : Finset ι) (coeff entry : ι → ℤ)
    (halign : ∀ i ∈ rows, entry i = coeff i) (hsign : ∀ i ∈ rows, coeff i ^ 2 = 1) :
    (∑ i ∈ rows, coeff i * entry i) = (rows.card : ℤ) := by
  calc
    _ = ∑ _i ∈ rows, (1 : ℤ) := Finset.sum_congr rfl (fun i hi => by
      rw [halign i hi, ← pow_two, hsign i hi])
    _ = _ := by simp

/-- Sum the lower bounds from all signature classes and compare with the
second moment for each twist. The analytic large sieve supplies henergy. -/
theorem fiber_energy {α β : Type*} [DecidableEq β] (S : Finset α) (sig : α → β)
    (W : β → α → ℝ) (M B : ℝ)
    (hpeak : ∀ x ∈ S, W (sig x) x = M)
    (henergy : ∀ y ∈ S.image sig, (∑ x ∈ S, (W y x)^2) ≤ B) :
    (S.card : ℝ)*M^2 ≤ ((S.image sig).card : ℝ)*B := by
  classical
  have hf (y : β) (hy : y ∈ S.image sig) :
      (((S.filter (fun x => sig x = y)).card : ℕ) : ℝ)*M^2 ≤ B := by
    calc
      _ = ∑ _x ∈ S.filter (fun x => sig x = y), M^2 := by simp
      _ = ∑ x ∈ S.filter (fun x => sig x = y), (W y x)^2 :=
        Finset.sum_congr rfl (fun x hx => by
          obtain ⟨hxS, he⟩ := Finset.mem_filter.mp hx
          rw [← he, hpeak x hxS])
      _ ≤ ∑ x ∈ S, (W y x)^2 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) (by intros; positivity)
      _ ≤ B := henergy y hy
  have hc := congrArg (fun a : ℕ => (a : ℝ)) (Finset.card_eq_sum_card_image sig S)
  push_cast at hc
  calc
    _ = ∑ y ∈ S.image sig, (((S.filter (fun x => sig x = y)).card : ℕ) : ℝ)*M^2 := by
      rw [← Finset.sum_mul, ← hc]
    _ ≤ ∑ _y ∈ S.image sig, B := Finset.sum_le_sum hf
    _ = _ := by simp

/-- The binomial lower bound underlying the polynomial binary rank result.
The image-size hypothesis is the finite-field dimension bound; the
large-sieve input is left as the moment henergy. -/
theorem subset_rank_bound {α β : Type*} [DecidableEq β]
    (Q : Finset α) (P k j R : ℕ) (sig : Finset α → β)
    (W : β → Finset α → ℝ) {B : ℝ} (hB : 0 ≤ B)
    (hsize : ((Q.powersetCard k).image sig).card ≤ 2^R)
    (hpeak : ∀ x ∈ Q.powersetCard k, W (sig x) x = P.choose j)
    (henergy : ∀ y ∈ (Q.powersetCard k).image sig,
      (∑ x ∈ Q.powersetCard k, (W y x)^2) ≤ B) :
    (Q.card.choose k : ℝ) * (P.choose j : ℝ)^2 ≤ (2:ℝ)^R * B := by
  classical
  have hh := fiber_energy (Q.powersetCard k) sig W _ _ hpeak henergy
  rw [Finset.card_powersetCard] at hh
  exact hh.trans (mul_le_mul_of_nonneg_right (by exact_mod_cast hsize) hB)

end Brocard.PrimeMatrix
