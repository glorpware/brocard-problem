-- --- Imports --- --

import Brocard.V.AlternatingLocal

/-!
Claim V5.4. If n ≥ 9 and n! divides m² − 1, a virtual character of degree
m on the alternating group with absolute trace one off the identity exists
exactly when m has one common sign modulo (n!/2) divided by the product of
the primes in (n − 3, n]. In that case a real-valued lift exists, and it
can be taken to be a difference of permutation characters.
-/

namespace Brocard.Alternating

variable {n p : ℕ}

-- --- Separating the last three possible primes --- --

----------------------------------------------------------------
/-- The excluded prime divisors lie in the final three positions. -/
def terminalPrimes (n : ℕ) : Finset ℕ := (Finset.Ioc (n - 3) n).filter Nat.Prime

----------------------------------------------------------------
/-- Divisibility by this modulus means the small prime factors all carry one sign. -/
def globalModulus (n : ℕ) : ℕ := (n.factorial / 2) / ∏ p ∈ terminalPrimes n, p

----------------------------------------------------------------
/-- Every prime through n divides the order of the alternating group. -/
theorem prime_dvd_alternating_card (hn : 4 ≤ n) (hp : p.Prime) (hpn : p ≤ n) :
    p ∣ Nat.card (alternatingGroup (Fin n)) := by
  by_cases h : p = 2
  · subst p
    exact two_dvd_alternating_card hn
  have hd := hp.dvd_factorial.mpr hpn
  rw [← alternating_card (by omega)] at hd
  exact (hp.dvd_mul.mp hd).resolve_left (fun h2 => h ((Nat.prime_dvd_prime_iff_eq hp
    Nat.prime_two).mp h2))

----------------------------------------------------------------
/-- A prime above n/2 occurs only once in the factorial. -/
private theorem not_square_dvd_factorial (hp : p.Prime) (hpn : p ≤ n) (h : n < 2 * p) :
    ¬ p ^ 2 ∣ n.factorial := by
  induction n, hpn using Nat.le_induction with
  | base =>
    have hpos := hp.pos
    intro hd
    have hf : p.factorial = p * (p - 1).factorial := by
      simpa only [Nat.sub_add_cancel hpos] using Nat.factorial_succ (p - 1)
    rw [hf, sq] at hd
    have := hp.dvd_factorial.mp (Nat.dvd_of_mul_dvd_mul_left hpos hd)
    omega
  | succ n hpn ih =>
    have hn : ¬ p ∣ n + 1 := fun hd => by
      have := Nat.eq_of_dvd_of_lt_two_mul (by omega) hd h
      omega
    rw [Nat.factorial_succ]
    exact fun hd => ih (by omega) (hp.prime.pow_dvd_of_dvd_mul_left 2 hn hd)

----------------------------------------------------------------
/-- The product is squarefree and divides the group order. -/
private theorem terminal_product_dvd (hn : 4 ≤ n) :
    (∏ p ∈ terminalPrimes n, p) ∣ Nat.card (alternatingGroup (Fin n)) := by
  apply Finset.prod_primes_dvd
  · exact fun _ hp => (Finset.mem_filter.mp hp).2.prime
  · intro p hp
    obtain ⟨hl, hp⟩ := Finset.mem_filter.mp hp
    exact prime_dvd_alternating_card hn hp (Finset.mem_Ioc.mp hl).2

----------------------------------------------------------------
/-- The exact factorization after removing the terminal primes. -/
theorem globalModulus_mul (hn : 4 ≤ n) :
    globalModulus n * ∏ p ∈ terminalPrimes n, p = Nat.card (alternatingGroup (Fin n)) := by
  have hc : Nat.card (alternatingGroup (Fin n)) = n.factorial / 2 :=
    Nat.eq_div_of_mul_eq_right (by decide) (alternating_card (by omega))
  rw [globalModulus, ← hc]
  exact Nat.div_mul_cancel (terminal_product_dvd hn)

