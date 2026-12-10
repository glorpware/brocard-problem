import Brocard.Geometry.AbcFiniteness
import Mathlib.Data.Nat.Dist

/-!
Claim J8.1. The gcd-sensitive lower bound for the factorial gap frontier.

The primes in a power's base above the factorial index survive division by
the gcd with the factorial. Their radical therefore has a kth power dividing
the reduced power endpoint. Keeping this fact improves the gcd exponent in
the earlier E1.2 bound. The abc hypothesis remains explicit.
-/

namespace Brocard.GcdGapFrontier

open UniqueFactorizationMonoid

/-- The product of distinct prime divisors of `m` exceeding `n`. -/
noncomputable def roughRadical (n m : ℕ) : ℕ :=
  ∏ p ∈ m.primeFactors.filter (n < ·), p

theorem roughRadical_pos (n m : ℕ) : 0 < roughRadical n m := by
  apply Finset.prod_pos
  intro p hp
  exact (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1).pos

private theorem prime_dvd_primorial {p n : ℕ} (hp : p.Prime) (hpn : p ≤ n) :
    p ∣ primorial n := by
  apply Finset.dvd_prod_of_mem
  exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hp⟩

/-- The rough radical of a base keeps its complete kth power after gcd reduction. -/
theorem roughRadical_pow_dvd_reduced (n m k : ℕ) :
    roughRadical n m ^ k ∣ m ^ k / n.factorial.gcd (m ^ k) := by
  classical
  unfold roughRadical
  rw [← Finset.prod_pow]
  apply Finset.prod_dvd_of_isRelPrime
  · intro p hp q hq hpq
    exact Nat.coprime_iff_isRelPrime.mp (Nat.coprime_pow_primes _ _
      (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1)
      (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hq).1) hpq)
  · intro p hp
    obtain ⟨hpm, hpn⟩ := Finset.mem_filter.mp hp
    have hprime := Nat.prime_of_mem_primeFactors hpm
    have hnot : ¬ p ∣ n.factorial.gcd (m ^ k) := by
      intro h
      have hle := hprime.dvd_factorial.mp (h.trans (Nat.gcd_dvd_left ..))
      omega
    have hcop := hprime.coprime_pow_of_not_dvd (m := k) hnot
    apply hcop.symm.dvd_of_dvd_mul_right
    rw [Nat.div_mul_cancel (Nat.gcd_dvd_right ..)]
    exact pow_dvd_pow_of_dvd (Nat.dvd_of_mem_primeFactors hpm) k

