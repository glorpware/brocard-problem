import Brocard.Arithmetic.UpperCapacity
import Brocard.V.RelativeCriterion
import Brocard.V.SupportBounds

/-!
Claim V1.37. Localize the odd capacity to primes missing from the
radicand. At a controlled removal the extra block is detected by
the parity of the order of the norm-one group modulo scalars.
-/

namespace Brocard.Orders

open Pell Finset Upper Descent

variable {F d C p r : ℕ}

def localSet (F d : ℕ) := (eligible F).filter fun q => ¬q ∣ d

def localCapacity (F d : ℕ) := halfBlocks F (localSet F d)

theorem local_le (F d : ℕ) : localCapacity F d ≤ V F :=
  Nat.le_of_dvd (V_pos F) (Finset.prod_dvd_prod_of_subset _ _
    (fun q => q^(F.factorization q/2)) (filter_subset (fun q => ¬q ∣ d) (eligible F)))

lemma local_primes (F d : ℕ) : ∀ p ∈ localSet F d, Nat.Prime p := fun _ hp =>
  primes F _ (Finset.mem_filter.mp hp).1

theorem square_local_dvd (u : Solution₁ (d : ℤ)) (hx : 1 < u.x) (hd : 2 ∣ d)
    (he : (F : ℤ) = d*(u^2).y^2) :
    F = phi u.x.natAbs ∧ u.x.natAbs ∣ localCapacity F d := by
  have ht : 2 ≤ u.x.natAbs := by omega
  have ha := offset hx
  have hf := square_formula hx he
  have hφ : F = phi u.x.natAbs := by
    unfold phi
    rw [← ha,Nat.add_sub_cancel]
    exact hf
  refine ⟨hφ,?_⟩
  apply (Nat.factorization_le_iff_dvd (by omega) (half_pos (local_primes F d) F).ne').mp
  intro p
  by_cases hp : p.Prime
  · by_cases hpt : p ∣ u.x.natAbs
    · have hn : ¬ p ∣ d := by
        intro hpd
        have h : p ∣ (u.x^2-1).natAbs := hpd.trans (by simpa using offset_dvd u)
        exact hp.not_dvd_one ((Nat.dvd_add_right h).mp (by rw [ha]; exact dvd_pow hpt (by decide)))
      have ho : p ≠ 2 := by rintro rfl; contradiction
      obtain ⟨hh,hv⟩ := odd_center ht hp ho hpt
      rw [← hφ] at hh hv
      have hm : p ∈ localSet F d := Finset.mem_filter.mpr ⟨hh,hn⟩
      rw [half_val (local_primes F d) hp F,if_pos hm]
      omega
    rw [Nat.factorization_eq_zero_of_not_dvd hpt]
    exact Nat.zero_le _
  rw [Nat.factorization_eq_zero_of_non_prime _ hp]
  exact Nat.zero_le _

theorem local_bound (u : Solution₁ (d : ℤ)) (hd : 2 ∣ d)
    (he : (F : ℤ) = d*u.y^2) (hs : PositivePower u 2) :
    F ≤ phi (localCapacity F d) := by
  obtain ⟨v,hx,_,rfl⟩ := hs
  obtain ⟨hφ,hdiv⟩ := square_local_dvd v hx hd he
  exact hφ.le.trans (phi_mono (Nat.le_of_dvd (half_pos (local_primes F d) F) hdiv))

variable [Fact p.Prime]

theorem torus_even_iff (ho : p ≠ 2) (hd : ¬p ∣ d) :
    Even (torusHalf (d : ℤ) p) ↔ IsSquare (-(d : ZMod p)) := by
  have hp : p.Prime := Fact.out
  have h₁ : (↑(d : ℤ) : ZMod p) ≠ 0 := by
    rw [Int.cast_natCast]
    exact mt (ZMod.natCast_eq_zero_iff _ _).mp hd
  have h₂ : (↑(-(d : ℤ)) : ZMod p) ≠ 0 := by rw [Int.cast_neg]; exact neg_ne_zero.mpr h₁
  have h₃ := legendreSym.eq_one_iff p h₂
  rw [Int.cast_neg,Int.cast_natCast,← neg_one_mul (d : ℤ),legendreSym.mul,
    legendreSym.at_neg_one ho,ZMod.χ₄_nat_eq_if_mod_four] at h₃
  have he := hp.eq_two_or_odd.resolve_left ho
  have hl := hp.two_le
  rw [← h₃,Nat.even_iff,torusHalf,if_neg (show p%2 ≠ 0 by omega)]
  rcases legendreSym.eq_one_or_neg_one p h₁ with h|h <;>
    rw [h] <;> split_ifs <;> norm_num <;> omega

theorem eligible_removal (ho : p ≠ 2) (hd : ¬p ∣ d)
    (hf : F ≠ 0) (he : F = p^2*d*r^2) :
    p ∈ eligible F ↔ Even (torusHalf d p) := by
  have hp : p.Prime := Fact.out
  have hdv : p ∣ F := by
    rw [he]
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_pow_self _ (by decide : 2 ≠ 0)) _) _
  have h : F = d*(p*r)^2 := by rw [he]; ring
  rw [mem_eligible hf,firstRow_iff_of_not_dvd hp hf h hd,torus_even_iff ho hd]
  tauto

