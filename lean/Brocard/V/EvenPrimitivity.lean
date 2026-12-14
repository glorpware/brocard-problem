import Brocard.V.LocalCapacity

/-!
Claim V1.38. Two inequalities independent of the choice of order
suffice for primitivity in every even integral radicand.
-/

namespace Brocard.Orders

open Pell Finset Upper

variable {F d p q : ℕ}

def oddMass (F : ℕ) :=
  F.primeFactors.filter fun p => p ≠ 2 ∧ Odd (F.factorization p)

def largestBlock (F : ℕ) := max 1 ((oddMass F).sup (fun p => p^F.factorization p))

def residualMass (F : ℕ) := 2^F.factorization 2 * blocks F (oddMass F) / largestBlock F

theorem mass_lower (hq : q ≠ 2) (F : ℕ) :
    residualMass F ≤ blocks F ((insert 2 (oddMass F)).erase q) := by
  let S := insert 2 (oddMass F)
  have h₂ : 2 ∉ oddMass F := by simp [oddMass]
  have he : 2^F.factorization 2 * blocks F (oddMass F) = blocks F S := by
    rw [blocks,blocks,show S = insert 2 (oddMass F) from rfl,Finset.prod_insert h₂]
  have hl : 1 ≤ largestBlock F := le_max_left _ _
  have hw : q^(if q ∈ S then F.factorization q else 0) ≤ largestBlock F := by
    split_ifs with h
    · have hm := (mem_insert.mp h).resolve_left hq
      exact (Finset.le_sup (f := fun p => p^F.factorization p) hm).trans (le_max_right _ _)
    rw [pow_zero]
    exact hl
  unfold residualMass
  rw [he]
  apply le_of_mul_le_mul_right _ (show 0 < largestBlock F from hl)
  exact (Nat.div_mul_le_self _ _).trans ((block_omission F q S).le.trans (Nat.mul_le_mul_left _ hw))

theorem forced_support {u : Solution₁ (d : ℤ)} (hd : 2 ∣ d)
    (he : (F : ℤ) = d*u.y^2) (hf : 0 < F) :
    insert 2 (oddMass F) ⊆ (d : ℤ).natAbs.primeFactors := by
  have he' : F = d*u.y.natAbs^2 := by
    simpa only [Int.natAbs_natCast,Int.natAbs_mul,Int.natAbs_pow] using congrArg Int.natAbs he
  have hd' : d ≠ 0 := by intro h; simp [he',h] at hf
  have hy : u.y.natAbs^2 ≠ 0 := by intro h; simp [he',h] at hf
  rw [Int.natAbs_natCast]
  intro p hp
  rcases Finset.mem_insert.mp hp with rfl|hp
  · exact Nat.mem_primeFactors.mpr ⟨Nat.prime_two,hd,hd'⟩
  obtain ⟨hp,_,ho⟩ := Finset.mem_filter.mp hp
  refine Nat.mem_primeFactors.mpr ⟨Nat.prime_of_mem_primeFactors hp,?_,hd'⟩
  by_contra hn
  rw [he',Nat.factorization_mul hd' hy,Finsupp.add_apply,Nat.factorization_eq_zero_of_not_dvd hn,
    Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,Nat.odd_iff] at ho
  omega

theorem odd_power_mass {u : Solution₁ (d : ℤ)} (hd : 2 ∣ d)
    (he : (F : ℤ) = d*u.y^2) (hq : q.Prime) (ho : q ≠ 2) (h : PositivePower u q) :
    residualMass F ^ 3 < F := by
  obtain ⟨w,hx,_,rfl⟩ := h
  have hpow := power_lower hx hq.one_lt he
  have hf : 0 < F := lt_of_le_of_lt (Nat.zero_le _) hpow
  have ha : 0 < (w.x^2-1).natAbs := by
    have : 1 < w.x^2 := by nlinarith
    omega
  have hs := forced_support hd he hf
  have hv := odd_support w he hq ((Finset.erase_subset q _).trans hs) (notMem_erase q _)
  have hl := (mass_lower ho F).trans (Nat.le_of_dvd ha hv)
  have h₃ := hq.two_le
  exact lt_of_le_of_lt ((Nat.pow_le_pow_left hl 3).trans
    (Nat.pow_le_pow_right ha (by omega))) hpow

/-- The weak inequality suffices on the odd-power side. -/
theorem even_primitivity (hf : F ≤ residualMass F ^ 3) (hv : phi (V F) < F)
    (hd : 2 ∣ d) (u : Solution₁ (d : ℤ)) (hx : 1 < u.x) (hy : 0 < u.y)
    (he : (F : ℤ) = d*u.y^2) : IsFundamental u := by
  by_contra hn
  obtain ⟨w,hw,i,hi,rfl⟩ := proper_power hx hy hn
  obtain ⟨q,hq,hdq⟩ := Nat.exists_prime_and_dvd (show i ≠ 1 by omega)
  have hp := positive_of_index hw (show 0 < i by omega) hdq
  by_cases h₂ : q = 2
  · subst q
    exact hv.not_ge ((local_bound _ hd he hp).trans (phi_mono (local_le F d)))
  exact hf.not_gt (odd_power_mass hd he hq h₂ hp)

end Brocard.Orders
