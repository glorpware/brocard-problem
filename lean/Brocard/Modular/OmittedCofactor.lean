import Init

/-! Claim B8.29. Integer identities for reconstructing the product of omitted even blocks.
For the doubled factorial application, `b = t²`, `E` is the product of all
even-exponent blocks, `O` the product of all odd-exponent blocks, and
`r = E / b`. The required factorization of factorial blocks is a hypothesis. -/

namespace Brocard.PrimeMatrix

/-- Cancel the selected upper block and express the even-block product in
terms of the omitted cofactor. -/
private theorem omitted_cofactor_identity {E O b r : Nat} (hb : 0 < b)
    (hpart : E = b * r) (hsol : E * O + b = b ^ 2) :
    E = O * r ^ 2 + r := by
  have heq : b * (r * O + 1) = b * b := by
    calc
      b * (r * O + 1) = (b * r) * O + b := by
        rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
      _ = E * O + b := by rw [hpart]
      _ = b * b := by simpa [Nat.pow_succ] using hsol
  have hb' := Nat.eq_of_mul_eq_mul_left hb heq
  calc
    E = b * r := hpart
    _ = (r * O + 1) * r := congrArg (fun m => m * r) hb'.symm
    _ = O * r ^ 2 + r := by
      rw [Nat.add_mul, Nat.one_mul, Nat.pow_two, Nat.mul_comm r O, Nat.mul_assoc]

/-- A divisor of the odd-block product reconstructs the cofactor as soon as
the increasing polynomial evaluated at the divisor exceeds the known total. -/
theorem omitted_cofactor_div_mod {E O D b r : Nat} (hb : 0 < b)
    (hpart : E = b * r) (hsol : E * O + b = b ^ 2)
    (hD : D ∣ O) (hbound : E < O * D ^ 2 + D) :
    E = O * r ^ 2 + r ∧ E % D = r ∧ E / D = (O / D) * r ^ 2 := by
  have hid := omitted_cofactor_identity hb hpart hsol
  refine ⟨hid, ?_⟩
  have hsmall : r < D := by
    apply Nat.lt_of_not_ge
    intro h
    have hle := Nat.add_le_add (Nat.mul_le_mul_left O (Nat.pow_le_pow_left h 2)) h
    exact Nat.not_le_of_gt hbound (hid ▸ hle)
  have hpos : 0 < D := Nat.zero_lt_of_lt hsmall
  obtain ⟨k, hk⟩ := hD
  have hexp : E = r + D * (k * r ^ 2) := by
    rw [hid, hk, Nat.mul_assoc, Nat.add_comm]
  constructor
  · rw [hexp, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hsmall]
  · rw [hexp, Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt hsmall,
      Nat.zero_add, hk, Nat.mul_div_cancel_left _ hpos]

end Brocard.PrimeMatrix
