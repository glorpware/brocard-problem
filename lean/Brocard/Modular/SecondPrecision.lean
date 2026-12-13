import Brocard.Modular.OmissionDefect
import Brocard.V.SupportBounds

/-!
Claim B8.53. Checking the largest half to second precision suffices.
More generally, a test of order k+1 on each checked odd block needs
only a fraction 1/(k+1) of the blocks, ranked by prime power.
No conjecture about the distribution of the primes is used.
-/

namespace Brocard.Upper

open Finset Orders

variable {A C d t u v w p k M Y D G N : ℕ} {S : Finset ℕ}

/-- Unlike the true-root calculation, there is a defect G.
Its coefficient is always a unit at the primes of Y. -/
theorem perturbed_iteration (h : Y = D+G) (hn : Y^2 = Y+N+Y*G) (k : ℕ) :
    ∃ a b z : ℤ, iterateRoot N k = (Y : ℤ)*z ∧
      (D : ℤ) - iterateRoot N k = (Y : ℤ)^(k+1)*a + (G : ℤ)*(Y*b-1) := by
  have h₁ : (Y : ℤ) = D + (G : ℤ) := by exact_mod_cast h
  have h₂ : (Y : ℤ)^2 = Y+N+(Y : ℤ)*G := by exact_mod_cast hn
  induction k with
  | zero => exact ⟨1,0,0,by simp [iterateRoot],by simp [iterateRoot]; omega⟩
  | succ k ih =>
    obtain ⟨a,b,z,hz,he⟩ := ih
    refine ⟨a*(1+z),(Y : ℤ)*b*(1+z)-1,(Y : ℤ)*z^2-Y+1+G,?_,?_⟩
    · rw [iterateRoot,hz]
      linear_combination h₂
    rw [iterateRoot]
    calc
      _ = ((D : ℤ)-iterateRoot N k+G)*(Y + iterateRoot N k) - (Y+1)*(G : ℤ) := by
        linear_combination ((Y : ℤ) + iterateRoot N k - 1)*h₁ - h₂
      _ = _ := by rw [he,hz]; ring

theorem iteration_test (h : Y = D+G) (hn : Y^2 = Y+N+Y*G)
    (hm : M ∣ Y^(k+1)) :
    ((M : ℤ) ∣ (D : ℤ) - iterateRoot N k) ↔ M ∣ G := by
  obtain ⟨a,b,z,_,he⟩ := perturbed_iteration h hn k
  have hi : (M : ℤ) ∣ (Y : ℤ)^(k+1) := by exact_mod_cast hm
  have hc : IsCoprime (Y : ℤ) ((Y : ℤ)*b-1) := ⟨b,-1,by ring⟩
  have hu := hc.pow_left.of_isCoprime_of_dvd_left hi
  rw [he,dvd_add_right (dvd_mul_of_dvd_left hi a),← Int.natCast_dvd_natCast]
  exact ⟨hu.dvd_of_dvd_mul_right,fun hv => dvd_mul_of_dvd_left hv _⟩

def Precision (A C d t p k : ℕ) : Prop :=
  ((p : ℤ)^((2*t.factorization p)*(k+1)) ∣
      (A : ℤ)*d^2+1 - iterateRoot (A*C^2) k)

theorem Candidate.precision (x : Candidate A C d u v) (p k : ℕ) :
    Precision A C d (u*v) p k ↔
      p^((2*(u*v).factorization p)*(k+1)) ∣ gap A d (u*v) := by
  have hn : ((u*v)^2)^2 = (u*v)^2+A*C^2+(u*v)^2*gap A d (u*v) := by
    rw [x.split,mul_pow (u*v) d]
    linear_combination (u*v)^2*x.decomposition
  have hd := Nat.ordProj_dvd ((u*v)^2) p
  rw [Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul] at hd
  have hm := pow_dvd_pow_of_dvd hd (k+1)
  rw [← pow_mul] at hm
  simpa only [Precision,Nat.cast_pow,Nat.cast_mul,Nat.cast_add,Nat.cast_one] using
    iteration_test x.decomposition hn hm

/-- The second test is exactly the inverse-residue test from B8.44,
with no inverse of a nonunit accepted. -/
def Second (A C d t p : ℕ) : Prop :=
  let m := p^((2*t.factorization p)*2)
  IsUnit (A : ZMod m) ∧
    (d : ZMod m)^2 = -(A : ZMod m)⁻¹ - (C : ZMod m)^2