----------------------------------------------------------------
/-- Any prime remaining after the division is at most n − 3. -/
theorem prime_of_globalModulus (hn : 9 ≤ n) (hp : p.Prime) (hd : p ∣ globalModulus n) :
    p ≤ n - 3 := by
  have hfac : globalModulus n ∣ n.factorial := by
    rw [← alternating_card (by omega), ← globalModulus_mul (by omega)]
    exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _
  have hpn := hp.dvd_factorial.mp (hd.trans hfac)
  by_contra! h
  have ht : p ∈ terminalPrimes n :=
    Finset.mem_filter.mpr ⟨Finset.mem_Ioc.mpr ⟨h, hpn⟩, hp⟩
  apply not_square_dvd_factorial hp hpn (by omega)
  rw [sq, ← alternating_card (by omega), ← globalModulus_mul (by omega)]
  exact dvd_mul_of_dvd_right (mul_dvd_mul hd (Finset.dvd_prod_of_mem _ ht)) _

----------------------------------------------------------------
/-- Every small prime retains its entire primary factor. -/
theorem primary_part_dvd_globalModulus (hn : 4 ≤ n) (hp : p.Prime) (hpn : p ≤ n - 3) :
    p ^ (Nat.card (alternatingGroup (Fin n))).factorization p ∣ globalModulus n := by
  have hcop : p.Coprime (∏ q ∈ terminalPrimes n, q) := by
    apply Nat.Coprime.prod_right
    intro q hq
    obtain ⟨hl, hq⟩ := Finset.mem_filter.mp hq
    have := (Finset.mem_Ioc.mp hl).1
    exact (Nat.coprime_primes hp hq).mpr (by omega)
  apply (hcop.pow_left _).dvd_of_dvd_mul_right
  rw [globalModulus_mul hn]
  exact Nat.ordProj_dvd _ _

