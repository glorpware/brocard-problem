-- --- Imports --- --

import Brocard.V.AlternatingParseval
import Brocard.V.AlternatingSmallPrime

/-!
Claim V5.10. A solution n! + 1 = m² with n ≥ 396 gives a prime 5 ≤ q ≤ 4⌊√n⌋.
Set P = 3^⌊(n − q)/3⌋. On any product of finite abelian groups of orders P and q,
consider a difference of two complex characters of degree difference m and absolute
value one on both punctured axes. Some element with both coordinates nonzero has
squared absolute trace at least P − 1/(P − 1).
-/

namespace Brocard.Alternating

open CategoryTheory Multiplicative
open scoped ComplexConjugate

-- --- Integral Fourier coefficients --- --

section Fourier

variable {G : Type} [AddCommGroup G] [Fintype G]

----------------------------------------------------------------
/-- The virtual character obtained by subtracting the trace of W from that of V. -/
noncomputable def virtualTrace (V W : FDRep ℂ (Multiplicative G)) (x : G) : ℂ :=
  V.character (ofAdd x) - W.character (ofAdd x)

----------------------------------------------------------------
/-- The coefficient of a linear character counts equivariant maps from its line. -/
private theorem character_coefficient (V : FDRep ℂ (Multiplicative G)) (ψ : AddChar G ℂ) :
    ∃ a : ℕ, ∑ x : G, V.character (ofAdd x) * ψ (-x) = (Fintype.card G : ℂ) * a := by
  let ρ : Representation ℂ (Multiplicative G) ℂ :=
    (algebraMap ℂ (Module.End ℂ ℂ)).toMonoidHom.comp ψ.toMonoidHom
  have hline (g : Multiplicative G) : (FDRep.of ρ).character g = ψ g.toAdd := by
    change LinearMap.trace ℂ ℂ (algebraMap ℂ (Module.End ℂ ℂ) (ψ g.toAdd)) = _
    simp [Algebra.algebraMap_eq_smul_one]
  have h := FDRep.scalar_product_char_eq_finrank_equivariant (FDRep.of ρ) V
  have hcard : (Fintype.card (Multiplicative G) : ℂ) ≠ 0 :=
    Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  rw [invOf_eq_inv, smul_eq_mul, inv_mul_eq_iff_eq_mul₀ hcard] at h
  refine ⟨Module.finrank ℂ (FDRep.of ρ ⟶ V), ?_⟩
  rw [← Fintype.card_congr (toAdd : Multiplicative G ≃ G)]
  refine Eq.trans ?_ h
  exact Fintype.sum_equiv (ofAdd : G ≃ Multiplicative G) _ _ (by intro x; simp [hline])

----------------------------------------------------------------
/-- Subtraction of characters makes the coefficients integers of either sign. -/
private theorem virtual_coefficients (V W : FDRep ℂ (Multiplicative G)) :
    ∃ b : AddChar G ℂ → ℤ, ∀ ψ : AddChar G ℂ,
      ∑ x : G, virtualTrace V W x * ψ (-x) = (Fintype.card G : ℂ) * b ψ := by
  choose a ha using character_coefficient V
  choose c hc using character_coefficient W
  refine ⟨fun ψ => (a ψ : ℤ) - c ψ, ?_⟩
  intro ψ
  simp only [virtualTrace, sub_mul, Finset.sum_sub_distrib, ha, hc]
  push_cast
  ring

----------------------------------------------------------------
/-- Summing all linear characters isolates the term at the requested group element. -/
private theorem fourier_inversion {f : G → ℂ} {b : AddChar G ℂ → ℤ}
    (hb : ∀ ψ : AddChar G ℂ, ∑ x : G, f x * ψ (-x) = (Fintype.card G : ℂ) * b ψ)
    (y : G) : ∑ ψ : AddChar G ℂ, (b ψ : ℂ) * ψ y = f y := by
  classical
  apply mul_left_cancel₀ (by exact_mod_cast Fintype.card_ne_zero : (Fintype.card G : ℂ) ≠ 0)
  rw [Finset.mul_sum]
  simp_rw [← mul_assoc, ← hb, Finset.sum_mul, mul_assoc, ← AddChar.map_add_eq_mul]
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum, AddChar.sum_apply_eq_ite]
  simp [neg_add_eq_zero, mul_comm]