theorem second_iff : Second A C d t p ↔ Precision A C d t p 1 := by
  have hi : (A : ℤ)*d^2+1 - iterateRoot (A*C^2) 1 = ↑(A*(d^2+C^2)+1 : ℕ) := by
    simp only [iterateRoot]
    push_cast
    ring
  change _ ↔ (p : ℤ)^((2*t.factorization p)*2) ∣ _
  rw [hi,← Nat.cast_pow,Int.natCast_dvd_natCast]
  constructor
  · rintro ⟨hu,hd⟩
    rw [← ZMod.natCast_eq_zero_iff]
    push_cast
    rw [hd,sub_add_cancel,mul_neg,ZMod.mul_inv_of_unit _ hu,neg_add_cancel]
  intro h
  obtain ⟨hu,hd⟩ := inverse_residue h
  push_cast at hd
  exact ⟨hu,eq_sub_of_add_eq hd⟩

def OddPart (u : ℕ) := u.primeFactors.erase 2

theorem Candidate.first_of_higher (x : Candidate A C d u v)
    (h : ∀ p ∈ OddPart u, Precision A C d (u*v) p k) : First A d (u*v) u := by
  intro p hp ho hd
  have hu := x.positive.1
  have hs := h p (mem_erase.mpr ⟨ho,Nat.mem_primeFactors.mpr ⟨hp,hd,hu.ne'⟩⟩)
  have h₁ := (x.precision p k).mp hs
  have h₂ := Nat.ordProj_dvd ((u*v)^2) p
  rw [Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul] at h₂
  have h₃ : p^(2*(u*v).factorization p) ∣ gap A d (u*v) :=
    (pow_dvd_pow p (Nat.le_mul_of_pos_right _ (Nat.succ_pos k))).trans h₁
  rw [x.decomposition,Nat.dvd_add_left h₃] at h₂
  exact h₂

theorem odd_spec (h : p ∈ OddPart u) : p.Prime ∧ p ≠ 2 ∧ p ∣ u := by
  obtain ⟨ho,hd⟩ := mem_erase.mp h
  have hp := Nat.mem_primeFactors.mp hd
  exact ⟨hp.1,ho,hp.2.1⟩

theorem Candidate.higher_dvd (x : Candidate A C d u v)
    (hs : S ⊆ OddPart u) (ht : ∀ p ∈ S, Precision A C d (u*v) p k)
    (hw : gap A d (u*v) = w*u^2) (hpw : 0 < w) :
    (blocks u S)^(2*k) ∣ w := by
  have hb : (blocks u S)^(2*k) = blocks (u^(2*k)) S := by
    rw [blocks,blocks,← prod_pow]
    apply prod_congr rfl
    intro p _
    rw [Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,← pow_mul,mul_comm]
  rw [hb]
  apply blocks_divide
  intro p hp
  obtain ⟨hpr,_,hpu⟩ := odd_spec (hs hp)
  obtain ⟨hu,hv⟩ := x.positive
  have hpn := hpr.coprime_iff_not_dvd.mp (x.cop.coprime_dvd_left hpu)
  have h := (x.precision p k).mp (ht p hp)
  rw [hw,hpr.pow_dvd_iff_le_factorization (by positivity),
    Nat.factorization_mul hu.ne' hv.ne',Nat.factorization_mul hpw.ne' (by positivity),
    Finsupp.add_apply,Finsupp.add_apply,Nat.factorization_eq_zero_of_not_dvd hpn,
    add_zero,Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul,mul_add,mul_one] at h
  refine ⟨hpr,?_⟩
  rw [hpr.pow_dvd_iff_le_factorization hpw.ne',Nat.factorization_pow,
    Finsupp.smul_apply,smul_eq_mul,mul_right_comm 2 k]
  omega

theorem odd_blocks (hs : S ⊆ OddPart u) : Nat.Coprime 2 (blocks u S) := by
  apply Nat.Coprime.prod_right
  intro p hp
  obtain ⟨hpr,ho,_⟩ := odd_spec (hs hp)
  exact ((Nat.coprime_primes Nat.prime_two hpr).mpr (Ne.symm ho)).pow_right _

theorem blocks_positive (hs : S ⊆ OddPart u) : 0 < blocks u S :=
  prod_pos (fun _ hp => pow_pos (odd_spec (hs hp)).1.pos _)

/-- The exact upper bound and its weaker version without the
endpoint factor. Both apply to an arbitrary subset of upgrades. -/
theorem precision_budget (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v)) (ht : First A d (u*v) u)
    (hs : S ⊆ OddPart u) (hh : ∀ p ∈ S, Precision A C d (u*v) p k)
    (hf : 4*C^2*A ≠ phi (u*v)) :
    let b := 2^(row.extra (twos A C))*(blocks u S)^(2*k)
    b*(d+1)^4 < v^2*delta4 d ∧ b < v^2 := by
  obtain ⟨w,hw,hd,hp,he,_,hl⟩ := (omission_defect x h ht).1 hf
  have hc := ((odd_blocks hs).pow_left (row.extra (twos A C))).pow_right (2*k)
  have hb := Nat.le_of_dvd hp (hc.mul_dvd_of_dvd_of_dvd hd (x.higher_dvd hs hh hw hp))
  exact ⟨(Nat.mul_le_mul_right _ hb).trans_lt he,hb.trans_lt hl⟩

