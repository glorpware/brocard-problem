import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim A10.11: if n! + 1 = m², m = w² + s with s ≥ 2, and 2^(v₂(s−1)+4) and 2^(v₂(s+1)+4)
both divide n!, then the odd part of s − 1 is 5 or 7 modulo 8.
-/

namespace Brocard.ElementaryGap

private theorem sq_mod_eight (w : ℕ) : w^2%8=0 ∨ w^2%8=1 ∨ w^2%8=4 := by
  have hh := (Nat.mod_modEq w 8).pow 2
  change (w%8)^2%8 = w^2%8 at hh
  have hb := Nat.mod_lt w (by decide : 0<8)
  interval_cases hw : w%8 <;> simp_all

/-- A sufficiently precise dyadic square congruence at a negative integer
forces an even valuation and odd part equal to seven modulo eight. -/
theorem negative_square_unit (a : ℕ) {A w : ℕ} (hA : Odd A)
    (h : 2^(a+3) ∣ w^2+2^a*A) : Even a ∧ A%8=7 := by
  induction a using Nat.strong_induction_on generalizing w with
  | h a ih =>
    cases a with
    | zero =>
      norm_num at h
      have hs := sq_mod_eight w
      obtain ⟨t,ht⟩ := hA
      exact ⟨by decide, by omega⟩
    | succ a =>
      cases a with
      | zero =>
        norm_num at h
        obtain ⟨t,ht⟩ := hA
        have hs := sq_mod_eight w
        omega
      | succ a =>
        have hf : 4 ∣ w^2 := by
          have h1 : 4 ∣ w^2+2^(a+2)*A :=
            (pow_dvd_pow 2 (by omega : 2≤a+2+3)).trans h
          have h2 : 4 ∣ 2^(a+2)*A :=
            dvd_mul_of_dvd_left (pow_dvd_pow 2 (by omega : 2≤a+2)) _
          omega
        have h2 : 2 ∣ w := Nat.prime_two.dvd_of_dvd_pow
          ((by decide : 2∣4).trans hf)
        obtain ⟨v,hv⟩ := h2
        have hs : 2^(a+3) ∣ v^2+2^a*A := by
          have hlarge : 4*2^(a+3) ∣ 4*(v^2+2^a*A) := by
            convert h using 1 <;> simp only [hv, pow_succ] <;> ring
          exact (Nat.mul_dvd_mul_iff_left (by decide : 0<4)).mp hlarge
        obtain ⟨⟨k,hk⟩,hA8⟩ := ih a (by omega) hs
        exact ⟨⟨k+1,by omega⟩, hA8⟩

/-- If the high precision branch is the upper neighbor then its odd
part still determines the required class of the lower neighbor. -/
theorem companion_unit {a b A B : ℕ} (hA : Odd A) (he : 2^a*A+2=2^b*B)
    (hbe : Even b) (hB8 : B%8=7) : A%8=5 ∨ A%8=7 := by
  obtain ⟨t,ht⟩ := hA
  rcases hbe with ⟨k,hk⟩
  cases k with
  | zero =>
    simp at hk
    rw [hk] at he
    cases a with
    | zero => simp at he; omega
    | succ a =>
      rw [pow_succ] at he
      simp only [pow_zero,one_mul] at he
      rw [show 2^a*2*A=2*(2^a*A) by ring] at he
      omega
  | succ k =>
    have h4 : 4∣2^b*B := dvd_mul_of_dvd_left (pow_dvd_pow 2 (by omega : 2≤b)) _
    have h4' : 4∣2^a*A+2 := he ▸ h4
    have h1 : a=1 := by
      cases a with
      | zero => simp at h4'; omega
      | succ a =>
        by_contra hbad
        have hh : 4∣2^(a+1)*A := dvd_mul_of_dvd_left
          (pow_dvd_pow 2 (by omega : 2≤a+1)) _
        omega
    rw [h1] at he
    cases k with
    | zero =>
      have : b=2 := by omega
      rw [this] at he
      norm_num at he
      omega
    | succ k =>
      have h16 : 16∣2^b*B := dvd_mul_of_dvd_left (pow_dvd_pow 2 (by omega : 4≤b)) _
      rw [←he] at h16
      norm_num at h16
      omega

