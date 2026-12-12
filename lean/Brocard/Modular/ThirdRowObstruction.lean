import Brocard.Modular.ThirdPowerRows

/-!
Claim B5.30. Let F = D s² be positive and divisible by 4, with D squarefree. Test the
divisors d > 1 of D, also allowing a factor 2 when D ≡ 3 modulo 4, against B5.29 with
c = D/d if d divides D and c = 4D/d otherwise. If none pass and
F < 16W′(W′+1)(2W′+1)², then F+1 is not a square.
-/

namespace Brocard.Descent

/-- Only D ≡ 3 modulo 4 needs an extra factor of 2. -/
def thirdSupport (D : ℕ) : ℕ := if D % 4 = 3 then 2 * D else D

/-- With the extra factor, both squarefree parts are even and their product is 4D. -/
def thirdComplement (D d : ℕ) : ℕ := if d ∣ D then D / d else 4 * D / d

/-- Nonidentity divisors that pass every projected row at level three. -/
def thirdCandidates (F D : ℕ) : Finset ℕ :=
  (thirdSupport D).divisors.filter fun d => 1 < d ∧ passesThirdRows F (thirdComplement D d) d

/-- The ordinary split supplies a candidate without the extra 2. -/
private lemma mem_thirdCandidates_of_split {F D c d : ℕ} (hD : D ≠ 0) (hcd : D = c * d)
    (hd : 1 < d) (hr : passesThirdRows F c d) : d ∈ thirdCandidates F D := by
  have hdD : d ∣ D := by rw [hcd]; exact dvd_mul_left _ _
  have hc : thirdComplement D d = c := by
    rw [thirdComplement, if_pos hdD, hcd, Nat.mul_div_cancel _ (by omega)]
  have hs : d ∣ thirdSupport D := by
    unfold thirdSupport
    split
    · exact dvd_mul_of_dvd_right hdD _
    · exact hdD
  have hn : thirdSupport D ≠ 0 := by unfold thirdSupport; split <;> simp [hD]
  exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨hs, hn⟩, hd, hc.symm ▸ hr⟩

/-- When D ≡ 3 modulo 4, the even candidate is a divisor of 2D and avoids D. -/
private lemma mem_thirdCandidates_of_extra_two {F D c d : ℕ} (hD : D % 4 = 3)
    (hcd : D = c * d) (hd : d ≠ 0) (hr : passesThirdRows F (2 * c) (2 * d)) :
    2 * d ∈ thirdCandidates F D := by
  have hn : ¬2 * d ∣ D := by
    intro h
    have := dvd_trans (dvd_mul_right 2 d) h
    omega
  have hc : thirdComplement D (2 * d) = 2 * c := by
    rw [thirdComplement, if_neg hn, show 4 * D = 2 * c * (2 * d) by rw [hcd]; ring,
      Nat.mul_div_cancel _ (by omega)]
  have hs : 2 * d ∣ thirdSupport D := by
    rw [thirdSupport, if_pos hD, hcd]
    exact mul_dvd_mul_left _ (dvd_mul_left _ _)
  have hpos : thirdSupport D ≠ 0 := by rw [thirdSupport, if_pos hD]; omega
  exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨hs, hpos⟩, by omega, hc.symm ▸ hr⟩

/-- If the upper factor is not square its own squarefree part is nontrivial. -/
private lemma third_candidate_of_nonsquare {F D s u : ℕ} (hF : 0 < F)
    (hs : F = D * s ^ 2) (hD : Squarefree D) (he : F = ladderStep u)
    (hu : ¬IsSquare (u + 1)) : (thirdCandidates F D).Nonempty := by
  have he' : F = u * (u + 1) * 2 ^ 2 := by rw [he]; unfold ladderStep; ring
  obtain ⟨c, d, x, y, hcd, hd, hx, hy⟩ := coprime_squarefree_parts hF hs hD he' (by simp)
  have hn : d ≠ 1 := by
    intro h
    rw [h, one_mul] at hy
    exact hu ((isSquare_iff_exists_sq _).mpr ⟨y, hy⟩)
  refine ⟨d, mem_thirdCandidates_of_split hD.ne_zero hcd (by omega) ?_⟩
  apply square_gap_third_rows (r := 1) hF he' (by simp) hx hy
  intro p hp ho
  have hprime := Nat.prime_of_mem_primeFactors hp
  exact ⟨hprime.not_dvd_one, fun h => (ho ((Nat.prime_dvd_prime_iff_eq hprime Nat.prime_two).mp h)).elim⟩