def Largest (u v : ℕ) (S : Finset ℕ) :=
  ∀ p ∈ S, ∀ q ∈ v.primeFactors, q^v.factorization q ≤ p^u.factorization p

theorem blocks_dominate (hv : 0 < v) (hs : S ⊆ OddPart u) (hl : Largest u v S)
    (hc : v.primeFactors.card ≤ S.card*k) : v ≤ (blocks u S)^k := by
  have he : ∏ q ∈ v.primeFactors, q^v.factorization q = v :=
    Nat.factorization_prod_pow_eq_self hv.ne'
  rcases v.primeFactors.eq_empty_or_nonempty with h|h
  · rw [h,prod_empty] at he
    exact he.symm.le.trans (pow_pos (blocks_positive hs) _)
  obtain ⟨q,hq,hmax⟩ := exists_max_image _ (fun x => x^v.factorization x) h
  let a := q^v.factorization q
  have ha : 0 < a := pow_pos (Nat.mem_primeFactors.mp hq).1.pos _
  calc
    v = ∏ r ∈ v.primeFactors, r^v.factorization r := he.symm
    _ ≤ ∏ _r ∈ v.primeFactors, a := prod_le_prod' hmax
    _ = a^v.primeFactors.card := prod_const _
    _ ≤ a^(S.card*k) := Nat.pow_le_pow_right ha hc
    _ = (∏ _p ∈ S, a)^k := by rw [prod_const,pow_mul]
    _ ≤ (blocks u S)^k := Nat.pow_le_pow_left
      (prod_le_prod' (fun p hp => hl p hp q hq)) k

theorem Candidate.odd_count (x : Candidate A C d u v) :
    (OddPart (u*v)).card = (OddPart u).card + v.primeFactors.card := by
  have hn : 2 ∉ v.primeFactors := fun h => x.odd_v (Nat.mem_primeFactors.mp h).2.1
  rw [OddPart,Nat.primeFactors_mul x.positive.1.ne' x.positive.2.ne',
    erase_union_distrib,erase_eq_of_notMem hn,
    card_union_of_disjoint (Disjoint.mono_left (erase_subset 2 _) x.cop.disjoint_primeFactors)]
  rfl

theorem largest_fraction (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v))
    (ht : ∀ p ∈ OddPart u, Precision A C d (u*v) p k)
    (hl : Largest u v (OddPart u))
    (hc : ((OddPart (u*v)).card + k)/(k+1) ≤ (OddPart u).card) :
    4*C^2*A = phi (u*v) := by
  rw [x.odd_count,Nat.div_le_iff_le_mul (Nat.succ_pos k),Nat.mul_succ] at hc
  have hv := blocks_dominate (k := k) x.positive.2 (Subset.refl _) hl (by omega)
  by_contra hf
  have he := (precision_budget x h (x.first_of_higher ht) (Subset.refl _) ht hf).2
  rw [mul_comm 2 k,pow_mul] at he
  exact he.not_ge ((Nat.pow_le_pow_left hv 2).trans (Nat.le_mul_of_pos_left _ (by positivity)))

theorem largest_half (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v))
    (ht : ∀ p ∈ OddPart u, Second A C d (u*v) p)
    (hl : Largest u v (OddPart u))
    (hc : ((OddPart (u*v)).card+1)/2 ≤ (OddPart u).card) :
    4*C^2*A = phi (u*v) :=
  largest_fraction x h (fun p hp => second_iff.mp (ht p hp)) hl hc

theorem second_precision (x : Candidate A C d u v) {row : Test}
    (h : row.passes A C d (u*v)) (ht : First A d (u*v) u)
    (hs : S ⊆ OddPart u) (hh : ∀ p ∈ S, Second A C d (u*v) p)
    (hf : 4*C^2*A ≠ phi (u*v)) :
    2^(row.extra (twos A C))*(blocks u S)^2*(d+1)^4 < v^2*delta4 d :=
  (precision_budget x h ht hs (fun p hp => second_iff.mp (hh p hp)) hf).1

end Brocard.Upper