/-- Consecutive even integers differ by two, so the smaller two-adic
valuation is at most one. -/
private theorem one_val_small {u v : ℕ} (hu : 0<u) (hv : v=u+2) :
    u.factorization 2≤1 ∨ v.factorization 2≤1 := by
  by_contra! h
  have h1 : 4∣u := (Nat.prime_two.pow_dvd_iff_le_factorization (by omega : u≠0)).mpr h.1
  have h2 : 4∣v := (Nat.prime_two.pow_dvd_iff_le_factorization (by omega : v≠0)).mpr h.2
  omega

/-- At factorial precision, the odd part of the lower neighbor of any
square distance is 5 or 7 mod 8. The two explicit precision divisibilities
can be supplied from n>=32 and 2<=s<n. -/
theorem brown_lower_oddpart {n m s w : ℕ} (hB : Brocard.IsSolution n m)
    (hm : m=w^2+s) (hs : 2≤s)
    (hlo : 2^((s-1).factorization 2+4)∣n.factorial)
    (hhi : 2^((s+1).factorization 2+4)∣n.factorial) :
    (ordCompl[2] (s-1))%8=5 ∨ (ordCompl[2] (s-1))%8=7 := by
  let r := s-1
  let v := s+1
  have hr : 0<r := by dsimp [r]; omega
  have hv : 0<v := by dsimp [v]; omega
  have hdiff : r+2=v := by dsimp [r,v]; omega
  have hA := Nat.ordProj_mul_ordCompl_eq_self r 2
  have hB' := Nat.ordProj_mul_ordCompl_eq_self v 2
  have oddr : Odd (ordCompl[2] r) := by
    have hh := Nat.not_dvd_ordCompl Nat.prime_two (by omega : r≠0)
    exact Nat.not_even_iff_odd.mp (fun he => hh (even_iff_two_dvd.mp he))
  have oddv : Odd (ordCompl[2] v) := by
    have hh := Nat.not_dvd_ordCompl Nat.prime_two (by omega : v≠0)
    exact Nat.not_even_iff_odd.mp (fun he => hh (even_iff_two_dvd.mp he))
  have hfac : n.factorial=(w^2+r)*(w^2+v) := by
    change n.factorial+1=m^2 at hB
    have hsr : s=r+1 := by dsimp [r]; omega
    rw [hm,hsr] at hB
    rw [←hdiff]
    nlinarith
  have hsum : n.factorial.factorization 2 =
      (w^2+r).factorization 2+(w^2+v).factorization 2 := by
    rw [hfac,Nat.factorization_mul (by positivity) (by positivity)]
    rfl
  rcases one_val_small (u:=w^2+r) (v:=w^2+v) (by positivity) (by omega) with hsmall | hsmall
  · have hprec := (Nat.prime_two.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero n)).mp hhi
    change v.factorization 2+4 ≤ _ at hprec
    have high : 2^(v.factorization 2+3) ∣ w^2+v :=
      (Nat.prime_two.pow_dvd_iff_le_factorization (by positivity)).mpr (by omega)
    have high' : 2^(v.factorization 2+3) ∣ w^2+2^(v.factorization 2)*(ordCompl[2] v) := by
      simpa only [hB'] using high
    obtain ⟨hbe, hB8⟩ := negative_square_unit _ oddv high'
    exact companion_unit oddr (by rw [hA,hB',hdiff]) hbe hB8
  · have hprec := (Nat.prime_two.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero n)).mp hlo
    change r.factorization 2+4 ≤ _ at hprec
    have high : 2^(r.factorization 2+3) ∣ w^2+r :=
      (Nat.prime_two.pow_dvd_iff_le_factorization (by positivity)).mpr (by omega)
    have high' : 2^(r.factorization 2+3) ∣ w^2+2^(r.factorization 2)*(ordCompl[2] r) := by
      simpa only [hA] using high
    exact Or.inr (negative_square_unit _ oddr high').2

end Brocard.ElementaryGap