/-- After taking the upper square root, every odd prime of the middle factor
sees 2 in the upper neighbor. -/
private lemma root_third_rows {F u t c d x y : ℕ} (hF : 0 < F)
    (he : F = ladderStep u) (hu : u + 1 = t ^ 2)
    (hx : 2 * (t - 1) = c * x ^ 2) (hy : 2 * (t + 1) = d * y ^ 2) :
    passesThirdRows F c d := by
  have ht1 : 1 ≤ t := Nat.one_le_iff_ne_zero.mpr (by rintro rfl; simp at hu)
  apply square_gap_third_rows (r := 2) hF (root_product he hu) (by omega) hx hy
  intro p hp ho
  have hprime := Nat.prime_of_mem_primeFactors hp
  refine ⟨hprime.coprime_iff_not_dvd.mp ((Nat.coprime_primes hprime Nat.prime_two).mpr ho), ?_⟩
  intro hpt
  simp [(ZMod.natCast_eq_zero_iff _ _).mpr hpt]

/-- A square is 0 or 1 modulo 4. -/
private lemma square_mod_four (w : ℕ) : w ^ 2 % 4 = 0 ∨ w ^ 2 % 4 = 1 := by
  rw [pow_two, Nat.mul_mod]
  have hw : w % 4 = 0 ∨ w % 4 = 1 ∨ w % 4 = 2 ∨ w % 4 = 3 := by omega
  rcases hw with h | h | h | h <;> rw [h] <;> decide

/-- An even upper root forces the squarefree part of t²−1 to be 3 modulo 4. -/
private lemma mod_four_of_even_root {D t w : ℕ} (ht : Even t)
    (he : D * w ^ 2 + 1 = t ^ 2) : D % 4 = 3 := by
  have ht4 : 4 ∣ t ^ 2 := by
    obtain ⟨v, hv⟩ := ht
    exact ⟨v ^ 2, by rw [hv]; ring⟩
  have hmod : D * w ^ 2 % 4 = 3 := by omega
  rw [Nat.mul_mod] at hmod
  rcases square_mod_four w with h | h
  · simp [h] at hmod
  · simpa [h] using hmod

/-- The even root gives coprime neighbors at distance two. Their doubled
squarefree parts use the extra column at 2. -/
private lemma third_candidate_of_even_root {F D s u t : ℕ} (hF : 0 < F)
    (hs : F = D * s ^ 2) (hD : Squarefree D) (he : F = ladderStep u)
    (hu : u + 1 = t ^ 2) (ht : Even t) :
    ∃ d ∈ thirdCandidates F D, ∃ y : ℕ, 2 * (t + 1) = d * y ^ 2 := by
  have ht1 : 1 ≤ t := Nat.one_le_iff_ne_zero.mpr (by rintro rfl; simp at hu)
  have hcop : (t - 1).Coprime (t + 1) := by
    rw [show t + 1 = t - 1 + 2 by omega, Nat.coprime_self_add_right, Nat.coprime_two_right,
      Nat.odd_iff]
    rw [Nat.even_iff] at ht
    omega
  have hprod : F = (t - 1) * (t + 1) * (2 * t) ^ 2 := by
    rw [root_product he hu]
    ring
  obtain ⟨c, d, x, y, hcd, hd, hx, hy⟩ := coprime_squarefree_parts hF hs hD hprod hcop
  have hmod : D % 4 = 3 := by
    apply mod_four_of_even_root (w := x * y) ht
    calc D * (x * y) ^ 2 + 1 = (t - 1) * (t + 1) + 1 := by rw [hcd, hx, hy]; ring
         _ = t ^ 2 := by rw [← root_neighbors hu, hu]
  have hx' : 2 * (t - 1) = 2 * c * x ^ 2 := by rw [hx, mul_assoc]
  have hy' : 2 * (t + 1) = 2 * d * y ^ 2 := by rw [hy, mul_assoc]
  have hr := root_third_rows hF he hu hx' hy'
  exact ⟨2 * d, mem_thirdCandidates_of_extra_two hmod hcd hd hr, y, hy'⟩

