import Brocard.V.LastPrimeReturn
import Brocard.Arithmetic.PellGrowth

/-!
Claim V1.33. An elementary last-multiplier proof of the factorial
exponent bound. We also get the sharper prime-power inequality used
in V1.41. The calculation modulo the square of the ramified ideal
isolates the possible loss at three without a primitive-divisor theorem.
-/

namespace Brocard.Orders

open Pell

variable {D x : ℤ} {u : Solution₁ D} {p q a n H i : ℕ}

theorem multiplier_recurrence (x : ℤ) (i : ℕ) :
    multiplier x (i+2) = 2*x*multiplier x (i+1) - multiplier x i := by
  simp only [multiplier,pow_succ,Solution₁.x_mul,Solution₁.y_mul,
    show (pellBase x).x = x from rfl, show (pellBase x).y = 1 from rfl]
  ring

/-- First-order term in A = x² - 1. The factor 6x avoids division
and makes the statement valid for all commutative target rings. -/
theorem multiplier_mod_square {R : Type*} [CommRing R] (f : ℤ →+* R)
    (hd : (f x ^ 2 - 1)^2 = 0) (i : ℕ) :
    6*f x*f (multiplier x i) = f x ^ i *
      (6*(i : R) + i*((i : R)-1)*(i-2)*(f x ^ 2 - 1)) := by
  let P (j : ℕ) := 6*f x*f (multiplier x j) = f x ^ j *
      (6*(j : R) + j*((j : R)-1)*(j-2)*(f x ^ 2 - 1))
  suffices P i ∧ P (i+1) from this.1
  induction i with
  | zero =>
    simp [P,multiplier,pellBase]
    ring
  | succ i ih =>
    refine ⟨ih.2,?_⟩
    obtain ⟨h₁,h₂⟩ := ih
    dsimp [P] at *
    rw [multiplier_recurrence,map_sub,map_mul,map_mul,map_ofNat]
    push_cast at h₂ ⊢
    rw [pow_succ, pow_succ]
    rw [pow_succ] at h₂
    linear_combination 2 * f x * h₂ - h₁ +
      (f x ^ i * (i * ((i : R)-1) * (i-2) - 6*i)) * hd

theorem multiplier_depth_one (hp : p.Prime) (h5 : 5 ≤ p)
    (hd : (p : ℤ) ∣ x^2-1) : ¬ (p : ℤ)^2 ∣ multiplier x p := by
  intro he
  let R := ZMod (p^2)
  have ha : ((x : R)^2 - 1)^2 = 0 := by
    have h : (((x^2-1)^2 : ℤ) : R) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr
      (by rw [Nat.cast_pow]; exact pow_dvd_pow_of_dvd hd 2)
    push_cast at h
    exact h
  have hm := multiplier_mod_square (Int.castRingHom R) (x := x) ha p
  have hz : (multiplier x p : R) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr
    (by rw [Nat.cast_pow]; exact he)
  have hb : (p : R) * ((x : R)^2-1) = 0 := by
    have h : (((p : ℤ)*(x^2-1) : ℤ) : R) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr
      (by rw [Nat.cast_pow,sq]; exact mul_dvd_mul (dvd_refl _) hd)
    push_cast at h
    exact h
  simp only [Int.coe_castRingHom,hz,mul_zero] at hm
  have hc : (x : R)^p * (6*(p : R)) = 0 := by
    linear_combination -hm - ((x : R)^p * ((p : R)-1) * (p-2)) * hb
  have ht : p^2 ∣ x.natAbs^p * (6*p) := by
    rw [← Int.natCast_dvd_natCast]
    have h := (ZMod.intCast_zmod_eq_zero_iff_dvd (x^p*(6*p)) (p^2)).mp (by
      push_cast
      exact hc)
    rw [← Int.natAbs_dvd_natAbs, Int.natAbs_natCast, Int.natAbs_mul, Int.natAbs_pow,
      Int.natAbs_mul,Int.natAbs_natCast] at h
    exact Int.natCast_dvd_natCast.mpr h
  rw [sq,← mul_assoc,Nat.mul_dvd_mul_iff_right hp.pos] at ht
  rcases hp.dvd_or_dvd ht with h|h
  · have hx := Int.natCast_dvd.mpr (hp.dvd_of_dvd_pow h)
    have h1 : (p : ℤ) ∣ 1 := by
      convert dvd_sub (hx.trans (dvd_pow_self _ (by decide : 2 ≠ 0))) hd using 1
      ring
    exact (Nat.prime_iff_prime_int.mp hp).not_unit (isUnit_of_dvd_one h1)
  rcases hp.dvd_or_dvd (show p ∣ 2*3 from h) with h|h
  · have := Nat.le_of_dvd (by decide : 0 < 2) h
    omega
  have := Nat.le_of_dvd (by decide : 0 < 3) h
  omega

