import Brocard.V.PrimePowerReturns
import Brocard.V.ModifiedChain

/-!
Claim A6.64. Exact gcd spectrum, natural densities and the
parametrization of every coprime factorial dilation.
-/

namespace Brocard.Orders

open Pell Finset Filter Topology

variable {F n M i d B : ℕ} {u : Solution₁ (F : ℤ)}

theorem split_gcd (B i : ℕ) (hF : 0 < F) :
    (B*i).gcd F = B.gcd F * (F / B.gcd F).gcd i := by
  have h := Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_right B hF)
  calc
    _ = (B.gcd F * (B/B.gcd F*i)).gcd (B.gcd F * (F/B.gcd F)) := by
      rw [← mul_assoc,Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _),
        Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)]
    _ = _ := by rw [Nat.gcd_mul_left,h.gcd_mul_left_cancel,Nat.gcd_comm _ i]

theorem gcd_coefficient (u : Solution₁ (F : ℤ)) (hF : 0 < F) (i : ℕ) :
    (u^i).y.natAbs.gcd F = (i*u.y.natAbs).gcd F := by
  rw [power_y,Int.natAbs_mul,mul_comm i,split_gcd _ _ hF,split_gcd _ i hF]
  let M := F / u.y.natAbs.gcd F
  have hm : M ∣ F := Nat.div_dvd_of_dvd (Nat.gcd_dvd_right _ _)
  have h (d : ℕ) (hd : d ∣ M) :
      d ∣ (multiplier u.x i).natAbs ↔ d ∣ i := by
    have h₁ : (d : ℤ) ∣ u.x^2-1 := by
      rw [← u.prop_y]
      exact dvd_mul_of_dvd_left (Int.natCast_dvd_natCast.mpr (hd.trans hm)) _
    rw [← Int.natCast_dvd,multiplier_iff h₁]
  congr 1
  exact Nat.dvd_antisymm (Nat.dvd_gcd (Nat.gcd_dvd_left _ _)
    ((h _ (Nat.gcd_dvd_left _ _)).mp (Nat.gcd_dvd_right _ _)))
    (Nat.dvd_gcd (Nat.gcd_dvd_left _ _)
    ((h _ (Nat.gcd_dvd_left _ _)).mpr (Nat.gcd_dvd_right _ _)))

theorem gcd_spectrum (u : Solution₁ (F : ℤ)) (hF : 0 < F) (i : ℕ) :
    (u^i).y.natAbs.gcd F =
      u.y.natAbs.gcd F * (F/u.y.natAbs.gcd F).gcd i := by
  rw [gcd_coefficient u hF,mul_comm,split_gcd _ _ hF]

theorem gcd_fiber (u : Solution₁ (F : ℤ)) (hF : 0 < F) (v : ℕ) :
    (∃ i : ℕ, 0 < i ∧ (u^i).y.natAbs.gcd F = v) ↔
    ∃ d : ℕ, d ∣ F/u.y.natAbs.gcd F ∧ v = u.y.natAbs.gcd F * d := by
  constructor
  · rintro ⟨i,_,rfl⟩
    exact ⟨_,Nat.gcd_dvd_left _ i,gcd_spectrum u hF i⟩
  rintro ⟨d,hd,rfl⟩
  have hM := Nat.pos_of_dvd_of_pos (Nat.div_dvd_of_dvd (Nat.gcd_dvd_right u.y.natAbs F)) hF
  exact ⟨d,Nat.pos_of_dvd_of_pos hd hM,by rw [gcd_spectrum u hF,Nat.gcd_eq_right hd]⟩

def hits (P : ℕ → Prop) [DecidablePred P] (n : ℕ) := ((range n).filter P).card

theorem period_count (P : ℕ → Prop) [DecidablePred P]
    (hp : ∀ i : ℕ, P (i+M) ↔ P i) (k r : ℕ) :
    hits P (k*M+r) = k*hits P M + hits P r := by
  have h (n : ℕ) : hits P (M+n) = hits P M + hits P n := by
    have hh (a : ℕ) : hits P a = ∑ i ∈ range a, if P i then 1 else 0 := by
      simp [hits]
    simp only [hh,sum_range_add]
    congr 1
    apply sum_congr rfl
    intro j _
    rw [add_comm M]
    exact if_congr (hp j) rfl rfl
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.succ_mul,add_comm (k*M),add_assoc,h,ih,Nat.succ_mul]
    omega

