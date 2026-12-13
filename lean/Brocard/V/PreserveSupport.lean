import Brocard.V.ConductorRadical

/-!
Claim V1.35. When enlarging an order without losing radicand
support, only the last copy of a ramified 3 can change the index.
The gcd identity for two relative indices holds unconditionally.
-/

namespace Brocard.Orders

open Pell Finset

variable {D : ℤ} {u : Solution₁ D} {f g j H a b p n : ℕ}

theorem div_gcd_eq_div_lcm (hf : 0 < f) (ha : a ∣ f) (hb : b ∣ f) :
    (f/a).gcd (f/b) = f/(a.lcm b) := by
  have h := Nat.div_lcm_eq_div_gcd (Nat.div_dvd_of_dvd ha) (Nat.div_dvd_of_dvd hb)
  rw [Nat.div_div_self ha hf.ne',Nat.div_div_self hb hf.ne'] at h
  rw [h,Nat.div_div_self ((Nat.gcd_dvd_left _ _).trans (Nat.div_dvd_of_dvd ha)) hf.ne']

theorem relative_gcd (u : Solution₁ D) (hf : 0 < f) (hg : g ∣ f) (hj : j ∣ f) :
    (relative u f g).gcd (relative u f j) = relative u f (g.gcd j) := by
  have hd := Nat.div_dvd_of_dvd hg
  have he := Nat.div_dvd_of_dvd hj
  have ha := Nat.pos_of_dvd_of_pos hd hf
  have hb := Nat.pos_of_dvd_of_pos he hf
  rw [relative_formula u hf hg, relative_formula u hf hj,
    relative_formula u hf ((Nat.gcd_dvd_left _ _).trans hg),
    div_gcd_eq_div_lcm (rho_spec u hf).1 (rho_dvd _ ha hf hd) (rho_dvd _ hb hf he),
    ← rho_lcm u ha hb,Nat.div_lcm_eq_div_gcd hg hj]

theorem ramified_return (u : Solution₁ D) (hp : p.Prime) (hd : (p : ℤ) ∣ D) :
    rho u p = 1 ∨ rho u p = p := by
  apply hp.eq_one_or_self_of_dvd
  rw [← return_iff _ hp.pos,power_y]
  have h : (p : ℤ) ∣ u.x^2-1 := by rw [← u.prop_y]; exact dvd_mul_of_dvd_left hd _
  exact dvd_mul_of_dvd_right ((multiplier_iff h p).mpr (dvd_refl _)) _

theorem ramified_exception (hu : IsFundamental u) (hH : 0 < H) (hf : 0 < f)
    (h : f*H ∣ (u^H).y.natAbs) (hp : p.Prime) (hd : p ∣ f) (hD : (p : ℤ) ∣ D)
    (hr : rho u p = p) : p = 3 := by
  have h₁ := first_depth_lower hu hH hf h hp hd
  unfold firstDepth at h₁
  rw [hr,hp.factorization_self] at h₁
  have h₂ : 2 ≤ yVal (u^p) p := by
    have := hp.factorization_pos_of_dvd hf.ne' hd
    omega
  have h₃ := (yVal_iff hp (y_positive hu.x_pos hu.2.1 hp.pos).ne').mpr h₂
  have hn : ¬ (p : ℤ) ∣ u.y := fun he => hp.ne_one (hr.symm.trans ((rho_one_iff _ hp.pos).mpr he))
  rw [power_y] at h₃
  have hm := (Nat.prime_iff_prime_int.mp hp).pow_dvd_of_dvd_mul_left 2 hn h₃
  have hv : (p : ℤ) ∣ u.x^2-1 := by rw [← u.prop_y]; exact dvd_mul_of_dvd_left hD _
  rcases hp.eq_two_or_odd with rfl|ho
  · rw [multiplier,square_y] at hm
    change ((2 : ℕ) : ℤ)^2 ∣ 2*u.x*1 at hm
    have he : (2 : ℤ) ∣ u.x := by norm_num at hm; omega
    have hx := he.trans (dvd_pow_self u.x (by decide : 2 ≠ 0))
    norm_num at hv
    omega
  have := hp.two_le
  by_contra hh
  exact multiplier_depth_one hp (by omega) hv hm

def SameSupport (D : ℤ) (f g : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → (p : ℤ) ∣ D*(f : ℤ)^2 →
    (p : ℤ) ∣ D*((f/g : ℕ) : ℤ)^2

def ThreeCase (u : Solution₁ D) (f g : ℕ) : Prop :=
  3 ∣ f ∧ (3 : ℤ) ∣ D ∧ ¬3 ∣ f/g ∧ rho u 3 = 3 ∧ ¬3 ∣ rho u (f/g)

theorem only_three (hu : IsFundamental u) (hH : 0 < H) (hf : 0 < f)
    (h : f*H ∣ (u^H).y.natAbs) (hg : g ∣ f) (hs : SameSupport D f g)
    (hp : p.Prime) (hd : p ∣ f) (hn : ¬rho u p ∣ rho u (f/g)) :
    p = 3 ∧ ThreeCase u f g := by
  have ha := Nat.pos_of_dvd_of_pos (Nat.div_dvd_of_dvd hg) hf
  have he : ¬p ∣ f/g := fun h' => hn (rho_dvd u hp.pos ha h')
  have hD : (p : ℤ) ∣ D := by
    have h₁ := hs p hp (dvd_mul_of_dvd_right
      ((Int.natCast_dvd_natCast.mpr hd).trans (dvd_pow_self _ (by decide))) _)
    have hp' := Nat.prime_iff_prime_int.mp hp
    exact (hp'.dvd_or_dvd h₁).resolve_right fun hh =>
      he (Int.natCast_dvd_natCast.mp (hp'.dvd_of_dvd_pow hh))
  have hr := (ramified_return u hp hD).resolve_left (by intro ht; rw [ht] at hn; exact hn (one_dvd _))
  obtain rfl := ramified_exception hu hH hf h hp hd hD hr
  exact ⟨rfl,hd,by simpa using hD,he,hr,by rw [hr] at hn; exact hn⟩

theorem preserve_support (hu : IsFundamental u) (hn : 4 ≤ n)
    (h : (n.factorial : ℤ) = D*(u^H).y^2) (hH : 0 < H)
    (hs : (u^H).y.natAbs = f * (n/2).factorial)
    (hg : g ∣ f) (ht : SameSupport D f g) :
    (ThreeCase u f g → relative u f g = 3) ∧
    (¬ThreeCase u f g → relative u f g = 1) ∧
    (∀ j : ℕ, j ∣ f → (relative u f g).gcd (relative u f j) = relative u f (g.gcd j)) := by
  have hf : 0 < f := Nat.pos_of_ne_zero (by
    intro he
    exact Int.natAbs_ne_zero.mpr (y_positive hu.x_pos hu.2.1 hH).ne' (by simp [hs,he]))
  have hv : f*H ∣ (u^H).y.natAbs := by
    rw [hs]
    exact Nat.mul_dvd_mul (dvd_refl _) (exponent_divisibility hn hu.1 hu.2.1 h hH).2
  have hd := Nat.div_dvd_of_dvd hg
  have ha := Nat.pos_of_dvd_of_pos hd hf
  have hr := (rho_spec u ha).1
  have he := rho_dvd u ha hf hd
  refine ⟨?_,?_,fun _ hj => relative_gcd _ hf hg hj⟩
  · rintro ⟨hd3,_,_,he3,hn3⟩
    rw [relative_formula _ hf hg]
    apply Nat.div_eq_of_eq_mul_left hr
    apply Nat.dvd_antisymm
    · rw [rho_simple hu hH hf hv]
      apply Finset.lcm_dvd_iff.mpr
      intro p hp
      by_cases h' : rho u p ∣ rho u (f/g)
      · exact dvd_mul_of_dvd_right h' _
      obtain ⟨hl,hdp,_⟩ := Nat.mem_primeFactors.mp hp
      have h₁ := (only_three hu hH hf hv hg ht hl hdp h').1
      rw [h₁,he3]
      exact dvd_mul_right _ _
    have hp3 : Nat.Prime 3 := by decide
    have hc := hp3.coprime_iff_not_dvd.mpr hn3
    apply hc.mul_dvd_of_dvd_of_dvd _ he
    simpa only [he3] using rho_dvd u hp3.pos hf hd3
  intro hn3
  have h₁ : rho u f ∣ rho u (f/g) := by
    rw [rho_simple hu hH hf hv]
    apply Finset.lcm_dvd_iff.mpr
    intro p hp
    obtain ⟨hl,hdp,_⟩ := Nat.mem_primeFactors.mp hp
    by_contra h'
    exact hn3 (only_three hu hH hf hv hg ht hl hdp h').2
  rw [relative_formula _ hf hg,Nat.dvd_antisymm h₁ he,Nat.div_self hr]

end Brocard.Orders