theorem torus_size [Fact p.Prime] (ho : Odd p) (hd : ¬ (p : ℤ) ∣ D) :
    0 < torusHalf D p ∧ 2 * torusHalf D p ≤ p+1 := by
  have hp : p.Prime := Fact.out
  have hD : (D : ZMod p) ≠ 0 := mt (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hd
  have := hp.two_le
  have := Nat.odd_iff.mp ho
  unfold torusHalf
  rcases legendreSym.eq_one_or_neg_one p hD with h|h <;> rw [h] <;> omega

theorem ramified_of_same_prime (hp : p.Prime) (ho : Odd p)
    (h : (p : ℤ) ∣ multiplier x p) : (p : ℤ) ∣ x^2-1 := by
  by_contra hd
  letI : Fact p.Prime := ⟨hp⟩
  have h₀ : rho (pellBase x) p ≠ 1 := by
    intro he
    have hu := (rho_one_iff _ hp.pos).mp he
    change (p : ℤ) ∣ 1 at hu
    exact (Nat.prime_iff_prime_int.mp hp).not_unit (isUnit_of_dvd_one hu)
  have h₁ := (hp.eq_one_or_self_of_dvd _ ((return_iff _ hp.pos p).mp
    (show (p : ℤ) ∣ ((pellBase x)^p).y from h))).resolve_left h₀
  have hr := return_divides_half ho hd (pellBase x)
  rw [h₁] at hr
  have ht := torus_size ho hd
  have := Nat.le_of_dvd ht.1 hr
  have := hp.two_le
  omega

theorem multiplier_odd (x : ℤ) (ho : Odd q) : ¬ (2 : ℤ) ∣ multiplier x q := by
  obtain ⟨j,rfl⟩ := ho
  induction j with
  | zero => simp [multiplier,pellBase]
  | succ j ih =>
    rw [show 2*(j+1)+1=2*j+1+2 by omega,multiplier_recurrence, mul_assoc]
    omega

theorem prime_off (hx : 1 < x) (ho : ¬ (2 : ℤ) ∣ x) (hn : ¬ (q : ℤ) ∣ x) :
    ∃ p : ℕ, p.Prime ∧ Odd p ∧ p ≠ q ∧ (p : ℤ) ∣ x := by
  obtain ⟨p,hp,h⟩ := Nat.exists_prime_and_dvd (show x.natAbs ≠ 1 by omega)
  have hd := Int.natCast_dvd.mpr h
  exact ⟨p,hp,hp.odd_of_ne_two (by rintro rfl; exact ho (by simpa using hd)),
    by rintro rfl; exact hn hd,hd⟩

theorem multiplier_large (hx : 1 < x) (hq : 3 ≤ q) : (q : ℤ) < multiplier x q := by
  have h : ∀ k : ℕ, 2 ≤ k → (k : ℤ) + 1 < x^k := by
    intro k hk
    induction k, hk using Nat.le_induction with
    | base => norm_num; nlinarith
    | succ i hi ih =>
      rw [pow_succ]
      push_cast
      nlinarith
  have ht := pell_y_growth (pellBase x) (show 0 < x by omega) (by exact one_pos) (q-1)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ q)] at ht
  have hi := h (q-1) (by omega)
  rw [Nat.cast_sub (by omega : 1 ≤ q),Nat.cast_one,sub_add_cancel] at hi
  exact hi.trans_le ht