theorem periodic_density (P : ℕ → Prop) [DecidablePred P] (hM : 0 < M)
    (hp : ∀ i : ℕ, P (i+M) ↔ P i) :
    Tendsto (fun n : ℕ => (hits P n : ℝ) / n) atTop (𝓝 ((hits P M : ℝ) / M)) := by
  have hbound (n : ℕ) : hits P n ≤ n := (card_filter_le _ _).trans_eq (card_range n)
  have h : ∀ᶠ n : ℕ in atTop,
      |(hits P n : ℝ)/n - (hits P M : ℝ)/M| ≤ (M : ℝ)/n := by
    filter_upwards [eventually_gt_atTop 0] with n hn
    let k := n/M
    let r := n%M
    have he : k*M+r = n := Nat.div_add_mod' n M
    have hr : r ≤ M := (Nat.mod_lt n hM).le
    have hc := period_count P hp k r
    rw [he] at hc
    have h₁ : hits P n * M ≤ hits P M * n + M*M := by
      rw [hc]
      nlinarith [Nat.mul_le_mul_right M ((hbound r).trans hr),congrArg (hits P M * ·) he]
    have h₂ : hits P M * n ≤ hits P n * M + M*M := by
      rw [hc]
      nlinarith [Nat.mul_le_mul (hbound M) hr,congrArg (hits P M * ·) he]
    rw [abs_le]
    have hn' : (0 : ℝ) < n := by exact_mod_cast hn
    have hM' : (0 : ℝ) < M := by exact_mod_cast hM
    constructor
    · field_simp
      linarith [show (hits P M : ℝ)*n ≤ hits P n * (M : ℝ) + M*M by exact_mod_cast h₂]
    field_simp
    linarith [show (hits P n : ℝ)*M ≤ hits P M * (n : ℝ) + M*M by exact_mod_cast h₁]
  rw [tendsto_iff_dist_tendsto_zero]
  exact squeeze_zero' (Eventually.of_forall fun _ => dist_nonneg)
    (by simpa only [Real.dist_eq] using h)
    (tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop)

theorem fiber_density (u : Solution₁ (F : ℤ)) (hF : 0 < F)
    (hd : d ∣ F/u.y.natAbs.gcd F) :
    let g := u.y.natAbs.gcd F
    let N := F/g
    Tendsto (fun n : ℕ => (hits (fun i : ℕ => (u^i).y.natAbs.gcd F = g*d) n : ℝ)/n)
      atTop (𝓝 ((Nat.totient (N/d) : ℝ)/N)) := by
  let g := u.y.natAbs.gcd F
  let N := F/g
  have hg := Nat.gcd_pos_of_pos_right u.y.natAbs hF
  have hN := Nat.pos_of_dvd_of_pos (Nat.div_dvd_of_dvd (Nat.gcd_dvd_right u.y.natAbs F)) hF
  have hh (i : ℕ) : ((u^i).y.natAbs.gcd F = g*d) = (N.gcd i = d) := by
    rw [gcd_spectrum u hF]
    exact propext (mul_right_inj' hg.ne')
  let P := fun i : ℕ => (u^i).y.natAbs.gcd F = g*d
  have hc : hits P N = (N/d).totient := by
    rw [hits,Nat.totient_div_of_dvd hd]
    apply congrArg Finset.card
    exact Finset.filter_congr (fun i _ => Iff.of_eq (hh i))
  change Tendsto (fun n : ℕ => (hits P n : ℝ)/n) atTop (𝓝 (((N/d).totient : ℝ)/N))
  rw [← hc]
  apply periodic_density P hN
  intro i
  unfold P
  rw [hh,hh,Nat.gcd_add_self_right]

theorem coprime_coefficient (u : Solution₁ (F : ℤ)) (hF : 0 < F) (i : ℕ) :
    (u^i).y.natAbs.Coprime F ↔ i.Coprime F ∧ u.y.natAbs.Coprime F := by
  rw [Nat.coprime_iff_gcd_eq_one,gcd_coefficient _ hF,← Nat.coprime_iff_gcd_eq_one,
    Nat.coprime_mul_iff_left]

def Dilation (F r t : ℕ) : Prop :=
  0 < r ∧ 0 < t ∧ r*(r+1) = F/4*t^2 ∧ t.Coprime F

