import drafts.SupportBinary

/-!
Claim B8.129. A single integral pair for N lifts a root of t²-t=N
for every prime power dividing N^(k+1). Each local root is this one
or its complement, including at the prime two.

Uncompiled draft. The equation for the exact signed neighbor requires
an integral root. The local construction works without one.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

/-- Coordinates independent of any reference split. -/
def neighborPair (N : ℤ) : ℕ → ℤ × ℤ
  | 0 => (0, 1)
  | k + 1 => (N * (neighborPair N k).2, (neighborPair N k).1 - (neighborPair N k).2)

theorem neighbor_scaled (U V : ℤ) (k : ℕ) :
    neighborPair (U * V) k = (V * (liftPair U V k).1, (liftPair U V k).2) := by
  induction k with
  | zero => simp [neighborPair, liftPair]
  | succ k ih =>
    rw [neighborPair, ih, liftPair]
    apply Prod.ext <;> simp only [combine] <;> ring

theorem neighbor_error {N s : ℤ} (he : s ^ 2 - s = N) (k : ℕ) :
    s * (neighborPair N k).2 - (neighborPair N k).1 = s * (-s) ^ k := by
  induction k with
  | zero => simp [neighborPair]
  | succ k ih =>
    rw [neighborPair, pow_succ]
    dsimp only
    linarith only [congrArg (fun t => t * (neighborPair N k).2) he,
      congrArg (fun t => t * (-s)) ih]

private theorem root_pair (N : ℤ) (k : ℕ) :
    let P := neighborPair N k
    N ∣ P.1 ∧ IsCoprime N P.2 ∧ P.1 ^ 2 - P.1 * P.2 - N * P.2 ^ 2 = (-N) ^ (k + 1) := by
  have hs := neighbor_scaled 1 N k
  rw [one_mul] at hs
  rw [hs]
  refine ⟨dvd_mul_right _ _, liftPair_unit 1 N k, ?_⟩
  have h := liftPair_form 1 N k
  simp only [form] at h
  rw [show -N = N * (-1) by ring, mul_pow N (-1 : ℤ) (k + 1), pow_succ N k]
  dsimp only
  linarith only [congrArg (fun t => N * t) h]

private theorem root_or_complement {p r t N : ℤ} (hp : Prime p) {g : ℕ}
    (hpr : p ∣ r) (hr : p ^ g ∣ r ^ 2 - r - N) (ht : p ^ g ∣ t ^ 2 - t - N) :
    p ^ g ∣ t - r ∨ p ^ g ∣ t - (1 - r) := by
  have hf : p ^ g ∣ (t - r) * (t - (1 - r)) := by
    rw [show (t - r) * (t - (1 - r)) = (t ^ 2 - t - N) - (r ^ 2 - r - N) by ring]
    exact dvd_sub ht hr
  by_cases h : p ∣ t - r
  · left
    apply hp.pow_dvd_of_dvd_mul_right g _ hf
    intro hd
    apply hp.not_dvd_one
    rw [show (1 : ℤ) = (t - r) + 2 * r - (t - (1 - r)) by ring]
    exact dvd_sub (dvd_add h (dvd_mul_of_dvd_right hpr 2)) hd
  · exact Or.inr (hp.pow_dvd_of_dvd_mul_left g h hf)

/-- The coprime denominator is invertible, and its quotient gives the zero class. -/
theorem neighbor_local_roots {N p : ℤ} {g k : ℕ} (hp : Prime p) (hg : g ≠ 0)
    (hm : p ^ g ∣ N ^ (k + 1)) :
    let P := neighborPair N k
    ∃ r : ℤ, p ^ g ∣ r * P.2 - P.1 ∧ p ∣ r ∧ ¬ p ∣ 1 - r ∧
      p ^ g ∣ r ^ 2 - r - N ∧ p ^ g ∣ (1 - r) ^ 2 - (1 - r) - N ∧
      ∀ t : ℤ, p ^ g ∣ t ^ 2 - t - N ↔ p ^ g ∣ t - r ∨ p ^ g ∣ t - (1 - r) := by
  intro P
  have hd : p ∣ N := hp.dvd_of_dvd_pow ((dvd_pow (dvd_refl p) hg).trans hm)
  obtain ⟨hx, hy, he⟩ := root_pair N k
  change P.1 ^ 2 - P.1 * P.2 - N * P.2 ^ 2 = (-N) ^ (k + 1) at he
  have hc : IsCoprime (p ^ g) P.2 := (hy.of_isCoprime_of_dvd_left hd).pow_left
  have hc' : IsCoprime (p ^ g) (P.2 ^ 2) := hc.pow_right
  obtain ⟨a, b, hb⟩ := hc
  let r := b * P.1
  have hpr : p ∣ r := dvd_mul_of_dvd_right (hd.trans hx) _
  have hnr : ¬ p ∣ 1 - r := fun h => hp.not_dvd_one ((dvd_sub_left hpr).mp h)
  have hs : p ^ g ∣ r * P.2 - P.1 := by
    refine ⟨-a * P.1, ?_⟩
    unfold r
    linarith only [congrArg (fun t => t * P.1) hb]
  have hr : p ^ g ∣ r ^ 2 - r - N := by
    apply hc'.dvd_of_dvd_mul_left
    have hf : p ^ g ∣ P.1 ^ 2 - P.1 * P.2 - N * P.2 ^ 2 := by
      rw [he, show -N = -1 * N by ring, mul_pow (-1 : ℤ) N (k + 1)]
      exact dvd_mul_of_dvd_right hm _
    rw [show P.2 ^ 2 * (r ^ 2 - r - N) = (P.1 ^ 2 - P.1 * P.2 - N * P.2 ^ 2) +
      (r * P.2 - P.1) * (r * P.2 + P.1 - P.2) by ring]
    exact dvd_add hf (dvd_mul_of_dvd_left hs _)
  have hr' : p ^ g ∣ (1 - r) ^ 2 - (1 - r) - N := by
    rw [show (1 - r) ^ 2 - (1 - r) - N = r ^ 2 - r - N by ring]
    exact hr
  have change_root : ∀ u t : ℤ, p ^ g ∣ u ^ 2 - u - N → p ^ g ∣ t - u →
      p ^ g ∣ t ^ 2 - t - N := by
    intro u t hu ht
    rw [show t ^ 2 - t - N = (u ^ 2 - u - N) + (t - u) * (t + u - 1) by ring]
    exact dvd_add hu (dvd_mul_of_dvd_left ht _)
  refine ⟨r, hs, hpr, hnr, hr, hr', fun t => ⟨root_or_complement hp hpr hr, ?_⟩⟩
  exact fun h => h.elim (change_root r t hr) (change_root (1 - r) t hr')

end Brocard.Draft.Support
