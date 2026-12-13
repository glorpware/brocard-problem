import Brocard.Modular.SignedReflection
import Mathlib.NumberTheory.LucasPrimality

/-!
Claim U1.17. For every odd positive reflected pair with gap at most
52 there is no simultaneous double divisibility. There is no prime bound.

The 309 witnesses and 26 lists of factors transcribe docs/data/u-reflected-radius.json
in increasing order. For each q the certificate consists of the given generator,
the bit length of q, the prime factors of q-1 and their earlier proofs. Each
number and power computation is verified by the Lean kernel.
-/

/-!
Reusable certificate verifier for U1.17. A list of smaller primes
whose product is exactly p-1 and a modular witness imply primality by
Lucas's criterion. Computation uses only kernel reduction on natural
numbers, with a proof of the binary exponentiation used by the verifier.
-/

namespace Brocard.Pratt

def powRem (m a : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 1
  | d + 1, e =>
    let t := powRem m a d (e / 2)
    if e % 2 = 0 then t ^ 2 % m else t ^ 2 * a % m

theorem powRem_spec {m a e d : ℕ} (h : e < 2 ^ d) :
    (powRem m a d e : ZMod m) = (a : ZMod m) ^ e := by
  induction d generalizing e with
  | zero =>
    rw [pow_zero] at h
    rw [show e = 0 by omega, powRem, Nat.cast_one, pow_zero]
  | succ d ih =>
    rw [pow_succ] at h
    have hh := ih (e := e / 2) (by omega)
    rw [powRem]
    split_ifs with hpar
    · rw [ZMod.natCast_mod, Nat.cast_pow, hh, ← pow_mul, show e / 2 * 2 = e by omega]
    · rw [ZMod.natCast_mod, Nat.cast_mul, Nat.cast_pow, hh, ← pow_mul, ← pow_succ,
        show e / 2 * 2 + 1 = e by omega]

/-- A tuple of independently justified prime factors, including multiplicity. -/
def Factors : List ℕ → Prop
  | [] => True
  | q :: qs => q.Prime ∧ Factors qs

theorem Factors.prime {qs : List ℕ} (hf : Factors qs) {q : ℕ} (h : q ∈ qs) : q.Prime := by
  induction qs with
  | nil => simp at h
  | cons a t ih =>
    rw [Factors] at hf
    rcases List.mem_cons.mp h with rfl | h
    · exact hf.1
    exact ih hf.2 h

theorem Factors.mem {qs : List ℕ} (hf : Factors qs) {q : ℕ} (hq : q.Prime)
    (hd : q ∣ qs.prod) : q ∈ qs := by
  obtain ⟨a, ha, he⟩ := hq.prime.dvd_prod_iff.mp hd
  rwa [(Nat.prime_dvd_prime_iff_eq hq (hf.prime ha)).mp he]

def checks (p g d : ℕ) (qs : List ℕ) : Bool :=
  decide (p - 1 = qs.prod) && decide (p < 2 ^ d) &&
  decide (powRem p g d (p - 1) % p = 1 % p) &&
  qs.all (fun q => decide (powRem p g d ((p - 1) / q) % p ≠ 1 % p))

theorem certify (p g d : ℕ) (qs : List ℕ) (hf : Factors qs)
    (hc : checks p g d qs = true) : p.Prime := by
  simp only [checks, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at hc
  obtain ⟨⟨⟨he, hbound⟩, hpow⟩, hdiv⟩ := hc
  have hw : ∀ e ≤ p - 1, ((g : ZMod p) ^ e = 1 ↔ powRem p g d e % p = 1 % p) := by
    intro e hh
    rw [← powRem_spec (by omega : e < 2 ^ d), ← Nat.cast_one (R := ZMod p)]
    exact ZMod.natCast_eq_natCast_iff' _ _ p
  apply lucas_primality p (g : ZMod p) ((hw _ le_rfl).mpr hpow)
  intro q hq hd
  rw [he] at hd
  exact mt (hw _ (Nat.div_le_self _ q)).mp (hdiv q (hf.mem hq hd))

end Brocard.Pratt

namespace Brocard.PrimeJets.Radius
open Brocard.Pratt

set_option maxRecDepth 3500
set_option maxHeartbeats 800000

private theorem q3 : Nat.Prime 3 :=
  certify _ 2 2 [2]
    ⟨Nat.prime_two, trivial⟩ (by decide +kernel)

private theorem q5 : Nat.Prime 5 :=
  certify _ 2 3 [2, 2]
    ⟨Nat.prime_two, Nat.prime_two, trivial⟩ (by decide +kernel)

private theorem q7 : Nat.Prime 7 :=
  certify _ 3 3 [2, 3]
    ⟨Nat.prime_two, q3, trivial⟩ (by decide +kernel)

private theorem q11 : Nat.Prime 11 :=
  certify _ 2 4 [2, 5]
    ⟨Nat.prime_two, q5, trivial⟩ (by decide +kernel)

private theorem q13 : Nat.Prime 13 :=
  certify _ 2 4 [2, 2, 3]
    ⟨Nat.prime_two, Nat.prime_two, q3, trivial⟩ (by decide +kernel)

private theorem q17 : Nat.Prime 17 :=
  certify _ 3 5 [2, 2, 2, 2]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, trivial⟩ (by decide +kernel)

private theorem q19 : Nat.Prime 19 :=
  certify _ 2 5 [2, 3, 3]
    ⟨Nat.prime_two, q3, q3, trivial⟩ (by decide +kernel)

private theorem q23 : Nat.Prime 23 :=
  certify _ 5 5 [2, 11]
    ⟨Nat.prime_two, q11, trivial⟩ (by decide +kernel)

private theorem q29 : Nat.Prime 29 :=
  certify _ 2 5 [2, 2, 7]
    ⟨Nat.prime_two, Nat.prime_two, q7, trivial⟩ (by decide +kernel)

private theorem q31 : Nat.Prime 31 :=
  certify _ 3 5 [2, 3, 5]
    ⟨Nat.prime_two, q3, q5, trivial⟩ (by decide +kernel)

private theorem q37 : Nat.Prime 37 :=
  certify _ 2 6 [2, 2, 3, 3]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, trivial⟩ (by decide +kernel)

private theorem q41 : Nat.Prime 41 :=
  certify _ 6 6 [2, 2, 2, 5]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, trivial⟩ (by decide +kernel)

private theorem q43 : Nat.Prime 43 :=
  certify _ 3 6 [2, 3, 7]
    ⟨Nat.prime_two, q3, q7, trivial⟩ (by decide +kernel)

private theorem q47 : Nat.Prime 47 :=
  certify _ 5 6 [2, 23]
    ⟨Nat.prime_two, q23, trivial⟩ (by decide +kernel)

private theorem q53 : Nat.Prime 53 :=
  certify _ 2 6 [2, 2, 13]
    ⟨Nat.prime_two, Nat.prime_two, q13, trivial⟩ (by decide +kernel)

private theorem q59 : Nat.Prime 59 :=
  certify _ 2 6 [2, 29]
    ⟨Nat.prime_two, q29, trivial⟩ (by decide +kernel)

private theorem q61 : Nat.Prime 61 :=
  certify _ 2 6 [2, 2, 3, 5]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, trivial⟩ (by decide +kernel)

private theorem q71 : Nat.Prime 71 :=
  certify _ 7 7 [2, 5, 7]
    ⟨Nat.prime_two, q5, q7, trivial⟩ (by decide +kernel)

private theorem q73 : Nat.Prime 73 :=
  certify _ 5 7 [2, 2, 2, 3, 3]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, trivial⟩ (by decide +kernel)

private theorem q79 : Nat.Prime 79 :=
  certify _ 3 7 [2, 3, 13]
    ⟨Nat.prime_two, q3, q13, trivial⟩ (by decide +kernel)

private theorem q83 : Nat.Prime 83 :=
  certify _ 2 7 [2, 41]
    ⟨Nat.prime_two, q41, trivial⟩ (by decide +kernel)

private theorem q89 : Nat.Prime 89 :=
  certify _ 3 7 [2, 2, 2, 11]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q11, trivial⟩ (by decide +kernel)

private theorem q97 : Nat.Prime 97 :=
  certify _ 5 7 [2, 2, 2, 2, 2, 3]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, trivial⟩ (by decide +kernel)

private theorem q101 : Nat.Prime 101 :=
  certify _ 2 7 [2, 2, 5, 5]
    ⟨Nat.prime_two, Nat.prime_two, q5, q5, trivial⟩ (by decide +kernel)

private theorem q103 : Nat.Prime 103 :=
  certify _ 5 7 [2, 3, 17]
    ⟨Nat.prime_two, q3, q17, trivial⟩ (by decide +kernel)

private theorem q109 : Nat.Prime 109 :=
  certify _ 6 7 [2, 2, 3, 3, 3]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q3, trivial⟩ (by decide +kernel)

private theorem q113 : Nat.Prime 113 :=
  certify _ 3 7 [2, 2, 2, 2, 7]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, trivial⟩ (by decide +kernel)

private theorem q127 : Nat.Prime 127 :=
  certify _ 3 7 [2, 3, 3, 7]
    ⟨Nat.prime_two, q3, q3, q7, trivial⟩ (by decide +kernel)

private theorem q131 : Nat.Prime 131 :=
  certify _ 2 8 [2, 5, 13]
    ⟨Nat.prime_two, q5, q13, trivial⟩ (by decide +kernel)

private theorem q137 : Nat.Prime 137 :=
  certify _ 3 8 [2, 2, 2, 17]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q17, trivial⟩ (by decide +kernel)

private theorem q139 : Nat.Prime 139 :=
  certify _ 2 8 [2, 3, 23]
    ⟨Nat.prime_two, q3, q23, trivial⟩ (by decide +kernel)

private theorem q149 : Nat.Prime 149 :=
  certify _ 2 8 [2, 2, 37]
    ⟨Nat.prime_two, Nat.prime_two, q37, trivial⟩ (by decide +kernel)

private theorem q151 : Nat.Prime 151 :=
  certify _ 6 8 [2, 3, 5, 5]
    ⟨Nat.prime_two, q3, q5, q5, trivial⟩ (by decide +kernel)

private theorem q157 : Nat.Prime 157 :=
  certify _ 5 8 [2, 2, 3, 13]
    ⟨Nat.prime_two, Nat.prime_two, q3, q13, trivial⟩ (by decide +kernel)

private theorem q167 : Nat.Prime 167 :=
  certify _ 5 8 [2, 83]
    ⟨Nat.prime_two, q83, trivial⟩ (by decide +kernel)

private theorem q173 : Nat.Prime 173 :=
  certify _ 2 8 [2, 2, 43]
    ⟨Nat.prime_two, Nat.prime_two, q43, trivial⟩ (by decide +kernel)

private theorem q179 : Nat.Prime 179 :=
  certify _ 2 8 [2, 89]
    ⟨Nat.prime_two, q89, trivial⟩ (by decide +kernel)

private theorem q181 : Nat.Prime 181 :=
  certify _ 2 8 [2, 2, 3, 3, 5]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q5, trivial⟩ (by decide +kernel)

private theorem q191 : Nat.Prime 191 :=
  certify _ 19 8 [2, 5, 19]
    ⟨Nat.prime_two, q5, q19, trivial⟩ (by decide +kernel)

private theorem q193 : Nat.Prime 193 :=
  certify _ 5 8 [2, 2, 2, 2, 2, 2, 3]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, trivial⟩ (by decide +kernel)

private theorem q197 : Nat.Prime 197 :=
  certify _ 2 8 [2, 2, 7, 7]
    ⟨Nat.prime_two, Nat.prime_two, q7, q7, trivial⟩ (by decide +kernel)

private theorem q199 : Nat.Prime 199 :=
  certify _ 3 8 [2, 3, 3, 11]
    ⟨Nat.prime_two, q3, q3, q11, trivial⟩ (by decide +kernel)

private theorem q211 : Nat.Prime 211 :=
  certify _ 2 8 [2, 3, 5, 7]
    ⟨Nat.prime_two, q3, q5, q7, trivial⟩ (by decide +kernel)

private theorem q223 : Nat.Prime 223 :=
  certify _ 3 8 [2, 3, 37]
    ⟨Nat.prime_two, q3, q37, trivial⟩ (by decide +kernel)

private theorem q229 : Nat.Prime 229 :=
  certify _ 6 8 [2, 2, 3, 19]
    ⟨Nat.prime_two, Nat.prime_two, q3, q19, trivial⟩ (by decide +kernel)

private theorem q233 : Nat.Prime 233 :=
  certify _ 3 8 [2, 2, 2, 29]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q29, trivial⟩ (by decide +kernel)

private theorem q239 : Nat.Prime 239 :=
  certify _ 7 8 [2, 7, 17]
    ⟨Nat.prime_two, q7, q17, trivial⟩ (by decide +kernel)

private theorem q251 : Nat.Prime 251 :=
  certify _ 6 8 [2, 5, 5, 5]
    ⟨Nat.prime_two, q5, q5, q5, trivial⟩ (by decide +kernel)

private theorem q263 : Nat.Prime 263 :=
  certify _ 5 9 [2, 131]
    ⟨Nat.prime_two, q131, trivial⟩ (by decide +kernel)

private theorem q277 : Nat.Prime 277 :=
  certify _ 5 9 [2, 2, 3, 23]
    ⟨Nat.prime_two, Nat.prime_two, q3, q23, trivial⟩ (by decide +kernel)

private theorem q281 : Nat.Prime 281 :=
  certify _ 3 9 [2, 2, 2, 5, 7]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q7, trivial⟩ (by decide +kernel)

private theorem q293 : Nat.Prime 293 :=
  certify _ 2 9 [2, 2, 73]
    ⟨Nat.prime_two, Nat.prime_two, q73, trivial⟩ (by decide +kernel)

private theorem q307 : Nat.Prime 307 :=
  certify _ 5 9 [2, 3, 3, 17]
    ⟨Nat.prime_two, q3, q3, q17, trivial⟩ (by decide +kernel)

private theorem q311 : Nat.Prime 311 :=
  certify _ 17 9 [2, 5, 31]
    ⟨Nat.prime_two, q5, q31, trivial⟩ (by decide +kernel)

private theorem q313 : Nat.Prime 313 :=
  certify _ 10 9 [2, 2, 2, 3, 13]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q13, trivial⟩ (by decide +kernel)

private theorem q331 : Nat.Prime 331 :=
  certify _ 3 9 [2, 3, 5, 11]
    ⟨Nat.prime_two, q3, q5, q11, trivial⟩ (by decide +kernel)

private theorem q349 : Nat.Prime 349 :=
  certify _ 2 9 [2, 2, 3, 29]
    ⟨Nat.prime_two, Nat.prime_two, q3, q29, trivial⟩ (by decide +kernel)

private theorem q359 : Nat.Prime 359 :=
  certify _ 7 9 [2, 179]
    ⟨Nat.prime_two, q179, trivial⟩ (by decide +kernel)

private theorem q379 : Nat.Prime 379 :=
  certify _ 2 9 [2, 3, 3, 3, 7]
    ⟨Nat.prime_two, q3, q3, q3, q7, trivial⟩ (by decide +kernel)

private theorem q409 : Nat.Prime 409 :=
  certify _ 21 9 [2, 2, 2, 3, 17]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q17, trivial⟩ (by decide +kernel)

private theorem q421 : Nat.Prime 421 :=
  certify _ 2 9 [2, 2, 3, 5, 7]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q7, trivial⟩ (by decide +kernel)

private theorem q433 : Nat.Prime 433 :=
  certify _ 5 9 [2, 2, 2, 2, 3, 3, 3]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q3, trivial⟩ (by decide +kernel)

private theorem q443 : Nat.Prime 443 :=
  certify _ 2 9 [2, 13, 17]
    ⟨Nat.prime_two, q13, q17, trivial⟩ (by decide +kernel)

private theorem q457 : Nat.Prime 457 :=
  certify _ 13 9 [2, 2, 2, 3, 19]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q19, trivial⟩ (by decide +kernel)

private theorem q461 : Nat.Prime 461 :=
  certify _ 2 9 [2, 2, 5, 23]
    ⟨Nat.prime_two, Nat.prime_two, q5, q23, trivial⟩ (by decide +kernel)

private theorem q463 : Nat.Prime 463 :=
  certify _ 3 9 [2, 3, 7, 11]
    ⟨Nat.prime_two, q3, q7, q11, trivial⟩ (by decide +kernel)

private theorem q467 : Nat.Prime 467 :=
  certify _ 2 9 [2, 233]
    ⟨Nat.prime_two, q233, trivial⟩ (by decide +kernel)

private theorem q479 : Nat.Prime 479 :=
  certify _ 13 9 [2, 239]
    ⟨Nat.prime_two, q239, trivial⟩ (by decide +kernel)

private theorem q491 : Nat.Prime 491 :=
  certify _ 2 9 [2, 5, 7, 7]
    ⟨Nat.prime_two, q5, q7, q7, trivial⟩ (by decide +kernel)

private theorem q499 : Nat.Prime 499 :=
  certify _ 7 9 [2, 3, 83]
    ⟨Nat.prime_two, q3, q83, trivial⟩ (by decide +kernel)

private theorem q503 : Nat.Prime 503 :=
  certify _ 5 9 [2, 251]
    ⟨Nat.prime_two, q251, trivial⟩ (by decide +kernel)

private theorem q523 : Nat.Prime 523 :=
  certify _ 2 10 [2, 3, 3, 29]
    ⟨Nat.prime_two, q3, q3, q29, trivial⟩ (by decide +kernel)

private theorem q557 : Nat.Prime 557 :=
  certify _ 2 10 [2, 2, 139]
    ⟨Nat.prime_two, Nat.prime_two, q139, trivial⟩ (by decide +kernel)

private theorem q593 : Nat.Prime 593 :=
  certify _ 3 10 [2, 2, 2, 2, 37]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q37, trivial⟩ (by decide +kernel)

private theorem q599 : Nat.Prime 599 :=
  certify _ 7 10 [2, 13, 23]
    ⟨Nat.prime_two, q13, q23, trivial⟩ (by decide +kernel)

private theorem q607 : Nat.Prime 607 :=
  certify _ 3 10 [2, 3, 101]
    ⟨Nat.prime_two, q3, q101, trivial⟩ (by decide +kernel)

private theorem q617 : Nat.Prime 617 :=
  certify _ 3 10 [2, 2, 2, 7, 11]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q11, trivial⟩ (by decide +kernel)

private theorem q619 : Nat.Prime 619 :=
  certify _ 2 10 [2, 3, 103]
    ⟨Nat.prime_two, q3, q103, trivial⟩ (by decide +kernel)

private theorem q631 : Nat.Prime 631 :=
  certify _ 3 10 [2, 3, 3, 5, 7]
    ⟨Nat.prime_two, q3, q3, q5, q7, trivial⟩ (by decide +kernel)

private theorem q673 : Nat.Prime 673 :=
  certify _ 5 10 [2, 2, 2, 2, 2, 3, 7]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q7, trivial⟩ (by decide +kernel)

private theorem q691 : Nat.Prime 691 :=
  certify _ 3 10 [2, 3, 5, 23]
    ⟨Nat.prime_two, q3, q5, q23, trivial⟩ (by decide +kernel)

private theorem q709 : Nat.Prime 709 :=
  certify _ 2 10 [2, 2, 3, 59]
    ⟨Nat.prime_two, Nat.prime_two, q3, q59, trivial⟩ (by decide +kernel)

private theorem q739 : Nat.Prime 739 :=
  certify _ 3 10 [2, 3, 3, 41]
    ⟨Nat.prime_two, q3, q3, q41, trivial⟩ (by decide +kernel)

private theorem q761 : Nat.Prime 761 :=
  certify _ 6 10 [2, 2, 2, 5, 19]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q19, trivial⟩ (by decide +kernel)

private theorem q773 : Nat.Prime 773 :=
  certify _ 2 10 [2, 2, 193]
    ⟨Nat.prime_two, Nat.prime_two, q193, trivial⟩ (by decide +kernel)

private theorem q787 : Nat.Prime 787 :=
  certify _ 2 10 [2, 3, 131]
    ⟨Nat.prime_two, q3, q131, trivial⟩ (by decide +kernel)

private theorem q823 : Nat.Prime 823 :=
  certify _ 3 10 [2, 3, 137]
    ⟨Nat.prime_two, q3, q137, trivial⟩ (by decide +kernel)

private theorem q911 : Nat.Prime 911 :=
  certify _ 17 10 [2, 5, 7, 13]
    ⟨Nat.prime_two, q5, q7, q13, trivial⟩ (by decide +kernel)

private theorem q971 : Nat.Prime 971 :=
  certify _ 6 10 [2, 5, 97]
    ⟨Nat.prime_two, q5, q97, trivial⟩ (by decide +kernel)

private theorem q983 : Nat.Prime 983 :=
  certify _ 5 10 [2, 491]
    ⟨Nat.prime_two, q491, trivial⟩ (by decide +kernel)

private theorem q997 : Nat.Prime 997 :=
  certify _ 7 10 [2, 2, 3, 83]
    ⟨Nat.prime_two, Nat.prime_two, q3, q83, trivial⟩ (by decide +kernel)

private theorem q1021 : Nat.Prime 1021 :=
  certify _ 10 10 [2, 2, 3, 5, 17]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q17, trivial⟩ (by decide +kernel)

private theorem q1031 : Nat.Prime 1031 :=
  certify _ 14 11 [2, 5, 103]
    ⟨Nat.prime_two, q5, q103, trivial⟩ (by decide +kernel)

private theorem q1033 : Nat.Prime 1033 :=
  certify _ 5 11 [2, 2, 2, 3, 43]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q43, trivial⟩ (by decide +kernel)

private theorem q1091 : Nat.Prime 1091 :=
  certify _ 2 11 [2, 5, 109]
    ⟨Nat.prime_two, q5, q109, trivial⟩ (by decide +kernel)

private theorem q1109 : Nat.Prime 1109 :=
  certify _ 2 11 [2, 2, 277]
    ⟨Nat.prime_two, Nat.prime_two, q277, trivial⟩ (by decide +kernel)

private theorem q1187 : Nat.Prime 1187 :=
  certify _ 2 11 [2, 593]
    ⟨Nat.prime_two, q593, trivial⟩ (by decide +kernel)

private theorem q1213 : Nat.Prime 1213 :=
  certify _ 2 11 [2, 2, 3, 101]
    ⟨Nat.prime_two, Nat.prime_two, q3, q101, trivial⟩ (by decide +kernel)

private theorem q1217 : Nat.Prime 1217 :=
  certify _ 3 11 [2, 2, 2, 2, 2, 2, 19]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q19, trivial⟩ (by decide +kernel)

private theorem q1229 : Nat.Prime 1229 :=
  certify _ 2 11 [2, 2, 307]
    ⟨Nat.prime_two, Nat.prime_two, q307, trivial⟩ (by decide +kernel)

private theorem q1297 : Nat.Prime 1297 :=
  certify _ 10 11 [2, 2, 2, 2, 3, 3, 3, 3]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q3, q3, trivial⟩ (by decide +kernel)

private theorem q1301 : Nat.Prime 1301 :=
  certify _ 2 11 [2, 2, 5, 5, 13]
    ⟨Nat.prime_two, Nat.prime_two, q5, q5, q13, trivial⟩ (by decide +kernel)

private theorem q1321 : Nat.Prime 1321 :=
  certify _ 13 11 [2, 2, 2, 3, 5, 11]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5, q11, trivial⟩ (by decide +kernel)

private theorem q1429 : Nat.Prime 1429 :=
  certify _ 6 11 [2, 2, 3, 7, 17]
    ⟨Nat.prime_two, Nat.prime_two, q3, q7, q17, trivial⟩ (by decide +kernel)

private theorem q1433 : Nat.Prime 1433 :=
  certify _ 3 11 [2, 2, 2, 179]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q179, trivial⟩ (by decide +kernel)

private theorem q1451 : Nat.Prime 1451 :=
  certify _ 2 11 [2, 5, 5, 29]
    ⟨Nat.prime_two, q5, q5, q29, trivial⟩ (by decide +kernel)

private theorem q1523 : Nat.Prime 1523 :=
  certify _ 2 11 [2, 761]
    ⟨Nat.prime_two, q761, trivial⟩ (by decide +kernel)

private theorem q1571 : Nat.Prime 1571 :=
  certify _ 2 11 [2, 5, 157]
    ⟨Nat.prime_two, q5, q157, trivial⟩ (by decide +kernel)

private theorem q1583 : Nat.Prime 1583 :=
  certify _ 5 11 [2, 7, 113]
    ⟨Nat.prime_two, q7, q113, trivial⟩ (by decide +kernel)

private theorem q1607 : Nat.Prime 1607 :=
  certify _ 5 11 [2, 11, 73]
    ⟨Nat.prime_two, q11, q73, trivial⟩ (by decide +kernel)

private theorem q1657 : Nat.Prime 1657 :=
  certify _ 11 11 [2, 2, 2, 3, 3, 23]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q23, trivial⟩ (by decide +kernel)

private theorem q1697 : Nat.Prime 1697 :=
  certify _ 3 11 [2, 2, 2, 2, 2, 53]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q53, trivial⟩ (by decide +kernel)

private theorem q1879 : Nat.Prime 1879 :=
  certify _ 6 11 [2, 3, 313]
    ⟨Nat.prime_two, q3, q313, trivial⟩ (by decide +kernel)

private theorem q1913 : Nat.Prime 1913 :=
  certify _ 3 11 [2, 2, 2, 239]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q239, trivial⟩ (by decide +kernel)

private theorem q2063 : Nat.Prime 2063 :=
  certify _ 5 12 [2, 1031]
    ⟨Nat.prime_two, q1031, trivial⟩ (by decide +kernel)

private theorem q2297 : Nat.Prime 2297 :=
  certify _ 5 12 [2, 2, 2, 7, 41]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q41, trivial⟩ (by decide +kernel)

private theorem q2393 : Nat.Prime 2393 :=
  certify _ 3 12 [2, 2, 2, 13, 23]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q13, q23, trivial⟩ (by decide +kernel)

private theorem q2459 : Nat.Prime 2459 :=
  certify _ 2 12 [2, 1229]
    ⟨Nat.prime_two, q1229, trivial⟩ (by decide +kernel)

private theorem q2543 : Nat.Prime 2543 :=
  certify _ 5 12 [2, 31, 41]
    ⟨Nat.prime_two, q31, q41, trivial⟩ (by decide +kernel)

private theorem q2731 : Nat.Prime 2731 :=
  certify _ 3 12 [2, 3, 5, 7, 13]
    ⟨Nat.prime_two, q3, q5, q7, q13, trivial⟩ (by decide +kernel)

private theorem q2767 : Nat.Prime 2767 :=
  certify _ 3 12 [2, 3, 461]
    ⟨Nat.prime_two, q3, q461, trivial⟩ (by decide +kernel)

private theorem q2803 : Nat.Prime 2803 :=
  certify _ 2 12 [2, 3, 467]
    ⟨Nat.prime_two, q3, q467, trivial⟩ (by decide +kernel)

private theorem q2857 : Nat.Prime 2857 :=
  certify _ 11 12 [2, 2, 2, 3, 7, 17]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q7, q17, trivial⟩ (by decide +kernel)

private theorem q2953 : Nat.Prime 2953 :=
  certify _ 13 12 [2, 2, 2, 3, 3, 41]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q41, trivial⟩ (by decide +kernel)

private theorem q3019 : Nat.Prime 3019 :=
  certify _ 2 12 [2, 3, 503]
    ⟨Nat.prime_two, q3, q503, trivial⟩ (by decide +kernel)

private theorem q3347 : Nat.Prime 3347 :=
  certify _ 2 12 [2, 7, 239]
    ⟨Nat.prime_two, q7, q239, trivial⟩ (by decide +kernel)

private theorem q3433 : Nat.Prime 3433 :=
  certify _ 5 12 [2, 2, 2, 3, 11, 13]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q11, q13, trivial⟩ (by decide +kernel)

private theorem q3613 : Nat.Prime 3613 :=
  certify _ 2 12 [2, 2, 3, 7, 43]
    ⟨Nat.prime_two, Nat.prime_two, q3, q7, q43, trivial⟩ (by decide +kernel)

private theorem q3637 : Nat.Prime 3637 :=
  certify _ 2 12 [2, 2, 3, 3, 101]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q101, trivial⟩ (by decide +kernel)

private theorem q3643 : Nat.Prime 3643 :=
  certify _ 2 12 [2, 3, 607]
    ⟨Nat.prime_two, q3, q607, trivial⟩ (by decide +kernel)

private theorem q3821 : Nat.Prime 3821 :=
  certify _ 3 12 [2, 2, 5, 191]
    ⟨Nat.prime_two, Nat.prime_two, q5, q191, trivial⟩ (by decide +kernel)

private theorem q4481 : Nat.Prime 4481 :=
  certify _ 3 13 [2, 2, 2, 2, 2, 2, 2, 5, 7]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q7, trivial⟩ (by decide +kernel)

private theorem q4591 : Nat.Prime 4591 :=
  certify _ 11 13 [2, 3, 3, 3, 5, 17]
    ⟨Nat.prime_two, q3, q3, q3, q5, q17, trivial⟩ (by decide +kernel)

private theorem q4919 : Nat.Prime 4919 :=
  certify _ 13 13 [2, 2459]
    ⟨Nat.prime_two, q2459, trivial⟩ (by decide +kernel)

private theorem q5059 : Nat.Prime 5059 :=
  certify _ 2 13 [2, 3, 3, 281]
    ⟨Nat.prime_two, q3, q3, q281, trivial⟩ (by decide +kernel)

private theorem q5087 : Nat.Prime 5087 :=
  certify _ 5 13 [2, 2543]
    ⟨Nat.prime_two, q2543, trivial⟩ (by decide +kernel)

private theorem q5197 : Nat.Prime 5197 :=
  certify _ 7 13 [2, 2, 3, 433]
    ⟨Nat.prime_two, Nat.prime_two, q3, q433, trivial⟩ (by decide +kernel)

private theorem q5261 : Nat.Prime 5261 :=
  certify _ 2 13 [2, 2, 5, 263]
    ⟨Nat.prime_two, Nat.prime_two, q5, q263, trivial⟩ (by decide +kernel)

private theorem q5717 : Nat.Prime 5717 :=
  certify _ 2 13 [2, 2, 1429]
    ⟨Nat.prime_two, Nat.prime_two, q1429, trivial⟩ (by decide +kernel)

private theorem q7561 : Nat.Prime 7561 :=
  certify _ 13 13 [2, 2, 2, 3, 3, 3, 5, 7]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q3, q5, q7, trivial⟩ (by decide +kernel)

private theorem q8599 : Nat.Prime 8599 :=
  certify _ 3 14 [2, 3, 1433]
    ⟨Nat.prime_two, q3, q1433, trivial⟩ (by decide +kernel)

private theorem q8623 : Nat.Prime 8623 :=
  certify _ 3 14 [2, 3, 3, 479]
    ⟨Nat.prime_two, q3, q3, q479, trivial⟩ (by decide +kernel)

private theorem q8941 : Nat.Prime 8941 :=
  certify _ 6 14 [2, 2, 3, 5, 149]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q149, trivial⟩ (by decide +kernel)

private theorem q9689 : Nat.Prime 9689 :=
  certify _ 3 14 [2, 2, 2, 7, 173]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q173, trivial⟩ (by decide +kernel)

private theorem q9697 : Nat.Prime 9697 :=
  certify _ 10 14 [2, 2, 2, 2, 2, 3, 101]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q101, trivial⟩ (by decide +kernel)

private theorem q9931 : Nat.Prime 9931 :=
  certify _ 10 14 [2, 3, 5, 331]
    ⟨Nat.prime_two, q3, q5, q331, trivial⟩ (by decide +kernel)

private theorem q10331 : Nat.Prime 10331 :=
  certify _ 2 14 [2, 5, 1033]
    ⟨Nat.prime_two, q5, q1033, trivial⟩ (by decide +kernel)

private theorem q10459 : Nat.Prime 10459 :=
  certify _ 2 14 [2, 3, 3, 7, 83]
    ⟨Nat.prime_two, q3, q3, q7, q83, trivial⟩ (by decide +kernel)

private theorem q11177 : Nat.Prime 11177 :=
  certify _ 3 14 [2, 2, 2, 11, 127]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q11, q127, trivial⟩ (by decide +kernel)

private theorem q11213 : Nat.Prime 11213 :=
  certify _ 2 14 [2, 2, 2803]
    ⟨Nat.prime_two, Nat.prime_two, q2803, trivial⟩ (by decide +kernel)

private theorem q12457 : Nat.Prime 12457 :=
  certify _ 10 14 [2, 2, 2, 3, 3, 173]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q173, trivial⟩ (by decide +kernel)

private theorem q13093 : Nat.Prime 13093 :=
  certify _ 6 14 [2, 2, 3, 1091]
    ⟨Nat.prime_two, Nat.prime_two, q3, q1091, trivial⟩ (by decide +kernel)

private theorem q13619 : Nat.Prime 13619 :=
  certify _ 2 14 [2, 11, 619]
    ⟨Nat.prime_two, q11, q619, trivial⟩ (by decide +kernel)

private theorem q14821 : Nat.Prime 14821 :=
  certify _ 2 14 [2, 2, 3, 5, 13, 19]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q13, q19, trivial⟩ (by decide +kernel)

private theorem q17783 : Nat.Prime 17783 :=
  certify _ 5 15 [2, 17, 523]
    ⟨Nat.prime_two, q17, q523, trivial⟩ (by decide +kernel)

private theorem q18461 : Nat.Prime 18461 :=
  certify _ 2 15 [2, 2, 5, 13, 71]
    ⟨Nat.prime_two, Nat.prime_two, q5, q13, q71, trivial⟩ (by decide +kernel)

private theorem q19013 : Nat.Prime 19013 :=
  certify _ 2 15 [2, 2, 7, 7, 97]
    ⟨Nat.prime_two, Nat.prime_two, q7, q7, q97, trivial⟩ (by decide +kernel)

private theorem q21859 : Nat.Prime 21859 :=
  certify _ 2 15 [2, 3, 3643]
    ⟨Nat.prime_two, q3, q3643, trivial⟩ (by decide +kernel)

private theorem q23251 : Nat.Prime 23251 :=
  certify _ 2 15 [2, 3, 5, 5, 5, 31]
    ⟨Nat.prime_two, q3, q5, q5, q5, q31, trivial⟩ (by decide +kernel)

private theorem q23321 : Nat.Prime 23321 :=
  certify _ 3 15 [2, 2, 2, 5, 11, 53]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q11, q53, trivial⟩ (by decide +kernel)

private theorem q27239 : Nat.Prime 27239 :=
  certify _ 7 15 [2, 13619]
    ⟨Nat.prime_two, q13619, trivial⟩ (by decide +kernel)

private theorem q27961 : Nat.Prime 27961 :=
  certify _ 13 15 [2, 2, 2, 3, 5, 233]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5, q233, trivial⟩ (by decide +kernel)

private theorem q32141 : Nat.Prime 32141 :=
  certify _ 2 15 [2, 2, 5, 1607]
    ⟨Nat.prime_two, Nat.prime_two, q5, q1607, trivial⟩ (by decide +kernel)

private theorem q32159 : Nat.Prime 32159 :=
  certify _ 7 15 [2, 7, 2297]
    ⟨Nat.prime_two, q7, q2297, trivial⟩ (by decide +kernel)

private theorem q33589 : Nat.Prime 33589 :=
  certify _ 2 16 [2, 2, 3, 3, 3, 311]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q3, q311, trivial⟩ (by decide +kernel)

private theorem q35393 : Nat.Prime 35393 :=
  certify _ 3 16 [2, 2, 2, 2, 2, 2, 7, 79]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q79, trivial⟩ (by decide +kernel)

private theorem q35993 : Nat.Prime 35993 :=
  certify _ 3 16 [2, 2, 2, 11, 409]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q11, q409, trivial⟩ (by decide +kernel)

private theorem q36563 : Nat.Prime 36563 :=
  certify _ 2 16 [2, 101, 181]
    ⟨Nat.prime_two, q101, q181, trivial⟩ (by decide +kernel)

private theorem q36923 : Nat.Prime 36923 :=
  certify _ 2 16 [2, 18461]
    ⟨Nat.prime_two, q18461, trivial⟩ (by decide +kernel)

private theorem q37967 : Nat.Prime 37967 :=
  certify _ 5 16 [2, 41, 463]
    ⟨Nat.prime_two, q41, q463, trivial⟩ (by decide +kernel)

private theorem q42841 : Nat.Prime 42841 :=
  certify _ 23 16 [2, 2, 2, 3, 3, 5, 7, 17]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q5, q7, q17, trivial⟩ (by decide +kernel)

private theorem q46643 : Nat.Prime 46643 :=
  certify _ 2 16 [2, 23321]
    ⟨Nat.prime_two, q23321, trivial⟩ (by decide +kernel)

private theorem q53639 : Nat.Prime 53639 :=
  certify _ 11 16 [2, 13, 2063]
    ⟨Nat.prime_two, q13, q2063, trivial⟩ (by decide +kernel)

private theorem q60083 : Nat.Prime 60083 :=
  certify _ 2 16 [2, 11, 2731]
    ⟨Nat.prime_two, q11, q2731, trivial⟩ (by decide +kernel)

private theorem q76001 : Nat.Prime 76001 :=
  certify _ 3 17 [2, 2, 2, 2, 2, 5, 5, 5, 19]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q5, q5, q19, trivial⟩ (by decide +kernel)

private theorem q77513 : Nat.Prime 77513 :=
  certify _ 3 17 [2, 2, 2, 9689]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q9689, trivial⟩ (by decide +kernel)

private theorem q83621 : Nat.Prime 83621 :=
  certify _ 2 17 [2, 2, 5, 37, 113]
    ⟨Nat.prime_two, Nat.prime_two, q5, q37, q113, trivial⟩ (by decide +kernel)

private theorem q85991 : Nat.Prime 85991 :=
  certify _ 11 17 [2, 5, 8599]
    ⟨Nat.prime_two, q5, q8599, trivial⟩ (by decide +kernel)

private theorem q91381 : Nat.Prime 91381 :=
  certify _ 17 17 [2, 2, 3, 5, 1523]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q1523, trivial⟩ (by decide +kernel)

private theorem q92177 : Nat.Prime 92177 :=
  certify _ 6 17 [2, 2, 2, 2, 7, 823]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q823, trivial⟩ (by decide +kernel)

private theorem q93287 : Nat.Prime 93287 :=
  certify _ 5 17 [2, 46643]
    ⟨Nat.prime_two, q46643, trivial⟩ (by decide +kernel)

private theorem q93523 : Nat.Prime 93523 :=
  certify _ 2 17 [2, 3, 11, 13, 109]
    ⟨Nat.prime_two, q3, q11, q13, q109, trivial⟩ (by decide +kernel)

private theorem q93719 : Nat.Prime 93719 :=
  certify _ 13 17 [2, 47, 997]
    ⟨Nat.prime_two, q47, q997, trivial⟩ (by decide +kernel)

private theorem q106699 : Nat.Prime 106699 :=
  certify _ 3 17 [2, 3, 17783]
    ⟨Nat.prime_two, q3, q17783, trivial⟩ (by decide +kernel)

private theorem q110573 : Nat.Prime 110573 :=
  certify _ 3 17 [2, 2, 7, 11, 359]
    ⟨Nat.prime_two, Nat.prime_two, q7, q11, q359, trivial⟩ (by decide +kernel)

private theorem q112741 : Nat.Prime 112741 :=
  certify _ 2 17 [2, 2, 3, 5, 1879]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q1879, trivial⟩ (by decide +kernel)

private theorem q120167 : Nat.Prime 120167 :=
  certify _ 5 17 [2, 60083]
    ⟨Nat.prime_two, q60083, trivial⟩ (by decide +kernel)

private theorem q122273 : Nat.Prime 122273 :=
  certify _ 3 17 [2, 2, 2, 2, 2, 3821]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3821, trivial⟩ (by decide +kernel)

private theorem q137209 : Nat.Prime 137209 :=
  certify _ 11 18 [2, 2, 2, 3, 5717]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5717, trivial⟩ (by decide +kernel)

private theorem q157667 : Nat.Prime 157667 :=
  certify _ 2 18 [2, 31, 2543]
    ⟨Nat.prime_two, q31, q2543, trivial⟩ (by decide +kernel)

private theorem q159697 : Nat.Prime 159697 :=
  certify _ 5 18 [2, 2, 2, 2, 3, 3, 1109]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q1109, trivial⟩ (by decide +kernel)

private theorem q176369 : Nat.Prime 176369 :=
  certify _ 3 18 [2, 2, 2, 2, 73, 151]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q73, q151, trivial⟩ (by decide +kernel)

private theorem q207371 : Nat.Prime 207371 :=
  certify _ 2 18 [2, 5, 89, 233]
    ⟨Nat.prime_two, q5, q89, q233, trivial⟩ (by decide +kernel)

private theorem q215959 : Nat.Prime 215959 :=
  certify _ 6 18 [2, 3, 35993]
    ⟨Nat.prime_two, q3, q35993, trivial⟩ (by decide +kernel)

private theorem q218591 : Nat.Prime 218591 :=
  certify _ 7 18 [2, 5, 21859]
    ⟨Nat.prime_two, q5, q21859, trivial⟩ (by decide +kernel)

private theorem q220537 : Nat.Prime 220537 :=
  certify _ 5 18 [2, 2, 2, 3, 3, 3, 1021]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q3, q1021, trivial⟩ (by decide +kernel)

private theorem q320833 : Nat.Prime 320833 :=
  certify _ 5 19 [2, 2, 2, 2, 2, 2, 3, 3, 557]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q557, trivial⟩ (by decide +kernel)

private theorem q326869 : Nat.Prime 326869 :=
  certify _ 6 19 [2, 2, 3, 27239]
    ⟨Nat.prime_two, Nat.prime_two, q3, q27239, trivial⟩ (by decide +kernel)

private theorem q335743 : Nat.Prime 335743 :=
  certify _ 3 19 [2, 3, 11, 5087]
    ⟨Nat.prime_two, q3, q11, q5087, trivial⟩ (by decide +kernel)

private theorem q420499 : Nat.Prime 420499 :=
  certify _ 2 19 [2, 3, 3, 3, 13, 599]
    ⟨Nat.prime_two, q3, q3, q3, q13, q599, trivial⟩ (by decide +kernel)

private theorem q465679 : Nat.Prime 465679 :=
  certify _ 3 19 [2, 3, 3, 41, 631]
    ⟨Nat.prime_two, q3, q3, q41, q631, trivial⟩ (by decide +kernel)

private theorem q530197 : Nat.Prime 530197 :=
  certify _ 5 20 [2, 2, 3, 17, 23, 113]
    ⟨Nat.prime_two, Nat.prime_two, q3, q17, q23, q113, trivial⟩ (by decide +kernel)

private theorem q548837 : Nat.Prime 548837 :=
  certify _ 2 20 [2, 2, 137209]
    ⟨Nat.prime_two, Nat.prime_two, q137209, trivial⟩ (by decide +kernel)

private theorem q561529 : Nat.Prime 561529 :=
  certify _ 7 20 [2, 2, 2, 3, 3, 11, 709]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q11, q709, trivial⟩ (by decide +kernel)

private theorem q586769 : Nat.Prime 586769 :=
  certify _ 3 20 [2, 2, 2, 2, 7, 13, 13, 31]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q13, q13, q31, trivial⟩ (by decide +kernel)

private theorem q641681 : Nat.Prime 641681 :=
  certify _ 3 20 [2, 2, 2, 2, 5, 13, 617]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q13, q617, trivial⟩ (by decide +kernel)

private theorem q771289 : Nat.Prime 771289 :=
  certify _ 11 20 [2, 2, 2, 3, 7, 4591]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q7, q4591, trivial⟩ (by decide +kernel)

private theorem q790967 : Nat.Prime 790967 :=
  certify _ 5 20 [2, 11, 157, 229]
    ⟨Nat.prime_two, q11, q157, q229, trivial⟩ (by decide +kernel)

private theorem q1075441 : Nat.Prime 1075441 :=
  certify _ 7 21 [2, 2, 2, 2, 3, 5, 4481]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5, q4481, trivial⟩ (by decide +kernel)

private theorem q1548541 : Nat.Prime 1548541 :=
  certify _ 10 21 [2, 2, 3, 3, 5, 7, 1229]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q5, q7, q1229, trivial⟩ (by decide +kernel)

private theorem q1721651 : Nat.Prime 1721651 :=
  certify _ 2 21 [2, 5, 5, 7, 4919]
    ⟨Nat.prime_two, q5, q5, q7, q4919, trivial⟩ (by decide +kernel)

private theorem q1746629 : Nat.Prime 1746629 :=
  certify _ 2 21 [2, 2, 13, 33589]
    ⟨Nat.prime_two, Nat.prime_two, q13, q33589, trivial⟩ (by decide +kernel)

private theorem q1823953 : Nat.Prime 1823953 :=
  certify _ 7 21 [2, 2, 2, 2, 3, 13, 37, 79]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q13, q37, q79, trivial⟩ (by decide +kernel)

private theorem q1944799 : Nat.Prime 1944799 :=
  certify _ 12 21 [2, 3, 29, 11177]
    ⟨Nat.prime_two, q3, q29, q11177, trivial⟩ (by decide +kernel)

private theorem q2026769 : Nat.Prime 2026769 :=
  certify _ 3 21 [2, 2, 2, 2, 19, 59, 113]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q19, q59, q113, trivial⟩ (by decide +kernel)

private theorem q2235767 : Nat.Prime 2235767 :=
  certify _ 5 22 [2, 13, 85991]
    ⟨Nat.prime_two, q13, q85991, trivial⟩ (by decide +kernel)

private theorem q2489533 : Nat.Prime 2489533 :=
  certify _ 5 22 [2, 2, 3, 19, 61, 179]
    ⟨Nat.prime_two, Nat.prime_two, q3, q19, q61, q179, trivial⟩ (by decide +kernel)

private theorem q2809559 : Nat.Prime 2809559 :=
  certify _ 7 22 [2, 37, 37967]
    ⟨Nat.prime_two, q37, q37967, trivial⟩ (by decide +kernel)

private theorem q2938697 : Nat.Prime 2938697 :=
  certify _ 3 22 [2, 2, 2, 101, 3637]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q101, q3637, trivial⟩ (by decide +kernel)

private theorem q3544907 : Nat.Prime 3544907 :=
  certify _ 2 22 [2, 19, 93287]
    ⟨Nat.prime_two, q19, q93287, trivial⟩ (by decide +kernel)

private theorem q3770009 : Nat.Prime 3770009 :=
  certify _ 3 22 [2, 2, 2, 11, 42841]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q11, q42841, trivial⟩ (by decide +kernel)

private theorem q4317239 : Nat.Prime 4317239 :=
  certify _ 11 23 [2, 23, 127, 739]
    ⟨Nat.prime_two, q23, q127, q739, trivial⟩ (by decide +kernel)

private theorem q5198377 : Nat.Prime 5198377 :=
  certify _ 5 23 [2, 2, 2, 3, 167, 1297]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q167, q1297, trivial⟩ (by decide +kernel)

private theorem q5759981 : Nat.Prime 5759981 :=
  certify _ 2 23 [2, 2, 5, 29, 9931]
    ⟨Nat.prime_two, Nat.prime_two, q5, q29, q9931, trivial⟩ (by decide +kernel)

private theorem q9656281 : Nat.Prime 9656281 :=
  certify _ 7 24 [2, 2, 2, 3, 3, 3, 5, 8941]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q3, q5, q8941, trivial⟩ (by decide +kernel)

private theorem q10688687 : Nat.Prime 10688687 :=
  certify _ 5 24 [2, 151, 35393]
    ⟨Nat.prime_two, q151, q35393, trivial⟩ (by decide +kernel)

private theorem q13699039 : Nat.Prime 13699039 :=
  certify _ 3 24 [2, 3, 19, 120167]
    ⟨Nat.prime_two, q3, q19, q120167, trivial⟩ (by decide +kernel)

private theorem q14426033 : Nat.Prime 14426033 :=
  certify _ 5 24 [2, 2, 2, 2, 79, 101, 113]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q79, q101, q113, trivial⟩ (by decide +kernel)

private theorem q18264767 : Nat.Prime 18264767 :=
  certify _ 5 25 [2, 13, 17, 31, 31, 43]
    ⟨Nat.prime_two, q13, q17, q31, q31, q43, trivial⟩ (by decide +kernel)

private theorem q19175053 : Nat.Prime 19175053 :=
  certify _ 2 25 [2, 2, 3, 13, 101, 1217]
    ⟨Nat.prime_two, Nat.prime_two, q3, q13, q101, q1217, trivial⟩ (by decide +kernel)

private theorem q27641629 : Nat.Prime 27641629 :=
  certify _ 6 25 [2, 2, 3, 3, 3, 7, 36563]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q3, q7, q36563, trivial⟩ (by decide +kernel)

private theorem q28466437 : Nat.Prime 28466437 :=
  certify _ 7 25 [2, 2, 3, 691, 3433]
    ⟨Nat.prime_two, Nat.prime_two, q3, q691, q3433, trivial⟩ (by decide +kernel)

private theorem q33673313 : Nat.Prime 33673313 :=
  certify _ 3 26 [2, 2, 2, 2, 2, 71, 14821]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q71, q14821, trivial⟩ (by decide +kernel)

private theorem q34537913 : Nat.Prime 34537913 :=
  certify _ 3 26 [2, 2, 2, 4317239]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q4317239, trivial⟩ (by decide +kernel)

private theorem q45289259 : Nat.Prime 45289259 :=
  certify _ 2 26 [2, 7, 17, 37, 37, 139]
    ⟨Nat.prime_two, q7, q17, q37, q37, q139, trivial⟩ (by decide +kernel)

private theorem q46675177 : Nat.Prime 46675177 :=
  certify _ 7 26 [2, 2, 2, 3, 1944799]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q1944799, trivial⟩ (by decide +kernel)

private theorem q49506071 : Nat.Prime 49506071 :=
  certify _ 17 26 [2, 5, 31, 159697]
    ⟨Nat.prime_two, q5, q31, q159697, trivial⟩ (by decide +kernel)

private theorem q64892609 : Nat.Prime 64892609 :=
  certify _ 3 26 [2, 2, 2, 2, 2, 2, 11, 92177]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q11, q92177, trivial⟩ (by decide +kernel)

private theorem q67346627 : Nat.Prime 67346627 :=
  certify _ 2 27 [2, 33673313]
    ⟨Nat.prime_two, q33673313, trivial⟩ (by decide +kernel)

private theorem q148701797 : Nat.Prime 148701797 :=
  certify _ 2 28 [2, 2, 47, 790967]
    ⟨Nat.prime_two, Nat.prime_two, q47, q790967, trivial⟩ (by decide +kernel)

private theorem q194108809 : Nat.Prime 194108809 :=
  certify _ 14 28 [2, 2, 2, 3, 37, 218591]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q37, q218591, trivial⟩ (by decide +kernel)

private theorem q215343253 : Nat.Prime 215343253 :=
  certify _ 2 28 [2, 2, 3, 3, 3, 379, 5261]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q3, q379, q5261, trivial⟩ (by decide +kernel)

private theorem q277206353 : Nat.Prime 277206353 :=
  certify _ 3 29 [2, 2, 2, 2, 17, 19, 53639]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q17, q19, q53639, trivial⟩ (by decide +kernel)

private theorem q300686273 : Nat.Prime 300686273 :=
  certify _ 3 29 [2, 2, 2, 2, 2, 2, 37, 43, 2953]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q37, q43, q2953, trivial⟩ (by decide +kernel)

private theorem q307225517 : Nat.Prime 307225517 :=
  certify _ 2 29 [2, 2, 13, 19, 103, 3019]
    ⟨Nat.prime_two, Nat.prime_two, q13, q19, q103, q3019, trivial⟩ (by decide +kernel)

private theorem q383320501 : Nat.Prime 383320501 :=
  certify _ 10 29 [2, 2, 3, 5, 5, 5, 421, 607]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q5, q5, q421, q607, trivial⟩ (by decide +kernel)

private theorem q579447623 : Nat.Prime 579447623 :=
  certify _ 5 30 [2, 13, 53, 420499]
    ⟨Nat.prime_two, q13, q53, q420499, trivial⟩ (by decide +kernel)

private theorem q588790193 : Nat.Prime 588790193 :=
  certify _ 5 30 [2, 2, 2, 2, 31, 157, 7561]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q31, q157, q7561, trivial⟩ (by decide +kernel)

private theorem q769103849 : Nat.Prime 769103849 :=
  certify _ 3 30 [2, 2, 2, 43, 2235767]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q43, q2235767, trivial⟩ (by decide +kernel)

private theorem q771173419 : Nat.Prime 771173419 :=
  certify _ 10 30 [2, 3, 83, 1548541]
    ⟨Nat.prime_two, q3, q83, q1548541, trivial⟩ (by decide +kernel)

private theorem q927002977 : Nat.Prime 927002977 :=
  certify _ 7 30 [2, 2, 2, 2, 2, 3, 9656281]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q9656281, trivial⟩ (by decide +kernel)

private theorem q1082876429 : Nat.Prime 1082876429 :=
  certify _ 2 31 [2, 2, 47, 5759981]
    ⟨Nat.prime_two, Nat.prime_two, q47, q5759981, trivial⟩ (by decide +kernel)

private theorem q2231840041 : Nat.Prime 2231840041 :=
  certify _ 11 32 [2, 2, 2, 3, 5, 31, 379, 1583]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5, q31, q379, q1583, trivial⟩ (by decide +kernel)

private theorem q2319523313 : Nat.Prime 2319523313 :=
  certify _ 3 32 [2, 2, 2, 2, 83, 1746629]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q83, q1746629, trivial⟩ (by decide +kernel)

private theorem q2513201351 : Nat.Prime 2513201351 :=
  certify _ 11 32 [2, 5, 5, 11, 349, 13093]
    ⟨Nat.prime_two, q5, q5, q11, q349, q13093, trivial⟩ (by decide +kernel)

private theorem q2682362533 : Nat.Prime 2682362533 :=
  certify _ 5 32 [2, 2, 3, 43, 5198377]
    ⟨Nat.prime_two, Nat.prime_two, q3, q43, q5198377, trivial⟩ (by decide +kernel)

private theorem q3253047337 : Nat.Prime 3253047337 :=
  certify _ 5 32 [2, 2, 2, 3, 3, 7, 11, 586769]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q7, q11, q586769, trivial⟩ (by decide +kernel)

private theorem q4040323687 : Nat.Prime 4040323687 :=
  certify _ 5 32 [2, 3, 3, 3, 7, 10688687]
    ⟨Nat.prime_two, q3, q3, q3, q7, q10688687, trivial⟩ (by decide +kernel)

private theorem q4639046627 : Nat.Prime 4639046627 :=
  certify _ 2 33 [2, 2319523313]
    ⟨Nat.prime_two, q2319523313, trivial⟩ (by decide +kernel)

private theorem q6552450857 : Nat.Prime 6552450857 :=
  certify _ 3 33 [2, 2, 2, 7, 47, 2489533]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q47, q2489533, trivial⟩ (by decide +kernel)

private theorem q9020588191 : Nat.Prime 9020588191 :=
  certify _ 6 34 [2, 3, 5, 300686273]
    ⟨Nat.prime_two, q3, q5, q300686273, trivial⟩ (by decide +kernel)

private theorem q10000298471 : Nat.Prime 10000298471 :=
  certify _ 7 34 [2, 5, 73, 13699039]
    ⟨Nat.prime_two, q5, q73, q13699039, trivial⟩ (by decide +kernel)

private theorem q12994517149 : Nat.Prime 12994517149 :=
  certify _ 2 34 [2, 2, 3, 1082876429]
    ⟨Nat.prime_two, Nat.prime_two, q3, q1082876429, trivial⟩ (by decide +kernel)

private theorem q14574999287 : Nat.Prime 14574999287 :=
  certify _ 5 34 [2, 211, 34537913]
    ⟨Nat.prime_two, q211, q34537913, trivial⟩ (by decide +kernel)

private theorem q35189786041 : Nat.Prime 35189786041 :=
  certify _ 17 36 [2, 2, 2, 3, 5, 457, 641681]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5, q457, q641681, trivial⟩ (by decide +kernel)

private theorem q42879982897 : Nat.Prime 42879982897 :=
  certify _ 5 36 [2, 2, 2, 2, 3, 3, 911, 326869]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q911, q326869, trivial⟩ (by decide +kernel)

private theorem q53581166251 : Nat.Prime 53581166251 :=
  certify _ 2 36 [2, 3, 5, 5, 5, 5, 1657, 8623]
    ⟨Nat.prime_two, q3, q5, q5, q5, q5, q1657, q8623, trivial⟩ (by decide +kernel)

private theorem q175827539533 : Nat.Prime 175827539533 :=
  certify _ 2 38 [2, 2, 3, 19, 771173419]
    ⟨Nat.prime_two, Nat.prime_two, q3, q19, q771173419, trivial⟩ (by decide +kernel)

private theorem q289476391933 : Nat.Prime 289476391933 :=
  certify _ 5 39 [2, 2, 3, 3, 7, 7, 13, 23, 548837]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q7, q7, q13, q23, q548837, trivial⟩ (by decide +kernel)

private theorem q310855368661 : Nat.Prime 310855368661 :=
  certify _ 2 39 [2, 2, 3, 5, 41, 43, 2938697]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q41, q43, q2938697, trivial⟩ (by decide +kernel)

private theorem q316234139129 : Nat.Prime 316234139129 :=
  certify _ 3 39 [2, 2, 2, 17, 11213, 207371]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q17, q11213, q207371, trivial⟩ (by decide +kernel)

private theorem q316234147321 : Nat.Prime 316234147321 :=
  certify _ 101 39 [2, 2, 2, 3, 3, 5, 7, 13, 103, 93719]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q5, q7, q13, q103, q93719, trivial⟩ (by decide +kernel)

private theorem q387628339897 : Nat.Prime 387628339897 :=
  certify _ 5 39 [2, 2, 2, 3, 3, 7, 769103849]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q7, q769103849, trivial⟩ (by decide +kernel)

private theorem q681942562583 : Nat.Prime 681942562583 :=
  certify _ 5 40 [2, 23, 27961, 530197]
    ⟨Nat.prime_two, q23, q27961, q530197, trivial⟩ (by decide +kernel)

private theorem q756716191043 : Nat.Prime 756716191043 :=
  certify _ 5 40 [2, 7, 251, 215343253]
    ⟨Nat.prime_two, q7, q251, q215343253, trivial⟩ (by decide +kernel)

private theorem q1106607761177 : Nat.Prime 1106607761177 :=
  certify _ 3 41 [2, 2, 2, 499, 277206353]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q499, q277206353, trivial⟩ (by decide +kernel)

private theorem q1543698305923 : Nat.Prime 1543698305923 :=
  certify _ 5 41 [2, 3, 5197, 49506071]
    ⟨Nat.prime_two, q3, q5197, q49506071, trivial⟩ (by decide +kernel)

private theorem q2147123573669 : Nat.Prime 2147123573669 :=
  certify _ 2 41 [2, 2, 443, 1571, 771289]
    ⟨Nat.prime_two, Nat.prime_two, q443, q1571, q771289, trivial⟩ (by decide +kernel)

private theorem q2894763919331 : Nat.Prime 2894763919331 :=
  certify _ 6 42 [2, 5, 289476391933]
    ⟨Nat.prime_two, q5, q289476391933, trivial⟩ (by decide +kernel)

private theorem q3613074059869 : Nat.Prime 3613074059869 :=
  certify _ 2 42 [2, 2, 3, 7, 13, 23, 1301, 110573]
    ⟨Nat.prime_two, Nat.prime_two, q3, q7, q13, q23, q1301, q110573, trivial⟩ (by decide +kernel)

private theorem q3730264423933 : Nat.Prime 3730264423933 :=
  certify _ 5 42 [2, 2, 3, 310855368661]
    ⟨Nat.prime_two, Nat.prime_two, q3, q310855368661, trivial⟩ (by decide +kernel)

private theorem q7697344831357 : Nat.Prime 7697344831357 :=
  certify _ 19 43 [2, 2, 3, 1451, 19013, 23251]
    ⟨Nat.prime_two, Nat.prime_two, q3, q1451, q19013, q23251, trivial⟩ (by decide +kernel)

private theorem q12135008099293 : Nat.Prime 12135008099293 :=
  certify _ 5 44 [2, 2, 3, 13, 29, 2682362533]
    ⟨Nat.prime_two, Nat.prime_two, q3, q13, q29, q2682362533, trivial⟩ (by decide +kernel)

private theorem q12330449396803 : Nat.Prime 12330449396803 :=
  certify _ 3 44 [2, 3, 3, 47, 14574999287]
    ⟨Nat.prime_two, q3, q3, q47, q14574999287, trivial⟩ (by decide +kernel)

private theorem q17240980454209 : Nat.Prime 17240980454209 :=
  certify _ 11 44 [2, 2, 2, 2, 2, 2, 3, 3, 7, 223, 19175053]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q7, q223, q19175053, trivial⟩ (by decide +kernel)

private theorem q23227299995573 : Nat.Prime 23227299995573 :=
  certify _ 2 45 [2, 2, 167, 157667, 220537]
    ⟨Nat.prime_two, Nat.prime_two, q167, q157667, q220537, trivial⟩ (by decide +kernel)

private theorem q43616043249059 : Nat.Prime 43616043249059 :=
  certify _ 2 46 [2, 7, 215959, 14426033]
    ⟨Nat.prime_two, q7, q215959, q14426033, trivial⟩ (by decide +kernel)

private theorem q79174764415457 : Nat.Prime 79174764415457 :=
  certify _ 3 47 [2, 2, 2, 2, 2, 47, 59, 5059, 176369]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q47, q59, q5059, q176369, trivial⟩ (by decide +kernel)

private theorem q633398115323657 : Nat.Prime 633398115323657 :=
  certify _ 3 50 [2, 2, 2, 79174764415457]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q79174764415457, trivial⟩ (by decide +kernel)

private theorem q663790271546891 : Nat.Prime 663790271546891 :=
  certify _ 2 50 [2, 5, 43, 1543698305923]
    ⟨Nat.prime_two, q5, q43, q1543698305923, trivial⟩ (by decide +kernel)

private theorem q1830927804437101 : Nat.Prime 1830927804437101 :=
  certify _ 2 51 [2, 2, 3, 5, 5, 1721651, 3544907]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q5, q1721651, q3544907, trivial⟩ (by decide +kernel)

private theorem q4365303990351149 : Nat.Prime 4365303990351149 :=
  certify _ 2 52 [2, 2, 13, 29, 2894763919331]
    ⟨Nat.prime_two, Nat.prime_two, q13, q29, q2894763919331, trivial⟩ (by decide +kernel)

private theorem q6656400797889377 : Nat.Prime 6656400797889377 :=
  certify _ 3 53 [2, 2, 2, 2, 2, 139, 173, 191, 45289259]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q139, q173, q191, q45289259, trivial⟩ (by decide +kernel)

private theorem q14493835197237553 : Nat.Prime 14493835197237553 :=
  certify _ 7 54 [2, 2, 2, 2, 3, 13, 23227299995573]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q13, q23227299995573, trivial⟩ (by decide +kernel)

private theorem q976599054962881333 : Nat.Prime 976599054962881333 :=
  certify _ 2 60 [2, 2, 3, 251, 293, 1106607761177]
    ⟨Nat.prime_two, Nat.prime_two, q3, q251, q293, q1106607761177, trivial⟩ (by decide +kernel)

private theorem q1113784399380402181 : Nat.Prime 1113784399380402181 :=
  certify _ 2 60 [2, 2, 3, 3, 5, 2857, 32159, 67346627]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q5, q2857, q32159, q67346627, trivial⟩ (by decide +kernel)

private theorem q3566859269581340093 : Nat.Prime 3566859269581340093 :=
  certify _ 2 62 [2, 2, 523, 9697, 175827539533]
    ⟨Nat.prime_two, Nat.prime_two, q523, q9697, q175827539533, trivial⟩ (by decide +kernel)

private theorem q12700412722372931317 : Nat.Prime 12700412722372931317 :=
  certify _ 2 64 [2, 2, 3, 3, 53, 6656400797889377]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q53, q6656400797889377, trivial⟩ (by decide +kernel)

private theorem q1192818876185624073149 : Nat.Prime 1192818876185624073149 :=
  certify _ 3 71 [2, 2, 7, 93523, 112741, 4040323687]
    ⟨Nat.prime_two, Nat.prime_two, q7, q93523, q112741, q4040323687, trivial⟩ (by decide +kernel)

private theorem q4611500737534725654427 : Nat.Prime 4611500737534725654427 :=
  certify _ 2 72 [2, 3, 787, 976599054962881333]
    ⟨Nat.prime_two, q3, q787, q976599054962881333, trivial⟩ (by decide +kernel)

private theorem q17403889767924868352581 : Nat.Prime 17403889767924868352581 :=
  certify _ 2 74 [2, 2, 3, 5, 383320501, 756716191043]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q383320501, q756716191043, trivial⟩ (by decide +kernel)

private theorem q3552026975318723319741263 : Nat.Prime 3552026975318723319741263 :=
  certify _ 5 82 [2, 773, 42879982897, 53581166251]
    ⟨Nat.prime_two, q773, q42879982897, q53581166251, trivial⟩ (by decide +kernel)

private theorem q135582717973813521542325581 : Nat.Prime 135582717973813521542325581 :=
  certify _ 2 87 [2, 2, 5, 31, 32141, 1823953, 3730264423933]
    ⟨Nat.prime_two, Nat.prime_two, q5, q31, q32141, q1823953, q3730264423933, trivial⟩ (by decide +kernel)

private theorem q222111093398391641355736927 : Nat.Prime 222111093398391641355736927 :=
  certify _ 3 88 [2, 3, 2147123573669, 17240980454209]
    ⟨Nat.prime_two, q3, q2147123573669, q17240980454209, trivial⟩ (by decide +kernel)

private theorem q6219110615154965957960633957 : Nat.Prime 6219110615154965957960633957 :=
  certify _ 2 93 [2, 2, 7, 222111093398391641355736927]
    ⟨Nat.prime_two, Nat.prime_two, q7, q222111093398391641355736927, trivial⟩ (by decide +kernel)

private theorem q8315709579344761799849366923 : Nat.Prime 8315709579344761799849366923 :=
  certify _ 2 93 [2, 3, 3, 2809559, 3770009, 43616043249059]
    ⟨Nat.prime_two, q3, q3, q2809559, q3770009, q43616043249059, trivial⟩ (by decide +kernel)

private theorem q33262838317379047199397467693 : Nat.Prime 33262838317379047199397467693 :=
  certify _ 2 95 [2, 2, 8315709579344761799849366923]
    ⟨Nat.prime_two, Nat.prime_two, q8315709579344761799849366923, trivial⟩ (by decide +kernel)

private theorem q1192568192774434123539924417841 : Nat.Prime 1192568192774434123539924417841 :=
  certify _ 113 100 [2, 2, 2, 2, 3, 3, 5, 7, 13, 17, 157, 10000298471, 681942562583]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q3, q5, q7, q13, q17, q157, q10000298471, q681942562583, trivial⟩ (by decide +kernel)

private theorem q162594968621347822874664233140659769527575674766797 : Nat.Prime 162594968621347822874664233140659769527575674766797 :=
  certify _ 2 167 [2, 2, 3, 47, 307225517, 2231840041, 633398115323657, 663790271546891]
    ⟨Nat.prime_two, Nat.prime_two, q3, q47, q307225517, q2231840041, q633398115323657, q663790271546891, trivial⟩ (by decide +kernel)

/-- Check the factorization against the exact central constant. The
only possible repeated factors across these 26 lists are 17 and 11. -/
private theorem test_factors (r : ℕ) (qs : List ℕ) (hf : Factors qs)
    (he : (centralConstant r 1).natAbs = qs.prod)
    (ht : qs.all (fun q => decide (q ^ 2 ∣ qs.prod → (r = 3 ∧ q = 17) ∨ (r = 4 ∧ q = 11))) = true)
    {p : ℕ} (hp : p.Prime) (hd : (p : ℤ) ^ 2 ∣ centralConstant r 1) :
    (r = 3 ∧ p = 17) ∨ (r = 4 ∧ p = 11) := by
  have hh := Int.natAbs_dvd_natAbs.mpr hd
  rw [Int.natAbs_pow, Int.natAbs_natCast, he] at hh
  have hm := hf.mem hp ((dvd_pow_self p (by decide : 2 ≠ 0)).trans hh)
  exact of_decide_eq_true (List.all_eq_true.mp ht p hm) hh

theorem repeated_factor {p r : ℕ} (hp : p.Prime) (hr : 1 ≤ r) (hu : r ≤ 26)
    (hd : (p : ℤ) ^ 2 ∣ centralConstant r 1) :
    (r = 3 ∧ p = 17) ∨ (r = 4 ∧ p = 11) := by
  interval_cases r
  · exact test_factors 1 [5]
      ⟨q5, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 2 [7]
      ⟨q7, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 3 [17, 17]
      ⟨q17, q17, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 4 [11, 11, 89]
      ⟨q11, q11, q89, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 5 [13, 97, 709]
      ⟨q13, q97, q709, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 6 [10331, 10459]
      ⟨q10331, q10459, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 7 [17, 1913, 561529]
      ⟨q17, q1913, q561529, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 8 [19, 106699, 2026769]
      ⟨q19, q106699, q2026769, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 9 [91381, 12994517149]
      ⟨q91381, q12994517149, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 10 [23, 199, 983, 3347, 28466437]
      ⟨q23, q199, q983, q3347, q28466437, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 11 [53, 3566859269581340093]
      ⟨q53, q3566859269581340093, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 12 [316234139129, 316234147321]
      ⟨q316234139129, q316234147321, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 13 [29, 148701797, 14493835197237553]
      ⟨q29, q148701797, q14493835197237553, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 14 [31, 59, 1187, 12457, 77513, 465679, 46675177]
      ⟨q31, q59, q1187, q12457, q77513, q465679, q46675177, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 15 [233, 1213, 135582717973813521542325581]
      ⟨q233, q1213, q135582717973813521542325581, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 16 [71, 79, 197, 1075441, 2513201351, 12330449396803]
      ⟨q71, q79, q197, q1075441, q2513201351, q12330449396803, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 17 [37, 320833, 194108809, 17403889767924868352581]
      ⟨q37, q320833, q194108809, q17403889767924868352581, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 18 [199, 18264767, 12135008099293, 1113784399380402181]
      ⟨q199, q18264767, q12135008099293, q1113784399380402181, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 19 [41, 73, 3613074059869, 6219110615154965957960633957]
      ⟨q41, q73, q3613074059869, q6219110615154965957960633957, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 20 [43, 971, 1321, 2767, 27641629, 579447623, 4639046627, 9020588191]
      ⟨q43, q971, q1321, q2767, q27641629, q579447623, q4639046627, q9020588191, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 21 [1697, 927002977, 3253047337, 7697344831357, 4365303990351149]
      ⟨q1697, q927002977, q3253047337, q7697344831357, q4365303990351149, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 22 [47, 122273, 6552450857, 1830927804437101, 4611500737534725654427]
      ⟨q47, q122273, q6552450857, q1830927804437101, q4611500737534725654427, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 23 [89, 2393, 3613, 64892609, 387628339897, 33262838317379047199397467693]
      ⟨q89, q2393, q3613, q64892609, q387628339897, q33262838317379047199397467693, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 24 [335743, 3552026975318723319741263, 1192568192774434123539924417841]
      ⟨q335743, q3552026975318723319741263, q1192568192774434123539924417841, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 25 [53, 673, 588790193, 162594968621347822874664233140659769527575674766797]
      ⟨q53, q673, q588790193, q162594968621347822874664233140659769527575674766797, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd
  · exact test_factors 26 [71, 36923, 76001, 83621, 35189786041, 12700412722372931317, 1192818876185624073149]
      ⟨q71, q36923, q76001, q83621, q35189786041, q12700412722372931317, q1192818876185624073149, trivial⟩ (by decide +kernel) (by decide +kernel) hp hd

end Brocard.PrimeJets.Radius

namespace Brocard.PrimeJets

/-- Neither exceptional repeated factor supplies the required initial zero. -/
theorem reflected_radius {p a b : ℕ} (hp : p.Prime) (ha : Odd a) (hb : Odd b)
    (hab : a < b) (hsize : a + b = p - 1) (hgap : b - a ≤ 52) :
    ¬ (p ^ 2 ∣ a.factorial + 1 ∧ p ^ 2 ∣ b.factorial + 1) ∧
    ((p ∣ a.factorial + 1 ∨ p ∣ b.factorial + 1) →
      ¬ (IsSquare (a.factorial + 1) ∧ IsSquare (b.factorial + 1))) := by
  have hpos := hp.pos
  have he : b + a + 1 = p := by omega
  let r := (b - a) / 2
  have hd : b = a + 2 * r := by
    obtain ⟨x, hx⟩ := ha
    obtain ⟨y, hy⟩ := hb
    unfold r; omega
  have hc : p = 2 * (a + r) + 1 := by omega
  have hno : ¬ (p ^ 2 ∣ a.factorial + 1 ∧ p ^ 2 ∣ b.factorial + 1) := by
    intro h
    have hz := (dvd_pow_self p (by decide : 2 ≠ 0)).trans h.1
    have hh := ((odd_double_criterion hp ha hc hd hz).mp h).2
    rcases Radius.repeated_factor hp (by omega) (by omega) hh with ⟨h3, h17⟩ | ⟨h4, h11⟩
    · rw [show a = 5 by omega, h17] at hz
      exact (by decide : ¬ 17 ∣ Nat.factorial 5 + 1) hz
    · rw [show a = 1 by omega, h11] at hz
      exact (by decide : ¬ 11 ∣ Nat.factorial 1 + 1) hz
  refine ⟨hno, fun hsing hs => hno ?_⟩
  have hdiv : p ∣ a.factorial + 1 := hsing.elim id (odd_reflection hp he ha).mp
  have force : ∀ F : ℕ, p ∣ F → IsSquare F → p ^ 2 ∣ F := by
    rintro F h ⟨x, rfl⟩
    rw [← pow_two] at h ⊢
    exact pow_dvd_pow_of_dvd (hp.dvd_of_dvd_pow h) _
  exact ⟨force _ hdiv hs.1, force _ ((odd_reflection hp he ha).mpr hdiv) hs.2⟩

end Brocard.PrimeJets
