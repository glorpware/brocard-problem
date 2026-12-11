-- --- Imports --- --

import Brocard.V.AlternatingMixedTrace
import Brocard.V.AlternatingObstruction

/-!
Claim V5.11. If n ≥ 9 and n! + 1 = m², every virtual character of degree m
on the alternating group on n letters has absolute value greater than one at
some nonidentity element. This rules out the global character identity in V5.1.
It does not assert that a solution produces such an identity.
-/

namespace Brocard.Alternating

open Equiv Multiplicative

-- --- Even permutations on two disjoint sets of letters --- --

----------------------------------------------------------------
/-- The sign of a translation in a group of odd order is both an odd-order
root of unity and a square root of one. -/
private theorem sign_translation_odd {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A]
    (hA : Odd (Fintype.card A)) (x : A) : Perm.sign (Equiv.addLeft x) = 1 := by
  have hpow : Equiv.addLeft x ^ Fintype.card A = 1 := by
    rw [Equiv.pow_addLeft, card_nsmul_eq_zero, Equiv.addLeft_zero]
  have hs := congrArg Perm.sign hpow
  obtain ⟨k, hk⟩ := odd_iff_exists_bit1.mp hA
  rw [map_pow, map_one, hk, pow_succ, pow_mul, pow_two, Int.units_mul_self, one_pow, one_mul] at hs
  exact hs

----------------------------------------------------------------
/-- On the four-group, translating one coordinate repeats a permutation twice. -/
private theorem sign_translation_four (x : ZMod 2 × ZMod 2) :
    Perm.sign (Equiv.addLeft x) = 1 := by
  have hsplit : Equiv.addLeft x =
      Equiv.prodCongrLeft (fun _ : ZMod 2 => Equiv.addLeft x.1) *
        Equiv.prodCongrRight (fun _ : ZMod 2 => Equiv.addLeft x.2) := by
    ext ⟨a, b⟩ <;> rfl
  rw [hsplit, map_mul, Perm.sign_prodCongrLeft, Perm.sign_prodCongrRight]
  simp [Finset.prod_const, ZMod.card, pow_two, Int.units_mul_self]

----------------------------------------------------------------
/-- Independent shifts of r triples of letters. -/
private def tripleShifts {r : ℕ} (x : Fin r → ZMod 3) : Perm (Fin r × ZMod 3) :=
  Equiv.prodCongrRight (fun i => Equiv.addLeft (x i))

----------------------------------------------------------------
/-- Translate the r triples and a separate block B, leaving k letters fixed. -/
private def disjointTranslations (B : Type) [AddCommGroup B] (r k : ℕ) :
    Multiplicative ((Fin r → ZMod 3) × B) →* Perm ((Fin r × ZMod 3) ⊕ B ⊕ Fin k) where
  toFun g := Perm.sumCongr (tripleShifts g.toAdd.1)
    (Perm.sumCongr (Equiv.addLeft g.toAdd.2) (1 : Perm (Fin k)))
  map_one' := by
    have h : tripleShifts (0 : Fin r → ZMod 3) = 1 := by
      ext ⟨i, a⟩ <;> simp [tripleShifts]
    simp [h]
  map_mul' g h := by
    have hadd (x y : Fin r → ZMod 3) : tripleShifts (x + y) = tripleShifts x * tripleShifts y := by
      ext ⟨i, a⟩ <;> simp [tripleShifts]
    simp [hadd]

----------------------------------------------------------------
/-- The image of zero in each block recovers the shift in that block. -/
private theorem disjointTranslations_injective (B : Type) [AddCommGroup B]
    (r k : ℕ) : Function.Injective (disjointTranslations B r k) := by
  intro g h hgh
  apply Multiplicative.toAdd.injective
  apply Prod.ext
  · funext i
    simpa [disjointTranslations, tripleShifts] using Equiv.congr_fun hgh (Sum.inl (i, 0))
  · simpa [disjointTranslations] using Equiv.congr_fun hgh (Sum.inr (Sum.inl 0))

----------------------------------------------------------------
/-- Relabel the letter blocks as Fin n and restrict the image to the alternating group. -/
private theorem exists_embedding {B : Type} [AddCommGroup B] [Fintype B] [DecidableEq B]
    {n r : ℕ} (hsize : r * 3 + Fintype.card B ≤ n)
    (hb : ∀ b : B, Perm.sign (Equiv.addLeft b) = 1) :
    ∃ φ : Multiplicative ((Fin r → ZMod 3) × B) →* alternatingGroup (Fin n),
      Function.Injective φ := by
  let k := n - (r * 3 + Fintype.card B)
  let e : ((Fin r × ZMod 3) ⊕ B ⊕ Fin k) ≃ Fin n :=
    Fintype.equivFinOfCardEq (by simp [k, ZMod.card]; omega)
  let f := e.permCongrHom.toMonoidHom.comp (disjointTranslations B r k)
  have hthree : Odd (Fintype.card (ZMod 3)) := by rw [ZMod.card]; decide
  have heven (g) : f g ∈ alternatingGroup (Fin n) := by
    rw [Perm.mem_alternatingGroup]
    change Perm.sign (e.permCongr (disjointTranslations B r k g)) = 1
    simp [disjointTranslations, tripleShifts, Perm.sign_prodCongrRight,
      sign_translation_odd hthree, hb]
  refine ⟨f.codRestrict _ heven, ?_⟩
  intro g h hgh
  have hfh : f g = f h := congrArg Subtype.val hgh
  exact disjointTranslations_injective B r k (e.permCongr.injective hfh)