----------------------------------------------------------------
/-- With the counting measure, Parseval has a factor equal to the group order. -/
private theorem fourier_energy {f : G → ℂ} {b : AddChar G ℂ → ℤ}
    (hb : ∀ ψ : AddChar G ℂ, ∑ x : G, f x * ψ (-x) = (Fintype.card G : ℂ) * b ψ) :
    ∑ x : G, ‖f x‖ ^ 2 = (Fintype.card G : ℝ) * (∑ ψ, (b ψ : ℝ) ^ 2) := by
  have hconj (x : G) : ∑ ψ : AddChar G ℂ, (b ψ : ℂ) * ψ (-x) = conj (f x) := by
    have h := congrArg (starRingEnd ℂ) (fourier_inversion hb x)
    simpa only [map_sum, map_mul, map_intCast, AddChar.map_neg_eq_inv,
      AddChar.inv_apply_eq_conj] using h
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum]
  calc
    _ = ∑ x : G, f x * conj (f x) := by simp only [Complex.mul_conj, Complex.sq_norm]
    _ = ∑ x : G, ∑ ψ : AddChar G ℂ, (b ψ : ℂ) * (f x * ψ (-x)) := by
      simp_rw [← hconj, Finset.mul_sum]
      exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun ψ _ => mul_left_comm _ _ _
    _ = ∑ ψ, (b ψ : ℂ) * ((Fintype.card G : ℂ) * b ψ) := by
      rw [Finset.sum_comm]
      simp_rw [← Finset.mul_sum, hb]
    _ = _ := by
      push_cast
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun ψ _ => by ring

----------------------------------------------------------------
/-- The first two moments of a virtual trace on an abelian group come from
a list of integers, one multiplicity for each linear character. -/
theorem virtual_trace_integral_moments {d : ℕ} {m : ℤ} (hcard : Fintype.card G = d)
    (V W : FDRep ℂ (Multiplicative G)) (hm : virtualTrace V W 0 = (m : ℂ)) :
    ∃ t : Fin d → ℤ, ∑ i, t i = m ∧
      ∑ x : G, ‖virtualTrace V W x‖ ^ 2 = (d : ℝ) * (∑ i, (t i : ℝ) ^ 2) := by
  obtain ⟨b, hb⟩ := virtual_coefficients V W
  have hsum : ∑ ψ, b ψ = m := by
    have hi := fourier_inversion hb 0
    simp only [AddChar.map_zero_eq_one, mul_one, hm] at hi
    exact_mod_cast hi
  let e : Fin d ≃ AddChar G ℂ :=
    (Fintype.equivFinOfCardEq (AddChar.card_eq.trans hcard)).symm
  refine ⟨fun i => b (e i), (e.sum_comp b).trans hsum, ?_⟩
  rw [fourier_energy hb, hcard]
  exact congrArg ((d : ℝ) * ·) (e.sum_comp (fun ψ => (b ψ : ℝ) ^ 2)).symm

----------------------------------------------------------------
/-- On every finite abelian group, the degree modulo the order bounds the
sum of squared absolute traces away from the identity. -/
theorem virtual_trace_energy_lower {d : ℕ} {m : ℤ} (hcard : Fintype.card G = d)
    (V W : FDRep ℂ (Multiplicative G)) (hm : virtualTrace V W 0 = (m : ℂ)) :
    ((m % (d : ℤ) : ℤ) : ℝ) * ((d : ℝ) - ((m % (d : ℤ) : ℤ) : ℝ)) ≤
      (∑ x : G, ‖virtualTrace V W x‖ ^ 2) - (m : ℝ) ^ 2 := by
  obtain ⟨t, ht, he⟩ := virtual_trace_integral_moments hcard V W hm
  rw [he]
  exact_mod_cast residue_mul_complement_le t ht

