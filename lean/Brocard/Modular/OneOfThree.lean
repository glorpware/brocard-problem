import Brocard.Modular.SecondPrecision

/-!
Claim B8.54. The largest of three odd blocks can miss a positive
defect even in a full capacity and with the strong dyadic test.
We verify the example without factoring the large number by trial division.
-/

namespace Brocard.Upper

open Descent Finset

namespace Miss

def A : ℕ := 23*61*101*103*179
def C : ℕ := 2*7*67*97
def F : ℕ := 4*C^2*A
def u : ℕ := 2*97
def v : ℕ := 7*67

theorem value {p n e : ℕ} (hp : p.Prime) (hn : n ≠ 0)
    (hd : p^e ∣ n) (hu : ¬p^(e+1) ∣ n) : n.factorization p = e := by
  rw [hp.pow_dvd_iff_le_factorization hn] at hd hu
  omega

theorem sf : Squarefree A := by
  unfold A
  rw [Nat.squarefree_mul (by decide),Nat.squarefree_mul (by decide),
    Nat.squarefree_mul (by decide),Nat.squarefree_mul (by decide)]
  exact ⟨⟨⟨⟨(by norm_num : Nat.Prime 23).squarefree,(by norm_num : Nat.Prime 61).squarefree⟩,
    (by norm_num : Nat.Prime 101).squarefree⟩,(by norm_num : Nat.Prime 103).squarefree⟩,
    (by norm_num : Nat.Prime 179).squarefree⟩

theorem form : F = A * (2*C)^2 := by decide

theorem mode : Mode F 1 := by
  have hv : F.factorization 2 = 4 := value Nat.prime_two (by decide) (by decide) (by decide)
  have hk : Kernel.sf F % 8 = 3 := by
    rw [form,Kernel.sf_eq sf (by decide)]
    decide
  exact ⟨by decide,by decide,.inr ⟨.inl ⟨hv,hk⟩,hv⟩⟩

theorem factors : C.primeFactors = {2,7,67,97} := by
  unfold C
  rw [Nat.primeFactors_mul (by decide) (by decide),Nat.primeFactors_mul (by decide) (by decide),
    Nat.primeFactors_mul (by decide) (by decide)]
  simp only [Nat.Prime.primeFactors Nat.prime_two,
    Nat.Prime.primeFactors (by decide : Nat.Prime 7),
    Nat.Prime.primeFactors (by decide : Nat.Prime 67),
    Nat.Prime.primeFactors (by decide : Nat.Prime 97)]
  decide

