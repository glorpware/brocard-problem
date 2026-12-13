import Brocard.V.BinomialReturns
import Brocard.Arithmetic.ChebyshevCoordinates

/-!
Claim V1.17. Exact first returns for prime powers and positive
composite moduli. Once p divides the second coefficient, the
p-th power adds exactly one digit, even at p = 2.
-/

namespace Brocard.Orders

open Pell Finset

variable {D : ℤ} {u : Solution₁ D} {p q e i j : ℕ}

/-- The multiplier in the y coordinate of a k-th power. -/
def multiplier (x : ℤ) (k : ℕ) : ℤ := ((pellBase x)^k).y

theorem power_y (u : Solution₁ D) (k : ℕ) : (u^k).y = u.y * multiplier u.x k := by
  unfold multiplier
  rw [(pell_chebyshev u k).2,(pell_chebyshev (pellBase u.x) k).2]
  simp [pellBase]

/-- For every divisor of x²−1, that divisor divides the multiplier
if and only if it divides the exponent. The modulus need not be prime. -/
theorem multiplier_iff {x : ℤ} (hd : (q : ℤ) ∣ x^2-1) (i : ℕ) :
    (q : ℤ) ∣ multiplier x i ↔ q ∣ i := by
  refine ⟨shared_divisor_divides_index _ _ _ hd,?_⟩
  intro h
  have hx := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hd
  push_cast at hx
  have ht : (x : ZMod q)^2 = 1 := sub_eq_zero.mp hx
  have h₀ : (i : ZMod q) = 0 := (ZMod.natCast_eq_zero_iff i q).mpr h
  have hv := (chebyshev_reduction (Int.castRingHom (ZMod q)) x ht i).2
  change (x : ZMod q) * (multiplier x i : ZMod q) = (i : ZMod q) * (x : ZMod q)^i at hv
  rw [h₀,zero_mul] at hv
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  calc
    _ = (x : ZMod q)^2 * multiplier x i := by rw [ht,one_mul]
    _ = 0 := by rw [sq,mul_assoc,hv,mul_zero]

def yVal (u : Solution₁ D) (p : ℕ) := u.y.natAbs.factorization p

theorem yVal_iff (hp : p.Prime) (hy : u.y ≠ 0) :
    (p : ℤ)^e ∣ u.y ↔ e ≤ yVal u p := by
  rw [← Int.natAbs_dvd_natAbs,Int.natAbs_pow,Int.natAbs_natCast]
  exact hp.pow_dvd_iff_le_factorization (Int.natAbs_ne_zero.mpr hy)

theorem yVal_step (u : Solution₁ D) (hp : p.Prime) (hy : u.y ≠ 0)
    (h : (p : ℤ) ∣ u.y) : yVal (u^p) p = yVal u p + 1 := by
  have h₁ : (p : ℤ) ∣ u.x^2-1 := by
    rw [← u.prop_y]
    exact dvd_mul_of_dvd_right (h.trans (dvd_pow_self _ (by decide))) _
  have h₂ : ((p^2 : ℕ) : ℤ) ∣ u.x^2-1 := by
    rw [← u.prop_y,Nat.cast_pow]
    exact dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd h 2) _
  have hm : (p : ℤ) ∣ multiplier u.x p := (multiplier_iff h₁ p).mpr (dvd_refl p)
  have hn : ¬ (p : ℤ)^2 ∣ multiplier u.x p := by
    intro he
    have hd := (multiplier_iff h₂ p).mp (by simpa using he)
    have hh := Nat.le_of_dvd hp.pos hd
    nlinarith [hp.two_le]
  have h₀ : (multiplier u.x p).natAbs ≠ 0 := by
    apply Int.natAbs_ne_zero.mpr
    intro h
    exact hn (by rw [h]; exact dvd_zero _)
  have he : (multiplier u.x p).natAbs.factorization p = 1 := by
    have hl := hp.factorization_pos_of_dvd h₀ (Int.natCast_dvd.mp hm)
    have hu : ¬ 2 ≤ (multiplier u.x p).natAbs.factorization p := by
      intro h
      apply hn
      rw [← Int.natAbs_dvd_natAbs,Int.natAbs_pow,Int.natAbs_natCast]
      exact (hp.pow_dvd_iff_le_factorization h₀).mpr h
    omega
  unfold yVal
  rw [power_y,Int.natAbs_mul,Nat.factorization_mul (Int.natAbs_ne_zero.mpr hy) h₀,
    Finsupp.add_apply,he]

