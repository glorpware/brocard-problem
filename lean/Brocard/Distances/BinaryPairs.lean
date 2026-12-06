import Mathlib
import Brocard.Distances.IndexSpan
import Brocard.Distances.DifferenceValuation
import Brocard.Distances.CoprimeDivisorBound

/-!
Claim M4.8: the only repeated powers of two with one positive shift are at (n,p) = (2,2), (4,8).
-/

namespace Brocard.CommonBase

/-- A complete, cutoff-free classification of repeated powers of two for positive
factorial indices and a single positive shift. Both exponent pairs are recovered. -/
theorem binary_positive_pairs {n t i d p : ℕ} (hn : 1 ≤ n) (ht : 1 ≤ t)
    (hd : 1 ≤ d) (hp : 0 < p) (h₁ : n.factorial+p=2^i)
    (h₂ : (n+t).factorial+p=2^(i+d)) :
    (n=2 ∧ t=1 ∧ p=2 ∧ i=2 ∧ d=1) ∨ (n=4 ∧ t=1 ∧ p=8 ∧ i=5 ∧ d=2) := by
  obtain ⟨q,hq,hqdiv,hqt⟩ := factorial_pair_span hp h₁ h₂
  have hq2 := ((Nat.dvd_prime Nat.prime_two).mp hqdiv).resolve_left hq.ne_one
  have ht1 : t=1 := by omega
  subst t
  rw [Nat.factorial_succ,mul_comm (n+1)] at h₂
  obtain ⟨r,hr,hrdiv,hrn⟩ := prime_in_multiplier (Nat.factorial_pos n) hp h₁ h₂
  have hr2 := ((Nat.dvd_prime Nat.prime_two).mp hrdiv).resolve_left hr.ne_one
  rw [hr2,Nat.add_sub_cancel] at hrn
  have hsmall : n<5 := by
    by_contra! h5
    obtain ⟨l,hl⟩ := Nat.exists_eq_add_of_le (show 2≤n by omega)
    have hnrepr : n=l+2 := by omega
    have h3 : 3 ∣ l.factorial := Nat.dvd_factorial (by decide) (by omega)
    have hfac : (3*(l+1)) ∣ n.factorial := by
      rw [hnrepr,Nat.factorial_succ,Nat.factorial_succ]
      obtain ⟨k,hk⟩ := h3
      exact ⟨(l+2)*k, by rw [hk]; ring⟩
    have hodd : Odd (3*(l+1)) := ⟨(3*(l+1))/2, by omega⟩
    have hgap := coprime_divisor_lt (by omega : 1<n+1) hp (Nat.factorial_pos n)
      hfac hodd.coprime_two_right h₁ h₂
    omega
  have hval := difference_valuation Nat.prime_two (dvd_refl 2) (by decide) hd h₁ h₂
  rw [Nat.add_sub_cancel, padicValNat_self (p:=2), mul_one] at hval
  have hn_cases : n=2 ∨ n=4 := by omega
  rcases hn_cases with hn2|hn4
  · subst n
    have hnumeric : padicValNat 2 ((2:ℕ).factorial*2)=2 := by
      have hlo : 2 ≤ padicValNat 2 ((2:ℕ).factorial*2) :=
        (padicValNat_dvd_iff_le (by decide)).mp (by decide)
      have hhi : ¬ 3 ≤ padicValNat 2 ((2:ℕ).factorial*2) :=
        fun h => (by decide : ¬ 2^3 ∣ (2:ℕ).factorial*2) ((padicValNat_dvd_iff_le (by decide)).mpr h)
      omega
    have hi : i=2 := hval.symm.trans hnumeric
    rw [hi] at h₁ h₂ ⊢
    norm_num [Nat.factorial] at h₁ h₂
    have he : 2+d=3 := Nat.pow_right_injective (by decide : 2≤2) (by norm_num; omega)
    left; exact ⟨rfl,rfl,by omega,rfl,by omega⟩
  · subst n
    have hnumeric : padicValNat 2 ((4:ℕ).factorial*4)=5 := by
      have hlo : 5 ≤ padicValNat 2 ((4:ℕ).factorial*4) :=
        (padicValNat_dvd_iff_le (by decide)).mp (by decide)
      have hhi : ¬ 6 ≤ padicValNat 2 ((4:ℕ).factorial*4) :=
        fun h => (by decide : ¬ 2^6 ∣ (4:ℕ).factorial*4) ((padicValNat_dvd_iff_le (by decide)).mpr h)
      omega
    have hi : i=5 := hval.symm.trans hnumeric
    rw [hi] at h₁ h₂ ⊢
    norm_num [Nat.factorial] at h₁ h₂
    have he : 5+d=7 := Nat.pow_right_injective (by decide : 2≤2) (by norm_num; omega)
    right; exact ⟨rfl,rfl,by omega,rfl,by omega⟩

end Brocard.CommonBase
