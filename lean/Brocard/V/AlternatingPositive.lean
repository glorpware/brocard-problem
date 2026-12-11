-- --- Imports --- --

import Brocard.V.AlternatingExclusion
import Brocard.Problem.BoundedClassification

/-!
Claim V5.1. For n ≥ 4, a virtual character χ of positive degree on the
alternating group satisfies χ times its conjugate equal to one plus twice
the regular character exactly at n = 4, 5, 7. At these indices honest
representations of degrees 5, 11, 71 come from graphs.
-/

namespace Brocard.Alternating

open LinearMap

noncomputable section

-- --- Permutation characters --- --

variable {G E V : Type} [Group G]

----------------------------------------------------------------
/-- Each basis vector contributes one to the trace precisely when its point is fixed. -/
theorem permutation_trace (X : Type) [Finite X] [MulAction G X] (g : G) :
    trace ℂ (X →₀ ℂ) (Representation.ofMulAction ℂ G X g) =
      (Nat.card {x : X // g • x = x} : ℂ) := by
  classical
  letI := Fintype.ofFinite X
  rw [trace_eq_matrix_trace ℂ Finsupp.basisSingleOne, Matrix.trace, Nat.card_eq_fintype_card,
    Fintype.card_subtype]
  simp only [Matrix.diag_apply, toMatrix_apply, Finsupp.basisSingleOne_repr,
    LinearEquiv.refl_apply]
  change (∑ x : X, Representation.ofMulAction ℂ G X g (Finsupp.single x 1) x) = _
  simp only [Representation.ofMulAction_single, Finsupp.single_apply, Finset.sum_boole]

----------------------------------------------------------------
/-- A permutation representation as a finite-dimensional complex representation. -/
def permutationRep (G X : Type) [Group G] [Finite X] [MulAction G X] : FDRep ℂ G :=
  FDRep.of (Representation.ofMulAction ℂ G X)

----------------------------------------------------------------
/-- Fixed point formula in the language of characters. -/
theorem permutationRep_character (X : Type) [Finite X] [MulAction G X] (g : G) :
    (permutationRep G X).character g = (Nat.card {x : X // g • x = x} : ℂ) :=
  permutation_trace X g

-- --- Oriented graphs --- --

----------------------------------------------------------------
/-- An edge goes from its source to its target. -/
def graphBoundary (s t : E → V) : (E →₀ ℂ) →ₗ[ℂ] (V →₀ ℂ) :=
  Finsupp.linearCombination ℂ (fun e => Finsupp.single (t e) 1 - Finsupp.single (s e) 1)

----------------------------------------------------------------
/-- The two endpoints carry opposite signs. -/
theorem graphBoundary_single (s t : E → V) (e : E) :
    graphBoundary s t (Finsupp.single e 1) = Finsupp.single (t e) 1 - Finsupp.single (s e) 1 := by
  simp [graphBoundary]

----------------------------------------------------------------
/-- The vertex augmentation sends every vertex to one. -/
private def total (V : Type) : (V →₀ ℂ) →ₗ[ℂ] ℂ :=
  Finsupp.linearCombination ℂ (fun _ => 1)

----------------------------------------------------------------
/-- Boundaries have zero total. -/
private theorem total_boundary (s t : E → V) (z : E →₀ ℂ) : total V (graphBoundary s t z) = 0 := by
  have h : total V ∘ₗ graphBoundary s t = 0 := by
    apply Finsupp.lhom_ext
    intro x c
    simp [total, graphBoundary]
  exact DFunLike.congr_fun h z

variable [MulAction G E] [MulAction G V] (s t : E → V)
  (hs : ∀ (g : G) (e : E), s (g • e) = g • s e)
  (ht : ∀ (g : G) (e : E), t (g • e) = g • t e)

include hs ht in
----------------------------------------------------------------
/-- Taking the boundary commutes with the action when both endpoints are equivariant. -/
private theorem boundary_equivariant (g : G) (z : E →₀ ℂ) :
    graphBoundary s t (Representation.ofMulAction ℂ G E g z) =
      Representation.ofMulAction ℂ G V g (graphBoundary s t z) := by
  have h : graphBoundary s t ∘ₗ Representation.ofMulAction ℂ G E g =
      Representation.ofMulAction ℂ G V g ∘ₗ graphBoundary s t := by
    apply Finsupp.lhom_ext
    intro e c
    simp [graphBoundary, hs, ht]
  exact DFunLike.congr_fun h z

include hs ht in
----------------------------------------------------------------
/-- The edge action carries cycles to cycles. -/
private theorem cycle_invariant (g : G) (z : E →₀ ℂ) (hz : z ∈ ker (graphBoundary s t)) :
    Representation.ofMulAction ℂ G E g z ∈ ker (graphBoundary s t) := by
  rw [mem_ker, boundary_equivariant s t hs ht, mem_ker.mp hz, map_zero]

----------------------------------------------------------------
/-- The actual representation on cycles, with complex coefficients. -/
def graphCycles : Representation ℂ G (ker (graphBoundary s t)) where
  toFun g := (Representation.ofMulAction ℂ G E g).restrict (cycle_invariant s t hs ht g)
  map_one' := by
    apply LinearMap.ext
    intro z
    apply Subtype.ext
    change Representation.ofMulAction ℂ G E 1 z.val = z.val
    rw [map_one, Module.End.one_apply]
  map_mul' g h := by
    apply LinearMap.ext
    intro z
    apply Subtype.ext
    change Representation.ofMulAction ℂ G E (g * h) z.val =
      Representation.ofMulAction ℂ G E g (Representation.ofMulAction ℂ G E h z.val)
    rw [map_mul, Module.End.mul_apply]

-- --- Trace on the cycle space --- --

----------------------------------------------------------------
/-- Moving a rectangular factor past the trace compares different chain spaces. -/
private theorem swap_trace {U W : Type} [AddCommGroup U] [Module ℂ U] [FiniteDimensional ℂ U]
    [AddCommGroup W] [Module ℂ W] [FiniteDimensional ℂ W] (f : U →ₗ[ℂ] W) (h : W →ₗ[ℂ] U) :
    trace ℂ U (h ∘ₗ f) = trace ℂ W (f ∘ₗ h) :=
  LinearMap.trace_comp_comm' f h

----------------------------------------------------------------
/-- Trace is additive on differences of endomorphisms. -/
private theorem sub_trace {U : Type} [AddCommGroup U] [Module ℂ U] (f h : U →ₗ[ℂ] U) :
    trace ℂ U (f - h) = trace ℂ U f - trace ℂ U h :=
  map_sub (trace ℂ U) f h

----------------------------------------------------------------
/-- Choose a chain from the base vertex to each vertex and extend by linearity.
The resulting right inverse on chains of total zero need not respect the action. -/
private theorem exists_paths (v : V)
    (connected : ∀ w : V, Finsupp.single w 1 - Finsupp.single v 1 ∈ range (graphBoundary s t)) :
    ∃ p : (V →₀ ℂ) →ₗ[ℂ] (E →₀ ℂ), ∀ z, graphBoundary s t (p z) =
      z - Finsupp.single v (total V z) := by
  choose f hf using fun w => mem_range.mp (connected w)
  let p := Finsupp.linearCombination ℂ f
  have h : graphBoundary s t ∘ₗ p =
      LinearMap.id - (Finsupp.lsingle v) ∘ₗ total V := by
    apply Finsupp.lhom_ext
    intro w c
    simp [p, total, hf, smul_sub, Finsupp.smul_single]
  exact ⟨p, fun z => DFunLike.congr_fun h z⟩

include hs ht in
----------------------------------------------------------------
/-- The incidence kernel has trace one plus the number of fixed edges minus
the number of fixed vertices. A path from one base vertex to every vertex
suffices for the connectivity hypothesis. -/
theorem graphCycles_character [Finite E] [Finite V] (v : V)
    (connected : ∀ w : V, Finsupp.single w 1 - Finsupp.single v 1 ∈ range (graphBoundary s t))
    (g : G) :
    (FDRep.of (V := ↥(ker (graphBoundary s t))) (graphCycles (G := G) s t hs ht)).character g =
      1 + (Nat.card {e : E // g • e = e} : ℂ) - (Nat.card {w : V // g • w = w} : ℂ) := by
  obtain ⟨p, hp⟩ := exists_paths s t v connected
  let d := graphBoundary s t
  let a := Representation.ofMulAction ℂ G E g
  let b := Representation.ofMulAction ℂ G V g
  -- Subtracting the chosen path to the boundary leaves a genuine cycle.
  let f : (E →₀ ℂ) →ₗ[ℂ] ker d := codRestrict (ker d) (a - p ∘ₗ (d ∘ₗ a)) (by
    intro z
    rw [mem_ker, sub_apply, map_sub, comp_apply, comp_apply]
    change d (a z) - graphBoundary s t (p (graphBoundary s t (a z))) = 0
    rw [hp, total_boundary, Finsupp.single_zero, sub_zero, sub_self])
  have hf : f ∘ₗ (ker d).subtype = graphCycles s t hs ht g := by
    apply LinearMap.ext
    intro z
    apply Subtype.ext
    change a z.val - p (d (a z.val)) = a z.val
    have hz : d (a z.val) = 0 := cycle_invariant s t hs ht g z.val z.property
    rw [hz, map_zero, sub_zero]
  have hv : (d ∘ₗ a) ∘ₗ p = b - (b ∘ₗ Finsupp.lsingle v) ∘ₗ total V := by
    apply LinearMap.ext
    intro z
    change graphBoundary s t (Representation.ofMulAction ℂ G E g (p z)) =
      b z - b (Finsupp.single v (total V z))
    rw [boundary_equivariant s t hs ht, hp, map_sub]
  have h1 : total V ∘ₗ (b ∘ₗ Finsupp.lsingle v) = LinearMap.id := by
    apply LinearMap.ext
    intro c
    simp [b, total]
  change trace ℂ (ker d) (graphCycles s t hs ht g) = _
  have hc := swap_trace (U := ↥(ker d)) (W := E →₀ ℂ) (ker d).subtype f
  have hd := swap_trace (U := E →₀ ℂ) (W := V →₀ ℂ) (d ∘ₗ a) p
  have he := swap_trace (U := V →₀ ℂ) (W := ℂ) (total V) (b ∘ₗ Finsupp.lsingle v)
  rw [← hf, hc]
  change trace ℂ (E →₀ ℂ) (a - p ∘ₗ (d ∘ₗ a)) = _
  rw [sub_trace, hd, hv, sub_trace, he, h1, trace_id]
  simp only [a, b, Module.finrank_self, Nat.cast_one, permutation_trace]
  ring

end
end Brocard.Alternating

namespace Brocard.Alternating

open Equiv

-- --- Subset actions --- --

----------------------------------------------------------------
/-- Subsets of a prescribed cardinality, with the induced action. -/
def Block (X : Type) (r : ℕ) := {u : Finset X // u.card = r}

namespace Block

variable {X G : Type} [Group G] [MulAction G X] {r : ℕ}

instance [Fintype X] : Fintype (Block X r) :=
  inferInstanceAs (Fintype {u : Finset X // u.card = r})

instance [DecidableEq X] : DecidableEq (Block X r) :=
  inferInstanceAs (DecidableEq {u : Finset X // u.card = r})

instance : MulAction G (Block X r) where
  smul g u := ⟨u.val.map (MulAction.toPerm g).toEmbedding, (Finset.card_map _).trans u.property⟩
  one_smul u := by
    apply Subtype.ext
    have h : (MulAction.toPerm (1 : G) : Perm X).toEmbedding = Function.Embedding.refl X := by
      ext x
      simp
    change u.val.map _ = u.val
    rw [h, Finset.map_refl]
  mul_smul g h u := by
    apply Subtype.ext
    have e : (MulAction.toPerm (g * h) : Perm X).toEmbedding =
        (MulAction.toPerm h).toEmbedding.trans (MulAction.toPerm g).toEmbedding := by
      ext x
      simp [mul_smul]
    change u.val.map _ = (u.val.map _).map _
    rw [Finset.map_map, e]

----------------------------------------------------------------
/-- A fixed subset is carried to itself by the permutation. -/
theorem smul_eq_iff (g : G) (u : Block X r) :
    g • u = u ↔ u.val.map (MulAction.toPerm g).toEmbedding = u.val :=
  Subtype.ext_iff

end Block

-- --- The disjointness graph --- --

variable {n r : ℕ}

----------------------------------------------------------------
/-- The left and right copies of the r-subsets of n letters. -/
abbrev SubsetVertex (n r : ℕ) := Block (Fin n) r ⊕ Block (Fin n) r

----------------------------------------------------------------
/-- Each ordered disjoint pair gives one oriented edge from left to right. -/
def SubsetEdge (n r : ℕ) :=
  {p : Block (Fin n) r × Block (Fin n) r // Disjoint p.1.val p.2.val}

namespace SubsetEdge

instance : Fintype (SubsetEdge n r) :=
  inferInstanceAs (Fintype {p : Block (Fin n) r × Block (Fin n) r // Disjoint p.1.val p.2.val})

instance : MulAction (Perm (Fin n)) (SubsetEdge n r) where
  smul g e := ⟨g • e.val, (Finset.disjoint_map g.toEmbedding).mpr e.property⟩
  one_smul e := Subtype.ext (one_smul _ e.val)
  mul_smul g h e := Subtype.ext (mul_smul g h e.val)

----------------------------------------------------------------
/-- The left endpoint. -/
def source (e : SubsetEdge n r) : SubsetVertex n r := Sum.inl e.val.1

----------------------------------------------------------------
/-- The right endpoint. -/
def target (e : SubsetEdge n r) : SubsetVertex n r := Sum.inr e.val.2

----------------------------------------------------------------
/-- The left part is invariant. -/
theorem source_smul (g : Perm (Fin n)) (e : SubsetEdge n r) :
    source (g • e) = g • source e := rfl

----------------------------------------------------------------
/-- The right part is invariant. -/
theorem target_smul (g : Perm (Fin n)) (e : SubsetEdge n r) :
    target (g • e) = g • target e := rfl

end SubsetEdge

open SubsetEdge

----------------------------------------------------------------
/-- The incidence kernel for the symmetric group, before restriction to even permutations. -/
noncomputable def subsetCycles (n r : ℕ) : FDRep ℂ (Perm (Fin n)) :=
  FDRep.of (V := ↥(LinearMap.ker (graphBoundary (source (n := n) (r := r)) target)))
    (graphCycles source target source_smul target_smul)

-- --- Connectivity by exchanges --- --

----------------------------------------------------------------
/-- A chain connecting vertices u and v, recorded by its boundary. -/
private def linked (u v : SubsetVertex n r) : Prop :=
  Finsupp.single v 1 - Finsupp.single u 1 ∈ LinearMap.range (graphBoundary source target)

----------------------------------------------------------------
/-- Paths concatenate by adding chains. -/
private theorem linked.trans {u v w : SubsetVertex n r} (h : linked u v) (k : linked v w) :
    linked u w := by
  simpa only [linked, sub_add_sub_cancel] using
    (LinearMap.range (graphBoundary (source (n := n) (r := r)) target)).add_mem k h

----------------------------------------------------------------
/-- A single oriented edge connects its endpoints in either direction. -/
private theorem linked_edge {x y : Block (Fin n) r} (h : Disjoint x.val y.val) :
    linked (Sum.inl x) (Sum.inr y) ∧ linked (Sum.inr y) (Sum.inl x) := by
  let e : SubsetEdge n r := ⟨(x, y), h⟩
  have he : linked (Sum.inl x) (Sum.inr y) :=
    LinearMap.mem_range.mpr ⟨Finsupp.single e 1, graphBoundary_single source target e⟩
  refine ⟨he, ?_⟩
  simpa only [linked, neg_sub] using
    (LinearMap.range (graphBoundary (source (n := n) (r := r)) target)).neg_mem he

----------------------------------------------------------------
/-- Delete one element outside the destination and insert one of its missing elements. -/
private theorem exchange (x y : Block (Fin n) r) (h : ¬ x.val ⊆ y.val) :
    ∃ z : Block (Fin n) r, (x.val ∪ z.val).card ≤ r + 1 ∧
      (z.val \ y.val).card < (x.val \ y.val).card := by
  obtain ⟨a, ha⟩ := Finset.sdiff_nonempty.mpr h
  have hxy := Finset.card_sdiff_comm (x.property.trans y.property.symm)
  obtain ⟨b, hb⟩ := Finset.card_pos.mp (hxy ▸ Finset.card_pos.mpr ⟨a, ha⟩ :
    0 < (y.val \ x.val).card)
  obtain ⟨hxa, hya⟩ := Finset.mem_sdiff.mp ha
  obtain ⟨hyb, hxb⟩ := Finset.mem_sdiff.mp hb
  let z : Block (Fin n) r := ⟨insert b (x.val.erase a), by
    rw [Finset.card_insert_of_notMem (fun hb => hxb (Finset.mem_of_mem_erase hb)),
      Finset.card_erase_of_mem hxa, x.property]
    have hr := Finset.card_pos.mpr ⟨a, hxa⟩
    rw [x.property] at hr
    omega⟩
  refine ⟨z, ?_, ?_⟩
  · have hs : x.val ∪ z.val ⊆ insert b x.val := by
      intro c hc
      change c ∈ x.val ∪ insert b (x.val.erase a) at hc
      simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_erase] at hc ⊢
      tauto
    exact (Finset.card_le_card hs).trans ((Finset.card_insert_le _ _).trans (by rw [x.property]))
  · apply Finset.card_lt_card
    have hs : z.val \ y.val ⊆ x.val \ y.val := by
      intro c hc
      change c ∈ insert b (x.val.erase a) \ y.val at hc
      simp only [Finset.mem_sdiff, Finset.mem_insert, Finset.mem_erase] at hc ⊢
      rcases hc with ⟨rfl | hc, hcy⟩
      · exact (hcy hyb).elim
      · exact ⟨hc.2, hcy⟩
    apply (Finset.ssubset_iff_of_subset hs).mpr
    refine ⟨a, ha, ?_⟩
    change a ∉ insert b (x.val.erase a) \ y.val
    have hab : a ≠ b := by rintro rfl; contradiction
    simp [hab]

----------------------------------------------------------------
/-- Two left vertices differing by one exchange have a common right neighbor. -/
private theorem linked_exchange (hn : 2 * r + 1 ≤ n) (x y : Block (Fin n) r)
    (h : (x.val ∪ y.val).card ≤ r + 1) : linked (Sum.inl x) (Sum.inl y) := by
  obtain ⟨s, hs, hc⟩ := Finset.exists_subset_card_eq
    (show r ≤ (x.val ∪ y.val)ᶜ.card by rw [Finset.card_compl, Fintype.card_fin]; omega)
  let z : Block (Fin n) r := ⟨s, hc⟩
  have hd : Disjoint (x.val ∪ y.val) z.val := Disjoint.mono_right hs disjoint_compl_right
  obtain ⟨hx, hy⟩ := Finset.disjoint_union_left.mp hd
  exact (linked_edge (x := x) (y := z) hx).1.trans (linked_edge (x := y) (y := z) hy).2

----------------------------------------------------------------
/-- Exchanges connect all left vertices. -/
private theorem linked_left (hn : 2 * r + 1 ≤ n) (x y : Block (Fin n) r) :
    linked (Sum.inl x) (Sum.inl y) := by
  by_cases h : x.val ⊆ y.val
  · have he : x = y := Subtype.ext
      (Finset.eq_of_subset_of_card_le h (y.property.trans x.property.symm).le)
    subst y
    simp [linked]
  obtain ⟨z, hz, hlt⟩ := exchange x y h
  exact (linked_exchange hn x z hz).trans (linked_left hn z y)
termination_by (x.val \ y.val).card

----------------------------------------------------------------
/-- Each right vertex has a neighbor on the left. -/
private theorem linked_all (hn : 2 * r + 1 ≤ n) (x : Block (Fin n) r) (v : SubsetVertex n r) :
    linked (Sum.inl x) v := by
  rcases v with y | y
  · exact linked_left hn x y
  obtain ⟨s, hs, hc⟩ := Finset.exists_subset_card_eq
    (show r ≤ y.valᶜ.card by rw [Finset.card_compl, Fintype.card_fin, y.property]; omega)
  let z : Block (Fin n) r := ⟨s, hc⟩
  have hd : Disjoint z.val y.val := Disjoint.mono_left hs disjoint_compl_left
  exact (linked_left hn x z).trans (linked_edge hd).1

-- --- Counting fixed vertices and edges --- --

----------------------------------------------------------------
/-- Fixed r-subsets on one side of the graph. -/
def fixedBlocks (g : Perm (Fin n)) (r : ℕ) : Finset (Block (Fin n) r) :=
  Finset.univ.filter fun x => g • x = x

----------------------------------------------------------------
/-- A fixed edge is precisely a disjoint pair of fixed blocks. -/
def fixedPairs (g : Perm (Fin n)) (r : ℕ) :
    Finset (Block (Fin n) r × Block (Fin n) r) :=
  ((fixedBlocks g r) ×ˢ (fixedBlocks g r)).filter fun p => Disjoint p.1.val p.2.val

----------------------------------------------------------------
/-- Each fixed block gives two vertices, one on either side. -/
private theorem fixed_vertices (g : Perm (Fin n)) (r : ℕ) :
    Nat.card {v : SubsetVertex n r // g • v = v} = 2 * (fixedBlocks g r).card := by
  let e : {v : SubsetVertex n r // g • v = v} ≃ (fixedBlocks g r) ⊕ (fixedBlocks g r) :=
    { toFun := fun
        | ⟨Sum.inl x, hx⟩ => Sum.inl ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ _, Sum.inl.inj hx⟩⟩
        | ⟨Sum.inr x, hx⟩ => Sum.inr ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ _, Sum.inr.inj hx⟩⟩
      invFun := fun
        | Sum.inl ⟨x, hx⟩ => ⟨Sum.inl x, congrArg Sum.inl (Finset.mem_filter.mp hx).2⟩
        | Sum.inr ⟨x, hx⟩ => ⟨Sum.inr x, congrArg Sum.inr (Finset.mem_filter.mp hx).2⟩
      left_inv := by rintro ⟨x | x, hx⟩ <;> rfl
      right_inv := by rintro (⟨x, hx⟩ | ⟨x, hx⟩) <;> rfl }
  rw [Nat.card_congr e, Nat.card_sum, Nat.card_eq_fintype_card, Fintype.card_coe, two_mul]

----------------------------------------------------------------
/-- The order on endpoints remembers the orientation. -/
private theorem fixed_edges (g : Perm (Fin n)) (r : ℕ) :
    Nat.card {e : SubsetEdge n r // g • e = e} = (fixedPairs g r).card := by
  let e : {e : SubsetEdge n r // g • e = e} ≃ (fixedPairs g r) :=
    { toFun := fun ⟨p, hp⟩ => ⟨p.val, by
        have h : g • p.val = p.val := congrArg Subtype.val hp
        refine Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨?_, ?_⟩, p.property⟩
        · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, congrArg Prod.fst h⟩
        · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, congrArg Prod.snd h⟩⟩
      invFun := fun ⟨p, hp⟩ => ⟨⟨p, (Finset.mem_filter.mp hp).2⟩, by
        obtain ⟨hx, hy⟩ := Finset.mem_product.mp (Finset.mem_filter.mp hp).1
        exact Subtype.ext (Prod.ext (Finset.mem_filter.mp hx).2 (Finset.mem_filter.mp hy).2)⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  rw [Nat.card_congr e, Nat.card_eq_fintype_card, Fintype.card_coe]

----------------------------------------------------------------
/-- Fixed-subset trace formula on the actual incidence kernel. -/
theorem subsetCycles_character (hn : 2 * r + 1 ≤ n) (g : Perm (Fin n)) :
    (subsetCycles n r).character g =
      1 + ((fixedPairs g r).card : ℂ) - 2 * ((fixedBlocks g r).card : ℂ) := by
  obtain ⟨s, _, hc⟩ := Finset.exists_subset_card_eq
    (show r ≤ (Finset.univ : Finset (Fin n)).card by simp; omega)
  let x : Block (Fin n) r := ⟨s, hc⟩
  have h := graphCycles_character source target source_smul target_smul (Sum.inl x)
    (linked_all hn x) g
  rw [fixed_vertices, fixed_edges, Nat.cast_mul, Nat.cast_ofNat] at h
  exact h

end Brocard.Alternating

namespace Brocard.Alternating

open Equiv

-- --- Exhaustion of the even cycle types --- --

variable {n r : ℕ}

----------------------------------------------------------------
/-- Fixed letters do not occur in Mathlib's cycle type. -/
private theorem short_even_types (hn : n ≤ 7) {g : Perm (Fin n)} (h : g.sign = 1)
    (hne : g ≠ 1) :
    g.cycleType = {3} ∨ g.cycleType = {2, 2} ∨
    (5 ≤ n ∧ g.cycleType = {5}) ∨ (6 ≤ n ∧ g.cycleType = {2, 4}) ∨
    (6 ≤ n ∧ g.cycleType = {3, 3}) ∨ (7 ≤ n ∧ g.cycleType = {2, 2, 3}) ∨
    (7 ≤ n ∧ g.cycleType = {7}) := by
  have hs : g.cycleType.sum ≤ n := by
    simpa [Perm.sum_cycleType] using Finset.card_le_univ g.support
  have hmin : ∀ a ∈ g.cycleType, 2 ≤ a := fun _ ha => Perm.two_le_of_mem_cycleType ha
  have hmax := Multiset.card_nsmul_le_sum hmin
  rw [smul_eq_mul] at hmax
  have hpos := Perm.card_cycleType_pos.mpr hne
  rw [Perm.sign_of_cycleType, neg_one_pow_eq_one_iff_even (by decide)] at h
  obtain ⟨k, hk⟩ := h
  have hc : g.cycleType.card = 1 ∨ g.cycleType.card = 2 ∨ g.cycleType.card = 3 := by omega
  rcases hc with h1 | h2 | h3
  · obtain ⟨a, ha⟩ := Multiset.card_eq_one.mp h1
    have ha₂ := hmin a (by simp [ha])
    rw [h1, ha, Multiset.sum_singleton] at hk
    rw [ha, Multiset.sum_singleton] at hs
    have hd : a = 3 ∨ a = 5 ∨ a = 7 := by omega
    rcases hd with rfl | rfl | rfl <;> simp [ha] <;> omega
  · obtain ⟨a, b, hab⟩ := Multiset.card_eq_two.mp h2
    have ha := hmin a (by simp [hab])
    have hb := hmin b (by simp [hab])
    rw [h2, hab, Multiset.sum_pair] at hk
    rw [hab, Multiset.sum_pair] at hs
    have hd : (a = 2 ∧ b = 2) ∨ (a = 2 ∧ b = 4) ∨ (a = 4 ∧ b = 2) ∨ (a = 3 ∧ b = 3) := by
      omega
    rcases hd with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact .inr (.inl hab)
    · exact .inr (.inr (.inr (.inl ⟨by omega, hab⟩)))
    · exact .inr (.inr (.inr (.inl ⟨by omega, hab.trans (by decide)⟩)))
    · exact .inr (.inr (.inr (.inr (.inl ⟨by omega, hab⟩))))
  · obtain ⟨a, b, c, habc⟩ := Multiset.card_eq_three.mp h3
    have ha := hmin a (by simp [habc])
    have hb := hmin b (by simp [habc])
    have hc := hmin c (by simp [habc])
    rw [h3] at hk
    simp [habc] at hk hs
    have hd : (a = 2 ∧ b = 2 ∧ c = 3) ∨ (a = 2 ∧ b = 3 ∧ c = 2) ∨
        (a = 3 ∧ b = 2 ∧ c = 2) := by omega
    right; right; right; right; right; left
    refine ⟨by omega, ?_⟩
    rw [habc]
    rcases hd with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ <;> decide

-- --- Kernel-checked representatives --- --

----------------------------------------------------------------
/-- The symmetric-group construction has the same trace on every permutation
of the given type, including types that split in the alternating group. -/
private theorem unit_row {g : Perm (Fin n)} {shape : Multiset ℕ} (hn : 2 * r + 1 ≤ n)
    (hs : g.cycleType = shape) (h : Perm (Fin n)) (v e : ℕ)
    (row : (h.cycleType, (fixedBlocks h r).card, (fixedPairs h r).card) = (shape, v, e))
    (ok : e = 2 * v ∨ e + 2 = 2 * v) :
    (subsetCycles n r).character g = 1 ∨ (subsetCycles n r).character g = -1 := by
  simp only [Prod.mk.injEq] at row
  obtain ⟨ht, hv, he⟩ := row
  obtain ⟨k, hk⟩ := isConj_iff.mp (Perm.isConj_of_cycleType_eq (ht.trans hs.symm))
  rw [← hk, FDRep.char_conj, subsetCycles_character hn, he, hv]
  rcases ok with h₀ | h₁
  · left
    rw [h₀]
    push_cast
    ring
  · right
    have heq : (e : ℂ) + 2 = 2 * v := by exact_mod_cast h₁
    linear_combination heq

----------------------------------------------------------------
/-- A graph with its exact degree and signs away from the identity. -/
def GraphSigns (n r m : ℕ) : Prop :=
  (subsetCycles n r).character 1 = (m : ℂ) ∧
  ∀ g : Perm (Fin n), g.sign = 1 → g ≠ 1 →
    (subsetCycles n r).character g = 1 ∨ (subsetCycles n r).character g = -1

set_option maxHeartbeats 5000000
set_option maxRecDepth 10000

----------------------------------------------------------------
/-- On four letters the two nontrivial types are a triple and two transpositions. -/
theorem graph_four : GraphSigns 4 1 5 := by
  have hn : 2 * 1 + 1 ≤ 4 := by decide
  constructor
  · rw [subsetCycles_character hn,
      show (fixedBlocks (1 : Perm (Fin 4)) 1).card = 4 by decide +kernel,
      show (fixedPairs (1 : Perm (Fin 4)) 1).card = 12 by decide +kernel]
    norm_num
  intro g h hne
  rcases short_even_types (by decide) h hne with t | t | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩
  · exact unit_row hn t (swap 0 1 * swap 1 2) 1 0 (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 2 3) 0 0 (by decide +kernel) (by decide)
  all_goals omega

----------------------------------------------------------------
/-- Five letters add the 5-cycle, with a second fixed block for the double transposition. -/
theorem graph_five : GraphSigns 5 2 11 := by
  have hn : 2 * 2 + 1 ≤ 5 := by decide
  constructor
  · rw [subsetCycles_character hn,
      show (fixedBlocks (1 : Perm (Fin 5)) 2).card = 10 by decide +kernel,
      show (fixedPairs (1 : Perm (Fin 5)) 2).card = 30 by decide +kernel]
    norm_num
  intro g h hne
  rcases short_even_types (by decide) h hne with
    t | t | ⟨_, t⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩
  · exact unit_row hn t (swap 0 1 * swap 1 2) 1 0 (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 2 3) 2 2 (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 1 2 * swap 2 3 * swap 3 4) 0 0
      (by decide +kernel) (by decide)
  all_goals omega

----------------------------------------------------------------
/-- Seven letters have seven nonidentity even types. -/
theorem graph_seven : GraphSigns 7 3 71 := by
  have hn : 2 * 3 + 1 ≤ 7 := by decide
  constructor
  · rw [subsetCycles_character hn,
      show (fixedBlocks (1 : Perm (Fin 7)) 3).card = 35 by decide +kernel,
      show (fixedPairs (1 : Perm (Fin 7)) 3).card = 140 by decide +kernel]
    norm_num
  intro g h hne
  rcases short_even_types (by decide) h hne with
    t | t | ⟨_, t⟩ | ⟨_, t⟩ | ⟨_, t⟩ | ⟨_, t⟩ | ⟨_, t⟩
  · exact unit_row hn t (swap 0 1 * swap 1 2) 5 8 (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 2 3) 7 12 (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 1 2 * swap 2 3 * swap 3 4) 0 0
      (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 2 3 * swap 3 4 * swap 4 5) 1 0
      (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 1 2 * swap 3 4 * swap 4 5) 2 2
      (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 2 3 * swap 4 5 * swap 5 6) 1 0
      (by decide +kernel) (by decide)
  · exact unit_row hn t (swap 0 1 * swap 1 2 * swap 2 3 * swap 3 4 * swap 4 5 * swap 5 6) 0 0
      (by decide +kernel) (by decide)

end Brocard.Alternating

namespace Brocard.Alternating

open scoped ComplexConjugate

variable {G : Type} [Group G] [Finite G] {n r m : ℕ}

-- --- The regular character and the square identity --- --

----------------------------------------------------------------
/-- The regular character evaluates to the group order at the identity. -/
theorem regular_one (G : Type) [Group G] [Finite G] :
    (permutationRep G G).character 1 = (Nat.card G : ℂ) := by
  rw [permutationRep_character]
  simp

----------------------------------------------------------------
/-- No nonidentity element fixes a point by left multiplication. -/
theorem regular_ne_one (g : G) (hg : g ≠ 1) : (permutationRep G G).character g = 0 := by
  rw [permutationRep_character]
  have h : IsEmpty {x : G // g • x = x} :=
    ⟨fun x => hg (mul_right_cancel (x.property.trans (one_mul x.val).symm))⟩
  rw [Nat.card_eq_zero.mpr (.inl h), Nat.cast_zero]

----------------------------------------------------------------
/-- The full regular-character identity, imposed on all group elements. -/
def RegularSquare (χ : G → ℂ) : Prop :=
  ∀ g, χ g * conj (χ g) = 1 + 2 * (permutationRep G G).character g

----------------------------------------------------------------
/-- The factor two in the identity precisely offsets the index of the alternating group. -/
theorem alternating_card (hn : 2 ≤ n) : 2 * Nat.card (alternatingGroup (Fin n)) = n.factorial := by
  letI : Nontrivial (Fin n) := Fin.nontrivial_iff_two_le.mpr hn
  rw [two_mul_nat_card_alternatingGroup, Nat.card_perm, Nat.card_fin]

----------------------------------------------------------------
/-- Evaluation at the identity recovers the factorial equation in both directions. -/
private theorem square_at_one (hn : 2 ≤ n) :
    (m : ℂ) * conj (m : ℂ) = 1 + 2 * (permutationRep (alternatingGroup (Fin n))
      (alternatingGroup (Fin n))).character 1 ↔ IsSolution n m := by
  rw [regular_one, map_natCast, ← sq, add_comm, IsSolution, ← alternating_card hn]
  exact_mod_cast eq_comm

----------------------------------------------------------------
/-- The restriction of the subset graph action to even permutations is still honest. -/
noncomputable def alternatingCycles (n r : ℕ) : FDRep ℂ (alternatingGroup (Fin n)) :=
  FDRep.of ((subsetCycles n r).ρ.comp (alternatingGroup (Fin n)).subtype)

----------------------------------------------------------------
/-- The actual graph cycle character has degree m and satisfies the required identity. -/
def GraphRoot (n r m : ℕ) : Prop :=
  (alternatingCycles n r).character 1 = (m : ℂ) ∧ RegularSquare (alternatingCycles n r).character

----------------------------------------------------------------
/-- Every checked row away from the identity is a real sign. -/
private theorem graph_root (hn : 2 ≤ n) (hm : IsSolution n m) (h : GraphSigns n r m) :
    GraphRoot n r m := by
  refine ⟨h.1, ?_⟩
  intro g
  by_cases hg : g = 1
  · subst g
    change (subsetCycles n r).character 1 * conj ((subsetCycles n r).character 1) = _
    rw [h.1]
    exact (square_at_one hn).mpr hm
  rw [regular_ne_one g hg]
  have hne : g.val ≠ 1 := fun h => hg (Subtype.ext h)
  change (subsetCycles n r).character g.val * conj ((subsetCycles n r).character g.val) = _
  rcases h.2 g.val (Equiv.Perm.mem_alternatingGroup.mp g.property) hne with he | he <;> simp [he]

----------------------------------------------------------------
/-- The three degree calculations are on the cycle spaces themselves. -/
theorem graph_roots : GraphRoot 4 1 5 ∧ GraphRoot 5 2 11 ∧ GraphRoot 7 3 71 :=
  ⟨graph_root (by decide) known_solutions.1 graph_four,
   graph_root (by decide) known_solutions.2.1 graph_five,
   graph_root (by decide) known_solutions.2.2 graph_seven⟩

-- --- Exact global classification --- --

----------------------------------------------------------------
/-- A virtual character is a difference of two finite-dimensional complex characters. -/
def VirtualRoot (n m : ℕ) : Prop :=
  ∃ V W : FDRep ℂ (alternatingGroup (Fin n)),
    V.character 1 - W.character 1 = (m : ℂ) ∧ RegularSquare (V.character - W.character)

----------------------------------------------------------------
/-- An honest character is virtual by subtraction of the empty permutation representation. -/
private theorem GraphRoot.virtualRoot (h : GraphRoot n r m) : VirtualRoot n m := by
  letI : MulAction (alternatingGroup (Fin n)) Empty :=
    { smul := fun _ x => x, one_smul := fun _ => rfl, mul_smul := fun _ _ _ => rfl }
  let W := permutationRep (alternatingGroup (Fin n)) Empty
  have hw : W.character = 0 := by
    funext g
    dsimp only [W]
    rw [permutationRep_character]
    simp
  refine ⟨alternatingCycles n r, W, ?_, ?_⟩
  · rw [hw, Pi.zero_apply, sub_zero, h.1]
  · rw [hw, sub_zero]
    exact h.2

----------------------------------------------------------------
/-- For n ≥ 4 the only virtual roots have (n,m) = (4,5), (5,11), (7,71).
Each is realized by the graph action of the corresponding degree. -/
theorem virtual_root_iff (hn : 4 ≤ n) :
    VirtualRoot n m ↔ (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) := by
  constructor
  · rintro ⟨V, W, hdeg, hχ⟩
    have h1 := hχ 1
    rw [Pi.sub_apply, hdeg] at h1
    have hs : IsSolution n m := (square_at_one (by omega)).mp h1
    by_cases hsmall : n < 9
    · exact (pairs_up_to_1000 (by omega)).mp hs
    obtain ⟨g, hg, hlarge⟩ := exists_large_alternating_trace (by omega) hs V W hdeg
    have hunit := congrArg norm (hχ g)
    rw [Pi.sub_apply, regular_ne_one g hg, mul_zero, add_zero, norm_mul, Complex.norm_conj,
      norm_one] at hunit
    nlinarith
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · exact graph_roots.1.virtualRoot
    · exact graph_roots.2.1.virtualRoot
    · exact graph_roots.2.2.virtualRoot

----------------------------------------------------------------
/-- A virtual character of positive degree satisfying the regular square identity
exists precisely at the three known indices. The indicated graph representations
realize all three possibilities without any negative multiplicities. -/
theorem alternating_square_classification (hn : 4 ≤ n) :
    ((∃ m : ℕ, 0 < m ∧ VirtualRoot n m) ↔ n = 4 ∨ n = 5 ∨ n = 7) ∧
    GraphRoot 4 1 5 ∧ GraphRoot 5 2 11 ∧ GraphRoot 7 3 71 := by
  refine ⟨?_, graph_roots⟩
  simp_rw [virtual_root_iff hn]
  constructor
  · rintro ⟨m, _, hp⟩
    omega
  · rintro (rfl | rfl | rfl)
    · exact ⟨5, by decide, by decide⟩
    · exact ⟨11, by decide, by decide⟩
    · exact ⟨71, by decide, by decide⟩

end Brocard.Alternating
