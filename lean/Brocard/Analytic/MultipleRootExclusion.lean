import Brocard.Arithmetic.UpperHalfPrime
import Mathlib

/-!
Claim C5.49. A prime not dividing the leading coefficient that divides
one integral value exactly once certifies a simple complex root. Hence
every polynomial with only multiple roots has an explicit cutoff.
-/

namespace Brocard.PolynomialCount

open Polynomial

variable {P Q T : ℤ[X]} {p n : ℕ} {x s : ℤ}

def Hit (P : ℤ[X]) (s : ℤ) (n : ℕ) : Prop := ∃ x : ℤ, P.eval x = s * n.factorial

/-- A fixed value divisible exactly once by p, with a leading unit. -/
def Anchor (P : ℤ[X]) (p : ℕ) : Prop :=
  p.Prime ∧ ¬ (p : ℤ) ∣ P.leadingCoeff ∧
  ∃ x : ℤ, (p : ℤ) ∣ P.eval x ∧ ¬ (p : ℤ) ^ 2 ∣ P.eval x

theorem factorial_prime_once (hn : 2 ≤ n) (hs : s ≠ 0) (hsize : 2 * s.natAbs ≤ n) :
    ∃ p : ℕ, p.Prime ∧ n < 2 * p ∧ p ≤ n ∧ (p : ℤ) ∣ s * n.factorial ∧
      ¬ (p : ℤ) ^ 2 ∣ s * n.factorial := by
  obtain ⟨q,hq,hlo,hhi⟩ := Nat.exists_prime_lt_and_le_two_mul (n/2) (by omega)
  have hq' := Nat.prime_iff_prime_int.mp hq
  have hqs : ¬ (q : ℤ) ∣ s := by
    intro hd
    have := Nat.le_of_dvd (Int.natAbs_pos.mpr hs) (Int.natCast_dvd.mp hd)
    omega
  have hu : q ≤ n := by omega
  refine ⟨q, hq, by omega, hu, dvd_mul_of_dvd_right
    (Int.natCast_dvd_natCast.mpr (hq.dvd_factorial.mpr hu)) _, ?_⟩
  intro hd
  have hh : q^2 ∣ n.factorial := by
    exact_mod_cast hq'.pow_dvd_of_dvd_mul_left 2 hqs hd
  rw [hq.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero _),
    factorial_valuation_one_upper_half hq hu (by omega)] at hh
  omega

/-- Either there are no large hits, or one of them supplies the fixed
prime for the subsequent packing argument. -/
theorem Hit.anchor (hs : s ≠ 0) (hP : P ≠ 0) (h : Hit P s n)
    (hn : 2 ≤ n) (hsize : 2 * s.natAbs ≤ n) (hl : 2 * P.leadingCoeff.natAbs ≤ n) :
    ∃ p, Anchor P p := by
  obtain ⟨p,hp,hpn,_,hd,he⟩ := factorial_prime_once hn hs hsize
  obtain ⟨x,hx⟩ := h
  refine ⟨p,hp,?_,x,by rw [hx]; exact hd, by rw [hx]; exact he⟩
  intro hd'
  have := Nat.le_of_dvd (Int.natAbs_pos.mpr (leadingCoeff_ne_zero.mpr hP)) (Int.natCast_dvd.mp hd')
  omega

/-- Isolate an irreducible *nonconstant* factor detected at x. -/
theorem detected_factor (hp : p.Prime)
    (hl : ¬(p : ℤ) ∣ P.leadingCoeff) (hx : (p : ℤ) ∣ P.eval x) :
    ∃ Q : ℤ[X], Irreducible Q ∧ Q.natDegree ≠ 0 ∧ Q ∣ P ∧ (p : ℤ) ∣ Q.eval x := by
  induction P using UniqueFactorizationMonoid.induction_on_prime with
  | h₁ => simp at hl
  | h₂ R hR =>
    obtain ⟨c,_,rfl⟩ := Polynomial.isUnit_iff.mp hR
    simp only [leadingCoeff_C] at hl
    exact False.elim (hl (by simpa using hx))
  | h₃ R Q _ hQ ih =>
    rw [leadingCoeff_mul] at hl
    rw [eval_mul] at hx
    rcases (Nat.prime_iff_prime_int.mp hp).dvd_or_dvd hx with h | h
    · refine ⟨Q,hQ.irreducible,?_,dvd_mul_right _ _,h⟩
      intro hdeg
      apply hl
      apply dvd_mul_of_dvd_left
      obtain ⟨a,rfl⟩ := natDegree_eq_zero.mp hdeg
      rw [leadingCoeff_C]
      rwa [eval_C] at h
    · obtain ⟨W,hi,hd,hw,he⟩ := ih (fun h' => hl (dvd_mul_of_dvd_right h' _)) h
      exact ⟨W,hi,hd,hw.trans (dvd_mul_left _ _),he⟩

