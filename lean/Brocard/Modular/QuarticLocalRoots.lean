import Brocard.Arithmetic.UpperCapacity
import Brocard.Modular.OddPrimeSquareDepth

/-!
Claim B8.41. Solve the quadratic in the square first. It has one
small root y and one unit root 1-y at *every* prime in question,
including 2. Squarehood of these two numbers is then a separate test.
-/

namespace Brocard.Upper

open Polynomial PadicInt Descent

variable {p F Q r : ℕ} [Fact p.Prime]

def LocalRoot (F : ℕ) (x : ℤ_[p]) := 4*x^2*(x^2-1) = F

lemma small_iff (x : ℤ_[p]) : ‖x‖ < 1 ↔ toZMod x = 0 := by
  rw [norm_lt_one_iff_dvd,← Ideal.mem_span_singleton,← maximalIdeal_eq_span_p,
    ← ker_toZMod,RingHom.mem_ker]

lemma unit_iff (x : ℤ_[p]) : IsUnit x ↔ toZMod x ≠ 0 := by
  rw [← not_iff_not,not_isUnit_iff,small_iff,not_not]

lemma unit_val {w : ℤ_[p]} (hw : IsUnit w) : w.valuation = 0 := by
  by_contra! h
  have h₁ := (mem_span_pow_iff_le_valuation w hw.ne_zero 1).mpr (by omega)
  rw [pow_one,Ideal.mem_span_singleton,← norm_lt_one_iff_dvd,← not_isUnit_iff] at h₁
  exact h₁ hw