/-- For an odd root 2v+1, the consecutive factors v and v+1 supply the split.
A square v+1 would already force the sharp bound of B5.26. -/
private lemma third_candidate_of_odd_root {F D s u t : ℕ} (hF : 0 < F)
    (hs : F = D * s ^ 2) (hD : Squarefree D) (he : F = ladderStep u)
    (hu : u + 1 = t ^ 2) (ht : Odd t)
    (hsmall : F < 16 * firstModulus F * (firstModulus F + 1) * (2 * firstModulus F + 1) ^ 2) :
    ∃ d ∈ thirdCandidates F D, ∃ y : ℕ, 2 * (t + 1) = d * y ^ 2 := by
  obtain ⟨v, hv⟩ := ht
  have hlow : t - 1 = 2 * v := by omega
  have hhigh : t + 1 = 2 * (v + 1) := by omega
  have hprod : F = v * (v + 1) * (4 * t) ^ 2 := by
    rw [root_product he hu, hlow, hhigh]
    ring
  obtain ⟨c, d, x, y, hcd, hd, hx, hy⟩ := coprime_squarefree_parts hF hs hD hprod (by simp)
  have hn : d ≠ 1 := by
    intro h
    have hm : F + 1 = (2 * u + 1) ^ 2 := by rw [he, ladderStep_add_one]
    have hm' : 2 * u + 1 + 1 = 2 * t ^ 2 := by omega
    have hy' : t + 1 = 2 * y ^ 2 := by rw [hhigh, hy, h, one_mul]
    exact hsmall.not_ge (double_square_bound hF hm hm' hy').2.1
  have hx' : 2 * (t - 1) = c * (2 * x) ^ 2 := by rw [hlow, hx]; ring
  have hy' : 2 * (t + 1) = d * (2 * y) ^ 2 := by rw [hhigh, hy]; ring
  have hr := root_third_rows hF he hu hx' hy'
  exact ⟨d, mem_thirdCandidates_of_split hD.ne_zero hcd (by omega) hr, 2 * y, hy'⟩

/-- In the square-upper branch a surviving divisor gives the square class
required by the upper-root reconstruction in B5.28. -/
lemma third_candidate_of_square_upper {F D s m t : ℕ} (hF : 0 < F)
    (hs : F = D * s ^ 2) (hD : Squarefree D) (hm : F + 1 = m ^ 2) (ht : m + 1 = 2 * t ^ 2)
    (hsmall : F < 16 * firstModulus F * (firstModulus F + 1) * (2 * firstModulus F + 1) ^ 2) :
    ∃ d ∈ thirdCandidates F D, ∃ y : ℕ, 2 * (t + 1) = d * y ^ 2 := by
  obtain ⟨u, he, _, hu⟩ := square_upper_step hm ht
  rcases Nat.even_or_odd t with ht' | ht'
  · exact third_candidate_of_even_root hF hs hD he hu ht'
  · exact third_candidate_of_odd_root hF hs hD he hu ht' hsmall

/-- Let F = D s² be positive and divisible by 4, with D squarefree. Test the
divisors d > 1 of D, also allowing a factor 2 when D ≡ 3 modulo 4, against B5.29 with
c = D/d if d divides D and c = 4D/d otherwise. If none pass and
F < 16W′(W′+1)(2W′+1)², then F+1 is not a square. -/
theorem third_rows_exclude {F D s : ℕ} (hF : 0 < F) (h4 : 4 ∣ F)
    (hs : F = D * s ^ 2) (hD : Squarefree D)
    (hsmall : F < 16 * firstModulus F * (firstModulus F + 1) * (2 * firstModulus F + 1) ^ 2)
    (hclear : thirdCandidates F D = ∅) : ¬IsSquare (F + 1) := by
  intro h
  obtain ⟨m, hm⟩ := h.exists_sq
  have heven : Even F := even_iff_two_dvd.mpr (dvd_trans (by decide : 2 ∣ 4) h4)
  have hodd : Odd (m ^ 2) := hm ▸ heven.add_one
  obtain ⟨u, hu⟩ := (Nat.odd_pow_iff (by decide : 2 ≠ 0)).mp hodd
  have he : F = ladderStep u := Nat.add_right_cancel (hm.trans (by rw [hu, ladderStep_add_one]))
  have hne : (thirdCandidates F D).Nonempty := by
    by_cases hsq : IsSquare (u + 1)
    · obtain ⟨t, ht⟩ := hsq.exists_sq
      have ht' : m + 1 = 2 * t ^ 2 := by omega
      obtain ⟨d, hd, _⟩ := third_candidate_of_square_upper hF hs hD hm ht' hsmall
      exact ⟨d, hd⟩
    · exact third_candidate_of_nonsquare hF hs hD he hsq
  exact hne.ne_empty hclear

