import Brocard.V.GeneratorHeight
import Brocard.V.HalfFactorial
import Brocard.Arithmetic.PellStrongDivisibility
import Brocard.Arithmetic.UpperHalfPrime

/-!
Claim V1.16. Scalar returns, including composite moduli, at every
integral order in the binomial chain. The smallest exponent at the
bottom tests the exact coefficient of the Brown equation. Flatness
of the adjacent indices tests just a divisibility.
-/

namespace Brocard.Orders

open Pell Brocard.Packing Brocard.Carries

variable {D : ℤ} {u : Solution₁ D} {i j q r n k : ℕ}

/-- Pigeonhole in the finite set of coordinate pairs, followed by
division in the group of integral norm-one units. -/
theorem exists_return (u : Solution₁ D) (hq : 0 < q) :
    ∃ i : ℕ, 0 < i ∧ (q : ℤ) ∣ (u^i).y := by
  letI : NeZero q := ⟨hq.ne'⟩
  let f (i : ℕ) := (((u^i).x : ZMod q), ((u^i).y : ZMod q))
  obtain ⟨a,b,hne,he⟩ := Finite.exists_ne_map_eq_of_infinite f
  obtain ⟨a,b,hab,he⟩ : ∃ a b : ℕ, a < b ∧ f a = f b := by
    rcases lt_or_gt_of_ne hne with h|h
    · exact ⟨a,b,h,he⟩
    exact ⟨b,a,h,he.symm⟩
  have he' : u^(b-a) = u^b * (u^a)⁻¹ := by
    rw [eq_mul_inv_iff_mul_eq, ← pow_add, Nat.sub_add_cancel hab.le]
  refine ⟨b-a,by omega,?_⟩
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  rw [he',Solution₁.y_mul,Solution₁.y_inv,Solution₁.x_inv]
  push_cast
  have hx := congrArg Prod.fst he
  have hy := congrArg Prod.snd he
  dsimp only [f] at hx hy
  rw [hx,hy]
  ring

noncomputable def rho (u : Solution₁ D) (q : ℕ) : ℕ := by
  classical
  exact if h : 0 < q then Nat.find (exists_return u h) else 0

theorem rho_spec (u : Solution₁ D) (hq : 0 < q) :
    0 < rho u q ∧ (q : ℤ) ∣ (u^rho u q).y := by
  classical
  unfold rho
  rw [dif_pos hq]
  exact Nat.find_spec (exists_return u hq)

theorem rho_le (hq : 0 < q) (hi : 0 < i) (h : (q : ℤ) ∣ (u^i).y) :
    rho u q ≤ i := by
  classical
  unfold rho
  rw [dif_pos hq]
  exact Nat.find_min' (exists_return u hq) ⟨hi,h⟩

theorem return_iff (u : Solution₁ D) (hq : 0 < q) (i : ℕ) :
    (q : ℤ) ∣ (u^i).y ↔ rho u q ∣ i := by
  obtain ⟨hr,hd⟩ := rho_spec u hq
  constructor
  · intro h
    have he := le_antisymm
      (rho_le hq (Nat.gcd_pos_of_pos_left i hr) (common_at_gcd u hd h))
      (Nat.le_of_dvd hr (Nat.gcd_dvd_left _ _))
    exact he.symm ▸ Nat.gcd_dvd_right (rho u q) i
  intro h
  exact hd.trans (divides_at_multiple u h)

theorem rho_dvd (u : Solution₁ D) (hq : 0 < q) (hr : 0 < r) (h : q ∣ r) :
    rho u q ∣ rho u r := by
  apply (return_iff u hq _).mp
  exact (Int.natCast_dvd_natCast.mpr h).trans (rho_spec u hr).2

theorem rho_one_iff (u : Solution₁ D) (hq : 0 < q) : rho u q = 1 ↔ (q : ℤ) ∣ u.y := by
  simpa using (return_iff u hq 1).symm

/-- Generators in all integral suborders, using the coordinate map
a + b√(Dq²) ↦ a + qb√D. The index is the least scalar return. -/
def RowGenerator (u : Solution₁ D) (q i : ℕ) : Prop :=
  ∃ v : Solution₁ (D*(q:ℤ)^2), IsFundamental v ∧
    v.x = (u^i).x ∧ (q : ℤ)*v.y = (u^i).y

theorem x_of_y_le {a b : Solution₁ D} (hd : 0 < D) (hb : 0 < b.x)
    (ha : 0 ≤ a.y) (h : a.y ≤ b.y) : a.x ≤ b.x := by
  have ht : a.x^2 ≤ b.x^2 := by
    rw [a.prop_x, b.prop_x]
    exact add_le_add_left
      (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ha h _) hd.le) _
  nlinarith