theorem odd_last_prime (hx : 1 < x) (hq : q.Prime) (ho : Odd q) :
    ∃ p : ℕ, p.Prime ∧ Odd p ∧ p ≠ q ∧ (p : ℤ) ∣ multiplier x q := by
  have hn := multiplier_odd x ho
  have hq₂ := hq.two_le
  have hq₁ := Nat.odd_iff.mp ho
  have ht := multiplier_large hx (show 3 ≤ q by omega)
  by_cases h : q = 3
  · subst q
    have hm : multiplier x 3 = (2*x-1)*(2*x+1) := by
      rw [multiplier_recurrence x 1]
      simp [multiplier,sq,pellBase]
      ring
    rw [hm]
    by_cases hd : (3 : ℤ) ∣ 2*x-1
    · obtain ⟨p,hp,h₁,h₂,h₃⟩ := prime_off (q := 3) (x := 2*x+1)
        (by omega) (by omega) (by omega)
      exact ⟨p,hp,h₁,h₂,dvd_mul_of_dvd_right h₃ _⟩
    obtain ⟨p,hp,h₁,h₂,h₃⟩ := prime_off (q := 3) (x := 2*x-1)
      (by omega) (by omega) hd
    exact ⟨p,hp,h₁,h₂,dvd_mul_of_dvd_left h₃ _⟩
  by_cases hd : (q : ℤ) ∣ multiplier x q
  · have hm := multiplier_depth_one hq (by omega) (ramified_of_same_prime hq ho hd)
    obtain ⟨z,hz⟩ := hd
    rw [hz] at ht hn hm ⊢
    have hz₁ : 1 < z := by nlinarith
    have hz₂ : ¬ (2 : ℤ) ∣ z := fun hh => hn (dvd_mul_of_dvd_right hh _)
    have hz₃ : ¬ (q : ℤ) ∣ z := fun hh => hm (by rw [sq]; exact mul_dvd_mul (dvd_refl _) hh)
    obtain ⟨p,hp,h₁,h₂,h₃⟩ := prime_off hz₁ hz₂ hz₃
    exact ⟨p,hp,h₁,h₂,dvd_mul_of_dvd_right h₃ _⟩
  exact prime_off (by omega) hn hd

theorem x_positive_power (hx : 1 < u.x) (hy : 0 < u.y) (hi : 0 < i) :
    1 < (u^i).x := by
  have hx' := Solution₁.x_pow_pos (zero_lt_one.trans hx) i
  have hy' := y_positive (zero_lt_one.trans hx) hy hi
  have hd := Solution₁.d_pos_of_one_lt_x hx
  have h : 1 < (u^i).x^2 := by rw [Solution₁.prop_x]; nlinarith [show 0 < D*(u^i).y^2 by positivity]
  nlinarith

theorem square_x (u : Solution₁ D) : (u^2).x = 2*u.x^2-1 := by
  rw [sq,Solution₁.x_mul]
  linear_combination -u.prop

theorem final_divisor (hx : 1 < u.x) (hy : 0 < u.y)
    (hq : q.Prime) (ha : 2 < q^(a+1)) :
    ∃ p : ℕ, p.Prime ∧ Odd p ∧ p ≠ q ∧
      (p : ℤ) ∣ multiplier (u^(q^a)).x q := by
  have h := x_positive_power hx hy (pow_pos hq.pos a)
  rcases hq.eq_two_or_odd with rfl|ho
  · have hn : a ≠ 0 := by rintro rfl; norm_num at ha
    obtain ⟨b,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn
    have hn : ¬(2 : ℤ) ∣ (u^(2^(b+1))).x := by
      rw [pow_succ,pow_mul,square_x]
      omega
    obtain ⟨p,hp,h₁,h₂,h₃⟩ := prime_off (q := 2) h hn (by simpa using hn)
    refine ⟨p,hp,h₁,h₂,?_⟩
    rw [multiplier,square_y]
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right h₃ _) _
  exact odd_last_prime h hq (Nat.odd_iff.mpr ho)

/-- A divisor of the final multiplier other than the exponent prime
forces the entire prime power as the exact first return. -/
theorem exact_prime_order (u : Solution₁ D) (hq : q.Prime) (hp : p.Prime)
    (hne : p ≠ q) (h : (p : ℤ) ∣ multiplier (u^(q^a)).x q) :
    ¬(p : ℤ) ∣ D ∧ rho u p = q^(a+1) := by
  have ht : ¬(p : ℤ) ∣ (u^(q^a)).x^2-1 := by
    intro hd
    exact hne ((Nat.prime_dvd_prime_iff_eq hp hq).mp ((multiplier_iff hd q).mp h))
  rw [← Solution₁.prop_y] at ht
  refine ⟨fun hh => ht (dvd_mul_of_dvd_left hh _),?_⟩
  have hr : rho u p ∣ q^(a+1) := by
    apply (return_iff _ hp.pos _).mp
    rw [pow_succ,pow_mul,power_y]
    exact dvd_mul_of_dvd_right h _
  obtain ⟨j,hj,he⟩ := (Nat.dvd_prime_pow hq).mp hr
  rcases hj.eq_or_lt with rfl|hl
  · exact he
  have hz : (p : ℤ) ∣ (u^(q^a)).y := (return_iff _ hp.pos _).mpr
    (he.symm ▸ pow_dvd_pow q (Nat.le_of_lt_succ hl))
  exact False.elim (ht (dvd_mul_of_dvd_right (hz.trans (dvd_pow_self _ (by decide))) _))