theorem lower_coordinate (u : Solution₁ (F : ℤ)) (h4 : 4 ∣ F) (hx : 1 < u.x) :
    ∃ r : ℕ, 0 < r ∧ u.x = 2*(r : ℤ)+1 := by
  have h : (2 : ℤ) ∣ u.x^2-1 := by
    rw [← u.prop_y]
    exact dvd_mul_of_dvd_left (Int.natCast_dvd_natCast.mpr
      ((by decide : 2 ∣ 4).trans h4)) _
  rcases Int.even_or_odd u.x with ⟨z,hz⟩|⟨z,hz⟩
  · have hh : (2 : ℤ) ∣ u.x^2 := (show (2 : ℤ) ∣ u.x by omega).trans
      (dvd_pow_self _ (by decide))
    omega
  exact ⟨z.toNat,by omega,by omega⟩

theorem dilation_iff (hu : IsFundamental u) (hF : 0 < F) (h4 : 4 ∣ F) (r t : ℕ) :
    Dilation F r t ↔
      u.y.natAbs.Coprime F ∧ ∃ i : ℕ, 0 < i ∧ i.Coprime F ∧
        (u^i).x = 2*(r : ℤ)+1 ∧ (u^i).y = t := by
  have h₄ : 4*((F/4 : ℕ) : ℤ) = F := by exact_mod_cast Nat.mul_div_cancel' h4
  constructor
  · rintro ⟨_,ht,he,hc⟩
    have hn : (r : ℤ)*(r+1) = ((F/4 : ℕ) : ℤ)*(t : ℤ)^2 := by exact_mod_cast he
    let v : Solution₁ (F : ℤ) := Solution₁.mk (2*r+1) t (by
      linear_combination 4 * hn + (t : ℤ)^2 * h₄)
    obtain ⟨i,hi⟩ := hu.eq_pow_of_nonneg (a := v) (by change 0 < 2*(r : ℤ)+1; omega)
      (by change 0 ≤ (t : ℤ); omega)
    have hx : (u^i).x = 2*(r : ℤ)+1 := by rw [← hi]; rfl
    have hy : (u^i).y = t := by rw [← hi]; rfl
    have hi' : 0 < i := by
      by_contra! hh
      have hz : i = 0 := by omega
      simp [hz] at hy
      omega
    have hc' := (coprime_coefficient u hF i).mp (by rw [hy,Int.natAbs_natCast]; exact hc)
    exact ⟨hc'.2,i,hi',hc'.1,hx,hy⟩
  rintro ⟨hc,i,hi,hi',hx,hy⟩
  have ht := y_positive hu.x_pos hu.2.1 hi
  have ht' : 0 < t := by omega
  have h₁ := (u^i).prop
  rw [hx,hy] at h₁
  have h₂ : (r : ℤ)*(r+1) = ((F/4 : ℕ) : ℤ)*(t : ℤ)^2 := by
    apply mul_left_cancel₀ (by decide : (4 : ℤ) ≠ 0)
    linear_combination h₁ - (t : ℤ)^2 * h₄
  have hc' := (coprime_coefficient u hF i).mpr ⟨hi',hc⟩
  rw [hy,Int.natAbs_natCast] at hc'
  have hr' : 0 < r := by
    by_contra! hh
    have hr₀ : r = 0 := by omega
    rw [hr₀] at h₁
    norm_num at h₁
    have : 0 < (F : ℤ)*(t : ℤ)^2 := by positivity
    nlinarith
  exact ⟨hr',ht',by exact_mod_cast h₂,hc'⟩