/-- All endpoint primes cost one primorial and the base's rough radical. -/
theorem radical_factorial_mul_pow_dvd (n m k : ℕ) (hm : 0 < m) :
    radical (n.factorial * m ^ k) ∣ primorial n * roughRadical n m := by
  classical
  rw [radical_dvd_iff_primeFactors_subset
    (Nat.mul_pos (primorial_pos n) (roughRadical_pos n m)).ne']
  rw [primeFactors_eq_natPrimeFactors]
  intro p hp
  have hprime := Nat.prime_of_mem_primeFactors hp
  apply (Nat.mem_primeFactors_of_ne_zero
    (Nat.mul_pos (primorial_pos n) (roughRadical_pos n m)).ne').mpr
  refine ⟨hprime, ?_⟩
  by_cases hpn : p ≤ n
  · exact dvd_mul_of_dvd_left (prime_dvd_primorial hprime hpn) _
  · have hpm : p ∣ m := by
      have hprod := Nat.dvd_of_mem_primeFactors hp
      rcases hprime.dvd_mul.mp hprod with hfac | hpow
      · exact (hpn (hprime.dvd_factorial.mp hfac)).elim
      · exact hprime.dvd_of_dvd_pow hpow
    apply dvd_mul_of_dvd_right
    apply Finset.dvd_prod_of_mem
    exact Finset.mem_filter.mpr
      ⟨(Nat.mem_primeFactors_of_ne_zero hm.ne').mpr ⟨hprime, hpm⟩, by omega⟩

private theorem reduced_gap_bound {ε C : ℝ} (hε : 0 < ε) (hC : 1 ≤ C)
    (habc : ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < C * ((radical (a * b * c) : ℕ) : ℝ) ^ (1 + ε))
    {u v : ℕ} (hu : 0 < u) (hv : 0 < v) (hne : u ≠ v) (hcop : u.Coprime v) :
    (max u v : ℕ) < C * ((radical (u * v) * Nat.dist u v : ℕ) : ℝ) ^ (1 + ε) := by
  wlog huv : u ≤ v generalizing u v
  · simpa only [max_comm v u, Nat.dist_comm v u, mul_comm v u] using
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
  have hr : radical (u * (v - u) * v) ≤ radical (u * v) * (v - u) := by
    rw [show u * (v - u) * v = (u * v) * (v - u) by ring]
    exact Nat.le_of_dvd (Nat.mul_pos (Nat.radical_pos _) hd)
      (radical_mul_dvd.trans (Nat.mul_dvd_mul_left _ radical_dvd_self))
  rw [max_eq_right huv, Nat.dist_eq_sub_of_le huv]
  apply h.trans_le
  exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow (by positivity)
    (by exact_mod_cast hr) (by linarith)) (by linarith)

private theorem factorial_power_gap_product {ε C : ℝ} (hε : 0 < ε) (hC : 1 ≤ C)
    (habc : ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < C * ((radical (a * b * c) : ℕ) : ℝ) ^ (1 + ε))
    (n m k : ℕ) (hm : 0 < m) (hne : n.factorial ≠ m ^ k) :
    let g := n.factorial.gcd (m ^ k)
    let D := Nat.dist n.factorial (m ^ k)
    (max n.factorial (m ^ k) : ℕ) / (g : ℝ) ≤
      C * ((primorial n : ℝ) * roughRadical n m * (D / (g : ℝ))) ^ (1 + ε) := by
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
  have hruv : radical (u * v) ≤ primorial n * roughRadical n m := by
    apply Nat.le_of_dvd (Nat.mul_pos (primorial_pos n) (roughRadical_pos n m))
    exact (radical_dvd_radical (Nat.mul_dvd_mul
      (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left ..))
      (Nat.div_dvd_of_dvd (Nat.gcd_dvd_right ..))) (Nat.mul_pos hF hX).ne').trans
      (radical_factorial_mul_pow_dvd n m k hm)
  have hheight : ((max u v : ℕ) : ℝ) * g = (max F X : ℕ) := by
    exact_mod_cast (show max u v * g = max F X by
      rw [max_mul_of_nonneg u v (Nat.zero_le g), hgu, hgv])
  have hdist : (Nat.dist u v : ℝ) * g = Nat.dist F X := by
    exact_mod_cast (show Nat.dist u v * g = Nat.dist F X by
      rw [← Nat.dist_mul_right, hgu, hgv])
  have hgn : (g : ℝ) ≠ 0 := by exact_mod_cast hg.ne'
  change (max F X : ℕ) / (g : ℝ) ≤
    C * ((primorial n : ℝ) * roughRadical n m * (Nat.dist F X / (g : ℝ))) ^ _
  rw [← (eq_div_iff hgn).mpr hheight, ← (eq_div_iff hgn).mpr hdist]
  apply h.le.trans
  push_cast
  gcongr
  exact_mod_cast hruv

private theorem rearrange_gap_bound {ε C H g P D q : ℝ} {k : ℕ}
    (hε : 0 < ε) (hC : 0 < C) (hH : 0 < H) (hg : 0 < g) (hP : 0 < P)
    (hD : 0 ≤ D) (hq : 0 ≤ q) (hk : 0 < k) (hqk : q ^ k ≤ H / g)
    (hbound : H / g ≤ C * (P * q * (D / g)) ^ (1 + ε)) :
    let a := 1 / (1 + ε)
    g ^ (1 - a + 1 / (k : ℝ)) * H ^ (a - 1 / (k : ℝ)) / (C ^ a * P) ≤ D := by
  let a := 1 / (1 + ε)
  let b := 1 / (k : ℝ)
  change g ^ (1 - a + b) * H ^ (a - b) / (C ^ a * P) ≤ D
  have ha : 0 < a := by dsimp [a]; positivity
  have hb : 0 < b := by dsimp [b]; positivity
  have he : (1 + ε) * a = 1 := by dsimp [a]; field_simp
  have he' : (k : ℝ) * b = 1 := by dsimp [b]; field_simp
  have hroot := Real.rpow_le_rpow (pow_nonneg hq k) hqk hb.le
  rw [← Real.rpow_natCast, ← Real.rpow_mul hq, he', Real.rpow_one,
    Real.div_rpow hH.le hg.le] at hroot
  have hpow := Real.rpow_le_rpow (div_nonneg hH.le hg.le) hbound ha.le
  rw [Real.div_rpow hH.le hg.le, Real.mul_rpow hC.le (by positivity),
    ← Real.rpow_mul (by positivity), he, Real.rpow_one] at hpow
  have hlarge : H ^ a / g ^ a ≤ C ^ a * (P * (H ^ b / g ^ b) * (D / g)) := by
    apply hpow.trans
    gcongr
  have hCa : 0 < C ^ a := Real.rpow_pos_of_pos hC _
  have hHb : 0 < H ^ b := Real.rpow_pos_of_pos hH _
  have hgb : 0 < g ^ b := Real.rpow_pos_of_pos hg _
  have hga : 0 < g ^ a := Real.rpow_pos_of_pos hg _
  rw [show 1 - a + b = 1 + b - a by ring, Real.rpow_sub hg,
    Real.rpow_add hg, Real.rpow_one, Real.rpow_sub hH]
  apply (div_le_iff₀ (mul_pos hCa hP)).mpr
  have hmul := mul_le_mul_of_nonneg_right hlarge
    (le_of_lt (mul_pos hg hgb))
  have heq : (C ^ a * (P * (H ^ b / g ^ b) * (D / g))) * (g * g ^ b) =
      D * (C ^ a * P) * H ^ b := by
    field_simp
  rw [heq] at hmul
  have heq' : g * g ^ b / g ^ a * (H ^ a / H ^ b) =
      ((H ^ a / g ^ a) * (g * g ^ b)) / H ^ b := by ring
  rw [heq']
  exact (div_le_iff₀ hHb).mpr hmul

/-- Under ordinary integer abc, a factorial gap pays the stronger gcd cost.
One abc constant works for every factorial index, positive base and exponent. -/
theorem factorial_power_gap_of_abc (habc : Brocard.AbcBound) {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ n m k : ℕ, 0 < m → 2 ≤ k → n.factorial ≠ m ^ k →
      let g := n.factorial.gcd (m ^ k)
      let H := max n.factorial (m ^ k)
      let a := 1 / (1 + ε)
      (g : ℝ) ^ (1 - a + 1 / (k : ℝ)) * (H : ℝ) ^ (a - 1 / (k : ℝ)) /
        (C ^ a * (primorial n : ℝ)) ≤ (Nat.dist n.factorial (m ^ k) : ℝ) := by
  obtain ⟨K, hK⟩ := habc ε hε
  let C := max 1 K
  have hC : 1 ≤ C := le_max_left _ _
  refine ⟨C, hC, ?_⟩
  intro n m k hm hk hne
  have hbound := factorial_power_gap_product hε hC (fun x y z hx hy hz hco hadd ↦
    (hK x y z hx hy hz hco hadd).trans_le (mul_le_mul_of_nonneg_right
      (le_max_right _ _) (by positivity))) n m k hm hne
  let H := max n.factorial (m ^ k)
  let g := n.factorial.gcd (m ^ k)
  have hH : 0 < H := lt_of_lt_of_le (Nat.factorial_pos _) (le_max_left _ _)
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ (Nat.factorial_pos _)
  have hX : 0 < m ^ k := pow_pos hm _
  have hquot : 0 < m ^ k / g :=
    Nat.div_pos (Nat.le_of_dvd hX (Nat.gcd_dvd_right ..)) hg
  have hq : roughRadical n m ^ k ≤ m ^ k / g :=
    Nat.le_of_dvd hquot (roughRadical_pow_dvd_reduced n m k)
  have hqR : (roughRadical n m : ℝ) ^ k ≤ H / (g : ℝ) := by
    have hqmul : roughRadical n m ^ k * g ≤ H := by
      calc
        _ ≤ (m ^ k / g) * g := Nat.mul_le_mul_right g hq
        _ = m ^ k := Nat.div_mul_cancel (Nat.gcd_dvd_right ..)
        _ ≤ H := le_max_right _ _
    apply (le_div_iff₀ (show (0 : ℝ) < g by exact_mod_cast hg)).mpr
    exact_mod_cast hqmul
  exact rearrange_gap_bound hε (lt_of_lt_of_le zero_lt_one hC)
    (by exact_mod_cast hH) (by exact_mod_cast hg) (by exact_mod_cast primorial_pos n)
    (by positivity) (by positivity) (by omega) hqR hbound

end Brocard.GcdGapFrontier