/-- At the known solution 7! + 1 = 71² the only surviving divisor is 14.
It uses the extra factor 2 because 14 does not divide 35. -/
lemma seven_third_candidates : thirdCandidates 5040 35 = {14} := by
  have hall : ∀ d ∈ (70 : ℕ).divisors, 1 < d →
      (5 ∣ d → IsSquare (-(↑(thirdComplement 35 d) : ZMod 5))) →
      (5 ∣ thirdComplement 35 d → IsSquare (d : ZMod 5)) →
      (7 ∣ d → IsSquare (-(↑(thirdComplement 35 d) : ZMod 7))) →
      (7 ∣ thirdComplement 35 d → IsSquare (d : ZMod 7)) → d = 14 := by decide
  ext d
  rw [Finset.mem_singleton]
  constructor
  · intro hm
    obtain ⟨hd, hpos, hr⟩ := Finset.mem_filter.mp hm
    have h5 := hr 5 (Nat.mem_primeFactors.mpr ⟨by decide, by decide, by decide⟩) (by decide)
    have h7 := hr 7 (Nat.mem_primeFactors.mpr ⟨by decide, by decide, by decide⟩) (by decide)
    exact hall d hd hpos h5.1 (fun h => h5.2 (Or.inl h)) h7.1 (fun h => h7.2 (Or.inl h))
  · rintro rfl
    have hr : passesThirdRows 5040 (2 * 5) (2 * 7) :=
      root_third_rows (u := 35) (t := 6) (x := 1) (y := 1)
        (by decide) (by rfl) (by decide) (by decide) (by decide)
    exact mem_thirdCandidates_of_extra_two (by decide) (by decide) (by decide) hr

/-- At equality all projected candidates can fail even though F+1 is square.
The ramified prime 3 removes 2 and 3, and the extra row at 7 removes 6. -/
lemma third_rows_strict_boundary :
    thirdCandidates 9408 3 = ∅ ∧ IsSquare (9408 + 1 : ℕ) ∧
      16 * firstModulus 9408 * (firstModulus 9408 + 1) * (2 * firstModulus 9408 + 1) ^ 2 =
        9408 := by
  refine ⟨?_, ⟨97, by decide⟩, double_square_boundary.2.2.2.2⟩
  have ht : thirdPrime 9408 7 := by
    have h3 : Nat.Prime 3 := by decide
    unfold thirdPrime
    rw [firstRow_iff_of_squarefree (by decide : Nat.Prime 7) (by decide : 9408 ≠ 0)
      (by decide : 9408 = 3 * 56 ^ 2) h3.squarefree]
    decide
  have hall : ∀ d ∈ (6 : ℕ).divisors, 1 < d →
      (3 ∣ d → IsSquare (-(↑(thirdComplement 3 d) : ZMod 3))) →
      (3 ∣ thirdComplement 3 d → IsSquare (d : ZMod 3)) →
      ¬ IsSquare (d : ZMod 7) := by decide
  apply Finset.eq_empty_iff_forall_notMem.mpr
  intro d hm
  obtain ⟨hd, hpos, hr⟩ := Finset.mem_filter.mp hm
  have h3 := hr 3 (Nat.mem_primeFactors.mpr ⟨by decide, by decide, by decide⟩) (by decide)
  have h7 := hr 7 (Nat.mem_primeFactors.mpr ⟨by decide, by decide, by decide⟩) (by decide)
  exact hall d hd hpos h3.1 (fun h => h3.2 (Or.inl h)) (h7.2 (Or.inr ht))

end Brocard.Descent
