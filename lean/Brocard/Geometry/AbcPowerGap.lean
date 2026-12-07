import Brocard.Geometry.AbcFiniteness
import Mathlib.Data.Nat.Dist

/-!
Claim E1.2. Assuming abc, the distance from a factorial to a distinct positive
perfect power has a lower bound depending on their size, common divisor and the primes
up to the factorial index.
-/

namespace Brocard

open UniqueFactorizationMonoid

private theorem reduced_gap_bound {ε C : ℝ} (hε : 0 < ε) (hC : 1 ≤ C)
    (habc : ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < C * ((radical (a * b * c) : ℕ) : ℝ) ^ (1 + ε))
    {u v : ℕ} (hu : 0 < u) (hv : 0 < v) (hne : u ≠ v) (hcop : u.Coprime v) :
    (max u v : ℕ) < C * ((radical u * radical v * Nat.dist u v : ℕ) : ℝ) ^ (1 + ε) := by
  wlog huv : u ≤ v generalizing u v
  · simpa only [max_comm v u, Nat.dist_comm v u, mul_comm (radical v) (radical u)] using
      this hv hu hne.symm hcop.symm (le_of_not_ge huv)
  have hd : 0 < v - u := by omega
  have hpair : ({u, v - u, v} : Set ℕ).Pairwise Nat.Coprime := by
    have hud := (Nat.coprime_sub_self_right huv).mpr hcop
    have hvd := (Nat.coprime_self_sub_right huv).mpr hcop.symm
    intro x hx y hy hxy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | hx | hx <;> rcases hy with hy | hy | hy <;> subst_vars <;>
      first | exact (hxy rfl).elim | exact hcop | exact hcop.symm | exact hud |
        exact hud.symm | exact hvd | exact hvd.symm
  have h := habc u (v - u) v hu hd hv hpair (by omega)
  have hr : radical (u * (v - u) * v) ≤ radical u * radical v * (v - u) := by
    rw [show u * (v - u) * v = u * v * (v - u) by ring]
    exact Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos (Nat.radical_pos _) (Nat.radical_pos _)) hd)
      (radical_mul_dvd.trans (Nat.mul_dvd_mul radical_mul_dvd radical_dvd_self))
  rw [max_eq_right huv, Nat.dist_eq_sub_of_le huv]
  apply h.trans_le
  exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow (by positivity)
    (by exact_mod_cast hr) (by linarith)) (by linarith)

