import Mathlib

/-!
Claim A10.12: if the odd part of l is 5 or 7 mod 8, some prime p ≡ 5 or 7 (mod 8) has an
odd exponent in l.
-/

namespace Brocard.RootShift

/-- The supplementary character at -2 detects a prime occurring to odd
multiplicity. The residue-class formulation avoids dependent typeclasses
in the existential conclusion. -/
theorem neg_two_odd_factor {A : ℕ} (hA : A % 8 = 5 ∨ A % 8 = 7) :
    ∃ p : ℕ, p.Prime ∧ p ∣ A ∧ Odd (padicValNat p A) ∧ (p % 8 = 5 ∨ p % 8 = 7) := by
  let χ : ℕ →* ℤ := ZMod.χ₈'.toMonoidHom.comp (Nat.castRingHom (ZMod 8)).toMonoidHom
  have hχ (b : ℕ) : χ b = if b%2=0 then 0 else if b%8=1 ∨ b%8=3 then 1 else -1 :=
    ZMod.χ₈'_nat_eq_if_mod_eight b
  have hA2 : A%2=1 := by omega
  have hAχ : χ A = -1 := by rw [hχ]; split_ifs <;> omega
  have prod : ∏ p ∈ A.primeFactors, p^(A.factorization p) = A :=
    Nat.factorization_prod_pow_eq_self (by omega)
  by_contra! h
  have hone : ∏ p ∈ A.primeFactors, χ (p^A.factorization p) = 1 := by
    apply Finset.prod_eq_one
    intro p hp
    obtain ⟨hpp,hd,-⟩ := Nat.mem_primeFactors.mp hp
    have hp2 : p ≠ 2 := by
      rintro rfl
      have hz := Nat.mod_eq_zero_of_dvd hd
      omega
    have hod := (hpp.eq_two_or_odd).resolve_left hp2
    rw [map_pow, hχ, if_neg (by omega)]
    split_ifs with good
    · simp
    · have hclass : p%8=5 ∨ p%8=7 := by omega
      have hpar : Even (padicValNat p A) := by
        by_contra hh
        obtain ⟨hn5,hn7⟩ := h p hpp hd (Nat.not_even_iff_odd.mp hh)
        exact hclass.elim hn5 hn7
      rw [Nat.factorization_def A hpp]
      exact hpar.neg_one_pow
  rw [←map_prod, prod, hAχ] at hone
  norm_num at hone

/-- Removing the 2-part preserves all odd-prime valuations. -/
theorem odd_part_witness {l : ℕ}
    (h : (ordCompl[2] l)%8=5 ∨ (ordCompl[2] l)%8=7) :
    ∃ p : ℕ, p.Prime ∧ p ∣ l ∧ Odd (padicValNat p l) ∧ (p%8=5 ∨ p%8=7) := by
  obtain ⟨p,hp,hd,ho,hr⟩ := neg_two_odd_factor h
  have hp2 : p≠2 := by omega
  have he : (ordCompl[2] l).factorization p = l.factorization p := by
    rw [Nat.factorization_ordCompl, Finsupp.erase_ne hp2]
  rw [Nat.factorization_def _ hp, Nat.factorization_def _ hp] at he
  exact ⟨p,hp,hd.trans (Nat.ordCompl_dvd l 2),he ▸ ho,hr⟩

/-- The same witness in Legendre-symbol notation, with the proof of primality
explicit so that the symbol is well typed. -/
theorem neg_two_legendre_witness {l : ℕ}
    (h : (ordCompl[2] l)%8=5 ∨ (ordCompl[2] l)%8=7) :
    ∃ (p : ℕ) (hp : p.Prime), p ∣ l ∧ Odd (padicValNat p l) ∧
      @legendreSym p ⟨hp⟩ (-2) = -1 := by
  obtain ⟨p,hp,hd,ho,hr⟩ := odd_part_witness h
  letI : Fact p.Prime := ⟨hp⟩
  refine ⟨p,hp,hd,ho,(legendreSym.eq_neg_one_iff p).mpr ?_⟩
  push_cast
  rw [ZMod.exists_sq_eq_neg_two_iff (by omega : p≠2)]
  omega

end Brocard.RootShift