theorem row_generator (hu : IsFundamental u) (hq : 0 < q) :
    RowGenerator u q (rho u q) := by
  have hq' : 0 < (q : ℤ) := by exact_mod_cast hq
  obtain ⟨hr,⟨b,hb⟩⟩ := rho_spec u hq
  let a := u^rho u q
  have hx : 0 < a.x := Solution₁.x_pow_pos hu.x_pos _
  have hy : 0 < a.y := by simpa [a] using y_strict hu hr
  have hp : 1 < a.x := by
    have ht := mul_pos hu.d_pos (sq_pos_of_pos hy)
    nlinarith [a.prop_x]
  have hbp : 0 < b := pos_of_mul_pos_right (hb ▸ hy : 0 < (q : ℤ)*b) hq'.le
  have hn : a.x^2 - D * (q : ℤ)^2 * b^2 = 1 := by
    rw [mul_assoc,← mul_pow,← hb]
    exact a.prop
  refine ⟨Solution₁.mk a.x b hn,⟨hp,hbp,?_⟩,rfl,hb.symm⟩
  intro w hw
  let c := (q : ℤ)*|w.y|
  have hc : 0 < c := mul_pos hq' (abs_pos.mpr (Solution₁.y_ne_zero_of_one_lt_x hw))
  have hnorm : w.x^2 - D*c^2 = 1 := by
    unfold c
    rw [mul_pow,sq_abs,← mul_assoc]
    exact w.prop
  let z := Solution₁.mk w.x c hnorm
  have hz : 0 < z.x := zero_lt_one.trans hw
  have hzy : 0 < z.y := hc
  obtain ⟨j,hj⟩ := hu.eq_pow_of_nonneg hz hzy.le
  have hj' : 0 < j := by
    by_contra! ht
    have : j = 0 := by omega
    simp [hj,this] at hzy
  have hd : (q : ℤ) ∣ (u^j).y := by rw [← hj]; exact ⟨|w.y|,rfl⟩
  have hyz : a.y ≤ z.y := by rw [hj]; exact y_mono hu (rho_le hq hj' hd)
  exact x_of_y_le (a := a) (b := z) hu.d_pos hz hy.le hyz

theorem exact_coefficient (hu : IsFundamental u) (hq : 0 < q)
    (he : (n.factorial : ℤ) = D*(q : ℤ)^2) :
    (∃ m, IsSolution n m) ↔ (u^rho u q).y = (q : ℤ) := by
  obtain ⟨hr,hd⟩ := rho_spec u hq
  have hq' : 0 < (q : ℤ) := by exact_mod_cast hq
  constructor
  · rintro ⟨m,hm⟩
    unfold IsSolution at hm
    have hm' : (n.factorial : ℤ) + 1 = (m : ℤ)^2 := by exact_mod_cast hm
    have hx : 0 < (m : ℤ) := by
      have h : 0 < m := by
        by_contra! hv
        have : m = 0 := by omega
        simp [this] at hm
      exact_mod_cast h
    let a : Solution₁ D := Solution₁.mk m q (by linear_combination he - hm')
    obtain ⟨i,hi⟩ := hu.eq_pow_of_nonneg (a := a) hx hq'.le
    have hy : (u^i).y = q := by rw [← hi]; rfl
    have hi' : 0 < i := by
      by_contra! ht
      have : i = 0 := by omega
      rw [this,pow_zero,Solution₁.y_one] at hy
      omega
    have hle : rho u q ≤ i := rho_le hq hi' (by rw [hy])
    have hp : 0 < (u^rho u q).y := by simpa using y_strict hu hr
    exact le_antisymm ((y_mono hu hle).trans hy.le) (Int.le_of_dvd hp hd)
  intro hy
  have hp := (u^rho u q).prop_x
  rw [hy,← he, add_comm] at hp
  refine ⟨(u^rho u q).x.natAbs,?_⟩
  unfold IsSolution
  have hh := congrArg Int.natAbs hp.symm
  simpa [Int.natAbs_pow] using hh

/-- The inclusion of row j into the top order multiplies y by qⱼ. -/
def ratio (n j : ℕ) := (n/2).factorial / j.factorial

theorem ratio_mul {j : ℕ} (hj : j ≤ n/2) : ratio n j * j.factorial = (n/2).factorial :=
  Nat.div_mul_cancel (Nat.factorial_dvd_factorial hj)

theorem ratio_pos {j : ℕ} (hj : j ≤ n/2) : 0 < ratio n j := by
  have h := ratio_mul hj
  have := Nat.factorial_pos (n/2)
  exact Nat.pos_of_ne_zero (fun hq => by rw [hq,zero_mul] at h; omega)

theorem ratio_dvd {j : ℕ} (hj : j ≤ n/2) : ratio n j ∣ (n/2).factorial :=
  ⟨_, (ratio_mul hj).symm⟩

theorem ratio_step {j : ℕ} (hj : j < n/2) : ratio n j = ratio n (j+1) * (j+1) := by
  apply mul_right_cancel₀ (Nat.factorial_ne_zero j)
  rw [ratio_mul hj.le,mul_assoc,← Nat.factorial_succ,ratio_mul hj]

theorem top_factorization (n : ℕ) : coefficient n * (n / 2).factorial ^ 2 = n.factorial := by
  let k := n/2
  have h : (k+k).choose k * k.factorial^2 = (k+k).factorial := by
    rw [sq,← mul_assoc,Nat.add_choose_mul_factorial_mul_factorial]
  change (if n % 2 = 0 then 1 else n) * (k+k).choose k * k.factorial^2 = _
  rw [mul_assoc,h]
  split
  · rw [one_mul,show k+k=n by unfold k; omega]
  · have he : k+k+1=n := by unfold k; omega
    simpa only [he] using (Nat.factorial_succ (k+k)).symm

def Flat (u : Solution₁ D) (n : ℕ) : Prop :=
  ∀ j : ℕ, 1 ≤ j → j < n/2 →
    rho u (ratio n j) = rho u (ratio n (j+1))

theorem flat_iff (u : Solution₁ D) (hn : 2 ≤ n) :
    Flat u n ↔ ((n/2).factorial : ℤ) ∣ u.y := by
  have hq : 0 < (n/2).factorial := Nat.factorial_pos _
  constructor
  · intro h
    have he (j : ℕ) (hj : 1 ≤ j) (hj' : j ≤ n/2) :
        rho u (ratio n 1) = rho u (ratio n j) := by
      induction j, hj using Nat.le_induction with
      | base => rfl
      | succ j hj ih => exact (ih (by omega)).trans (h j hj hj')
    have ht := he (n/2) (by omega) le_rfl
    have ht' : ratio n (n/2) = 1 := Nat.div_self hq
    have h₁ : ratio n 1 = (n/2).factorial := by simp [ratio]
    rw [ht',h₁] at ht
    apply (rho_one_iff u hq).mp
    exact ht.trans ((rho_one_iff u one_pos).mpr (by simp))
  intro h j _ hj
  rw [(rho_one_iff u (ratio_pos hj.le)).mpr
    ((Int.natCast_dvd_natCast.mpr (ratio_dvd hj.le)).trans h),
    (rho_one_iff u (ratio_pos hj)).mpr
      ((Int.natCast_dvd_natCast.mpr (ratio_dvd hj)).trans h)]

theorem binomial_returns (hn : 4 ≤ n) (u : Solution₁ (coefficient n : ℤ))
    (hu : IsFundamental u) :
    (∀ j : ℕ, 1 ≤ j → j ≤ n/2 → RowGenerator u (ratio n j) (rho u (ratio n j))) ∧
    (∀ j : ℕ, 1 ≤ j → j < n/2 → rho u (ratio n (j+1)) ∣ rho u (ratio n j)) ∧
    (Flat u n ↔ ((n/2).factorial : ℤ) ∣ u.y) ∧
    ((∃ m, IsSolution n m) ↔ (u^rho u ((n/2).factorial)).y = (n/2).factorial) := by
  refine ⟨fun j _ hj => row_generator hu (ratio_pos hj),?_,flat_iff u (by omega),
    exact_coefficient hu (Nat.factorial_pos _) (by exact_mod_cast (top_factorization n).symm)⟩
  intro j _ hj
  exact rho_dvd u (ratio_pos hj) (ratio_pos hj.le) ⟨_,ratio_step hj⟩

theorem row_radicand (hj : j ≤ n/2) :
    coefficient n * ratio n j ^ 2 = n.factorial / j.factorial^2 := by
  apply (Nat.div_eq_of_eq_mul_left (pow_pos (Nat.factorial_pos j) 2) _).symm
  rw [mul_assoc,← mul_pow,ratio_mul hj,top_factorization]

/-- Every factorial at least 2! has an odd valuation. -/
theorem top_not_square (hn : 2 ≤ n) : ¬ IsSquare (coefficient n : ℤ) := by
  obtain ⟨p,hp,hlo,hhi⟩ := Nat.exists_prime_lt_and_le_two_mul (n/2) (by omega)
  have hv := Brocard.factorial_valuation_one_upper_half hp (by omega : p ≤ n) (by omega)
  rintro ⟨a,ha⟩
  have hh : n.factorial = (a.natAbs * (n/2).factorial)^2 := by
    have hg := congrArg Int.natAbs ha
    rw [Int.natAbs_natCast,Int.natAbs_mul] at hg
    rw [mul_pow,← top_factorization n,hg,sq a.natAbs]
  rw [hh,Nat.factorization_pow,Finsupp.smul_apply, smul_eq_mul] at hv
  omega

theorem top_fundamental (hn : 2 ≤ n) :
    ∃ u : Solution₁ (coefficient n : ℤ), IsFundamental u := by
  have hpos : 0 < coefficient n := by
    by_contra! h
    have h' := top_factorization n
    rw [show coefficient n = 0 by omega,zero_mul] at h'
    exact Nat.factorial_ne_zero _ h'.symm
  exact IsFundamental.exists_of_not_isSquare (by exact_mod_cast hpos) (top_not_square hn)

end Brocard.Orders
