import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim C5.52. With x² = 1 + n! and y² = 1 + R n!, split the four neighbors
into pairwise coprime intersections. The two diagonal products then recover
the half-difference and half-sum of the roots, and their cofactors multiply
to R − 1. We store the identities without truncated subtraction.
-/

namespace Brocard.Analytic

/-- All four intersections and their exact multiplier and diagonal identities. -/
structure FourCells (R x y : ℕ) where
  A : ℕ
  B : ℕ
  C : ℕ
  D : ℕ
  p : ℕ
  q : ℕ
  k : ℕ
  l : ℕ
  posA : 0 < A
  posB : 0 < B
  posC : 0 < C
  posD : 0 < D
  posP : 0 < p
  posQ : 0 < q
  posK : 0 < k
  posL : 0 < l
  copAB : A.Coprime B
  copAC : A.Coprime C
  copAD : A.Coprime D
  copBC : B.Coprime C
  copBD : B.Coprime D
  copCD : C.Coprime D
  lowerX : x = 2 * (A * B) + 1
  upperX : x + 1 = 2 * (C * D)
  lowerY : y = 2 * (p * A * C) + 1
  upperY : y + 1 = 2 * (q * B * D)
  mult : p * q = R
  first : p * A ^ 2 + k = q * D ^ 2
  second : q * B ^ 2 + l = p * C ^ 2
  pred : k * l + 1 = R
  diff : x + 2 * (l * A * D) = y
  sum : y + x = 2 * (k * B * C)

/-- Intersect each of two coprime blocks with a second coprime split.
Extra powers in the second product belong to the two multipliers. -/
private theorem split_four {a b R : ℕ} (ha : 0 < a)
    (h : b * (b + 1) = R * (a * (a + 1))) :
    ∃ A B C D p q : ℕ, A * B = a ∧ C * D = a + 1 ∧ p * A * C = b ∧
      q * B * D = b + 1 ∧ p * q = R ∧
      A.Coprime B ∧ A.Coprime C ∧ A.Coprime D ∧ B.Coprime C ∧ B.Coprime D ∧ C.Coprime D := by
  let A := a.gcd b
  let B := a.gcd (b + 1)
  let C := (a + 1).gcd b
  let D := (a + 1).gcd (b + 1)
  have hc := consecutive_coprime b
  have hab : A * B = a := (Nat.gcd_mul_gcd_eq_iff_dvd_mul_of_coprime hc).mpr
    (by rw [h]; exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _)
  have hcd : C * D = a + 1 := (Nat.gcd_mul_gcd_eq_iff_dvd_mul_of_coprime hc).mpr
    (by rw [h]; exact dvd_mul_of_dvd_right (dvd_mul_left _ _) _)
  have hrows : (A * B).Coprime (C * D) := by rw [hab, hcd]; exact consecutive_coprime a
  simp only [Nat.coprime_mul_iff_left, Nat.coprime_mul_iff_right] at hrows
  obtain ⟨⟨hac, hbc⟩, had, hbd⟩ := hrows
  obtain ⟨p, hp⟩ := hac.mul_dvd_of_dvd_of_dvd (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_right _ _)
  obtain ⟨q, hq⟩ := hbd.mul_dvd_of_dvd_of_dvd (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_right _ _)
  refine ⟨A, B, C, D, p, q, hab, hcd, ?_, ?_, ?_, hc.gcd_both a a, hac, had,
    hbc, hbd, hc.gcd_both (a + 1) (a + 1)⟩
  · rw [hp]; ring
  · rw [hq]; ring
  · apply Nat.eq_of_mul_eq_mul_right (show 0 < a * (a + 1) by positivity)
    calc
      p * q * (a * (a + 1)) = A * C * p * (B * D * q) := by rw [← hcd, ← hab]; ring
      _ = R * (a * (a + 1)) := by rw [← hp, ← hq]; exact h

