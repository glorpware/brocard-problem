import Brocard.V.OrderThreshold

/-!
Claim A6.16. The index in the positive norm-one Pell group in
the integer-coordinate order is even exactly at an upper square.
-/

namespace Brocard.Orders

open Pell Upper

variable {D n m k s : ℕ}

theorem even_coefficient (hn : 4 ≤ n) (hD : Squarefree D)
    (he : n.factorial = D*s^2) : 2 ∣ s := by
  have hs : s ≠ 0 := by
    intro hz
    have := Nat.factorial_pos n
    simp [he,hz] at this
  have hv := (Nat.prime_two.pow_dvd_iff_le_factorization (k := 3)
    (Nat.factorial_ne_zero n)).mp ((by decide : 2^3 ∣ Nat.factorial 4).trans
      (Nat.factorial_dvd_factorial hn))
  rw [he,Nat.factorization_mul hD.ne_zero (pow_ne_zero _ hs),Finsupp.add_apply,
    Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul] at hv
  have h := hD.natFactorization_le_one 2
  rw [Nat.prime_two.dvd_iff_one_le_factorization hs]
  omega

theorem power_iff_index {d : ℤ} (v : Solution₁ d) (hv : IsFundamental v)
    (hk : 0 < k) (q : ℕ) : PositivePower (v^k) q ↔ q ∣ k := by
  refine ⟨?_,positive_of_index hv hk⟩
  rintro ⟨w,hx,hy,he⟩
  obtain ⟨i,hi⟩ := hv.eq_pow_of_nonneg (a := w) (by omega) hy.le
  rw [hi,← pow_mul] at he
  have hs : StrictMono (fun i : ℕ => (v^i).y) := fun _ _ h => y_strict hv h
  have hh : k = i*q := hs.injective (congrArg Solution₁.y he)
  rw [hh]
  exact dvd_mul_left _ _

theorem even_pell_index (hn : 4 ≤ n) (hD : Squarefree D)
    (he : n.factorial = D*s^2) (v : Solution₁ (D : ℤ)) (hv : IsFundamental v)
    (hx : (v^k).x = m) (hy : (v^k).y = s) :
    Even k ↔ IsSquare ((m+1)/2) := by
  have hk : 0 < k := by
    by_contra! hz
    rw [show k = 0 by omega,pow_zero,Solution₁.y_one] at hy
    have hs : s = 0 := by omega
    have := Nat.factorial_pos n
    simp [he,hs] at this
  have hm : IsSolution n m := by
    have h := (v^k).prop_x
    rw [hx,hy] at h
    rw [IsSolution,he,add_comm]
    exact_mod_cast h.symm
  rw [even_iff_two_dvd,← power_iff_index v hv hk,← root_iff_power _ hx hy]
  constructor
  · intro h
    obtain ⟨u,_,hs,_⟩ := root_coordinate h
    exact (isSquare_iff_exists_sq _).mpr ⟨u,by omega⟩
  intro h
  obtain ⟨u,hs⟩ := (isSquare_iff_exists_sq _).mp h
  have ho := Nat.odd_iff.mp (solution_odd (by omega) hm)
  have hu : m+1 = 2*u^2 := by omega
  have hf := phi_of_upper_square hm hu
  have ht := phi_ge_two (hf ▸ Nat.factorial_pos n : 0 < phi u)
  have hm' : D*s^2+1 = m^2 := by rw [← he]; exact hm
  exact (root_iff_coprime hm' ht hu (even_coefficient hn hD he)).mpr
    (kernel_coprime ht hD (hf.symm.trans he))

end Brocard.Orders