theorem Anchor.factor (ha : Anchor P p) :
    ∃ Q T : ℤ[X], P = Q*T ∧ Irreducible Q ∧ Q.natDegree ≠ 0 ∧ ¬Q ∣ T := by
  obtain ⟨hp,hl,x,hx,hx'⟩ := ha
  obtain ⟨Q,hi,hd,⟨T,rfl⟩,he⟩ := detected_factor hp hl hx
  refine ⟨Q,T,rfl,hi,hd,?_⟩
  rintro ⟨V,rfl⟩
  apply hx'
  rw [eval_mul, eval_mul, sq]
  exact mul_dvd_mul he (dvd_mul_of_dvd_left he _)

/-- An irreducible polynomial over the integers stays irreducible over
the rationals when it has positive degree. A complementary factor may
have content. Remove it only from the coprimality test. -/
theorem coprime_complement (hi : Irreducible Q) (hd : Q.natDegree ≠ 0)
    (hT : ¬ Q ∣ T) :
    IsCoprime (Q.map (algebraMap ℤ ℚ)) (T.map (algebraMap ℤ ℚ)) := by
  have hp := hi.isPrimitive hd
  have hi' := (hp.irreducible_iff_irreducible_map_fraction_map (K := ℚ)).mp hi
  apply hi'.coprime_iff_not_dvd.mpr
  intro he
  have hT0 : T ≠ 0 := by intro h; exact hT (h ▸ dvd_zero _)
  have ht : T.content ≠ 0 := by rwa [Ne, content_eq_zero_iff]
  have hu : IsUnit (C (algebraMap ℤ ℚ T.content)) :=
    (isUnit_iff_ne_zero.mpr ((map_ne_zero_iff _ (IsFractionRing.injective ℤ ℚ)).mpr ht)).map C
  rw [T.eq_C_content_mul_primPart, Polynomial.map_mul, map_C] at he
  have hv : Q ∣ T.primPart := hp.dvd_of_fraction_map_dvd_fraction_map T.isPrimitive_primPart
    ((hu.dvd_mul_left).mp he)
  apply hT
  exact hv.trans ⟨C T.content, by rw [mul_comm]; exact T.eq_C_content_mul_primPart⟩

private theorem second_ne_zero {U V : ℚ[X]} {z : ℂ} (h : IsCoprime U V)
    (hU : aeval z U = 0) : aeval z V ≠ 0 := by
  intro hv
  obtain ⟨a,b,h⟩ := h
  have := congrArg (aeval z) h
  simp [hU,hv] at this

/-- In particular, a single such integer value suffices. We do not
need infinitely many distinct primes or any bound on the discriminant. -/
theorem Anchor.simple (ha : Anchor P p) :
    ∃ z : ℂ, aeval z P = 0 ∧ aeval z P.derivative ≠ 0 := by
  obtain ⟨Q,T,rfl,hi,hd,hT⟩ := ha.factor
  let f := algebraMap ℤ ℚ
  have hirr : Irreducible (Q.map f) :=
    ((hi.isPrimitive hd).irreducible_iff_irreducible_map_fraction_map (K := ℚ)).mp hi
  have hg : (Q.map f).degree ≠ 0 := by
    intro hh
    apply hd
    rw [← natDegree_map_eq_of_injective (IsFractionRing.injective ℤ ℚ) Q]
    exact natDegree_eq_of_degree_eq_some hh
  obtain ⟨z,hz⟩ := IsAlgClosed.exists_aeval_eq_zero ℂ _ hg
  have ht := second_ne_zero (coprime_complement hi hd hT) hz
  have hd' := second_ne_zero (show IsCoprime (Q.map f) (Q.map f).derivative
    from hirr.separable) hz
  unfold f at hz hd'
  rw [derivative_map, aeval_map_algebraMap] at hd'
  rw [aeval_map_algebraMap] at hz ht
  refine ⟨z,by rw [map_mul,hz,zero_mul],?_⟩
  rw [derivative_mul, map_add, map_mul, map_mul, hz, zero_mul, add_zero]
  exact mul_ne_zero hd' ht

/-- An explicit finite interval for all positive solutions. -/
theorem multiple_root_exclusion (hP : P ≠ 0) (hs : s ≠ 0)
    (hm : ∀ z : ℂ, aeval z P = 0 → aeval z P.derivative = 0) :
    (∀ n : ℕ, Hit P s n → n < 2 * max s.natAbs P.leadingCoeff.natAbs) ∧
      {n : ℕ | Hit P s n}.Finite := by
  have bound (n : ℕ) (h : Hit P s n) : n < 2 * max s.natAbs P.leadingCoeff.natAbs := by
    have := Int.natAbs_pos.mpr hs
    by_contra hn
    obtain ⟨p,hp⟩ := h.anchor hs hP (by omega) (by omega) (by omega)
    obtain ⟨z,hz,hz'⟩ := hp.simple
    exact hz' (hm z hz)
  exact ⟨bound, (Set.finite_Iio _).subset (fun n h => bound n h)⟩

end Brocard.PolynomialCount