/-- The diagonal relations first hold over the integers. Their product and
the first column identity then give positivity without any subtraction in ℕ. -/
private theorem diagonal_factors {A B C D p q : ℕ} (ha : 0 < A)
    (h₁ : C * D = A * B + 1) (h₂ : q * B * D = p * A * C + 1) (hr : 2 ≤ p * q) :
    ∃ k l : ℕ, 0 < k ∧ 0 < l ∧ p * A ^ 2 + k = q * D ^ 2 ∧
      q * B ^ 2 + l = p * C ^ 2 ∧ k * l + 1 = p * q ∧
      A * B + l * A * D = p * A * C ∧ q * B * D + A * B = k * B * C := by
  have h₃ : (C : ℤ) * D - A * B = 1 := sub_eq_iff_eq_add'.mpr (by exact_mod_cast h₁)
  have h₄ : (q : ℤ) * B * D - p * A * C = 1 :=
    sub_eq_iff_eq_add'.mpr (by exact_mod_cast h₂)
  let k : ℤ := q * (D : ℤ) ^ 2 - p * (A : ℤ) ^ 2
  let l : ℤ := p * (C : ℤ) ^ 2 - q * (B : ℤ) ^ 2
  have hprod : k * l + 1 = (p : ℤ) * q := by
    calc
      _ = p * (q : ℤ) * (C * (D : ℤ) - A * (B : ℤ)) ^ 2 -
            (q * (B : ℤ) * D - p * (A : ℤ) * C) ^ 2 + 1 := by unfold k l; ring
      _ = _ := by rw [h₃, h₄]; ring
  have hfirst : k * C = (A : ℤ) + q * (D : ℤ) := by
    unfold k
    linear_combination (q * (D : ℤ)) * h₃ + (A : ℤ) * h₄
  have hk : 0 < k := pos_of_mul_pos_left (hfirst.symm ▸ (by positivity : 0 < (A : ℤ) +
    q * (D : ℤ))) (by positivity)
  have hl : 0 < l := pos_of_mul_pos_right (show 0 < k * l by
    have : (2 : ℤ) ≤ p * (q : ℤ) := by exact_mod_cast hr
    omega) hk.le
  have hk' : (p : ℤ) * A ^ 2 + k = q * (D : ℤ) ^ 2 := by unfold k; ring
  have hl' : (q : ℤ) * B ^ 2 + l = p * (C : ℤ) ^ 2 := by unfold l; ring
  have hd : (A : ℤ) * B + l * A * D = p * (A : ℤ) * C := by
    unfold l
    linear_combination (p * (A : ℤ) * C) * h₃ - (A * (B : ℤ)) * h₄
  have hs : (q : ℤ) * B * D + A * B = k * B * C := by
    linear_combination -(B : ℤ) * hfirst
  refine ⟨k.toNat, l.toNat, by omega, by omega, ?_, ?_, ?_, ?_, ?_⟩ <;>
    zify <;> simp only [Int.toNat_of_nonneg hk.le, Int.toNat_of_nonneg hl.le] <;> assumption

/-- The four sign cells exist for every pair of positive factorial successors
with multiplier R ≥ 2. The hypotheses on the roots imply positivity themselves. -/
theorem factorial_four_cells {n R x y : ℕ} (hn : 4 ≤ n) (hr : 2 ≤ R)
    (hx : n.factorial + 1 = x ^ 2) (hy : R * n.factorial + 1 = y ^ 2) :
    Nonempty (FourCells R x y) := by
  obtain ⟨a, hfac, hx'⟩ := (solution_iff_consecutive (by omega : 2 ≤ n)).mp hx
  have ha : 0 < a := by
    have := Nat.factorial_pos n
    by_contra! h
    simp [Nat.eq_zero_of_le_zero h] at hfac
    omega
  have he : Even (R * n.factorial) :=
    even_iff_two_dvd.mpr (dvd_mul_of_dvd_right (Nat.dvd_factorial (by decide) (by omega)) _)
  have hodd : Odd (y ^ 2) := hy ▸ he.add_one
  obtain ⟨b, hy'⟩ := (Nat.odd_pow_iff (by decide : 2 ≠ 0)).mp hodd
  have h : b * (b + 1) = R * (a * (a + 1)) := by
    rw [hfac, hy'] at hy
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0 < 4)
    nlinarith only [hy]
  obtain ⟨A, B, C, D, p, q, hab, hcd, hp, hq, hpq, h₁, h₂, h₃, h₄, h₅, h₆⟩ :=
    split_four ha h
  have splitPos {u v : ℕ} (h : 0 < u * v) : 0 < u ∧ 0 < v :=
    ⟨Nat.pos_of_mul_pos_right h, Nat.pos_of_mul_pos_left h⟩
  obtain ⟨hA, hB⟩ := splitPos (show 0 < A * B by omega)
  obtain ⟨hC, hD⟩ := splitPos (show 0 < C * D by omega)
  obtain ⟨hP, hQ⟩ := splitPos (show 0 < p * q by omega)
  obtain ⟨k, l, hk, hl, hk', hl', hkl, hd, hs⟩ :=
    diagonal_factors hA (by omega : C * D = A * B + 1)
      (by omega : q * B * D = p * A * C + 1) (by omega)
  exact ⟨⟨A, B, C, D, p, q, k, l, hA, hB, hC, hD, hP, hQ, hk, hl, h₁, h₂, h₃, h₄, h₅, h₆,
    by omega, by omega, by omega, by omega, hpq, hk', hl', by omega, by omega, by omega⟩⟩

end Brocard.Analytic