theorem erase_control (F d : ℕ) :
    localSet F (p^2*d) = (localSet F d).erase p := by
  have hp : p.Prime := Fact.out
  ext q
  simp only [localSet,Finset.mem_filter,Finset.mem_erase]
  by_cases hq : q ∈ eligible F
  · have h := primes F q hq
    have hd : q ∣ p^2 ↔ q = p := by
      exact ⟨fun hv => (Nat.prime_dvd_prime_iff_eq h hp).mp (h.dvd_of_dvd_pow hv),
        fun he => by rw [he]; exact dvd_pow_self _ (by decide)⟩
    rw [h.dvd_mul,hd]
    tauto
  tauto

theorem controlled_capacity (ho : p ≠ 2) (hd : ¬p ∣ d) (hc : C = p^2*d)
    (hf : F ≠ 0) (he : F = C*r^2) :
    localCapacity F d = localCapacity F C *
      (if Even (torusHalf d p) then p^(F.factorization p/2) else 1) := by
  subst C
  have hm : p ∈ localSet F d ↔ Even (torusHalf d p) := by
    rw [localSet,mem_filter,and_iff_left hd,eligible_removal ho hd hf he]
  rw [localCapacity,localCapacity,erase_control]
  split_ifs with h
  · exact (Finset.prod_erase_mul _ (fun q => q^(F.factorization q/2)) (hm.mpr h)).symm
  rw [Finset.erase_eq_of_notMem (mt hm.mp h),mul_one]

theorem local_budget (hf : F ≠ 0) (d : ℕ) :
    localCapacity F d ^ 2 * blocks F d.primeFactors ∣ F := by
  have hdis : Disjoint (localSet F d) d.primeFactors := by
    refine Finset.disjoint_left.mpr fun q hq hd => ?_
    exact (mem_filter.mp hq).2 (Nat.mem_primeFactors.mp hd).2.1
  have hs : localCapacity F d ^ 2 = blocks F (localSet F d) := by
    unfold localCapacity halfBlocks blocks
    rw [← Finset.prod_pow]
    refine Finset.prod_congr rfl fun q hq => ?_
    have he := ((eligible_spec hf).mp (mem_filter.mp hq).1).2.2.2.1
    rw [← pow_mul,Nat.div_mul_cancel (even_iff_two_dvd.mp he)]
  rw [hs,blocks,blocks,← Finset.prod_union hdis]
  apply blocks_divide
  intro q hq
  refine ⟨?_,Nat.ordProj_dvd F q⟩
  rcases Finset.mem_union.mp hq with h|h
  · exact local_primes F d q h
  exact Nat.prime_of_mem_primeFactors h

theorem local_improvement (hf : 0 < F) (hw : 4*F ≤ blocks F d.primeFactors ^ 2) :
    phi (localCapacity F d) < F := by
  let k := localCapacity F d
  let W := blocks F d.primeFactors
  have hk : 0 < k := half_pos (local_primes F d) F
  have hl : 4*k^4 ≤ F := by
    apply le_of_mul_le_mul_right _ hf
    calc
      4*k^4*F = k^4*(4*F) := by ring
      _ ≤ k^4*W^2 := Nat.mul_le_mul_left _ hw
      _ = (k^2*W)^2 := by ring
      _ ≤ F*F := by
        rw [← sq]
        exact Nat.pow_le_pow_left (Nat.le_of_dvd hf (local_budget hf.ne' d)) _
  apply lt_of_lt_of_le _ hl
  calc
    phi k < 4*k^2*k^2 := Nat.mul_lt_mul_of_pos_left (by have := pow_pos hk 2; omega)
      (by positivity)
    _ = 4*k^4 := by ring

theorem local_capacity (F : ℕ) :
    (∀ (a : ℕ) (u : Solution₁ (a : ℤ)), 2 ∣ a → (F : ℤ) = a*u.y^2 →
      PositivePower u 2 → F ≤ phi (localCapacity F a)) ∧
    (∀ (p : ℕ) [Fact p.Prime] (d C r : ℕ), p ≠ 2 → ¬p ∣ d → C = p^2*d →
      F ≠ 0 → F = C*r^2 →
      localCapacity F d = localCapacity F C *
        (if Even (torusHalf d p) then p^(F.factorization p/2) else 1)) :=
  ⟨fun _ => local_bound,fun _ _ _ _ _ => controlled_capacity⟩

end Brocard.Orders