theorem infinite_dilations (hu : IsFundamental u) (hF : 0 < F) (h4 : 4 ∣ F) :
    {t : ℕ | ∃ r : ℕ, Dilation F r t}.Infinite ↔ u.y.natAbs.Coprime F := by
  constructor
  · intro hs
    obtain ⟨t,r,h⟩ := hs.nonempty
    exact ((dilation_iff hu hF h4 r t).mp h).1
  intro hc
  apply Set.infinite_of_forall_exists_gt
  intro N
  let i := 1 + N*F
  have hi : 0 < i := by unfold i; omega
  have hi' : i.Coprime F := by
    unfold i
    rw [Nat.coprime_iff_gcd_eq_one, Nat.gcd_comm,Nat.gcd_add_mul_right_right,Nat.gcd_one_right]
  have hx : 1 < (u^i).x := by
    have hp := Solution₁.x_pow_pos hu.x_pos i
    have ht := y_positive hu.x_pos hu.2.1 hi
    have he : 1 < (u^i).x^2 := by
      rw [Solution₁.prop_x]
      have : 0 < (F : ℤ)*(u^i).y^2 := by positivity
      linarith
    nlinarith
  have hy := y_positive hu.x_pos hu.2.1 hi
  obtain ⟨r,_,hr⟩ := lower_coordinate (u^i) h4 hx
  have hle (j : ℕ) : (j : ℤ) ≤ (u^j).y := by
    induction j with
    | zero => simp
    | succ j ih =>
      change ((j.succ : ℕ) : ℤ) ≤ (u^j.succ).y
      have := y_strict hu (Nat.lt_succ_self j)
      omega
  have hn : N < i := by unfold i; have := Nat.le_mul_of_pos_right N hF; omega
  refine ⟨(u^i).y.natAbs,⟨r,(dilation_iff hu hF h4 _ _).mpr ⟨hc,i,hi,hi',hr,by omega⟩⟩,?_⟩
  have := hle i
  omega

theorem dilation_spectrum :
    (∀ F : ℕ, 0 < F → ∀ u : Solution₁ (F : ℤ),
      let g := u.y.natAbs.gcd F
      let N := F/g
      (∀ i : ℕ, (u^i).y.natAbs.gcd F = (i*u.y.natAbs).gcd F) ∧
      (∀ v : ℕ, (∃ i : ℕ, 0 < i ∧ (u^i).y.natAbs.gcd F = v) ↔
        ∃ d : ℕ, d ∣ N ∧ v = g*d) ∧
      (∀ d : ℕ, d ∣ N →
        Tendsto (fun n : ℕ => (hits (fun i : ℕ => (u^i).y.natAbs.gcd F = g*d) n : ℝ)/n)
          atTop (𝓝 ((Nat.totient (N/d) : ℝ)/N)))) ∧
    (∀ n : ℕ, 4 ≤ n → ∀ u : Solution₁ (n.factorial : ℤ), IsFundamental u →
      (∀ r t : ℕ, Dilation n.factorial r t ↔
        u.y.natAbs.Coprime n.factorial ∧ ∃ i : ℕ, 0 < i ∧ i.Coprime n.factorial ∧
          (u^i).x = 2*(r : ℤ)+1 ∧ (u^i).y = t) ∧
      ((∃ r t : ℕ, Dilation n.factorial r t) ↔ u.y.natAbs.Coprime n.factorial) ∧
      ({t : ℕ | ∃ r : ℕ, Dilation n.factorial r t}.Infinite ↔ u.y.natAbs.Coprime n.factorial) ∧
      ((∃ m, IsSolution n m) ↔ u.y = 1)) := by
  refine ⟨fun _ hF u => ⟨gcd_coefficient u hF,gcd_fiber u hF,fun _ => fiber_density u hF⟩,?_⟩
  intro n hn u hu
  have h4 := Nat.dvd_factorial (by decide : 0 < 4) hn
  have he := dilation_iff hu (Nat.factorial_pos _) h4
  have hs := infinite_dilations hu (Nat.factorial_pos _) h4
  refine ⟨he,⟨?_,?_⟩,hs,?_⟩
  · rintro ⟨r,t,h⟩
    exact ((he r t).mp h).1
  · intro hc
    obtain ⟨t,r,h⟩ := (hs.mpr hc).nonempty
    exact ⟨r,t,h⟩
  have hr := (rho_one_iff u (by decide : 0 < 1)).mpr (by simp)
  rw [exact_coefficient hu (by decide : 0 < 1) (by simp),hr,pow_one,Nat.cast_one]

/-- Translate target-order indices to the generating unit of the
ambient integral order. Equality of both scaled coordinates is the
coordinate meaning of beta = epsilon^h. -/
theorem dilation_base_index {D : ℤ} {s : ℕ} (v : Solution₁ D) (h a : ℕ)
    (hx : u.x = (v^h).x) (hy : (s : ℤ)*u.y = (v^h).y) :
    (u^a).x = (v^(h*a)).x ∧ (s : ℤ)*(u^a).y = (v^(h*a)).y := by
  rw [pow_mul, (pell_chebyshev u a).1, (pell_chebyshev (v^h) a).1, power_y,
    power_y (v^h), ← mul_assoc, hy, hx]
  exact ⟨rfl,rfl⟩

end Brocard.Orders
