import Mathlib
import Brocard.Arithmetic.ShiftPrimeTest

/-!
Claim A10.4: if (−s − 1)(−s + 1) = N + x² with x coprime to N and a Jacobi symbol −1, then
a solution with m = w² + s has n < N.
-/

namespace Brocard.RootShift

/-- If ab=N+x² with x a unit at all primes of N, a negative Jacobi
symbol for either factor produces a prime at which BOTH are nonsquares. -/
theorem norm_prime_witness (a b : ℤ) {x N : ℕ} (h : a*b = N+(x:ℤ)^2)
    (hx : x.Coprime N) (hJ : jacobiSym a N = -1 ∨ jacobiSym b N = -1) :
    ∃ p : ℕ, p.Prime ∧ p ∣ N ∧
      ¬ IsSquare (a : ZMod p) ∧ ¬ IsSquare (b : ZMod p) := by
  have pick : ∃ p : ℕ, p.Prime ∧ p ∣ N ∧
      (jacobiSym a p = -1 ∨ jacobiSym b p = -1) := by
    rcases hJ with hJ | hJ
    · obtain ⟨p,hp,hd,hj⟩ := jacobiSym.eq_neg_one_at_prime_divisor_of_eq_neg_one hJ
      exact ⟨p,hp,hd,Or.inl hj⟩
    · obtain ⟨p,hp,hd,hj⟩ := jacobiSym.eq_neg_one_at_prime_divisor_of_eq_neg_one hJ
      exact ⟨p,hp,hd,Or.inr hj⟩
  obtain ⟨p,hp,hd,hj⟩ := pick
  letI : Fact p.Prime := ⟨hp⟩
  have hxn : ¬ p ∣ x := by
    intro hpx
    exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p,hp,hpx,hd⟩) hx
  have hxz : (x : ZMod p) ≠ 0 := fun hx0 => hxn ((ZMod.natCast_eq_zero_iff x p).mp hx0)
  have hNz := (ZMod.natCast_eq_zero_iff _ p).mpr hd
  have hh : ((a*b : ℤ) : ZMod p) = (x:ZMod p)^2 := by
    rw [h]; push_cast; rw [hNz,zero_add]
  have hab : legendreSym p (a*b)=1 :=
    (legendreSym.eq_one_iff p (hh ▸ (pow_ne_zero 2 hxz))).2
        ⟨(x:ZMod p),by rw [hh,pow_two]⟩
  rw [legendreSym.mul] at hab
  simp only [← jacobiSym.legendreSym.to_jacobiSym] at hj
  refine ⟨p,hp,hd,(legendreSym.eq_neg_one_iff p).mp ?_,(legendreSym.eq_neg_one_iff p).mp ?_⟩
  all_goals rcases hj with hj | hj <;> rw [hj] at hab <;> simp only [neg_mul,one_mul,mul_neg,mul_one] at hab <;> omega

/-- A square below a Brown root has a lower bound from every norm certificate. -/
theorem lower_gap_from_norm {s x N n m w : ℕ} (hB : Brocard.IsSolution n m)
    (hw : m=w^2+s) (hN : 0<N)
    (hnorm : (-(s:ℤ)-1)*(-(s:ℤ)+1)=N+(x:ℤ)^2)
    (hx : x.Coprime N)
    (hj : jacobiSym (-(s:ℤ)-1) N = -1 ∨ jacobiSym (-(s:ℤ)+1) N = -1) : n<N := by
  obtain ⟨p,hp,hd,ha,hb⟩ := norm_prime_witness _ _ hnorm hx hj
  letI : Fact p.Prime := ⟨hp⟩
  by_contra! hle
  have hpn : p ≤ n := (Nat.le_of_dvd hN hd).trans hle
  have hno := prime_excludes hpn hB (-(s:ℤ)) (by simpa using ha) (by simpa using hb)
  apply hno
  refine ⟨(w:ℤ), ?_⟩
  rw [hw]
  push_cast
  ring

end Brocard.RootShift