theorem allowed : eligible F = {7,67,97} := by
  ext p
  rw [mem_eligible (by decide : F ≠ 0)]
  constructor
  · rintro ⟨hp,hd,ho,he⟩
    rw [firstRow_iff_of_squarefree hp mode.pos.ne' form sf,not_or] at he
    rw [form] at hd
    have hc := (hp.dvd_mul.mp (hp.dvd_of_dvd_pow
      ((hp.dvd_mul.mp hd).resolve_left he.1))).resolve_left
        (mt (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp ho)
    have hh := Nat.mem_primeFactors.mpr ⟨hp,hc,by decide⟩
    rw [factors,mem_insert] at hh
    exact hh.resolve_left ho
  intro h
  simp only [mem_insert,mem_singleton] at h
  have hp : p.Prime ∧ p ∣ F ∧ p ≠ 2 ∧ ¬p ∣ A := by
    rcases h with rfl|rfl|rfl <;> decide
  rw [firstRow_iff_of_squarefree hp.1 mode.pos.ne' form sf,not_or,not_not]
  refine ⟨hp.1,hp.2.1,hp.2.2.1,hp.2.2.2,?_⟩
  rcases h with rfl|rfl|rfl
  · exact ⟨3,by decide⟩
  · exact ⟨15,by decide⟩
  · exact ⟨1,by decide⟩

theorem full : capacity F 1 = C := by
  have h₇ : F.factorization 7 = 2 := value (by decide) (by decide) (by decide) (by decide)
  have h₆ : F.factorization 67 = 2 := value (by decide) (by decide) (by decide) (by decide)
  have h₉ : F.factorization 97 = 2 := value (by decide) (by decide) (by decide) (by decide)
  rw [capacity,V,halfBlocks,allowed,prod_insert (by decide),prod_insert (by decide),
    prod_singleton,h₇,h₆,h₉]
  decide

theorem endpoint_one {a c : ℕ} (ha : 0 < a) (hc : 0 < c) (hl : a*1^4 < c^2)
    (hu : c^2 ≤ a*2^4) : endpoint a c = 1 := by
  have ht := endpoint_max ha hc
  refine le_antisymm ?_ (ht.2 hl)
  by_contra! hn
  have he : a*(endpoint a c)^4 < c^2 := ht.1
  exact he.not_ge (hu.trans (Nat.mul_le_mul_left a (Nat.pow_le_pow_left hn 4)))

theorem candidate : Candidate A C 1 u v :=
  ⟨by decide,by decide,by decide,by decide,by decide,by decide,by decide,by decide,
    endpoint_one (by decide) (by decide) (by decide) (by decide)⟩

theorem odd_u : OddPart u = {97} := by
  rw [OddPart,u,Nat.primeFactors_mul (by decide) (by decide),Nat.prime_two.primeFactors,
    (by decide : Nat.Prime 97).primeFactors]
  decide

theorem odd_v : v.primeFactors = {7,67} := by
  rw [v,Nat.primeFactors_mul (by decide) (by decide),(by decide : Nat.Prime 7).primeFactors,
    (by decide : Nat.Prime 67).primeFactors]
  decide

theorem largest : Largest u v (OddPart u) := by
  rw [Largest,odd_u,odd_v]
  have h₇ : v.factorization 7 = 1 := value (by decide) (by decide) (by decide) (by decide)
  have h₆ : v.factorization 67 = 1 := value (by decide) (by decide) (by decide) (by decide)
  have h₉ : u.factorization 97 = 1 := value (by decide) (by decide) (by decide) (by decide)
  simp only [mem_insert,mem_singleton]
  rintro p rfl q (rfl|rfl)
  · rw [h₇,h₉]; decide
  · rw [h₆,h₉]; decide

theorem dyadic : Test.evenStrong.passes A C 1 (u*v) := by
  have he : (u*v).factorization 2 = 1 := value (by decide) (by decide) (by decide) (by decide)
  have hf : F.factorization 2 = 4 := value (by decide) (by decide) (by decide) (by decide)
  have hc : C.factorization 2 = 1 := value (by decide) (by decide) (by decide) (by decide)
  refine ⟨by decide,by decide,?_⟩
  change ordCompl[2] F * 1^2 + (ordCompl[2] C)^2 ≡
    2^(2*(u*v).factorization 2)*1^2 [MOD 16*2^(2*(u*v).factorization 2)]
  simp only [he,hf,hc]
  decide

theorem high : ∀ p ∈ OddPart u, Second A C 1 (u*v) p := by
  rw [odd_u]
  intro p hp
  obtain rfl := mem_singleton.mp hp
  rw [second_iff,candidate.precision]
  have h₉ : (u*v).factorization 97 = 1 := value (by decide) (by decide) (by decide) (by decide)
  rw [h₉]
  decide

theorem nonfactorial (n : ℕ) : n.factorial ≠ F := by
  by_cases h : n < 3
  · interval_cases n <;> decide
  intro he
  have hd := (by decide : Nat.Prime 3).dvd_factorial.mpr (le_of_not_gt h)
  rw [he] at hd
  exact (show ¬3 ∣ F by decide) hd

end Miss

open Miss in
theorem one_of_three :
    Mode F 1 ∧ capacity F 1 = C ∧ Candidate A C 1 u v ∧
    (OddPart (u*v)).card = 3 ∧ (OddPart u).card = 1 ∧ Largest u v (OddPart u) ∧
    Test.evenStrong.passes A C 1 (u*v) ∧ (∀ p ∈ OddPart u, Second A C 1 (u*v) p) ∧
    gap A 1 (u*v) = 64*97^4 ∧ F ≠ phi (u*v) ∧ ∀ n : ℕ, n.factorial ≠ F := by
  refine ⟨mode,full,candidate,?_,?_,largest,dyadic,high,by decide,by decide,nonfactorial⟩
  · rw [candidate.odd_count,odd_u,odd_v]
    decide
  rw [odd_u,card_singleton]

end Brocard.Upper
