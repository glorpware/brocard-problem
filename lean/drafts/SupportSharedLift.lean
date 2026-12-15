import drafts.SupportGapLift
import drafts.SupportPrecision

/-!
Claim B8.121. The forward lift remains valid when the two reference
factors share primes. The same integer precision bound suffices for
uniqueness of the signed slope.

Uncompiled draft. The converse of the earlier gap test required
extra coprimality. Only the exact quadratic input is used here.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

theorem shared_lift {q z b U : ℤ} (hz : z ≠ 0)
    (he : q * z * b ^ 2 - U * z ^ 2 = b * z) (k : ℕ) :
    (q * z) ^ k ∣ z ^ k * (b - residue U (q * z) k * z) := by
  have hb : b + U * z = q * b ^ 2 := by
    apply mul_right_cancel₀ hz
    linarith only [he]
  rw [mul_pow, mul_comm (q ^ k)]
  apply mul_dvd_mul_left
  induction k with
  | zero => rw [pow_zero]; exact one_dvd _
  | succ k ih =>
    obtain ⟨t, ht⟩ := ih
    let s := residue U (q * z) k
    change b - s * z = q ^ k * t at ht
    refine ⟨t * (b + s * z), ?_⟩
    rw [residue]
    change b - (q * z * s ^ 2 - U) * z = _
    calc
      _ = q * (b - s * z) * (b + s * z) := by linarith only [hb]
      _ = _ := by rw [ht, pow_succ]; ring

/-- Use only the forward implication for the genuine assignment. -/
theorem shared_unique {q z b U R H Z w c : ℤ} {k : ℕ}
    (hz : 0 < z) (hq : 0 < q) (he : q * z * b ^ 2 - U * z ^ 2 = b * z)
    (hh : H * (q * z) ≤ R * Z)
    (h : 2 * R * Z ^ (2 * k + 2) < (q * z) ^ (k + 1))
    (hw : 0 < w) (hzZ : z ≤ Z) (hwZ : w ≤ Z)
    (hb : |b| ≤ H) (hc : |c| ≤ H)
    (ht : (q * z) ^ k ∣ w ^ k * (c - residue U (q * z) k * w)) :
    z * c = w * b :=
  unique_at_depth (mul_pos hq hz) hh h hz hw hzZ hwZ hb hc (shared_lift hz.ne' he k) ht

end Brocard.Draft.Support