/-- Assuming abc, normalize a factorial and a distinct perfect power by their
greatest common divisor. Their reduced height is bounded in terms of the
primorial, the base of the power and the reduced distance. -/
private theorem factorial_power_gap_product {ε C : ℝ} (hε : 0 < ε) (hC : 1 ≤ C)
    (habc : ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < C * ((radical (a * b * c) : ℕ) : ℝ) ^ (1 + ε))
    (n m k : ℕ) (hm : 0 < m) (hk : 0 < k) (hne : n.factorial ≠ m ^ k) :
    let g := n.factorial.gcd (m ^ k)
    let D := Nat.dist n.factorial (m ^ k)
    (max n.factorial (m ^ k) : ℕ) / (g : ℝ) ≤
      C * ((primorial n : ℝ) * m * (D / (g : ℝ))) ^ (1 + ε) := by
  let F := n.factorial
  let X := m ^ k
  let g := F.gcd X
  let u := F / g
  let v := X / g
  have hF : 0 < F := Nat.factorial_pos _
  have hX : 0 < X := pow_pos hm _
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hF
  have hgu : u * g = F := Nat.div_mul_cancel (Nat.gcd_dvd_left ..)
  have hgv : v * g = X := Nat.div_mul_cancel (Nat.gcd_dvd_right ..)
  have hu : 0 < u := Nat.div_pos (Nat.le_of_dvd hF (Nat.gcd_dvd_left ..)) hg
  have hv : 0 < v := Nat.div_pos (Nat.le_of_dvd hX (Nat.gcd_dvd_right ..)) hg
  have huv : u ≠ v := fun he ↦ hne (hgu.symm.trans ((congrArg (· * g) he).trans hgv))
  have h := reduced_gap_bound hε hC habc hu hv huv (Nat.coprime_div_gcd_div_gcd hg)
  have hru : radical u ≤ primorial n := by
    rw [← radical_factorial_eq_primorial]
    exact Nat.le_of_dvd (Nat.radical_pos _) (radical_dvd_radical
      (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left ..)) hF.ne')
  have hrv : radical v ≤ m := by
    have hh : radical v ∣ radical X := radical_dvd_radical
      (Nat.div_dvd_of_dvd (Nat.gcd_dvd_right ..)) hX.ne'
    rw [show X = m ^ k by rfl, radical_pow _ hk.ne'] at hh
    exact Nat.le_of_dvd hm (hh.trans radical_dvd_self)
  have hheight : ((max u v : ℕ) : ℝ) * g = (max F X : ℕ) := by
    exact_mod_cast (show max u v * g = max F X by rw [max_mul_of_nonneg u v (Nat.zero_le g), hgu, hgv])
  have hdist : (Nat.dist u v : ℝ) * g = Nat.dist F X := by
    exact_mod_cast (show Nat.dist u v * g = Nat.dist F X by rw [← Nat.dist_mul_right, hgu, hgv])
  have hgn : (g : ℝ) ≠ 0 := by exact_mod_cast hg.ne'
  change (max F X : ℕ) / (g : ℝ) ≤ C * ((primorial n : ℝ) * m * (Nat.dist F X / (g : ℝ))) ^ _
  rw [← (eq_div_iff hgn).mpr hheight, ← (eq_div_iff hgn).mpr hdist]
  apply h.le.trans
  push_cast
  gcongr

private theorem rearrange_gap_bound {ε C H g P D m : ℝ} {k : ℕ}
    (hε : 0 < ε) (hC : 0 < C) (hH : 0 < H) (hg : 0 < g) (hP : 0 < P)
    (hD : 0 ≤ D) (hm : 0 ≤ m) (hk : 0 < k) (hmk : m ^ k ≤ H)
    (hbound : H / g ≤ C * (P * m * (D / g)) ^ (1 + ε)) :
    let a := 1 / (1 + ε)
    g ^ (1 - a) * H ^ (a - 1 / (k : ℝ)) / (C ^ a * P) ≤ D := by
  let a := 1 / (1 + ε)
  let b := 1 / (k : ℝ)
  change g ^ (1 - a) * H ^ (a - b) / (C ^ a * P) ≤ D
  have ha : 0 < a := by dsimp [a]; positivity
  have hb : 0 < b := by dsimp [b]; positivity
  have he : (1 + ε) * a = 1 := by dsimp [a]; field_simp
  have he' : (k : ℝ) * b = 1 := by dsimp [b]; field_simp
  have hroot := Real.rpow_le_rpow (pow_nonneg hm k) hmk hb.le
  rw [← Real.rpow_natCast, ← Real.rpow_mul hm, he', Real.rpow_one] at hroot
  have hpow := Real.rpow_le_rpow (div_nonneg hH.le hg.le) hbound ha.le
  rw [Real.div_rpow hH.le hg.le, Real.mul_rpow hC.le (by positivity),
    ← Real.rpow_mul (by positivity), he, Real.rpow_one] at hpow
  have hlarge : H ^ a / g ^ a ≤ C ^ a * (P * H ^ b * (D / g)) := by
    apply hpow.trans
    gcongr
  rw [Real.rpow_sub hg, Real.rpow_one, Real.rpow_sub hH]
  have hCa : 0 < C ^ a := Real.rpow_pos_of_pos hC _
  have hHb : 0 < H ^ b := Real.rpow_pos_of_pos hH _
  calc
    (g / g ^ a * (H ^ a / H ^ b)) / (C ^ a * P)
        = ((H ^ a / g ^ a) * g) / (H ^ b * (C ^ a * P)) := by ring
    _ ≤ D := by
      apply (div_le_iff₀ (mul_pos hHb (mul_pos hCa hP))).mpr
      calc
        (H ^ a / g ^ a) * g ≤ (C ^ a * (P * H ^ b * (D / g))) * g :=
          mul_le_mul_of_nonneg_right hlarge hg.le
        _ = D * (H ^ b * (C ^ a * P)) := by field_simp

/-- Assuming abc, the distance from a factorial to a distinct positive
perfect power has a lower bound depending on their size, common divisor and the primes
up to the factorial index. -/
theorem factorial_power_gap_of_abc (habc : AbcBound) {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ n m k : ℕ, 0 < m → 2 ≤ k → n.factorial ≠ m ^ k →
      let g := n.factorial.gcd (m ^ k)
      let H := max n.factorial (m ^ k)
      let a := 1 / (1 + ε)
      (g : ℝ) ^ (1 - a) * (H : ℝ) ^ (a - 1 / (k : ℝ)) /
        (C ^ a * (primorial n : ℝ)) ≤ (Nat.dist n.factorial (m ^ k) : ℝ) := by
  obtain ⟨K, hK⟩ := habc ε hε
  let C := max 1 K
  have hC : 1 ≤ C := le_max_left _ _
  refine ⟨C, hC, ?_⟩
  intro n m k hm hk hne
  have hbound := factorial_power_gap_product hε hC (fun x y z hx hy hz hco hadd ↦
    (hK x y z hx hy hz hco hadd).trans_le (mul_le_mul_of_nonneg_right
      (le_max_right _ _) (by positivity))) n m k hm (by omega) hne
  let H := max n.factorial (m ^ k)
  let g := n.factorial.gcd (m ^ k)
  have hH : 0 < H := lt_of_lt_of_le (Nat.factorial_pos _) (le_max_left _ _)
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ (Nat.factorial_pos _)
  apply rearrange_gap_bound hε (lt_of_lt_of_le zero_lt_one hC)
    (by exact_mod_cast hH) (by exact_mod_cast hg) (by exact_mod_cast primorial_pos n)
    (by positivity) (by positivity : 0 ≤ (m : ℝ)) (by omega) _ hbound
  exact_mod_cast (le_max_right n.factorial (m ^ k))

end Brocard
