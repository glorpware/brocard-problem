import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.Squarefree
import Mathlib.Algebra.Group.Int.Even
import Mathlib.Data.Fintype.Parity

/-!
Claim B5.24. Write a positive integer F as D s² with D squarefree. For a prime p, let e
be its exponent in F. Then e is odd or −F/p^e is a nonsquare modulo p exactly when
p divides D or −D is a nonsquare modulo p.
-/

namespace Brocard.Descent

/-- Select a prime by its exponent and the residue of the complementary factor.
The product of the selected odd prime powers in F is the modulus W′. -/
def firstRow (F p : ℕ) : Prop :=
  Odd (F.factorization p) ∨ ¬ IsSquare (-(↑(ordCompl[p] F) : ZMod p))

/-- Positive moduli use finite enumeration. The zero-modulus case uses the
integer square test so the decision procedure is defined for all inputs. -/
scoped instance decidableSquareMod : ∀ p : ℕ, DecidablePred (IsSquare : ZMod p → Prop)
  | 0 => inferInstanceAs (DecidablePred (IsSquare : ℤ → Prop))
  | _ + 1 => Fintype.IsSquare.decidablePred

/-- Decide block selection using only natural arithmetic and a residue calculation. -/
scoped instance decidableFirstRow (F p : ℕ) : Decidable (firstRow F p) := by
  unfold firstRow
  infer_instance

/-- Multiplication by a nonzero square preserves the square class. -/
lemma isSquare_mul_sq_iff {K : Type*} [Field K] {x y : K} (hy : y ≠ 0) :
    IsSquare (x * y ^ 2) ↔ IsSquare x := by
  constructor
  · intro h
    have hs := h.div (IsSquare.sq y)
    rwa [mul_div_cancel_right₀ _ (pow_ne_zero 2 hy)] at hs
  · exact fun h => h.mul (IsSquare.sq y)

/-- The test is unchanged by any nonzero square factor, even one divisible by p. -/
lemma firstRow_mul_sq_iff {a s p : ℕ} (hp : p.Prime) (ha : a ≠ 0) (hs : s ≠ 0) :
    firstRow (a * s ^ 2) p ↔ firstRow a p := by
  letI : Fact p.Prime := ⟨hp⟩
  have hn : (↑(ordCompl[p] s) : ZMod p) ≠ 0 :=
    mt (ZMod.natCast_eq_zero_iff _ _).mp (Nat.not_dvd_ordCompl hp hs)
  have he : Odd ((a * s ^ 2).factorization p) ↔ Odd (a.factorization p) := by
    rw [Nat.factorization_mul ha (pow_ne_zero 2 hs), Nat.factorization_pow,
      Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul, Nat.odd_iff, Nat.odd_iff]
    omega
  unfold firstRow
  rw [he, Nat.ordCompl_mul, pow_two s, Nat.ordCompl_mul, ← pow_two (ordCompl[p] s),
    Nat.cast_mul, Nat.cast_pow, ← neg_mul, isSquare_mul_sq_iff hn]

/-- At a prime avoiding a, the test on a times a square is just the test on −a. -/
lemma firstRow_iff_of_not_dvd {F a s p : ℕ} (hp : p.Prime) (hF : F ≠ 0)
    (he : F = a * s ^ 2) (ha : ¬p ∣ a) :
    firstRow F p ↔ ¬ IsSquare (-(a : ZMod p)) := by
  have ha0 : a ≠ 0 := by rintro rfl; simp [he] at hF
  have hs : s ≠ 0 := by rintro rfl; simp [he] at hF
  rw [he, firstRow_mul_sq_iff hp ha0 hs]
  simp [firstRow, Nat.factorization_eq_zero_of_not_dvd ha]

/-- Write a positive integer F as D s² with D squarefree. For a prime p, let e be its
exponent in F. Then e is odd or −F/p^e is a nonsquare modulo p exactly when p divides D
or −D is a nonsquare modulo p. -/
theorem firstRow_iff_of_squarefree {F D s p : ℕ} (hp : p.Prime) (hF : F ≠ 0)
    (he : F = D * s ^ 2) (hD : Squarefree D) :
    firstRow F p ↔ p ∣ D ∨ ¬ IsSquare (-(D : ZMod p)) := by
  by_cases hd : p ∣ D
  · have hs : s ≠ 0 := by rintro rfl; simp [he] at hF
    rw [he, firstRow_mul_sq_iff hp hD.ne_zero hs]
    exact iff_of_true (Or.inl (by rw [Nat.factorization_eq_one_of_squarefree hD hp hd]
                                  exact odd_one)) (Or.inl hd)
  · rw [firstRow_iff_of_not_dvd hp hF he hd, or_iff_right hd]

end Brocard.Descent
