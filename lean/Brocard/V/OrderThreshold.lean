import Brocard.Arithmetic.UpperCapacity
import Brocard.V.SupportBounds
import Brocard.V.RelativeCriterion

/-!
Claim V1.28. The order Z[√d] contains a positive square root
exactly when the full conductor blocks at primes of u are removed.
-/

namespace Brocard.Orders

open Pell Upper

variable {n m d r u D f g L p : ℕ}

def HasRoot (d m r : ℕ) : Prop :=
  ∃ w : Solution₁ (d : ℤ), 1 < w.x ∧ 0 < w.y ∧ (w^2).x = m ∧ (w^2).y = r

theorem root_iff_power (w : Solution₁ (d : ℤ)) (hx : w.x = m) (hy : w.y = r) :
    HasRoot d m r ↔ PositivePower w 2 := by
  constructor
  · rintro ⟨v,hvx,hvy,hx',hy'⟩
    exact ⟨v,hvx,hvy,Solution₁.ext (hx.trans hx'.symm) (hy.trans hy'.symm)⟩
  rintro ⟨v,hvx,hvy,rfl⟩
  exact ⟨v,hvx,hvy,hx,hy⟩

theorem root_coordinate (h : HasRoot d m r) :
    ∃ u : ℕ, 2 ≤ u ∧ m+1 = 2*u^2 ∧ 2*u ∣ r ∧ Nat.Coprime u d := by
  obtain ⟨w,hx,hy,h₁,h₂⟩ := h
  have hx' := Int.natAbs_of_nonneg (show 0 ≤ w.x by omega)
  have hy' := Int.natAbs_of_nonneg hy.le
  rw [square_x] at h₁
  rw [square_y] at h₂
  refine ⟨w.x.natAbs,by omega,?_,⟨w.y.natAbs,?_⟩,?_⟩
  · rw [← Int.ofNat_inj,Nat.cast_mul,Nat.cast_pow,hx',Nat.cast_add,Nat.cast_one,
      Nat.cast_ofNat]
    omega
  · rw [← Int.ofNat_inj,Nat.cast_mul,Nat.cast_mul,hx',hy',Nat.cast_ofNat,h₂]
  apply Nat.coprime_of_dvd
  intro p hp hp₁ hp₂
  have hd := Int.natCast_dvd_natCast.mpr hp₂
  have hc := Int.natCast_dvd.mpr hp₁
  have h₃ := dvd_mul_of_dvd_right hc w.x
  rw [← sq] at h₃
  have h₄ : (p : ℤ) ∣ 1 := by
    rw [← w.prop]
    exact dvd_sub h₃ (dvd_mul_of_dvd_left hd _)
  exact hp.not_dvd_one (by exact_mod_cast h₄)

theorem root_of_coordinate (hm : d*r^2+1 = m^2) (hu : 2 ≤ u) (hs : m+1 = 2*u^2)
    (hr : 2*u ∣ r) : HasRoot d m r := by
  obtain ⟨b,rfl⟩ := hr
  have he' : (d : ℤ)*(2*(u : ℤ)*b)^2+1 = (m : ℤ)^2 := by exact_mod_cast hm
  have hs' : (m : ℤ)+1 = 2*(u : ℤ)^2 := by exact_mod_cast hs
  have hu' : 2 ≤ (u : ℤ) := by exact_mod_cast hu
  have hw : (u : ℤ)^2-d*(b : ℤ)^2 = 1 := by
    apply mul_left_cancel₀ (show (4 : ℤ)*u^2 ≠ 0 by positivity)
    linear_combination -he' - (m+2*(u : ℤ)^2-1)*hs'
  have hb : 0 < b := by
    by_contra! h
    rw [show b = 0 by omega] at hw
    norm_num at hw
    omega
  let w : Solution₁ (d : ℤ) := Solution₁.mk u b hw
  refine ⟨w,show 1 < (u : ℤ) by omega,show 0 < (b : ℤ) by omega,?_,?_⟩
  · rw [square_x]
    change 2*(u : ℤ)^2-1 = _
    omega
  rw [square_y]
  push_cast
  rfl

