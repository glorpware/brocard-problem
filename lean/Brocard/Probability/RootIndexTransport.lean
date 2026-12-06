import Mathlib
import Brocard.Problem.Statement

/-!
Claim I1.1: at matched cutoffs, successful roots and successful indices correspond one to
one, so any weighting of one transfers to the other.
-/

namespace Brocard.Sampling

/-- The unique possible natural root at an index. -/
def candidate (n : ℕ) : ℕ := (n.factorial + 1).sqrt

/-- Exact positive index events through a finite cutoff. -/
def indexHits (N : ℕ) : Finset ℕ :=
  (Finset.Icc 1 N).filter fun n => n.factorial + 1 = (candidate n)^2

/-- Exact positive root events through a finite cutoff. -/
noncomputable def rootHits (Y : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 Y).filter fun m => ∃ n, IsSolution n m

theorem candidate_of_hit {n m : ℕ} (h : IsSolution n m) : candidate n = m := by
  change (n.factorial + 1).sqrt = m
  rw [h, Nat.sqrt_eq']

theorem four_le_of_hit {n m : ℕ} (h : IsSolution n m) : 4 ≤ n := by
  by_contra! hn
  have bad : ∀ i : Fin 4, (i.val.factorial + 1) % 4 ≥ 2 := by decide
  have hb := bad ⟨n,hn⟩
  change 2 ≤ (n.factorial+1)%4 at hb
  rw [h, pow_two, Nat.mul_mod] at hb
  have hrem := Nat.mod_lt m (by decide : 0<4)
  interval_cases r : m % 4 <;> omega

theorem mem_indexHits {n N : ℕ} :
    n ∈ indexHits N ↔ (1 ≤ n ∧ n ≤ N) ∧ IsSolution n (candidate n) := by
  simp [indexHits, IsSolution]

theorem root_inj_on_hits (N : ℕ) : Set.InjOn candidate (indexHits N) := by
  intro n hn k hk h
  obtain ⟨_,hn'⟩ := mem_indexHits.mp hn
  obtain ⟨_,hk'⟩ := mem_indexHits.mp hk
  have hn4 := four_le_of_hit hn'
  apply (Nat.factorial_inj (by omega : 1 < n)).mp
  change n.factorial+1=(candidate n)^2 at hn'
  change k.factorial+1=(candidate k)^2 at hk'
  rw [h] at hn'
  omega

/-- A factorial cutoff matched to a root cutoff gives exactly corresponding
events, even though uniform sampling assigns them different probabilities. -/
theorem rootHits_eq_image {N Y : ℕ}
    (lo : N.factorial+1 ≤ Y^2) (hi : Y^2 < (N+1).factorial+1) :
    rootHits Y = (indexHits N).image candidate := by
  classical
  ext m
  simp only [rootHits, Finset.mem_filter, Finset.mem_Icc, Finset.mem_image, mem_indexHits]
  constructor
  · rintro ⟨⟨_,hm⟩,n,h⟩
    have hn4 := four_le_of_hit h
    have hn : n ≤ N := by
      by_contra! hN
      have hF := Nat.factorial_le (show N+1 ≤ n by omega)
      have hsq := Nat.pow_le_pow_left hm 2
      change n.factorial+1=m^2 at h
      omega
    exact ⟨n,⟨⟨by omega,hn⟩, by rwa [candidate_of_hit h]⟩,candidate_of_hit h⟩
  · rintro ⟨n,⟨⟨_,hn⟩,h⟩,rfl⟩
    have hF := Nat.factorial_le hn
    have hp := Nat.factorial_pos n
    change n.factorial+1=(candidate n)^2 at h
    have hm : candidate n ≤ Y := by
      by_contra! gt
      have hsq := Nat.pow_le_pow_left (show Y+1 ≤ candidate n by omega) 2
      nlinarith
    exact ⟨⟨by by_contra! hh; simp [show candidate n = 0 by omega] at h,hm⟩,n,h⟩

theorem equal_counts {N Y : ℕ}
    (lo : N.factorial+1 ≤ Y^2) (hi : Y^2 < (N+1).factorial+1) :
    (rootHits Y).card = (indexHits N).card := by
  rw [rootHits_eq_image lo hi, Finset.card_image_of_injOn (root_inj_on_hits N)]

/-- Arbitrary root weights transfer along the exact correspondence. -/
theorem weight_transport {N Y : ℕ} {G : Type*} [AddCommMonoid G]
    (w : ℕ → G) (lo : N.factorial+1 ≤ Y^2) (hi : Y^2 < (N+1).factorial+1) :
    (∑ m ∈ rootHits Y, w m) = ∑ n ∈ indexHits N, w (candidate n) := by
  rw [rootHits_eq_image lo hi]
  exact Finset.sum_image (root_inj_on_hits N)

end Brocard.Sampling