end Fourier

-- --- Opposite signs on a power of three and an odd prime --- --

----------------------------------------------------------------
/-- The first term of Legendre's sum already pays for all disjoint 3-cycles. -/
private theorem three_pow_dvd_factorial (n q : ℕ) : 3 ^ ((n - q) / 3) ∣ n.factorial := by
  have hp : Nat.Prime 3 := by decide
  rw [hp.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero _),
    Nat.factorization_factorial hp (show Nat.log 3 n < Nat.log 3 n + 2 by omega)]
  have hmem : 1 ∈ Finset.Ico 1 (Nat.log 3 n + 2) := by simp
  have h := Finset.single_le_sum (f := fun i : ℕ => n / 3 ^ i) (fun _ _ => Nat.zero_le _) hmem
  change n / 3 ^ 1 ≤ _ at h
  rw [pow_one] at h
  exact le_trans (by omega) h

----------------------------------------------------------------
/-- The neighbor divisible by 3 receives the whole required power, because the
other neighbor differs from it by two. -/
private theorem lift_three_sign {n m q : ℕ} (hs : IsSolution n m)
    (hopp : (3 ∣ m - 1 ∧ q ∣ m + 1) ∨ (3 ∣ m + 1 ∧ q ∣ m - 1)) :
    let P := (3 : ℤ) ^ ((n - q) / 3)
    (P ∣ (m : ℤ) - 1 ∧ (q : ℤ) ∣ (m : ℤ) + 1) ∨
      (P ∣ (m : ℤ) + 1 ∧ (q : ℤ) ∣ (m : ℤ) - 1) := by
  change n.factorial + 1 = m ^ 2 at hs
  have hm : 1 ≤ m := by nlinarith
  have hfac : (m - 1) * (m + 1) = n.factorial := by
    rw [← Nat.sub_add_cancel hm] at hs
    nlinarith [Nat.sub_add_cancel hm]
  have hdiv := three_pow_dvd_factorial n q
  rw [← hfac] at hdiv
  have hp : Nat.Prime 3 := by decide
  dsimp only
  rcases hopp with ⟨hl, hr⟩ | ⟨hr, hl⟩
  · have hc : Nat.Coprime 3 (m + 1) := hp.coprime_iff_not_dvd.mpr (by omega)
    have hd := (hc.pow_left _).dvd_of_dvd_mul_right hdiv
    left
    rw [← Int.natCast_one, ← Int.natCast_sub hm]
    exact ⟨by exact_mod_cast hd, by exact_mod_cast hr⟩
  · have hc : Nat.Coprime 3 (m - 1) := hp.coprime_iff_not_dvd.mpr (by omega)
    have hd := (hc.pow_left _).dvd_of_dvd_mul_left hdiv
    right
    rw [← Int.natCast_one, ← Int.natCast_sub hm]
    exact ⟨by exact_mod_cast hd, by exact_mod_cast hl⟩

----------------------------------------------------------------
/-- Neither 1 nor −1 can simultaneously fit the two opposite residues. -/
private theorem distance_of_opposite_signs {r P q : ℤ} (hr : 0 ≤ r) (hq : 2 < q)
    (h : (P ∣ r - 1 ∧ q ∣ r + 1) ∨ (P ∣ r + 1 ∧ q ∣ r - 1)) : P - 1 ≤ r := by
  rcases h with ⟨hP, hq'⟩ | ⟨hP, _⟩
  · have hsize := Int.le_of_dvd (by omega : 0 < r + 1) hq'
    have hsize' := Int.le_of_dvd (by omega : 0 < r - 1) hP
    omega
  · have hsize := Int.le_of_dvd (by omega : 0 < r + 1) hP
    omega