/-- The exact coefficient obstruction is a coprimality once the
second coordinate of the original unit is even. -/
theorem root_iff_coprime (hm : d*r^2+1 = m^2) (hu : 2 ≤ u) (hs : m+1 = 2*u^2)
    (hr : 2 ∣ r) : HasRoot d m r ↔ Nat.Coprime u d := by
  constructor
  · intro h
    obtain ⟨v,_,hv,_,hc⟩ := root_coordinate h
    have he : v = u := Nat.pow_left_injective (by decide : 2 ≠ 0)
      (show v^2 = u^2 by omega)
    rwa [← he]
  intro h
  refine root_of_coordinate hm hu hs ?_
  obtain ⟨a,rfl⟩ := hr
  have he : d*a^2 = u^2*(u^2-1) := by
    have hl : 1 ≤ u^2 := by nlinarith
    apply mul_left_cancel₀ (show (4 : ℕ) ≠ 0 by decide)
    rw [← mul_assoc 4,← mul_assoc 4]
    have hh : 4*u^2*(u^2-1) = d*(2*a)^2 := by
      have hh' : (m : ℤ)+1 = 2*(u : ℤ)^2 := by exact_mod_cast hs
      have hm' : (d : ℤ)*(2*a)^2 + 1 = (m : ℤ)^2 := by exact_mod_cast hm
      rw [← Int.ofNat_inj]
      push_cast [Nat.cast_sub hl]
      linear_combination -hm' - (m+2*(u : ℤ)^2-1)*hh'
    rw [hh]
    ring
  have hv : u^2 ∣ a^2 :=
    (h.pow_left 2).dvd_of_dvd_mul_left (by rw [he]; exact dvd_mul_right _ _)
  exact mul_dvd_mul_left 2 ((Nat.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp hv)

def threshold (f u : ℕ) := blocks f u.primeFactors

theorem threshold_iff (hf : f ≠ 0) (hu : u ≠ 0) (hg : g ∣ f) :
    threshold f u ∣ g ↔ Nat.Coprime u (f/g) := by
  have hg' := Nat.pos_of_dvd_of_pos hg (Nat.pos_of_ne_zero hf)
  have he := Nat.mul_div_cancel' hg
  have hh : f/g ≠ 0 := by intro h; rw [h,mul_zero] at he; exact hf he.symm
  constructor
  · intro h
    apply Nat.coprime_of_dvd
    intro p hp hpu hpd
    have hm := Nat.mem_primeFactors.mpr ⟨hp,hpu,hu⟩
    have hdiv := (Finset.dvd_prod_of_mem (fun q => q^f.factorization q) hm).trans h
    have hv := (hp.pow_dvd_iff_le_factorization hg'.ne').mp hdiv
    have h₁ := hp.factorization_pos_of_dvd hh hpd
    rw [Nat.factorization_div hg,Finsupp.tsub_apply] at h₁
    omega
  intro h
  apply blocks_divide
  intro p hpu
  obtain ⟨hp,hd,_⟩ := Nat.mem_primeFactors.mp hpu
  have hc := Nat.Coprime.of_dvd_left hd h
  refine ⟨hp,(hc.pow_left _).dvd_of_dvd_mul_right ?_⟩
  rw [he]
  exact Nat.ordProj_dvd _ _

lemma kernel_coprime (hu : 2 ≤ u) (hD : Squarefree D) (h : phi u = D*r^2) :
    Nat.Coprime u D := by
  have hr : r ≠ 0 := by
    intro hz
    have hp := phi_pos hu
    simp [h,hz] at hp
  have h₁ : 1 < u^2 := by nlinarith
  have he : D ∣ u^2-1 := by
    rw [← Kernel.sf_eq hD hr,← h,central_form,
      Kernel.sf_square_mul (by omega) (by positivity)]
    exact Kernel.sf_dvd (by omega)
  apply Nat.coprime_of_dvd
  intro p hp hpu hpd
  have hd := hpd.trans he
  have hc : p ∣ u^2-1+1 := by rw [Nat.sub_add_cancel (by omega)]; exact dvd_pow hpu (by decide)
  exact hp.not_dvd_one ((Nat.dvd_add_right hd).mp hc)

theorem order_threshold (hn : 4 ≤ n) (hm : IsSolution n m) (hD : Squarefree D)
    (hF : n.factorial = D*f^2*(n/2).factorial^2) (hg : g ∣ f) :
    HasRoot (D*f^2/g^2) m (g*(n/2).factorial) ↔
    ∃ u : ℕ, (m+1)/2 = u^2 ∧ threshold f u ∣ g := by
  have hf : f ≠ 0 := by
    intro hz
    have hp := Nat.factorial_pos n
    simp [hF,hz] at hp
  have hg' := Nat.pos_of_dvd_of_pos hg (Nat.pos_of_ne_zero hf)
  have hq : D*f^2/g^2 = D*(f/g)^2 := by
    have he : D*f^2 = D*(f/g)^2*g^2 := by
      rw [mul_assoc,← mul_pow,Nat.div_mul_cancel hg]
    exact Nat.div_eq_of_eq_mul_left (by positivity) he
  rw [hq]
  constructor
  · intro h
    obtain ⟨u,hu,hs,_,hc⟩ := root_coordinate h
    rw [Nat.coprime_mul_iff_right,Nat.coprime_pow_right_iff (by decide : 0 < 2)] at hc
    exact ⟨u,by omega,(threshold_iff hf (by omega) hg).mpr hc.2⟩
  rintro ⟨u,hs,hd⟩
  obtain ⟨a,ha⟩ := solution_odd (by omega) hm
  have hm' : m+1 = 2*u^2 := by omega
  have he := phi_of_upper_square hm hm'
  have hu := phi_ge_two (he ▸ Nat.factorial_pos n : 0 < phi u)
  have hm₁ : D*(f/g)^2*(g*(n/2).factorial)^2+1 = m^2 := by
    rw [mul_pow,← mul_assoc, mul_assoc D,← mul_pow,Nat.div_mul_cancel hg,← hF]
    exact hm
  have h₂ : 2 ∣ g*(n/2).factorial :=
    dvd_mul_of_dvd_right (Nat.dvd_factorial (by decide) (by omega)) _
  apply (root_iff_coprime hm₁ hu hm' h₂).mpr
  rw [Nat.coprime_mul_iff_right,Nat.coprime_pow_right_iff (by decide : 0 < 2)]
  refine ⟨kernel_coprime (r := f*(n/2).factorial) hu hD ?_,
    (threshold_iff hf (by omega) hg).mp hd⟩
  rw [← he,hF,mul_pow,mul_assoc]

open Finset

theorem threshold_dvd (hf : f ≠ 0) (hu : u ≠ 0) : threshold f u ∣ f := by
  rw [threshold_iff hf hu dvd_rfl,Nat.div_self (Nat.pos_of_ne_zero hf)]
  exact Nat.coprime_one_right _

theorem threshold_support (f u : ℕ) :
    (threshold f u).primeFactors ⊆ u.primeFactors := by
  intro p hp
  obtain ⟨hp,hpd,_⟩ := Nat.mem_primeFactors.mp hp
  unfold threshold blocks at hpd
  obtain ⟨q,hq,hd⟩ := (hp.prime.dvd_finset_prod_iff _).mp hpd
  have he := (Nat.prime_dvd_prime_iff_eq hp (Nat.prime_of_mem_primeFactors hq)).mp
    (hp.dvd_of_dvd_pow hd)
  exact he.symm ▸ hq

theorem threshold_val (f : ℕ) (hp : p ∈ u.primeFactors) :
    (threshold f u).factorization p = f.factorization p :=
  prime_product_val (fun _ h => Nat.prime_of_mem_primeFactors h) (fun q => f.factorization q) hp

theorem threshold_count (hf : f ≠ 0) (hu : u ≠ 0) :
    (f.divisors.filter (fun g => threshold f u ∣ g)).card *
      (∏ p ∈ u.primeFactors, (f.factorization p + 1)) = f.divisors.card := by
  let a := threshold f u
  have ha : a ∣ f := threshold_dvd hf hu
  have h₀ := Nat.pos_of_dvd_of_pos ha (Nat.pos_of_ne_zero hf)
  have hb := Nat.mul_div_cancel' ha
  have hn : f/a ≠ 0 := by intro hz; rw [hz,mul_zero] at hb; exact hf hb.symm
  have hc : a.Coprime (f/a) := by
    have hu' := (threshold_iff hf hu ha).mp dvd_rfl
    apply Nat.coprime_of_dvd
    intro p hp hpa hpb
    have hm := threshold_support f u (Nat.mem_primeFactors.mpr ⟨hp,hpa,h₀.ne'⟩)
    exact hp.coprime_iff_not_dvd.mp (Nat.Coprime.of_dvd_left
      (Nat.mem_primeFactors.mp hm).2.1 hu') hpb
  have he : (f.divisors.filter (fun g => a ∣ g)).card = (f/a).divisors.card := by
    symm
    apply Finset.card_bij (fun d _ => a*d)
    · intro d hd
      refine mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨?_,hf⟩,dvd_mul_right _ _⟩
      exact (mul_dvd_mul_left a (Nat.mem_divisors.mp hd).1).trans (dvd_of_eq hb)
    · exact fun _ _ _ _ heq => mul_left_cancel₀ h₀.ne' heq
    intro g hg
    obtain ⟨hg,⟨d,rfl⟩⟩ := mem_filter.mp hg
    refine ⟨d,Nat.mem_divisors.mpr ⟨Nat.dvd_of_mul_dvd_mul_left h₀ ?_,hn⟩,rfl⟩
    rw [hb]
    exact (Nat.mem_divisors.mp hg).1
  have hsize : (∏ p ∈ u.primeFactors, (f.factorization p+1)) = a.divisors.card := by
    rw [Nat.card_divisors h₀.ne']
    calc
      _ = ∏ p ∈ u.primeFactors, (a.factorization p+1) := by
        exact Finset.prod_congr rfl fun _ hp => by rw [show a = threshold f u from rfl,threshold_val f hp]
      _ = _ := (Finset.prod_subset (threshold_support f u) (by
        intro p hp hn'
        have hd : ¬p ∣ a := fun h => hn' (Nat.mem_primeFactors.mpr
          ⟨Nat.prime_of_mem_primeFactors hp,h,h₀.ne'⟩)
        rw [Nat.factorization_eq_zero_of_not_dvd hd,zero_add])).symm
  rw [he,hsize,mul_comm,← hc.card_divisors_mul,hb]

/-- Each prime that has to be removed costs at least a factor of two. -/
theorem threshold_bound (hf : f ≠ 0) (hu : u ≠ 0) :
    (f.divisors.filter (fun g => threshold f u ∣ g)).card *
      2^(threshold f u).primeFactors.card ≤ f.divisors.card := by
  have ha := (Nat.pos_of_dvd_of_pos (threshold_dvd hf hu) (Nat.pos_of_ne_zero hf)).ne'
  apply le_of_le_of_eq _ (threshold_count hf hu)
  apply Nat.mul_le_mul_left
  calc
    _ = ∏ _p ∈ (threshold f u).primeFactors, (2 : ℕ) := by simp
    _ ≤ ∏ p ∈ (threshold f u).primeFactors, (f.factorization p+1) := by
      apply Finset.prod_le_prod'
      intro p hp
      have h := Nat.mem_primeFactors.mp hp
      have hv := h.1.factorization_pos_of_dvd ha h.2.1
      rw [threshold_val f (threshold_support f u hp)] at hv
      omega
    _ ≤ _ := Nat.le_of_dvd (Finset.prod_pos (fun _ _ => Nat.succ_pos _))
      (Finset.prod_dvd_prod_of_subset _ _ _ (threshold_support f u))

end Brocard.Orders