----------------------------------------------------------------
/-- The r independent 3-cycles commute with a disjoint q-cycle. -/
theorem exists_prime_blocks_embedding {q r n : ℕ} (hq : q.Prime) (hq5 : 5 ≤ q)
    (hsize : r * 3 + q ≤ n) :
    ∃ φ : Multiplicative ((Fin r → ZMod 3) × ZMod q) →* alternatingGroup (Fin n),
      Function.Injective φ := by
  letI : NeZero q := ⟨hq.ne_zero⟩
  have hodd : Odd (Fintype.card (ZMod q)) := by
    rw [ZMod.card, Nat.odd_iff]
    exact hq.eq_two_or_odd.resolve_left (by omega)
  exact exists_embedding (by rw [ZMod.card]; exact hsize) (sign_translation_odd hodd)

-- --- Restriction of a virtual character --- --

----------------------------------------------------------------
/-- The integral moment obstruction transfers through an injective homomorphism. -/
private theorem large_trace_of_embedding {G H : Type} [AddCommGroup G] [Fintype G] [Group H]
    {d m : ℕ} (hcard : Fintype.card G = d) (φ : Multiplicative G →* H) (hφ : Function.Injective φ)
    (V W : FDRep ℂ H) (hm : V.character 1 - W.character 1 = (m : ℂ))
    (hgap : ∀ t : Fin d → ℤ, ∑ i, t i = (m : ℤ) →
      (d : ℤ) - 1 < (d : ℤ) * (∑ i, t i ^ 2) - (m : ℤ) ^ 2) :
    ∃ g : H, g ≠ 1 ∧ 1 < ‖V.character g - W.character g‖ := by
  classical
  let U := FDRep.of (V.ρ.comp φ)
  let T := FDRep.of (W.ρ.comp φ)
  have htrace (x : G) : virtualTrace U T x =
      V.character (φ (ofAdd x)) - W.character (φ (ofAdd x)) := by rfl
  have hzero : virtualTrace U T 0 = (m : ℂ) := by rw [htrace, ofAdd_zero, map_one, hm]
  obtain ⟨t, ht, he⟩ := virtual_trace_integral_moments (m := (m : ℤ)) hcard U T (by simpa using hzero)
  have hlarge : (d : ℝ) - 1 < (d : ℝ) * (∑ i, (t i : ℝ) ^ 2) - (m : ℝ) ^ 2 := by
    exact_mod_cast hgap t ht
  by_contra! hbad
  have hsmall : (∑ x ∈ Finset.univ.erase (0 : G), ‖virtualTrace U T x‖ ^ 2) ≤ (d : ℝ) - 1 := by
    calc
      _ ≤ ∑ _x ∈ Finset.univ.erase (0 : G), (1 : ℝ) := by
        apply Finset.sum_le_sum
        intro x hx
        have hne : φ (ofAdd x) ≠ 1 := by
          intro h
          have heq : ofAdd x = ofAdd (0 : G) := hφ (by rw [ofAdd_zero, map_one, h])
          exact (Finset.mem_erase.mp hx).1 (ofAdd.injective heq)
        rw [htrace]
        exact pow_le_one₀ (norm_nonneg _) (hbad _ hne)
      _ = _ := by
        rw [Finset.sum_const, nsmul_eq_mul, mul_one, Finset.cast_card_erase_of_mem
          (Finset.mem_univ _), Finset.card_univ, hcard]
  rw [Finset.sum_erase_eq_sub (Finset.mem_univ _), he, hzero, Complex.norm_natCast] at hsmall
  exact hlarge.not_ge hsmall

-- --- The alternating group obstruction --- --

----------------------------------------------------------------
/-- An order 12 test uses the four-group on four letters alongside a 3-cycle.
An order 3p test uses a p-cycle alongside a 3-cycle. -/
theorem exists_large_alternating_trace {n m : ℕ} (hn : 9 ≤ n) (hs : IsSolution n m)
    (V W : FDRep ℂ (alternatingGroup (Fin n)))
    (hm : V.character 1 - W.character 1 = (m : ℂ)) :
    ∃ g : alternatingGroup (Fin n), g ≠ 1 ∧ 1 < ‖V.character g - W.character g‖ := by
  obtain ⟨d, horder, hstrict, hbound⟩ := exists_parseval_gap hn hs
  have hgap (t : Fin d → ℤ) (ht : ∑ i, t i = (m : ℤ)) := hstrict.trans_le (hbound t ht)
  rcases horder with rfl | ⟨p, hp, hp5, hpn, rfl⟩
  · obtain ⟨φ, hφ⟩ := exists_embedding (r := 1) (B := ZMod 2 × ZMod 2) (n := n)
      (by simp; omega) sign_translation_four
    exact large_trace_of_embedding (by simp [ZMod.card]) φ hφ V W hm hgap
  · letI : NeZero p := ⟨hp.ne_zero⟩
    obtain ⟨φ, hφ⟩ := exists_prime_blocks_embedding (r := 1) (n := n) hp hp5 (by omega)
    exact large_trace_of_embedding (by simp [ZMod.card]) φ hφ V W hm hgap

end Brocard.Alternating
