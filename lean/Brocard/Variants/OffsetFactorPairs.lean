import Mathlib

/-!
Claim H2.1: for H > 0, 4H + t² = m² exactly when H = u·v with v = u + t and m = u + v.
-/

namespace Brocard.DivisorGap

/-- All square offsets of four times a positive integer, without a normalization
condition. The difference of the factors is the square root of the offset. -/
theorem offset_iff_factors {H m t : ℕ} (hH : 0<H) :
    4*H+t^2=m^2 ↔ ∃ u v : ℕ, 0<u ∧ u≤v ∧ u*v=H ∧ v=u+t ∧ m=u+v := by
  constructor
  · intro he
    have hmt : t< m := by
      by_contra! hh
      have := Nat.pow_le_pow_left hh 2
      nlinarith
    have parity : m%2=t%2 := by
      have bit (z : ℕ) : z^2%2=z%2 := by
        rw [pow_two,Nat.mul_mod]
        rcases (by omega : z%2=0 ∨ z%2=1) with h|h <;> rw [h]
      have h : (4*H+t^2)%2=m^2%2 := congrArg (fun x : ℕ => x%2) he
      rw [bit m] at h
      have ht := bit t
      omega
    let u := (m-t)/2
    have hu : m=2*u+t := by dsimp [u]; omega
    refine ⟨u,u+t,by omega,by omega,?_,rfl,by omega⟩
    nlinarith [he,hu,congrArg (fun x : ℕ => x^2) hu]
  · rintro ⟨u,v,_,_,hp,hv,hm⟩
    rw [←hp, hm, hv]
    ring

end Brocard.DivisorGap