theorem coefficient_prime_bound (hp : p.Prime)
    (h : (n.factorial : ℤ) = D*x^2) (hd : (p : ℤ) ∣ x) : 2*p ≤ n := by
  have he : p^2 ∣ n.factorial := by
    rw [← Int.natCast_dvd_natCast,Nat.cast_pow,h]
    exact dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd hd 2) _
  have hl := hp.dvd_factorial.mp ((dvd_pow_self _ (by decide : 2 ≠ 0)).trans he)
  by_contra! hn
  rw [hp.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero _),
    factorial_valuation_one_upper_half hp hl hn] at he
  omega

theorem two_power_bound (u : Solution₁ D) (hn : 4 ≤ n)
    (h : (n.factorial : ℤ) = D*(u^2).y^2) : 6 ≤ n := by
  have hd : (16 : ℤ) ∣ n.factorial := by
    rw [h,square_y]
    have he : D*(2*u.x*u.y)^2 = 4*(u.x^2-1)*u.x^2 := by
      rw [← u.prop_y]; ring
    rw [he]
    rcases Int.even_or_odd u.x with ⟨z,hz⟩|⟨z,hz⟩
    · refine ⟨(u.x^2-1)*z^2,?_⟩
      rw [hz]
      ring
    refine ⟨(z^2+z)*u.x^2,?_⟩
    rw [hz]
    ring
  by_contra! hu
  interval_cases n <;> norm_num [Nat.factorial] at hd

theorem sharp_prime_power_bound (hn : 4 ≤ n) (hx : 1 < u.x) (hy : 0 < u.y)
    (h : (n.factorial : ℤ) = D*(u^H).y^2) (hH : 0 < H)
    (hq : q.Prime) (ha : 0 < a) (hd : q^a ∣ H) : 4*q^a ≤ n+2 := by
  obtain ⟨i,rfl⟩ := hd
  have hi : 0 < i := Nat.pos_of_ne_zero (by intro he; simp [he] at hH)
  rw [mul_comm (q^a) i,pow_mul] at h
  have h₁ := x_positive_power hx hy hi
  have h₂ := y_positive (zero_lt_one.trans hx) hy hi
  have ht := le_self_pow₀ hq.one_lt.le ha.ne'
  rcases (hq.two_le.trans ht).eq_or_lt with he|hl
  · rw [← he] at h ⊢
    have := two_power_bound _ hn h
    omega
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero ha.ne'
  obtain ⟨p,hp,ho,hne,hm⟩ := final_divisor h₁ h₂ hq hl
  obtain ⟨hd,hr⟩ := exact_prime_order (u^i) hq hp hne hm
  letI : Fact p.Prime := ⟨hp⟩
  have hdv := return_divides_half ho hd (u^i)
  rw [hr] at hdv
  have hb := torus_size ho hd
  have hh := Nat.le_of_dvd hb.1 hdv
  have hh' := coefficient_prime_bound hp h (by
    rw [pow_succ q,pow_mul,power_y]
    exact dvd_mul_of_dvd_right hm _)
  change 4*q^(j+1) ≤ n+2
  omega

theorem exponent_divisibility (hn : 4 ≤ n) (hx : 1 < u.x) (hy : 0 < u.y)
    (h : (n.factorial : ℤ) = D*(u^H).y^2) (hH : 0 < H) :
    (∀ q a : ℕ, q.Prime → 1 ≤ a → q^a ∣ H → 2*a*q ≤ n) ∧ H ∣ (n/2).factorial := by
  have bound : ∀ q a : ℕ, q.Prime → 1 ≤ a → q^a ∣ H → 2*q^a ≤ n := by
    intro q a hq ha hd
    have := sharp_prime_power_bound hn hx hy h hH hq ha hd
    omega
  constructor
  · intro q a hq ha hd
    have ht := bound q a hq ha hd
    obtain ⟨i,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : a ≠ 0)
    have hi : i+1 ≤ q^i := (show i < 2^i from Nat.lt_two_pow_self).trans_le
      (Nat.pow_le_pow_left hq.two_le i)
    rw [pow_succ] at ht
    linarith [Nat.mul_le_mul_right q hi]
  rw [Nat.dvd_iff_prime_pow_dvd_dvd]
  intro p e hp he
  by_cases ht : e = 0
  · simp [ht]
  exact Nat.dvd_factorial (pow_pos hp.pos _) (by have := bound p e hp (by omega) he; omega)

end Brocard.Orders