----------------------------------------------------------------
/-- Both endpoints of the residue interval are at distance at least P − 1. -/
private theorem residue_distances {m P q : ℤ} (hP : 1 < P) (hq : 2 < q)
    (h : (P ∣ m - 1 ∧ q ∣ m + 1) ∨ (P ∣ m + 1 ∧ q ∣ m - 1)) :
    P - 1 ≤ m % (P * q) ∧ P - 1 ≤ P * q - m % (P * q) := by
  let d := P * q
  let r := m % d
  have hd : 0 < d := mul_pos (by omega) (by omega)
  have hpd : P ∣ d := dvd_mul_right _ _
  have hqd : q ∣ d := dvd_mul_left _ _
  have hsub {a : ℤ} (had : a ∣ d) (ha : a ∣ m - 1) : a ∣ r - 1 := by
    dsimp [r]
    rw [Int.emod_def, sub_right_comm]
    exact dvd_sub ha (dvd_mul_of_dvd_left had _)
  have hadd {a : ℤ} (had : a ∣ d) (ha : a ∣ m + 1) : a ∣ r + 1 := by
    dsimp [r]
    rw [Int.emod_def, sub_add_eq_add_sub]
    exact dvd_sub ha (dvd_mul_of_dvd_left had _)
  have hr : (P ∣ r - 1 ∧ q ∣ r + 1) ∨ (P ∣ r + 1 ∧ q ∣ r - 1) := by
    rcases h with ⟨hp, hq⟩ | ⟨hp, hq⟩
    · exact Or.inl ⟨hsub hpd hp, hadd hqd hq⟩
    · exact Or.inr ⟨hadd hpd hp, hsub hqd hq⟩
  refine ⟨distance_of_opposite_signs (Int.emod_nonneg _ hd.ne') hq hr, ?_⟩
  apply distance_of_opposite_signs (sub_nonneg.mpr (Int.emod_lt_of_pos m hd).le) hq
  change (P ∣ d - r - 1 ∧ q ∣ d - r + 1) ∨ (P ∣ d - r + 1 ∧ q ∣ d - r - 1)
  rw [show d - r - 1 = d - (r + 1) by ring, show d - r + 1 = d - (r - 1) by ring]
  rcases hr with ⟨hp, hq⟩ | ⟨hp, hq⟩
  · exact Or.inr ⟨dvd_sub hpd hp, dvd_sub hqd hq⟩
  · exact Or.inl ⟨dvd_sub hpd hp, dvd_sub hqd hq⟩

-- --- Averaging over the mixed elements --- --

section Product

variable {A B : Type} [AddCommGroup A] [AddCommGroup B] [Fintype A] [Fintype B]

----------------------------------------------------------------
/-- The unit absolute traces on a punctured axis contribute its size. -/
private theorem axis_energy [DecidableEq A] (f : A → ℂ) (hf : ∀ x, x ≠ 0 → ‖f x‖ = 1) :
    ∑ x ∈ Finset.univ.erase (0 : A), ‖f x‖ ^ 2 = (Fintype.card A : ℝ) - 1 := by
  calc
    _ = ∑ _x ∈ Finset.univ.erase (0 : A), (1 : ℝ) := by
      apply Finset.sum_congr rfl
      intro x hx
      rw [hf x (Finset.mem_erase.mp hx).1, one_pow]
    _ = _ := by
      rw [Finset.sum_const, nsmul_eq_mul, mul_one,
        Finset.cast_card_erase_of_mem (Finset.mem_univ _), Finset.card_univ]

----------------------------------------------------------------
/-- Remove the origin and both punctured axes from the full sum. -/
private theorem mixed_energy [DecidableEq A] [DecidableEq B] {f : A × B → ℂ}
    (ha : ∀ x, x ≠ 0 → ‖f (x, 0)‖ = 1) (hb : ∀ y, y ≠ 0 → ‖f (0, y)‖ = 1) :
    (∑ x ∈ Finset.univ.erase (0 : A), ∑ y ∈ Finset.univ.erase (0 : B), ‖f (x, y)‖ ^ 2) =
      (∑ z, ‖f z‖ ^ 2) - ‖f 0‖ ^ 2 - ((Fintype.card A : ℝ) - 1) -
        ((Fintype.card B : ℝ) - 1) := by
  have hrow := axis_energy (fun x => f (x, 0)) ha
  have hcol := axis_energy (fun y => f (0, y)) hb
  rw [Finset.sum_erase_eq_sub (Finset.mem_univ _)] at hcol
  have hsplit (x : A) :
      (∑ y ∈ Finset.univ.erase (0 : B), ‖f (x, y)‖ ^ 2) =
        (∑ y : B, ‖f (x, y)‖ ^ 2) - ‖f (x, 0)‖ ^ 2 :=
    Finset.sum_erase_eq_sub (Finset.mem_univ _)
  simp_rw [hsplit]
  rw [Finset.sum_sub_distrib, hrow, Finset.sum_erase_eq_sub (Finset.mem_univ _),
    Fintype.sum_prod_type]
  change (∑ y : B, ‖f (0, y)‖ ^ 2) - ‖f 0‖ ^ 2 = _ at hcol
  linarith only [hcol]

----------------------------------------------------------------
/-- One mixed element attains at least the lower bound for the mean. -/
private theorem exists_mixed_of_energy {f : A × B → ℂ} {M : ℝ}
    (hA : 1 < Fintype.card A) (hB : 1 < Fintype.card B)
    (ha : ∀ x, x ≠ 0 → ‖f (x, 0)‖ = 1) (hb : ∀ y, y ≠ 0 → ‖f (0, y)‖ = 1)
    (h : ((Fintype.card A : ℝ) - 1) * ((Fintype.card B : ℝ) - 1) * M ≤
      (∑ z, ‖f z‖ ^ 2) - ‖f 0‖ ^ 2 - ((Fintype.card A : ℝ) - 1) -
        ((Fintype.card B : ℝ) - 1)) :
    ∃ x : A, ∃ y : B, x ≠ 0 ∧ y ≠ 0 ∧ M ≤ ‖f (x, y)‖ ^ 2 := by
  classical
  have hneA : (Finset.univ.erase (0 : A)).Nonempty := by
    rw [← Finset.card_pos, Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ]
    omega
  have hneB : (Finset.univ.erase (0 : B)).Nonempty := by
    rw [← Finset.card_pos, Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ]
    omega
  by_contra! hbad
  have hlt : (∑ x ∈ Finset.univ.erase (0 : A), ∑ y ∈ Finset.univ.erase (0 : B),
      ‖f (x, y)‖ ^ 2) < ∑ _x ∈ Finset.univ.erase (0 : A), ∑ _y ∈ Finset.univ.erase (0 : B), M := by
    apply Finset.sum_lt_sum_of_nonempty hneA
    intro x hx
    apply Finset.sum_lt_sum_of_nonempty hneB
    intro y hy
    exact hbad x y (Finset.mem_erase.mp hx).1 (Finset.mem_erase.mp hy).1
  rw [mixed_energy ha hb] at hlt
  simp only [Finset.sum_const, nsmul_eq_mul, Finset.cast_card_erase_of_mem (Finset.mem_univ _),
    Finset.card_univ, ← mul_assoc] at hlt
  exact h.not_gt hlt

----------------------------------------------------------------
/-- The quadratic bound is minimized at an endpoint of the allowed residue interval.
Subtracting both punctured axes leaves at least (q − 1)(P(P − 1) − 1) in the mixed sum. -/
private theorem mixed_of_opposite_signs {m : ℤ} {P q : ℕ} (hP : 1 < P) (hq : 2 < q)
    (hopp : ((P : ℤ) ∣ m - 1 ∧ (q : ℤ) ∣ m + 1) ∨
      ((P : ℤ) ∣ m + 1 ∧ (q : ℤ) ∣ m - 1))
    (hA : Fintype.card A = P) (hB : Fintype.card B = q)
    (V W : FDRep ℂ (Multiplicative (A × B))) (hm : virtualTrace V W 0 = (m : ℂ))
    (ha : ∀ x : A, x ≠ 0 → ‖virtualTrace V W (x, 0)‖ = 1)
    (hb : ∀ y : B, y ≠ 0 → ‖virtualTrace V W (0, y)‖ = 1) :
    ∃ x : A, ∃ y : B, x ≠ 0 ∧ y ≠ 0 ∧
      (P : ℝ) - 1 / ((P : ℝ) - 1) ≤ ‖virtualTrace V W (x, y)‖ ^ 2 := by
  let r := m % ((P : ℤ) * q)
  have hr := residue_distances (by exact_mod_cast hP) (by exact_mod_cast hq) hopp
  have hlo : (P : ℝ) - 1 ≤ (r : ℝ) := by exact_mod_cast hr.1
  have hhi : (P : ℝ) - 1 ≤ (P : ℝ) * q - (r : ℝ) := by
    dsimp [r]
    exact_mod_cast hr.2
  have henergy := virtual_trace_energy_lower (d := P * q)
    (by rw [Fintype.card_prod, hA, hB]) V W hm
  push_cast at henergy
  have htotal : ((P : ℝ) - 1) * ((P : ℝ) * q - P + 1) ≤
      (r : ℝ) * ((P : ℝ) * q - (r : ℝ)) := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hlo) (sub_nonneg.mpr hhi)]
  apply exists_mixed_of_energy (by omega) (by omega) ha hb
  rw [hA, hB, hm, Complex.norm_intCast, sq_abs]
  have hden : (P : ℝ) - 1 ≠ 0 := sub_ne_zero.mpr (by exact_mod_cast hP.ne')
  calc
    _ = ((P : ℝ) - 1) * ((P : ℝ) * q - P + 1) - ((P : ℝ) - 1) - ((q : ℝ) - 1) := by
      field_simp
      ring
    _ ≤ _ := sub_le_sub (sub_le_sub (htotal.trans henergy) le_rfl) le_rfl

end Product

-- --- Application to a hypothetical solution --- --

----------------------------------------------------------------
/-- The prime and the power of three are fixed by the solution before choosing
either group or either representation. No extension from an ambient group is assumed. -/
theorem exists_large_mixed_trace {n m : ℕ} (hn : 396 ≤ n) (hs : IsSolution n m) :
    ∃ q : ℕ, q.Prime ∧ 5 ≤ q ∧ q ≤ 4 * n.sqrt ∧ q + 3 ≤ n ∧
      let P := 3 ^ ((n - q) / 3)
      ∀ (A B : Type) [AddCommGroup A] [AddCommGroup B] [Fintype A] [Fintype B],
        Fintype.card A = P → Fintype.card B = q →
        ∀ V W : FDRep ℂ (Multiplicative (A × B)), virtualTrace V W 0 = (m : ℂ) →
          (∀ x : A, x ≠ 0 → ‖virtualTrace V W (x, 0)‖ = 1) →
          (∀ y : B, y ≠ 0 → ‖virtualTrace V W (0, y)‖ = 1) →
          ∃ x : A, ∃ y : B, x ≠ 0 ∧ y ≠ 0 ∧
            (P : ℝ) - 1 / ((P : ℝ) - 1) ≤ ‖virtualTrace V W (x, y)‖ ^ 2 := by
  obtain ⟨q, hq, hq5, hsmall, hopp⟩ := exists_small_opposite_prime hn hs
  have hroot : 19 ≤ n.sqrt := Nat.le_sqrt'.mpr (by omega)
  have hqn : q + 3 ≤ n := by nlinarith [Nat.sqrt_le' n]
  have hP : 3 ≤ 3 ^ ((n - q) / 3) :=
    Nat.pow_le_pow_right (by decide : 0 < 3) (by omega : 1 ≤ (n - q) / 3)
  refine ⟨q, hq, hq5, hsmall, hqn, ?_⟩
  intro P A B _ _ _ _ hA hB V W hm ha hb
  exact mixed_of_opposite_signs (m := (m : ℤ)) (by omega) (by omega)
    (by simpa [P] using lift_three_sign hs hopp) hA hB V W (by simpa using hm) ha hb

end Brocard.Alternating
