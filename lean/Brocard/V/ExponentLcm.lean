import Brocard.V.ConductorRadical

/-!
Claim V1.41. All prime powers dividing the exponent have size
at most (n + 2)/4. Replacing the middle factorial by this smaller
least common multiple extends the radical formula.
-/

namespace Brocard.Orders

open Pell Finset UniqueFactorizationMonoid

variable {D : ℤ} {u : Solution₁ D} {n H f : ℕ}

def indexLcm (n : ℕ) : ℕ := (Icc 1 ((n+2)/4)).lcm id

theorem indexLcm_dvd (hn : 4 ≤ n) : indexLcm n ∣ (n/2).factorial := by
  apply Finset.lcm_dvd_iff.mpr
  intro i hi
  obtain ⟨hl,hr⟩ := mem_Icc.mp hi
  exact Nat.dvd_factorial hl (by change i ≤ n/2; omega)

theorem exponent_lcm (hu : IsFundamental u) (hn : 4 ≤ n)
    (h : (n.factorial : ℤ) = D*(u^H).y^2) (hH : 0 < H)
    (hs : (u^H).y.natAbs = f * (n/2).factorial) :
    (∀ q a : ℕ, q.Prime → 1 ≤ a → q^a ∣ H → 4*q^a-2 ≤ n) ∧
    H ∣ indexLcm n ∧ indexLcm n ∣ (n/2).factorial ∧
    (∀ b : ℕ, b ∣ (u^H).y.natAbs / indexLcm n → rho u b = rho u (radical b)) := by
  have hd : H ∣ indexLcm n := by
    rw [Nat.dvd_iff_prime_pow_dvd_dvd]
    intro p e hp he
    by_cases hz : e = 0
    · simp [hz]
    have hv := sharp_prime_power_bound hn hu.1 hu.2.1 h hH hp (Nat.pos_of_ne_zero hz) he
    have hm : p^e ∈ Icc 1 ((n+2)/4) := mem_Icc.mpr ⟨pow_pos hp.pos _,by omega⟩
    exact Finset.dvd_lcm (f := id) hm
  refine ⟨fun q a hq ha he => ?_,hd,indexLcm_dvd hn,?_⟩
  · have := sharp_prime_power_bound hn hu.1 hu.2.1 h hH hq ha he
    omega
  intro b hb
  have hj : indexLcm n ∣ (u^H).y.natAbs := by rw [hs]; exact dvd_mul_of_dvd_right (indexLcm_dvd hn) _
  have h₂ : b*H ∣ (u^H).y.natAbs := by
    rw [mul_comm]
    exact (Nat.mul_dvd_mul hd (dvd_refl b)).trans ((Nat.dvd_div_iff_mul_dvd hj).mp hb)
  have h₃ : 0 < b := Nat.pos_of_dvd_of_pos ((dvd_mul_right _ _).trans h₂)
    (Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr (y_positive hu.x_pos hu.2.1 hH).ne'))
  exact rho_radical hu hH h₃ h₂

end Brocard.Orders