----------------------------------------------------------------
/-- Divisibility at the small primary factors suffices for the displayed modulus. -/
theorem globalModulus_dvd (hn : 9 ≤ n) {z : ℤ}
    (h : ∀ p : ℕ, p.Prime → p ≤ n - 3 →
      ((p ^ (Nat.card (alternatingGroup (Fin n))).factorization p : ℕ) : ℤ) ∣ z) :
    (globalModulus n : ℤ) ∣ z := by
  have hd : globalModulus n ∣ Nat.card (alternatingGroup (Fin n)) :=
    ⟨_, (globalModulus_mul (n := n) (by omega)).symm⟩
  apply dvd_of_primary_parts (Nat.pos_of_dvd_of_pos hd Nat.card_pos).ne'
  intro p hp hpH
  have hpow := (hp.pow_dvd_iff_dvd_ordProj Nat.card_pos.ne').mp
    ((Nat.ordProj_dvd (globalModulus n) p).trans hd)
  exact (Int.natCast_dvd_natCast.mpr hpow).trans (h p hp (prime_of_globalModulus hn hp hpH))

-- --- Comparing the two possible residues --- --

----------------------------------------------------------------
/-- Moduli larger than two distinguish the two signs. -/
theorem sign_unique {m a b d : ℤ} (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1)
    (hd : 2 < d) (hma : d ∣ m - a) (hmb : d ∣ m - b) : a = b := by
  have h : d ∣ a - b := by
    rw [show a - b = (m - b) - (m - a) by ring]
    exact Int.dvd_sub hmb hma
  exact sub_eq_zero.mp (Int.eq_zero_of_dvd_of_natAbs_lt_natAbs h (by omega))

----------------------------------------------------------------
/-- The dyadic factor of the alternating group order includes four. -/
theorem four_dvd_alternating_primary (hn : 9 ≤ n) :
    4 ∣ 2 ^ (Nat.card (alternatingGroup (Fin n))).factorization 2 := by
  have h4 : 4 ∣ Nat.card (alternatingGroup (Fin n)) := by
    apply Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 2)
    rw [alternating_card (by omega)]
    exact Nat.dvd_factorial (by decide) (by omega)
  exact (Nat.prime_two.pow_dvd_iff_dvd_ordProj (k := 2) Nat.card_pos.ne').mp h4

----------------------------------------------------------------
/-- At each prime the full primary part is large enough to distinguish signs. -/
theorem sign_from_primary_part (hn : 9 ≤ n) (hp : p.Prime) (hpn : p ≤ n)
    {m a b : ℤ} (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1)
    (hma : ((p ^ (Nat.card (alternatingGroup (Fin n))).factorization p : ℕ) : ℤ) ∣ m - a)
    (hmb : ((p ^ (Nat.card (alternatingGroup (Fin n))).factorization p : ℕ) : ℤ) ∣ m - b) :
    a = b := by
  apply sign_unique ha hb _ hma hmb
  have hpos : 0 < p ^ (Nat.card (alternatingGroup (Fin n))).factorization p :=
    pow_pos hp.pos _
  by_cases h2 : p = 2
  · subst p
    have := Nat.le_of_dvd hpos (four_dvd_alternating_primary hn)
    omega
  · have := Nat.le_of_dvd hpos (dvd_primary_part Nat.card_pos.ne' hp
      (prime_dvd_alternating_card (by omega) hp hpn))
    have := hp.two_le
    omega

end Brocard.Alternating

namespace Brocard.Alternating

open Equiv

-- --- A terminal prime cannot mix with another prime --- --

variable {p n : ℕ}

----------------------------------------------------------------
/-- Each prime dividing the least common multiple is present in some part. -/
private theorem prime_dvd_part (hp : p.Prime) {s : Multiset ℕ} (h : p ∣ s.lcm) :
    ∃ a ∈ s, p ∣ a := by
  induction s using Multiset.induction_on with
  | empty => exact (hp.not_dvd_one (by simpa using h)).elim
  | cons a t ih =>
    rw [Multiset.lcm_cons, lcm_eq_nat_lcm, hp.dvd_lcm] at h
    rcases h with ha | ht
    · exact ⟨a, Multiset.mem_cons_self _ _, ha⟩
    · obtain ⟨b, hb, hd⟩ := ih ht
      exact ⟨b, Multiset.mem_cons_of_mem hb, hd⟩

----------------------------------------------------------------
/-- A terminal prime dividing a permutation order occurs as a cycle length.
At most two letters remain. A transposition there would have the wrong parity. -/
theorem terminal_order (hn : 9 ≤ n) (hp : p.Prime) (hlarge : n - 3 < p)
    (g : alternatingGroup (Fin n)) (hd : p ∣ orderOf g) : orderOf g = p := by
  have hdiv : p ∣ g.val.cycleType.lcm := by
    rw [Perm.lcm_cycleType, Subgroup.orderOf_coe]
    exact hd
  obtain ⟨a, ha, hpa⟩ := prime_dvd_part hp hdiv
  have ha₂ := Perm.two_le_of_mem_cycleType ha
  have has : a ≤ n :=
    (Perm.le_card_support_of_mem_cycleType ha).trans
      ((Finset.card_le_univ g.val.support).trans_eq (Fintype.card_fin n))
  have hap := Nat.eq_of_dvd_of_lt_two_mul (by omega) hpa (by omega)
  subst a
  obtain ⟨t, ht⟩ := Multiset.exists_cons_of_mem ha
  have hsum : g.val.cycleType.sum ≤ n := by
    rw [Perm.sum_cycleType]
    simpa using Finset.card_le_univ g.val.support
  have hmin : ∀ a ∈ t, 2 ≤ a := by
    intro a hat
    apply Perm.two_le_of_mem_cycleType (σ := g.val)
    rw [ht]
    exact Multiset.mem_cons_of_mem hat
  have hcard := Multiset.card_nsmul_le_sum hmin
  rw [smul_eq_mul] at hcard
  have hsign := Perm.mem_alternatingGroup.mp g.property
  rw [Perm.sign_of_cycleType, neg_one_pow_eq_one_iff_even (by decide), ht,
    Multiset.sum_cons, Multiset.card_cons] at hsign
  rw [ht, Multiset.sum_cons] at hsum
  obtain ⟨k, hk⟩ := hsign
  have hodd := hp.eq_two_or_odd
  have hzero : t = 0 := Multiset.card_eq_zero.mp (by omega)
  rw [← Subgroup.orderOf_coe g, ← Perm.lcm_cycleType, ht, hzero]
  simp

-- --- Sufficiency of the common sign --- --

----------------------------------------------------------------
/-- A common signed residue for the modulus forces every compatible small
prime sign to be that same sign. -/
private theorem common_small_sign (hn : 9 ≤ n) {m e : ℤ} {ε : ℕ → ℤ}
    (hs : SignChoice (Nat.card (alternatingGroup (Fin n))) ε)
    (hc : SignCongruences (Nat.card (alternatingGroup (Fin n))) m ε)
    (he : e = 1 ∨ e = -1) (hd : (globalModulus n : ℤ) ∣ m - e)
    (hp : p.Prime) (hpn : p ≤ n - 3) : ε p = e := by
  have hdvd := prime_dvd_alternating_card (n := n) (by omega) hp (by omega)
  apply sign_from_primary_part hn hp (by omega) (hs p hp hdvd) he (hc p hp hdvd)
  exact (Int.natCast_dvd_natCast.mpr (primary_part_dvd_globalModulus (by omega) hp hpn)).trans hd

----------------------------------------------------------------
/-- Every permutation order then has just one sign on its prime divisors. -/
private theorem uniform_order_sign (hn : 9 ≤ n) {m e : ℤ} {ε : ℕ → ℤ}
    (hs : SignChoice (Nat.card (alternatingGroup (Fin n))) ε)
    (hc : SignCongruences (Nat.card (alternatingGroup (Fin n))) m ε)
    (he : e = 1 ∨ e = -1) (hd : (globalModulus n : ℤ) ∣ m - e)
    (g : alternatingGroup (Fin n)) :
    ∃ s : ℤ, (s = 1 ∨ s = -1) ∧ UniformSign ε (orderOf g) s := by
  by_cases h : ∀ p : ℕ, p.Prime → p ∣ orderOf g → p ≤ n - 3
  · exact ⟨e, he, fun p hp hpg => common_small_sign hn hs hc he hd hp (h p hp hpg)⟩
  push_neg at h
  obtain ⟨p, hp, hpg, hlarge⟩ := h
  refine ⟨ε p, hs p hp (hpg.trans (orderOf_dvd_natCard g)), ?_⟩
  intro q hq hqg
  rw [terminal_order hn hp hlarge g hpg] at hqg
  rw [(Nat.prime_dvd_prime_iff_eq hq hp).mp hqg]

----------------------------------------------------------------
/-- A virtual character of degree m and unit modulus away from one. -/
def GlobalLift (G : Type) [Group G] (m : ℤ) : Prop :=
  ∃ V W : FDRep ℂ G, V.character 1 - W.character 1 = (m : ℂ) ∧
    ∀ g : G, g ≠ 1 → ‖V.character g - W.character g‖ = 1

----------------------------------------------------------------
/-- The stronger witness can be taken to be a difference of permutation
characters, with the local signs and real sign values at all mixed orders. -/
def RealPermutationLift (G : Type) [Group G] (m : ℤ) : Prop :=
  ∃ (ε : ℕ → ℤ) (X Y : FiniteAction G), SignChoice (Nat.card G) ε ∧
    LocalSigns m ε (X.rep.character - Y.rep.character) ∧
    ∀ g : G, g ≠ 1 → X.rep.character g - Y.rep.character g = 1 ∨
      X.rep.character g - Y.rep.character g = -1

----------------------------------------------------------------
/-- Real signs in particular have absolute value one. -/
theorem RealPermutationLift.globalLift {G : Type} [Group G] {m : ℤ}
    (h : RealPermutationLift G m) : GlobalLift G m := by
  obtain ⟨ε, X, Y, _, hdeg, hsign⟩ := h
  refine ⟨X.rep, Y.rep, hdeg.1, ?_⟩
  intro g hg
  rcases hsign g hg with h | h <;> simp [h]

----------------------------------------------------------------
/-- Subgroup interpolation imposes signs everywhere when the small primes agree. -/
theorem real_lift_of_global_sign (hn : 9 ≤ n) {m e : ℤ}
    (hr : (n.factorial : ℤ) ∣ m ^ 2 - 1) (he : e = 1 ∨ e = -1)
    (hd : (globalModulus n : ℤ) ∣ m - e) :
    RealPermutationLift (alternatingGroup (Fin n)) m := by
  obtain ⟨ε, hs, hc⟩ := (alternating_sign_congruences_iff (n := n) (by omega)).mpr hr
  obtain ⟨X, Y, hdeg, _, hu⟩ := exists_permutation_marks hs hc
  obtain ⟨hl, hsign⟩ := permutation_trace_of_marks hdeg hu
  refine ⟨ε, X, Y, hs, hl, ?_⟩
  intro g hg
  obtain ⟨s, hs', huni⟩ := uniform_order_sign hn hs hc he hd g
  rw [hsign g hg s huni]
  rcases hs' with rfl | rfl <;> simp

end Brocard.Alternating

namespace Brocard.Alternating

open Equiv Multiplicative

-- --- Equality at the lowest possible abelian energy --- --

----------------------------------------------------------------
/-- A nonzero residue whose quadratic product is at most d − 1 must be an endpoint. -/
private theorem endpoint_of_energy {m : ℤ} {d : ℕ} (hpos : 0 < d) (hm : ¬ (d : ℤ) ∣ m)
    (he : ((m % (d : ℤ) : ℤ) : ℝ) * ((d : ℝ) - ((m % (d : ℤ) : ℤ) : ℝ)) ≤ d - 1) :
    ∃ e : ℤ, (e = 1 ∨ e = -1) ∧ (d : ℤ) ∣ m - e := by
  let r := m % (d : ℤ)
  have hd : (0 : ℤ) < d := by exact_mod_cast hpos
  have hr0 : 0 ≤ r := Int.emod_nonneg _ hd.ne'
  have hrne : r ≠ 0 := mt Int.dvd_iff_emod_eq_zero.mpr hm
  have hrlt : r < d := Int.emod_lt_of_pos _ hd
  have hb : r * ((d : ℤ) - r) ≤ (d : ℤ) - 1 := by exact_mod_cast he
  have hcase : r = 1 ∨ r = (d : ℤ) - 1 := by
    by_contra! h
    have := mul_pos (show 0 < r - 1 by omega) (show 0 < (d : ℤ) - r - 1 by omega)
    nlinarith
  have hdiv : r + d * (m / d) = m := Int.emod_add_mul_ediv m d
  rcases hcase with h | h
  · exact ⟨1, .inl rfl, m / d, by omega⟩
  · exact ⟨-1, .inr rfl, m / d + 1, by rw [mul_add, mul_one]; omega⟩

----------------------------------------------------------------
/-- The restriction to an abelian subgroup has unit modulus away from its origin.
The integral Fourier bound detects the signed endpoint of the degree residue. -/
theorem degree_sign_of_abelian_embedding {A G : Type} [AddCommGroup A] [Fintype A] [Group G]
    {m : ℤ} {d : ℕ} (h : GlobalLift G m) (hm : ¬ (d : ℤ) ∣ m)
    (hd : Fintype.card A = d) (φ : Multiplicative A →* G) (hφ : Function.Injective φ) :
    ∃ e : ℤ, (e = 1 ∨ e = -1) ∧ (d : ℤ) ∣ m - e := by
  classical
  obtain ⟨V, W, hdeg, hunit⟩ := h
  let X := FDRep.of (V.ρ.comp φ)
  let Y := FDRep.of (W.ρ.comp φ)
  have hχ (x : A) : virtualTrace X Y x =
      V.character (φ (ofAdd x)) - W.character (φ (ofAdd x)) := by rfl
  have h₀ : virtualTrace X Y 0 = (m : ℂ) := by rw [hχ, ofAdd_zero, map_one, hdeg]
  have hs : ∑ x ∈ Finset.univ.erase (0 : A), ‖virtualTrace X Y x‖ ^ 2 = (d : ℝ) - 1 := by
    rw [Finset.sum_congr rfl (g := fun _ => (1 : ℝ)) (by
      intro x hx
      have hne : φ (ofAdd x) ≠ 1 := by
        intro he
        have h' : ofAdd x = ofAdd (0 : A) := hφ (by rw [ofAdd_zero, map_one, he])
        exact (Finset.mem_erase.mp hx).1 (ofAdd.injective h')
      rw [hχ, hunit _ hne, one_pow])]
    rw [Finset.sum_const, nsmul_eq_mul, mul_one, Finset.cast_card_erase_of_mem
      (Finset.mem_univ _), Finset.card_univ, hd]
  rw [Finset.sum_erase_eq_sub (Finset.mem_univ _), h₀, Complex.norm_intCast, sq_abs] at hs
  exact endpoint_of_energy (hd ▸ Fintype.card_pos) hm
    ((virtual_trace_energy_lower hd X Y h₀).trans_eq hs)

-- --- The two kinds of abelian test --- --

variable {n p : ℕ} {m : ℤ}

----------------------------------------------------------------
/-- The disjoint 4-cycle, 3-cycle and transposition on nine letters give
a cyclic subgroup of order twelve in every larger alternating group. -/
private theorem order_twelve (hn : 9 ≤ n) : ∃ g : alternatingGroup (Fin n), orderOf g = 12 := by
  classical
  let f : Perm (Fin 9) := swap 0 1 * swap 1 2 * swap 2 3 * swap 4 5 * swap 5 6 * swap 7 8
  have ht : f.cycleType = {4, 3, 2} := by decide +kernel
  let i := Fin.castLEEmb hn
  let e := Equiv.ofInjective i i.injective
  let g := f.extendDomain e
  have hg : g.cycleType = {4, 3, 2} := (Perm.cycleType_extendDomain e).trans ht
  have heven : g ∈ alternatingGroup (Fin n) := by
    rw [Perm.mem_alternatingGroup, Perm.sign_of_cycleType, hg]
    decide
  refine ⟨⟨g, heven⟩, ?_⟩
  rw [← Subgroup.orderOf_coe, ← Perm.lcm_cycleType]
  change g.cycleType.lcm = 12
  rw [hg]
  decide

----------------------------------------------------------------
/-- At a modular root the degree is not divisible by three. -/
private theorem not_three_dvd_degree (hn : 9 ≤ n) (hr : (n.factorial : ℤ) ∣ m ^ 2 - 1) :
    ¬ (3 : ℤ) ∣ m := by
  have hdiv : (3 : ℤ) ∣ m ^ 2 - 1 := by
    have hf : 3 ∣ n.factorial := Nat.dvd_factorial (by decide) (by omega)
    exact (by exact_mod_cast hf : (3 : ℤ) ∣ n.factorial).trans hr
  intro hm
  have hs : (3 : ℤ) ∣ m ^ 2 := by rw [sq]; exact dvd_mul_of_dvd_left hm m
  omega

----------------------------------------------------------------
/-- Order twelve connects the dyadic and ternary signs. -/
private theorem degree_sign_twelve (hn : 9 ≤ n) (hr : (n.factorial : ℤ) ∣ m ^ 2 - 1)
    (h : GlobalLift (alternatingGroup (Fin n)) m) :
    ∃ e : ℤ, (e = 1 ∨ e = -1) ∧ 12 ∣ m - e := by
  obtain ⟨g, hg⟩ := order_twelve hn
  let A := Additive (Subgroup.zpowers g)
  letI : Fintype A := Fintype.ofFinite A
  have hd : Fintype.card A = 12 := by
    rw [← Nat.card_eq_fintype_card]
    change Nat.card (Subgroup.zpowers g) = 12
    rw [Nat.card_zpowers, hg]
  have hm : ¬ ((12 : ℕ) : ℤ) ∣ m := by
    have := not_three_dvd_degree hn hr
    omega
  exact_mod_cast degree_sign_of_abelian_embedding h hm hd (Subgroup.zpowers g).subtype
    (Subgroup.zpowers g).subtype_injective

----------------------------------------------------------------
/-- A disjoint 3-cycle and p-cycle connect the two odd primes. -/
private theorem degree_sign_three_mul (hn : 9 ≤ n) (hr : (n.factorial : ℤ) ∣ m ^ 2 - 1)
    (h : GlobalLift (alternatingGroup (Fin n)) m) (hp : p.Prime) (hp5 : 5 ≤ p)
    (hpn : p ≤ n - 3) : ∃ e : ℤ, (e = 1 ∨ e = -1) ∧ 3 * (p : ℤ) ∣ m - e := by
  letI : NeZero p := ⟨hp.ne_zero⟩
  obtain ⟨φ, hφ⟩ := exists_prime_blocks_embedding (n := n) (r := 1) hp hp5 (by omega)
  have hm : ¬ ((3 * p : ℕ) : ℤ) ∣ m := by
    rw [Nat.cast_mul, Nat.cast_ofNat]
    exact fun hd => not_three_dvd_degree hn hr ((dvd_mul_right _ _).trans hd)
  have hd : Fintype.card ((Fin 1 → ZMod 3) × ZMod p) = 3 * p := by simp [ZMod.card]
  simpa only [Nat.cast_mul, Nat.cast_ofNat] using degree_sign_of_abelian_embedding h hm hd φ hφ

-- --- Propagating the common sign --- --

----------------------------------------------------------------
/-- Each primary factor retained by the modulus receives the order-twelve sign. -/
theorem global_sign_of_lift (hn : 9 ≤ n) (hr : (n.factorial : ℤ) ∣ m ^ 2 - 1)
    (h : GlobalLift (alternatingGroup (Fin n)) m) :
    ∃ e : ℤ, (e = 1 ∨ e = -1) ∧ (globalModulus n : ℤ) ∣ m - e := by
  obtain ⟨e, he, h12⟩ := degree_sign_twelve hn hr h
  obtain ⟨ε, hs, hc⟩ := (alternating_sign_congruences_iff (n := n) (by omega)).mpr hr
  refine ⟨e, he, globalModulus_dvd hn ?_⟩
  intro p hp hpn
  have hd := prime_dvd_alternating_card (n := n) (by omega) hp (by omega)
  have heₚ := hs p hp hd
  have hcₚ := hc p hp hd
  suffices ε p = e by rwa [← this]
  by_cases h2 : p = 2
  · subst p
    have h4 : 4 ∣ m - ε 2 := by
      have hd' := Int.natCast_dvd_natCast.mpr (four_dvd_alternating_primary hn)
      exact_mod_cast hd'.trans hcₚ
    exact sign_unique heₚ he (by decide) h4 (by omega)
  have hprim : (p : ℤ) ∣ m - ε p :=
    (Int.natCast_dvd_natCast.mpr (dvd_primary_part Nat.card_pos.ne' hp hd)).trans hcₚ
  have hp2 := hp.two_le
  apply sign_unique heₚ he (by omega) hprim
  by_cases h3 : p = 3
  · subst p
    omega
  have hp5 : 5 ≤ p := by
    have := hp.eq_two_or_odd
    omega
  obtain ⟨e', he', h3p⟩ := degree_sign_three_mul hn hr h hp hp5 hpn
  have heq : e' = e := sign_unique he' he (by decide : (2 : ℤ) < 3)
    ((dvd_mul_right _ _).trans h3p) (by omega)
  rw [← heq]
  exact (dvd_mul_left _ _).trans h3p

end Brocard.Alternating

namespace Brocard.Alternating

-- --- Classification of global lifts --- --

----------------------------------------------------------------
/-- Among all modular roots, the single signed congruence characterizes global
lifts of modulus one. Whenever one exists, a virtual permutation character
realizes the local signs and takes only real values on the entire group. -/
theorem global_lift_classification {n : ℕ} {m : ℤ} (hn : 9 ≤ n)
    (hr : (n.factorial : ℤ) ∣ m ^ 2 - 1) :
    (GlobalLift (alternatingGroup (Fin n)) m ↔
      (globalModulus n : ℤ) ∣ m - 1 ∨ (globalModulus n : ℤ) ∣ m + 1) ∧
    (GlobalLift (alternatingGroup (Fin n)) m ↔
      RealPermutationLift (alternatingGroup (Fin n)) m) := by
  have he : GlobalLift (alternatingGroup (Fin n)) m →
      RealPermutationLift (alternatingGroup (Fin n)) m := by
    intro h
    obtain ⟨e, hs, hd⟩ := global_sign_of_lift hn hr h
    exact real_lift_of_global_sign hn hr hs hd
  refine ⟨⟨?_, ?_⟩, he, RealPermutationLift.globalLift⟩
  · intro h
    obtain ⟨e, hs, hd⟩ := global_sign_of_lift hn hr h
    rcases hs with rfl | rfl
    · exact .inl hd
    · exact .inr (by rwa [sub_neg_eq_add] at hd)
  · rintro (hd | hd)
    · exact (real_lift_of_global_sign hn hr (.inl rfl) hd).globalLift
    · exact (real_lift_of_global_sign hn hr (.inr rfl) (by rwa [sub_neg_eq_add])).globalLift

end Brocard.Alternating
