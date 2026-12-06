import Mathlib
import Brocard.Distances.PrimaryPartBound

/-!
Claim M3.2: let q be prime; if q^a ≤ 2^n implies that some prime r dividing q^a has
v_r(n!) ≤ v_r(q^a), then v_q(n!) ≤ a.
-/

namespace Brocard.CommonBase

/-- An exact local criterion removes the size hypothesis of a proposed
all-prime alternative in the single-prime-shift case. -/
theorem prime_power_alternative {q a n : ℕ} (hq : q.Prime)
    (h : q^a ≤ 2^n → padicValNat q n.factorial ≤ a) :
    padicValNat q n.factorial ≤ a := by
  by_contra! hlt
  exact (not_le.mpr hlt) (h ((Nat.pow_le_pow_right hq.pos hlt.le).trans
    (primary_factor_le_two_pow hq n)))

/-- The witness in a prime-divisor alternative for a prime-power shift is
necessarily its unique supporting prime. The size hypothesis on the alternative
is discharged by the primary-factor bound. -/
theorem prime_power_witness {q a n : ℕ} (hq : q.Prime)
    (h : q^a ≤ 2^n → ∃ r, r.Prime ∧ r ∣ q^a ∧
        padicValNat r n.factorial ≤ padicValNat r (q^a)) :
    padicValNat q n.factorial ≤ a := by
  haveI : Fact q.Prime := ⟨hq⟩
  apply prime_power_alternative hq
  intro hz
  obtain ⟨r,hr,hrdiv,hv⟩ := h hz
  have hrq := ((Nat.dvd_prime hq).1 (hr.dvd_of_dvd_pow hrdiv)).resolve_left hr.ne_one
  subst r
  simpa [padicValNat.pow a hq.ne_zero, padicValNat_self] using hv

end Brocard.CommonBase
