import Brocard.V.ExponentDivisibility

/-!
Claim V1.34. A divisibility between the exponent and the available
coefficient absorbs all repeated prime factors of the conductor.
The relative index is computed as the least positive power of the
larger-order generator returning to the smaller order.
-/

namespace Brocard.Orders

open Pell Finset UniqueFactorizationMonoid

variable {D : ℤ} {u : Solution₁ D} {f g H a b p n : ℕ}

theorem first_depth_lower (hu : IsFundamental u) (hH : 0 < H) (hf : 0 < f)
    (h : f*H ∣ (u^H).y.natAbs) (hp : p.Prime) (hd : p ∣ f) :
    f.factorization p + (rho u p).factorization p ≤ firstDepth u p := by
  have hd' : p ∣ (u^H).y.natAbs := (hd.trans (dvd_mul_right f H)).trans h
  have hr := (return_iff u hp.pos H).mp (Int.natCast_dvd.mpr hd')
  obtain ⟨k,hk⟩ := hr
  have hk' : 0 < k := Nat.pos_of_ne_zero (by intro he; simp [he] at hk; omega)
  have hy := y_positive hu.x_pos hu.2.1 hH
  have hval := (Nat.factorization_le_iff_dvd (mul_pos hf hH).ne'
    (Int.natAbs_ne_zero.mpr hy.ne')).mpr h p
  obtain ⟨hr,hd''⟩ := rho_spec u hp.pos
  change (f*H).factorization p ≤ yVal (u^H) p at hval
  rw [Nat.factorization_mul hf.ne' hH.ne', Finsupp.add_apply,hk,
    Nat.factorization_mul hr.ne' hk'.ne',Finsupp.add_apply,pow_mul,
    yVal_lift hp (Solution₁.x_pow_pos hu.x_pos _) (y_positive hu.x_pos hu.2.1 hr) hd'' hk'] at hval
  unfold firstDepth
  omega

theorem rho_simple (hu : IsFundamental u) (hH : 0 < H) (hf : 0 < f)
    (h : f*H ∣ (u^H).y.natAbs) :
    rho u f = f.primeFactors.lcm (rho u) := by
  rw [composite_return u hf]
  apply Finset.lcm_congr rfl
  intro p hm
  obtain ⟨hp,hd,_⟩ := Nat.mem_primeFactors.mp hm
  have hl := first_depth_lower hu hH hf h hp hd
  rw [prime_power_return hu hp (hp.factorization_pos_of_dvd hf.ne' hd),
    Nat.sub_eq_zero_of_le (show f.factorization p ≤ firstDepth u p by omega),pow_zero,mul_one]

theorem rho_radical (hu : IsFundamental u) (hH : 0 < H) (hf : 0 < f)
    (h : f*H ∣ (u^H).y.natAbs) : rho u f = rho u (radical f) := by
  apply Nat.dvd_antisymm _ (rho_dvd u (Nat.radical_pos _) hf radical_dvd_self)
  rw [rho_simple hu hH hf h]
  apply Finset.lcm_dvd_iff.mpr
  intro p hm
  obtain ⟨hp,hd,_⟩ := Nat.mem_primeFactors.mp hm
  exact rho_dvd _ hp.pos (Nat.radical_pos _) ((dvd_radical_iff_of_irreducible
    (Nat.prime_iff.mp hp).irreducible hf.ne').mpr hd)

theorem rho_lcm (u : Solution₁ D) (ha : 0 < a) (hb : 0 < b) :
    rho u (a.lcm b) = (rho u a).lcm (rho u b) := by
  have hc := Nat.lcm_pos ha hb
  symm
  rw [Nat.lcm_eq_iff]
  refine ⟨rho_dvd u ha hc (Nat.dvd_lcm_left _ _),rho_dvd u hb hc (Nat.dvd_lcm_right _ _),?_⟩
  intro j
  rw [← return_iff _ ha,← return_iff _ hb,← return_iff _ hc,
    Int.natCast_dvd,Int.natCast_dvd,Int.natCast_dvd]
  exact Nat.lcm_dvd

/-- The smaller order has conductor f, the larger one f/g.
The unit u to the power ρ(f/g) generates the latter group. -/
noncomputable def relative (u : Solution₁ D) (f g : ℕ) : ℕ :=
  rho (u ^ rho u (f/g)) f

theorem relative_formula (u : Solution₁ D) (hf : 0 < f) (hg : g ∣ f) :
    relative u f g = rho u f / rho u (f/g) := by
  have hd := Nat.div_dvd_of_dvd hg
  have hx := Nat.pos_of_dvd_of_pos hd hf
  have hr := rho_dvd u hx hf hd
  have ht := (rho_spec u hx).1
  unfold relative
  suffices ∀ i, rho (u ^ rho u (f/g)) f ∣ i ↔ rho u f / rho u (f/g) ∣ i by
    exact Nat.dvd_antisymm ((this _).mpr (dvd_refl _)) ((this _).mp (dvd_refl _))
  intro i
  rw [← return_iff _ hf,← pow_mul,return_iff _ hf,Nat.div_dvd_iff_dvd_mul hr ht]

theorem conductor_radical (hu : IsFundamental u) (hn : 4 ≤ n)
    (h : (n.factorial : ℤ) = D*(u^H).y^2) (hH : 0 < H)
    (hs : (u^H).y.natAbs = f * (n/2).factorial) :
    (∀ a : ℕ, a ∣ f → rho u a = rho u (radical a) ∧
      rho u a = a.primeFactors.lcm (rho u)) ∧
    (∀ g : ℕ, g ∣ f → RowGenerator u (f/g) (rho u (f/g)) ∧
      relative u f g = rho u f / rho u (f/g)) := by
  have hk := (exponent_divisibility hn hu.1 hu.2.1 h hH).2
  have hf : 0 < f := Nat.pos_of_ne_zero (by
    intro he
    exact Int.natAbs_ne_zero.mpr (y_positive hu.x_pos hu.2.1 hH).ne' (by simp [hs,he]))
  constructor
  · intro a ha
    have h₁ := Nat.pos_of_dvd_of_pos ha hf
    have h₂ : a*H ∣ (u^H).y.natAbs := by rw [hs]; exact Nat.mul_dvd_mul ha hk
    exact ⟨rho_radical hu hH h₁ h₂,rho_simple hu hH h₁ h₂⟩
  intro g hg
  exact ⟨row_generator hu (Nat.pos_of_dvd_of_pos (Nat.div_dvd_of_dvd hg) hf),
    relative_formula u hf hg⟩

end Brocard.Orders