theorem factored_square {y w : ℤ_[p]} (hw : IsUnit w) (he : y = (p : ℤ_[p])^r*w) :
    IsSquare y ↔ Even r ∧ IsSquare w := by
  have hp : p.Prime := Fact.out
  have hp' : (p : ℤ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr hp.ne_zero
  constructor
  · intro hs
    obtain ⟨x,hx⟩ := (isSquare_iff_exists_sq _).mp hs
    have hx' : x ≠ 0 := by
      intro h
      have h0 : y ≠ 0 := he.symm ▸ mul_ne_zero (pow_ne_zero _ hp') hw.ne_zero
      simp [hx,h] at h0
    have hv : r = 2*x.valuation := by
      have hv := congrArg valuation (he.symm.trans hx)
      rw [valuation_p_pow_mul r w hw.ne_zero,unit_val hw,add_zero,valuation_pow] at hv
      exact hv
    refine ⟨⟨_,hv.trans (two_mul _)⟩,(isSquare_iff_exists_sq _).mpr
      ⟨(unitCoeff hx' : ℤ_[p]),?_⟩⟩
    apply mul_left_cancel₀ (pow_ne_zero r hp')
    calc
      _ = x^2 := he.symm.trans hx
      _ = _ := by
        conv_lhs => rw [unitCoeff_spec hx',mul_pow,← pow_mul]
        rw [hv,mul_comm 2 x.valuation,mul_comm]
  rintro ⟨⟨a,ha⟩,hs⟩
  rw [he,ha,pow_add]
  exact (show IsSquare ((p : ℤ_[p])^a * p^a) from ⟨_,rfl⟩).mul hs

structure Branch (Q : ℕ) (y w : ℤ_[p]) : Prop where
  small : toZMod y = 0
  eqn : y*(y-1) = Q
  unit : IsUnit w
  split : y = (p : ℤ_[p])^(Q.factorization p)*w
  stripped : w*(y-1) = (ordCompl[p] Q : ℕ)

/-- Hensel at zero has derivative -1 even in residue characteristic two. -/
theorem small_branch (hQ : Q ≠ 0) (hd : p ∣ Q) :
    ∃ y w : ℤ_[p], Branch Q y w := by
  have hp : p.Prime := Fact.out
  have hn : ‖(Q : ℤ_[p])‖ < 1 :=
    (small_iff _).mpr (by rw [map_natCast]; exact (ZMod.natCast_eq_zero_iff _ _).mpr hd)
  let f : Polynomial ℤ_[p] := X^2 - X - Polynomial.C (Q : ℤ_[p])
  have hd' : f.derivative.aeval (0 : ℤ_[p]) = -1 := by simp [f]
  have hh : ‖f.aeval (0 : ℤ_[p])‖ < ‖f.derivative.aeval (0 : ℤ_[p])‖^2 := by
    rw [hd']
    simpa [f] using hn
  obtain ⟨y,hy,hs,_⟩ := hensels_lemma hh
  rw [hd',norm_neg,norm_one,sub_zero,small_iff] at hs
  have he : y*(y-1) = Q := by
    simpa [f,sq,mul_sub,sub_eq_zero] using hy
  have hu : IsUnit (y-1) := by rw [unit_iff]; simp [hs]
  have hq : (p : ℤ_[p])^(Q.factorization p) * (ordCompl[p] Q : ℕ) = Q := by
    exact_mod_cast Nat.ordProj_mul_ordCompl_eq_self Q p
  have hdv : (p : ℤ_[p])^(Q.factorization p) ∣ y :=
    hu.dvd_mul_right.mp (by rw [he]; exact ⟨_,hq.symm⟩)
  obtain ⟨w,hw⟩ := hdv
  have he' : w*(y-1) = (ordCompl[p] Q : ℕ) := by
    apply mul_left_cancel₀ (pow_ne_zero (Q.factorization p)
      (Nat.cast_ne_zero.mpr hp.ne_zero : (p : ℤ_[p]) ≠ 0))
    rw [← mul_assoc,← hw,he,hq]
  have hw' : IsUnit (w*(y-1)) := by
    rw [he',unit_iff,map_natCast]
    exact mt (ZMod.natCast_eq_zero_iff _ _).mp (Nat.not_dvd_ordCompl hp hQ)
  exact ⟨y,w,hs,he,isUnit_of_mul_isUnit_left hw',hw,he'⟩

variable {y w x : ℤ_[p]}

theorem classify (hb : Branch Q y w) (hF : F = 4*Q) (x : ℤ_[p]) :
    (LocalRoot F x ↔ x^2 = y ∨ x^2 = 1-y) ∧
    (LocalRoot F x ∧ toZMod x = 0 ↔ x^2 = y) ∧
    (LocalRoot F x ∧ toZMod x ≠ 0 ↔ x^2 = 1-y) := by
  have h : LocalRoot F x ↔ x^2 = y ∨ x^2 = 1-y := by
    have hh : 4*x^2*(x^2-1)-(F : ℤ_[p]) = 4*((x^2-y)*(x^2-(1-y))) := by
      rw [hF,Nat.cast_mul,Nat.cast_ofNat,← hb.eqn]
      ring
    rw [LocalRoot,← sub_eq_zero,hh,mul_eq_zero,or_iff_right (by norm_num : (4 : ℤ_[p]) ≠ 0),
      mul_eq_zero,sub_eq_zero,sub_eq_zero]
  have h₀ : x^2 = y → toZMod x = 0 := fun he => by
    have hz := congrArg toZMod he
    rw [map_pow,hb.small] at hz
    exact pow_eq_zero hz
  have h₁ : x^2 = 1-y → toZMod x ≠ 0 := fun he hz => by
    have hu := congrArg toZMod he
    simp [hz,hb.small] at hu
  exact ⟨h,by rw [h]; tauto,by rw [h]; tauto⟩

theorem odd_unit_square (ho : p ≠ 2) (hu : IsUnit x) :
    IsSquare x ↔ IsSquare (toZMod x) := by
  have hp : p.Prime := Fact.out
  refine ⟨fun h => h.map _,fun h => ?_⟩
  obtain ⟨a,ha⟩ := (isSquare_iff_exists_sq _).mp h
  have hn : a ≠ 0 := by intro e; apply (unit_iff _).mp hu; simp [ha,e]
  have h₂ : (2 : ZMod p) ≠ 0 := by
    rw [← Nat.cast_ofNat,Ne,ZMod.natCast_eq_zero_iff]
    exact mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ho
  have hd : ‖2 * (a.val : ℤ_[p])‖ = 1 := by
    rw [← PadicInt.isUnit_iff,unit_iff]
    rw [map_mul,map_ofNat,map_natCast,ZMod.natCast_zmod_val]
    exact mul_ne_zero h₂ hn
  apply LocalSquares.hensel_square (x := (a.val : ℤ_[p]))
  rw [hd,one_pow,small_iff]
  simp [ha]

/-- The distinct simple outer branches are indexed by the two signs. -/
theorem outer_lift (ho : p ≠ 2) (hb : Branch Q y w) (hF : F = 4*Q)
    (s : ZMod p) (hs : s^2 = 1) :
    ∃! x : ℤ_[p], LocalRoot F x ∧ toZMod x = s := by
  have hp : p.Prime := Fact.out
  have hu : IsUnit (1-y) := by rw [unit_iff]; simp [hb.small]
  have hsq := (odd_unit_square ho hu).mpr (by simp [hb.small])
  obtain ⟨z,hz⟩ := (isSquare_iff_exists_sq _).mp hsq
  have hz' : (toZMod z)^2 = s^2 := by rw [← map_pow,← hz,hs]; simp [hb.small]
  have hex : ∃ x : ℤ_[p], x^2 = 1-y ∧ toZMod x = s := by
    rcases eq_or_eq_neg_of_sq_eq_sq _ _ hz' with he|he
    · exact ⟨z,hz.symm,he⟩
    exact ⟨-z,by rw [neg_sq,hz],by simp [he]⟩
  obtain ⟨x,hx,hr⟩ := hex
  refine ⟨x,⟨((classify hb hF x).2.2.mpr hx).1,hr⟩,?_⟩
  rintro a ⟨ha,ha'⟩
  have hs' : s ≠ 0 := by intro h; simp [h] at hs
  have he := (classify hb hF a).2.2.mp ⟨ha,ha' ▸ hs'⟩
  rcases eq_or_eq_neg_of_sq_eq_sq _ _ (he.trans hx.symm) with h|h
  · exact h
  have h₂ : (2 : ZMod p) ≠ 0 := by
    rw [← Nat.cast_ofNat,Ne,ZMod.natCast_eq_zero_iff]
    exact mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ho
  rw [h,map_neg,hr] at ha'
  exfalso
  exact (mul_ne_zero h₂ hs') (by linear_combination -ha')

/-- At odd primes the unit data of the small branch is exactly
the negative stripped cofactor in the free-column test. -/
theorem small_square (ho : p ≠ 2) (hb : Branch Q y w) (hF : F = 4*Q)
    (hQ : Q ≠ 0) (hd : p ∣ Q) : IsSquare y ↔ p ∈ eligible F := by
  have hp : p.Prime := Fact.out
  have hu := congrArg toZMod hb.stripped
  rw [map_mul,map_sub,map_one,hb.small,zero_sub,mul_neg_one,map_natCast] at hu
  have hw : toZMod w = - (↑(ordCompl[p] Q) : ZMod p) := by rw [← hu,neg_neg]
  have h₁ : F ≠ 0 := by rw [hF]; positivity
  have h₂ : p ∣ F := by rw [hF]; exact dvd_mul_of_dvd_right hd _
  have hr : firstRow F p ↔ firstRow Q p := by
    rw [hF,mul_comm,show 4 = (2 : ℕ)^2 by decide]
    exact firstRow_mul_sq_iff hp hQ (by decide)
  rw [factored_square hb.unit hb.split,odd_unit_square ho hb.unit,hw,mem_eligible h₁,hr,
    unforced_iff]
  tauto

def Central (F : ℕ) (x : ℤ_[p]) := LocalRoot F x ∧ toZMod x = 0

def PairOfRoots (P : ℤ_[p] → Prop) : Prop :=
  ∃ z : ℤ_[p], z ≠ -z ∧ ∀ x, P x ↔ x = z ∨ x = -z

theorem odd_roots (ho : p ≠ 2) (hF : F = 4*Q) (hQ : Q ≠ 0) (hd : p ∣ F) :
    (∀ s : ZMod p, s^2 = 1 → ∃! x : ℤ_[p], LocalRoot F x ∧ toZMod x = s) ∧
    (p ∈ eligible F → PairOfRoots (Central (p := p) F)) ∧
    (p ∉ eligible F → ∀ x : ℤ_[p], ¬Central F x) := by
  have hp : p.Prime := Fact.out
  have h₄ : ¬p ∣ 4 := fun h => ho
    ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow (show p ∣ 2^2 from h)))
  have hq : p ∣ Q := (hp.dvd_mul.mp (hF ▸ hd : p ∣ 4*Q)).resolve_left h₄
  obtain ⟨y,w,hb⟩ := small_branch hQ hq
  have hs := small_square ho hb hF hQ hq
  refine ⟨outer_lift ho hb hF,?_,?_⟩
  · intro h
    obtain ⟨z,hz⟩ := (isSquare_iff_exists_sq _).mp (hs.mpr h)
    refine ⟨z,?_,fun x => ?_⟩
    · intro he
      have h₀ : z = 0 := by
        have h₁ : (2 : ℤ_[p])*z = 0 := by linear_combination he
        exact (mul_eq_zero.mp h₁).resolve_left (by norm_num)
      have h₂ := hb.eqn
      simp [hz,h₀] at h₂
      exact Nat.cast_ne_zero.mpr hQ h₂.symm
    rw [Central,(classify hb hF x).2.1,hz,sq_eq_sq_iff_eq_or_eq_neg]
  · intro h x hx
    exact h (hs.mp ((isSquare_iff_exists_sq _).mpr ⟨x,((classify hb hF x).2.1.mp hx).symm⟩))

/-- A dyadic unit is a square precisely when its image modulo eight is one. -/
theorem dyadic_unit {u : ℤ_[2]} (hu : IsUnit u) :
    IsSquare u ↔ toZModPow 3 u = 1 := by
  constructor
  · intro hs
    obtain ⟨v,hv⟩ := (isSquare_iff_exists_sq _).mp hs
    have hunit := hu.map (toZModPow 3)
    rw [hv,map_pow] at hunit ⊢
    have hi : ∀ a b : ZMod 8, a^2*b = 1 → a^2 = 1 := by decide
    exact hi _ _ (ZMod.mul_inv_of_unit _ hunit)
  intro he
  apply LocalSquares.hensel_square (x := 1)
  have hd : (2 : ℤ_[2])^3 ∣ 1^2-u := by
    change ((2 : ℕ) : ℤ_[2])^3 ∣ 1^2-u
    rw [← Ideal.mem_span_singleton,← ker_toZModPow,RingHom.mem_ker]
    rw [map_sub,map_pow,map_one,he,one_pow,sub_self]
  obtain ⟨b,hb⟩ := hd
  have h₂ : ‖(2 : ℤ_[2])‖ = 1/2 := by simpa using (norm_p (p := 2))
  rw [hb,norm_mul,norm_pow,mul_one,h₂]
  linarith [norm_le_one b]

theorem dyadic_outer {y w : ℤ_[2]} (hb : Branch Q y w) :
    IsSquare (1-y) ↔ 3 ≤ Q.factorization 2 := by
  have hu : IsUnit (1-y) := by rw [unit_iff]; simp [hb.small]
  have h₀ : y ≠ 0 := by rw [hb.split]; exact mul_ne_zero (NeZero.ne _) hb.unit.ne_zero
  have hv : y.valuation = Q.factorization 2 := by
    rw [hb.split,valuation_p_pow_mul _ _ hb.unit.ne_zero,unit_val hb.unit,add_zero]
  rw [dyadic_unit hu,map_sub,map_one,sub_eq_self,← RingHom.mem_ker,ker_toZModPow,
      mem_span_pow_iff_le_valuation _ h₀ _,hv]

theorem dyadic_small {y w : ℤ_[2]} (hb : Branch Q y w) (hd : 2 ∣ Q) (hq : Q ≠ 0) :
    IsSquare y ↔
      Even (Q.factorization 2) ∧
        ((Q.factorization 2 = 2 ∧ (ordCompl[2] Q)%8 = 3) ∨
         (4 ≤ Q.factorization 2 ∧ (ordCompl[2] Q)%8 = 7)) := by
  rw [factored_square hb.unit hb.split,dyadic_unit hb.unit]
  apply and_congr_right
  intro he
  have hu := congrArg (toZModPow 3) hb.stripped
  rw [map_mul,map_sub,map_one,map_natCast] at hu
  rw [Nat.even_iff] at he
  have hv := Nat.prime_two.factorization_pos_of_dvd hq hd
  have hc : ∀ b : ℕ, (ordCompl[2] Q)%8 = b%8 ↔
      (↑(ordCompl[2] Q) : ZMod 8) = b := fun b => (ZMod.natCast_eq_natCast_iff _ _ _).symm
  by_cases hh : Q.factorization 2 = 2
  · rw [hb.split,hh,map_mul,map_pow,map_natCast] at hu
    have h₃ := hc 3
    norm_num at h₃
    rw [h₃,hh,← hu]
    have h₄ : ∀ a : ZMod 8, a = 1 ↔ a*(2^2*a-1) = 3 := by decide
    simpa using h₄ (toZModPow 3 w)
  have hr : 4 ≤ Q.factorization 2 := by omega
  have h₇ := hc 7
  norm_num at h₇
  have hy : toZModPow 3 y = 0 := by
    rw [← RingHom.mem_ker,ker_toZModPow,Ideal.mem_span_singleton,hb.split]
    exact dvd_mul_of_dvd_left (pow_dvd_pow _ (by omega)) _
  rw [hy] at hu
  rw [h₇,← hu]
  have h₈ : ∀ a : ZMod 8, a = 1 ↔ a*(0-1) = 7 := by decide
  simpa [hh,hr] using h₈ (toZModPow 3 w)

theorem dyadic_roots (hF : F = 4*Q) (hQ : Q ≠ 0) (hd : 2 ∣ Q) :
    ((∃ x : ℤ_[2], LocalRoot F x ∧ toZMod x ≠ 0) ↔ 5 ≤ F.factorization 2) ∧
    ((∃ x : ℤ_[2], Central F x) ↔ ∃ h : ℕ, 1 ≤ h ∧ F.factorization 2 = 2+2*h ∧
      ((h = 1 ∧ (ordCompl[2] F)%8 = 3) ∨ (1 < h ∧ (ordCompl[2] F)%8 = 7))) := by
  obtain ⟨y,w,hb⟩ := small_branch hQ hd
  have he : F.factorization 2 = 2 + Q.factorization 2 := by
    rw [hF,Nat.factorization_mul (by decide) hQ,Finsupp.add_apply]
    change (2^2 : ℕ).factorization 2 + _ = _
    rw [Nat.factorization_pow_self Nat.prime_two]
  have hu : ordCompl[2] F = ordCompl[2] Q := by
    rw [hF,Nat.ordCompl_mul,show ordCompl[2] 4 = 1 by
      change ordCompl[2] (2*2) = 1
      rw [Nat.ordCompl_mul,strip_prime Nat.prime_two,one_mul],one_mul]
  have h₁ : (∃ x : ℤ_[2], LocalRoot F x ∧ toZMod x ≠ 0) ↔ IsSquare (1-y) := by
    rw [isSquare_iff_exists_sq]
    exact exists_congr fun x => (classify hb hF x).2.2.trans eq_comm
  have h₂ : (∃ x : ℤ_[2], Central F x) ↔ IsSquare y := by
    rw [isSquare_iff_exists_sq]
    exact exists_congr fun x => (classify hb hF x).2.1.trans eq_comm
  rw [h₁,h₂,dyadic_outer hb,dyadic_small hb hd hQ,hu,he,Nat.even_iff]
  refine ⟨by omega,?_⟩
  constructor
  · intro h
    exact ⟨Q.factorization 2/2,by omega⟩
  rintro ⟨h,hh⟩
  omega

/-- Complete local tests for integers divisible by eight, hence for
all factorials at n ≥ 4. No height or smoothness on a root is imposed. -/
theorem local_roots (hF : F ≠ 0) (hd : 8 ∣ F) :
    ((∃ x : ℤ_[2], LocalRoot F x ∧ toZMod x ≠ 0) ↔ 5 ≤ F.factorization 2) ∧
    ((∃ x : ℤ_[2], Central F x) ↔ ∃ h : ℕ, 1 ≤ h ∧ F.factorization 2 = 2+2*h ∧
      ((h = 1 ∧ (ordCompl[2] F)%8 = 3) ∨ (1 < h ∧ (ordCompl[2] F)%8 = 7))) ∧
    ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → p ∣ F →
      (∀ s : ZMod p, s^2 = 1 → ∃! x : ℤ_[p], LocalRoot F x ∧ toZMod x = s) ∧
      (p ∈ eligible F → PairOfRoots (Central (p := p) F)) ∧
      (p ∉ eligible F → ∀ x : ℤ_[p], ¬Central F x) := by
  obtain ⟨a,ha⟩ := hd
  have he : F = 4*(2*a) := by omega
  have hn : 2*a ≠ 0 := by omega
  have h := dyadic_roots he hn (dvd_mul_right _ _)
  exact ⟨h.1,h.2,fun _ _ ho => odd_roots ho he hn⟩

lemma cast_val (hF : F ≠ 0) : (F : ℤ_[p]).valuation = F.factorization p := by
  have hp : p.Prime := Fact.out
  have hu : IsUnit ((ordCompl[p] F : ℕ) : ℤ_[p]) := by
    rw [unit_iff,map_natCast]
    exact mt (ZMod.natCast_eq_zero_iff _ _).mp (Nat.not_dvd_ordCompl hp hF)
  have he : (F : ℤ_[p]) = (p : ℤ_[p])^(F.factorization p) * (ordCompl[p] F : ℕ) := by
    exact_mod_cast (Nat.ordProj_mul_ordCompl_eq_self F p).symm
  rw [he,valuation_p_pow_mul _ _ hu.ne_zero,unit_val hu,add_zero]

theorem odd_depths (ho : p ≠ 2) (hF : F ≠ 0) (hx : LocalRoot F x) :
    (toZMod x = 0 → 2*x.valuation = F.factorization p) ∧
    ∀ s : ℤ_[p], s^2 = 1 → toZMod x = toZMod s →
      (x-s).valuation = F.factorization p := by
  have hp : p.Prime := Fact.out
  have h₂ : (2 : ZMod p) ≠ 0 := by
    rw [← Nat.cast_ofNat,Ne,ZMod.natCast_eq_zero_iff]
    exact mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ho
  have h₄ : IsUnit (4 : ℤ_[p]) := by
    rw [show (4 : ℤ_[p]) = 2^2 by norm_num]
    apply IsUnit.pow
    rw [unit_iff,map_ofNat]
    exact h₂
  have h₀ : (F : ℤ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr hF
  have hv := cast_val (p := p) hF
  constructor
  · intro h
    have hxx : x^2 ≠ 0 := by intro hz; unfold LocalRoot at hx; rw [hz,mul_zero,zero_mul] at hx; exact h₀ hx.symm
    have hu : IsUnit (x^2-1) := by rw [unit_iff]; simp [h]
    rw [← show 4*x^2*(x^2-1) = (F : ℤ_[p]) from hx,
      valuation_mul (mul_ne_zero h₄.ne_zero hxx) hu.ne_zero,
      valuation_mul h₄.ne_zero hxx,unit_val h₄,unit_val hu,valuation_pow,zero_add,add_zero] at hv
    exact hv
  intro s hs hr
  have hs' : toZMod s ≠ 0 := by
    intro hz
    have := congrArg toZMod hs
    simp [hz] at this
  have hu : IsUnit (4*x^2*(x+s)) := by
    refine (h₄.mul (((unit_iff x).mpr (hr ▸ hs')).pow 2)).mul ?_
    rw [unit_iff,map_add,hr,← two_mul]
    exact mul_ne_zero h₂ hs'
  have he : 4*x^2*(x+s)*(x-s) = (F : ℤ_[p]) := by
    unfold LocalRoot at hx
    rw [← hx, mul_assoc (4*x^2),← sq_sub_sq,hs]
  have hn : x-s ≠ 0 := fun h => h₀ (by rw [← he,h,mul_zero])
  rw [← he,valuation_mul hu.ne_zero hn,unit_val hu,zero_add] at hv
  exact hv

/-- Any finite list of branch truncations has unbounded representatives. -/
theorem arbitrary_truncations (S : Finset ℕ) (hS : ∀ p ∈ S, Nat.Prime p)
    (e r : ℕ → ℕ) (B : ℕ) :
    ∃ t : ℕ, B < t ∧ ∀ p ∈ S, t ≡ r p [MOD p^e p] := by
  let m := ∏ p ∈ S, p^e p
  have hm : 0 < m := Finset.prod_pos fun p hp => pow_pos (hS p hp).pos _
  let a := Nat.chineseRemainderOfFinset r (fun p => p^e p) S
    (fun p hp => pow_ne_zero _ (hS p hp).ne_zero)
    (fun p hp q hq hne => Nat.coprime_pow_primes _ _ (hS p hp) (hS q hq) hne)
  refine ⟨a.val + (B+1)*m,by have := Nat.le_mul_of_pos_right (B+1) hm; omega,?_⟩
  intro q hq
  have hd : q^e q ∣ m := Finset.dvd_prod_of_mem (fun p => p^e p) hq
  simpa using (a.prop q hq).add (dvd_mul_of_dvd_right hd (B+1)).modEq_zero_nat

private theorem residue_two : ∀ a : ZMod 2, a ≠ 0 → a = 1 := by decide

private theorem choose_outer {n : ℕ} (hn : 8 ≤ n) (hl : p ≤ n) :
    ∃ x : ℤ_[p], LocalRoot n.factorial x ∧ toZMod x = 1 := by
  have hp : p.Prime := Fact.out
  have h₈ := (show 8 ∣ Nat.factorial 8 by decide).trans (Nat.factorial_dvd_factorial hn)
  have h := local_roots (Nat.factorial_ne_zero n) h₈
  by_cases he : p = 2
  · subst p
    have hv := (Nat.prime_two.pow_dvd_iff_le_factorization (k := 5)
      (Nat.factorial_ne_zero n)).mp ((by decide : 2^5 ∣ Nat.factorial 8).trans
        (Nat.factorial_dvd_factorial hn))
    obtain ⟨x,hx,hr⟩ := h.1.mpr hv
    exact ⟨x,hx,residue_two _ hr⟩
  exact ((h.2.2 p he (hp.dvd_factorial.mpr hl)).1 1 (by simp)).exists

omit [Fact p.Prime] in
private theorem truncated_outer {n k : ℕ} (hn : 8 ≤ n) (hp : p.Prime) (hl : p ≤ n) :
    ∃ a : ℕ, ∀ t : ℕ, 0 < t → t ≡ a [MOD p^(k+1)] →
      t ≡ 1 [MOD p] ∧ phi t ≡ n.factorial [MOD p^(k+1)] := by
  letI : Fact p.Prime := ⟨hp⟩
  obtain ⟨x,hx,hr⟩ := choose_outer hn hl
  let π := (toZModPow (p := p) (k+1))
  refine ⟨(π x).val,?_⟩
  intro t ht h
  have he : (t : ZMod (p^(k+1))) = π x :=
    ((ZMod.natCast_eq_natCast_iff _ _ _).mpr h).trans (ZMod.natCast_zmod_val _)
  have hd : (p : ℤ_[p])^(k+1) ∣ (t : ℤ_[p])-x := by
    rw [← Ideal.mem_span_singleton,← ker_toZModPow,RingHom.mem_ker,map_sub,map_natCast]
    exact sub_eq_zero.mpr he
  have h₀ := (small_iff _).mp ((norm_lt_one_iff_dvd _).mpr
    ((dvd_pow_self _ (by omega)).trans hd))
  rw [map_sub,hr,map_natCast,sub_eq_zero] at h₀
  constructor
  · apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    rwa [Nat.cast_one]
  apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
  unfold LocalRoot at hx
  have hy := congrArg π hx
  rw [map_mul,map_mul,map_pow,map_sub,map_pow,map_one,map_natCast,map_ofNat] at hy
  rw [phi,Nat.cast_mul,Nat.cast_mul,Nat.cast_sub (by nlinarith : 1 ≤ t^2),
    Nat.cast_pow,he,Nat.cast_one,Nat.cast_ofNat]
  exact hy

/-- The local limitation applies to every smooth positive modulus,
and every prime through n can simultaneously take the +1 label. -/
theorem unbounded_outer {n : ℕ} (hn : 8 ≤ n) (hQ : Q ≠ 0)
    (hS : ∀ p : ℕ, p.Prime → p ∣ Q → p ≤ n) (B : ℕ) :
    ∃ t : ℕ, B < t ∧ Odd t ∧ phi t ≡ n.factorial [MOD Q] ∧
      ∀ p : ℕ, p.Prime → p ≤ n → t ≡ 1 [MOD p] := by
  have H : ∀ p ∈ n.factorial.primeFactors, ∃ a : ℕ, ∀ t : ℕ, 0 < t →
      t ≡ a [MOD p^(Q.factorization p+1)] →
      t ≡ 1 [MOD p] ∧ phi t ≡ n.factorial [MOD p^(Q.factorization p+1)] := by
    intro p hp
    obtain ⟨hp,hd,_⟩ := Nat.mem_primeFactors.mp hp
    exact truncated_outer hn hp (hp.dvd_factorial.mp hd)
  choose! r hr using H
  obtain ⟨t,ht,hh⟩ := arbitrary_truncations n.factorial.primeFactors
    (fun _ hp => Nat.prime_of_mem_primeFactors hp) (fun p => Q.factorization p+1) r B
  have hw : ∀ p : ℕ, p.Prime → p ≤ n →
      t ≡ 1 [MOD p] ∧ phi t ≡ n.factorial [MOD p^(Q.factorization p+1)] := by
    intro p hp hl
    have hd := Nat.mem_primeFactors.mpr ⟨hp,hp.dvd_factorial.mpr hl,Nat.factorial_ne_zero n⟩
    exact hr p hd t (by omega) (hh p hd)
  refine ⟨t,ht,Nat.odd_iff.mpr (hw 2 Nat.prime_two (by omega)).1,?_,fun p hp hl => (hw p hp hl).1⟩
  rw [Nat.modEq_iff_dvd,Int.natCast_dvd,Nat.dvd_iff_prime_pow_dvd_dvd]
  intro p k hp hd
  rcases eq_or_ne k 0 with rfl|hk
  · simp
  have hl := hS p hp ((dvd_pow_self _ hk).trans hd)
  have hpow := (hp.pow_dvd_iff_le_factorization hQ).mp hd
  have hmod := (hw p hp hl).2.of_dvd (pow_dvd_pow p (show k ≤ Q.factorization p+1 by omega))
  rwa [Nat.modEq_iff_dvd,Int.natCast_dvd] at hmod

end Brocard.Upper