theorem y_positive (hx : 0 < u.x) (hy : 0 < u.y) (hi : 0 < i) : 0 < (u^i).y := by
  cases i with
  | zero => omega
  | succ i => exact Solution₁.y_pow_succ_pos hx hy i

theorem multiplier_ne_zero (hx : 0 < u.x) (hy : 0 < u.y) (hi : 0 < i) :
    multiplier u.x i ≠ 0 := by
  have h := y_positive hx hy hi
  intro he
  rw [power_y,he,mul_zero] at h
  exact lt_irrefl _ h

theorem yVal_lift (hp : p.Prime) (hx : 0 < u.x) (hy : 0 < u.y)
    (h : (p : ℤ) ∣ u.y) (hi : 0 < i) :
    yVal (u^i) p = yVal u p + i.factorization p := by
  induction i using Nat.strong_induction_on generalizing u with
  | h i ih =>
    by_cases hd : p ∣ i
    · obtain ⟨k,rfl⟩ := hd
      have h₁ : 0 < k := Nat.pos_of_ne_zero (by intro he; simp [he] at hi)
      have hk : k < p*k := lt_mul_of_one_lt_left h₁ hp.one_lt
      have hy' : (p : ℤ) ∣ (u^p).y := by rw [power_y]; exact dvd_mul_of_dvd_left h _
      rw [pow_mul,ih k hk (Solution₁.x_pow_pos hx p) (y_positive hx hy hp.pos) hy' h₁,
        yVal_step _ hp hy.ne' h,Nat.factorization_mul hp.ne_zero h₁.ne',
        Finsupp.add_apply,hp.factorization_self,add_assoc]
    have hg : (p : ℤ) ∣ u.x^2-1 := by
      rw [← u.prop_y]
      exact dvd_mul_of_dvd_right (h.trans (dvd_pow_self _ (by decide))) _
    have hv : ¬p ∣ (multiplier u.x i).natAbs := by
      intro he
      exact hd ((multiplier_iff hg i).mp (Int.natCast_dvd.mpr he))
    unfold yVal
    rw [power_y, Int.natAbs_mul,Nat.factorization_mul (Int.natAbs_ne_zero.mpr hy.ne')
      (Int.natAbs_ne_zero.mpr (multiplier_ne_zero hx hy hi)),Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd hv,Nat.factorization_eq_zero_of_not_dvd hd]

noncomputable def firstDepth (u : Solution₁ D) (p : ℕ) := yVal (u ^ rho u p) p

theorem return_power_iff (hu : IsFundamental u) (hp : p.Prime) (he : 0 < e) (i : ℕ) :
    rho u (p^e) ∣ i ↔ rho u p * p^(e-firstDepth u p) ∣ i := by
  have hq := pow_pos hp.pos e
  obtain ⟨hr,h₁⟩ := rho_spec u hp.pos
  by_cases hi : i = 0
  · simp [hi]
  by_cases hd : rho u p ∣ i
  · obtain ⟨k,rfl⟩ := hd
    have hk : 0 < k := Nat.pos_of_ne_zero (by intro ht; simp [ht] at hi)
    have hy := y_positive hu.x_pos hu.2.1 hr
    rw [Nat.mul_dvd_mul_iff_left hr,← return_iff _ hq,Nat.cast_pow,pow_mul,
      yVal_iff hp (y_positive (Solution₁.x_pow_pos hu.x_pos _) hy hk).ne',
      yVal_lift hp (Solution₁.x_pow_pos hu.x_pos _) hy h₁ hk,
      hp.pow_dvd_iff_le_factorization hk.ne']
    unfold firstDepth
    omega
  exact iff_of_false (fun hh => hd ((rho_dvd u hp.pos hq (dvd_pow_self _ he.ne')).trans hh))
    (fun hh => hd ((dvd_mul_right _ _).trans hh))

theorem prime_power_return (hu : IsFundamental u) (hp : p.Prime) (he : 0 < e) :
    rho u (p^e) = rho u p * p^(e-firstDepth u p) :=
  Nat.dvd_antisymm ((return_power_iff hu hp he _).mpr (dvd_refl _))
    ((return_power_iff hu hp he _).mp (dvd_refl _))

theorem composite_return (u : Solution₁ D) (hq : 0 < q) :
    rho u q = q.primeFactors.lcm (fun p => rho u (p^q.factorization p)) := by
  let L := q.primeFactors.lcm (fun p => rho u (p^q.factorization p))
  apply Nat.dvd_antisymm
  · apply (return_iff _ hq L).mp
    rw [Int.natCast_dvd,Nat.dvd_iff_prime_pow_dvd_dvd]
    intro p e hp he
    by_cases ht : e = 0
    · simp [ht]
    have hd : p ∣ q := (dvd_pow_self p ht).trans he
    have hm := Nat.mem_primeFactors.mpr ⟨hp,hd,hq.ne'⟩
    have hr := (return_iff u (pow_pos hp.pos (q.factorization p)) L).mpr
      (Finset.dvd_lcm (f := fun p => rho u (p^q.factorization p)) hm)
    exact ((hp.pow_dvd_iff_dvd_ordProj hq.ne').mp he).trans (Int.natCast_dvd.mp hr)
  apply Finset.lcm_dvd_iff.mpr
  intro p hp
  exact rho_dvd u (pow_pos (Nat.mem_primeFactors.mp hp).1.pos _) hq (Nat.ordProj_dvd q p)

theorem two_odd_coefficient (hu : IsFundamental u) (ho : Odd u.y) :
    rho u 2 = 2 ∧ firstDepth u 2 = 1 + u.x.natAbs.factorization 2 := by
  have hd : (2 : ℤ) ∣ (u^2).y := by rw [square_y]; exact dvd_mul_of_dvd_left (dvd_mul_right _ _) _
  have hl := rho_le (q := 2) (by decide) (by decide : 0 < 2) (by simpa using hd : ((2 : ℕ) : ℤ) ∣ (u^2).y)
  have hn : ¬(2 : ℤ) ∣ u.y := by
    obtain ⟨a,ha⟩ := ho
    omega
  have hn' : rho u 2 ≠ 1 :=
    fun hh => hn (by simpa using (rho_one_iff u (by decide : 0 < 2)).mp hh)
  have hr := (rho_spec u (by decide : 0 < 2)).1
  have he : rho u 2 = 2 := by omega
  have ht : ¬ (2 : ℕ) ∣ u.y.natAbs := fun h => hn (by simpa using Int.natCast_dvd.mpr h)
  have hx := Int.natAbs_ne_zero.mpr hu.x_pos.ne'
  have hy := Int.natAbs_ne_zero.mpr hu.2.1.ne'
  refine ⟨he,?_⟩
  unfold firstDepth yVal
  rw [he,square_y,mul_assoc,Int.natAbs_mul,Int.natAbs_mul,show (2 : ℤ).natAbs = 2 by rfl,
    Nat.factorization_mul (by decide) (mul_ne_zero hx hy),Finsupp.add_apply,
    Nat.factorization_mul hx hy,Finsupp.add_apply,Nat.prime_two.factorization_self,
    Nat.factorization_eq_zero_of_not_dvd ht,add_zero]

theorem all_returns (hu : IsFundamental u) :
    (∀ p e : ℕ, p.Prime → 1 ≤ e →
      rho u (p^e) = rho u p * p^(e-firstDepth u p)) ∧
    (∀ q : ℕ, 0 < q → rho u q =
      q.primeFactors.lcm fun p => rho u (p^q.factorization p)) ∧
    (Odd u.y → rho u 2 = 2 ∧ firstDepth u 2 = 1 + u.x.natAbs.factorization 2) :=
  ⟨fun _ _ => prime_power_return hu,fun _ => composite_return u,two_odd_coefficient hu⟩

end Brocard.Orders
