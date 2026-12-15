import drafts.ReflectedStationary
import Brocard.Modular.ReflectedRadius

/-!
Claim U1.26, finite step. For each of the first eight even gaps, there
is no compressed stationary root with the required square divisibility
at a prime larger than the gap.

Uncompiled draft. The integers come from U1.25 in docs/data/u-reflected-gap.json.
Only the polynomial identities and the listed factorizations are needed here.
The prime proofs use the existing Lucas checker. No determinant calculation
or factorization oracle is assumed in the argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.ReflectedGap
open Brocard.Pratt

set_option maxRecDepth 3500
set_option maxHeartbeats 1500000

private theorem stationary_multiple {p m : ℕ} {t : ℤ}
    (ha : (p : ℤ) ^ 2 ∣ f m t) (hb : (p : ℤ) ∣ slope m t)
    (a b : ℤ) (d : ℕ) (hid : a * f m t + b * (slope m t) ^ 2 = (d : ℤ)) :
    p ^ 2 ∣ d := by
  apply Int.natCast_dvd_natCast.mp
  rw [Nat.cast_pow, ← hid]
  exact dvd_add (dvd_mul_of_dvd_right ha _) (dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd hb 2) _)

private theorem no_square {p m d : ℕ} (hp : p.Prime) (hgt : 2 * m < p)
    (hd : p ^ 2 ∣ d) (qs : List ℕ) (hf : Factors qs) (he : d = qs.prod)
    (ht : qs.all (fun q => decide (q ^ 2 ∣ qs.prod → q ≤ 2 * m)) = true) :
    False := by
  rw [he] at hd
  have hm := hf.mem hp ((dvd_pow_self p (by decide : 2 ≠ 0)).trans hd)
  exact (not_le_of_gt hgt) (of_decide_eq_true (List.all_eq_true.mp ht p hm) hd)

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

private theorem q61 : Nat.Prime 61 :=
  certify _ 2 6 [2, 2, 3, 5]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, trivial⟩ (by decide +kernel)

private theorem q67 : Nat.Prime 67 :=
  certify _ 2 7 [2, 3, 11]
    ⟨Nat.prime_two, q3, q11, trivial⟩ (by decide +kernel)

private theorem q71 : Nat.Prime 71 :=
  certify _ 7 7 [2, 5, 7]
    ⟨Nat.prime_two, q5, q7, trivial⟩ (by decide +kernel)

private theorem q83 : Nat.Prime 83 :=
  certify _ 2 7 [2, 41]
    ⟨Nat.prime_two, q41, trivial⟩ (by decide +kernel)

private theorem q101 : Nat.Prime 101 :=
  certify _ 2 7 [2, 2, 5, 5]
    ⟨Nat.prime_two, Nat.prime_two, q5, q5, trivial⟩ (by decide +kernel)

private theorem q103 : Nat.Prime 103 :=
  certify _ 5 7 [2, 3, 17]
    ⟨Nat.prime_two, q3, q17, trivial⟩ (by decide +kernel)

private theorem q167 : Nat.Prime 167 :=
  certify _ 5 8 [2, 83]
    ⟨Nat.prime_two, q83, trivial⟩ (by decide +kernel)

private theorem q173 : Nat.Prime 173 :=
  certify _ 2 8 [2, 2, 43]
    ⟨Nat.prime_two, Nat.prime_two, q43, trivial⟩ (by decide +kernel)

private theorem q233 : Nat.Prime 233 :=
  certify _ 3 8 [2, 2, 2, 29]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q29, trivial⟩ (by decide +kernel)

private theorem q239 : Nat.Prime 239 :=
  certify _ 7 8 [2, 7, 17]
    ⟨Nat.prime_two, q7, q17, trivial⟩ (by decide +kernel)

private theorem q241 : Nat.Prime 241 :=
  certify _ 7 8 [2, 2, 2, 2, 3, 5]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5, trivial⟩
      (by decide +kernel)

private theorem q277 : Nat.Prime 277 :=
  certify _ 5 9 [2, 2, 3, 23]
    ⟨Nat.prime_two, Nat.prime_two, q3, q23, trivial⟩ (by decide +kernel)

private theorem q349 : Nat.Prime 349 :=
  certify _ 2 9 [2, 2, 3, 29]
    ⟨Nat.prime_two, Nat.prime_two, q3, q29, trivial⟩ (by decide +kernel)

private theorem q367 : Nat.Prime 367 :=
  certify _ 6 9 [2, 3, 61]
    ⟨Nat.prime_two, q3, q61, trivial⟩ (by decide +kernel)

private theorem q373 : Nat.Prime 373 :=
  certify _ 2 9 [2, 2, 3, 31]
    ⟨Nat.prime_two, Nat.prime_two, q3, q31, trivial⟩ (by decide +kernel)

private theorem q431 : Nat.Prime 431 :=
  certify _ 7 9 [2, 5, 43]
    ⟨Nat.prime_two, q5, q43, trivial⟩ (by decide +kernel)

private theorem q457 : Nat.Prime 457 :=
  certify _ 13 9 [2, 2, 2, 3, 19]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q19, trivial⟩ (by decide +kernel)

private theorem q467 : Nat.Prime 467 :=
  certify _ 2 9 [2, 233]
    ⟨Nat.prime_two, q233, trivial⟩ (by decide +kernel)

private theorem q499 : Nat.Prime 499 :=
  certify _ 7 9 [2, 3, 83]
    ⟨Nat.prime_two, q3, q83, trivial⟩ (by decide +kernel)

private theorem q619 : Nat.Prime 619 :=
  certify _ 2 10 [2, 3, 103]
    ⟨Nat.prime_two, q3, q103, trivial⟩ (by decide +kernel)

private theorem q641 : Nat.Prime 641 :=
  certify _ 3 10 [2, 2, 2, 2, 2, 2, 2, 5]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two,
      Nat.prime_two, q5, trivial⟩ (by decide +kernel)

private theorem q661 : Nat.Prime 661 :=
  certify _ 2 10 [2, 2, 3, 5, 11]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q11, trivial⟩ (by decide +kernel)

private theorem q821 : Nat.Prime 821 :=
  certify _ 2 10 [2, 2, 5, 41]
    ⟨Nat.prime_two, Nat.prime_two, q5, q41, trivial⟩ (by decide +kernel)

private theorem q1213 : Nat.Prime 1213 :=
  certify _ 2 11 [2, 2, 3, 101]
    ⟨Nat.prime_two, Nat.prime_two, q3, q101, trivial⟩ (by decide +kernel)

private theorem q1913 : Nat.Prime 1913 :=
  certify _ 3 11 [2, 2, 2, 239]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q239, trivial⟩ (by decide +kernel)

private theorem q2081 : Nat.Prime 2081 :=
  certify _ 3 12 [2, 2, 2, 2, 2, 5, 13]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q13, trivial⟩
      (by decide +kernel)

private theorem q2341 : Nat.Prime 2341 :=
  certify _ 7 12 [2, 2, 3, 3, 5, 13]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q5, q13, trivial⟩ (by decide +kernel)

private theorem q2663 : Nat.Prime 2663 :=
  certify _ 5 12 [2, 11, 11, 11]
    ⟨Nat.prime_two, q11, q11, q11, trivial⟩ (by decide +kernel)

private theorem q3121 : Nat.Prime 3121 :=
  certify _ 7 12 [2, 2, 2, 2, 3, 5, 13]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q5, q13, trivial⟩
      (by decide +kernel)

private theorem q3449 : Nat.Prime 3449 :=
  certify _ 3 12 [2, 2, 2, 431]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q431, trivial⟩ (by decide +kernel)

private theorem q4637 : Nat.Prime 4637 :=
  certify _ 2 13 [2, 2, 19, 61]
    ⟨Nat.prime_two, Nat.prime_two, q19, q61, trivial⟩ (by decide +kernel)

private theorem q6607 : Nat.Prime 6607 :=
  certify _ 3 13 [2, 3, 3, 367]
    ⟨Nat.prime_two, q3, q3, q367, trivial⟩ (by decide +kernel)

private theorem q9419 : Nat.Prime 9419 :=
  certify _ 2 14 [2, 17, 277]
    ⟨Nat.prime_two, q17, q277, trivial⟩ (by decide +kernel)

private theorem q12487 : Nat.Prime 12487 :=
  certify _ 3 14 [2, 3, 2081]
    ⟨Nat.prime_two, q3, q2081, trivial⟩ (by decide +kernel)

private theorem q13691 : Nat.Prime 13691 :=
  certify _ 2 14 [2, 5, 37, 37]
    ⟨Nat.prime_two, q5, q37, q37, trivial⟩ (by decide +kernel)

private theorem q18131 : Nat.Prime 18131 :=
  certify _ 7 15 [2, 5, 7, 7, 37]
    ⟨Nat.prime_two, q5, q7, q7, q37, trivial⟩ (by decide +kernel)

private theorem q26801 : Nat.Prime 26801 :=
  certify _ 3 15 [2, 2, 2, 2, 5, 5, 67]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q5, q67, trivial⟩
      (by decide +kernel)

private theorem q41243 : Nat.Prime 41243 :=
  certify _ 2 16 [2, 17, 1213]
    ⟨Nat.prime_two, q17, q1213, trivial⟩ (by decide +kernel)

private theorem q53239 : Nat.Prime 53239 :=
  certify _ 3 16 [2, 3, 19, 467]
    ⟨Nat.prime_two, q3, q19, q467, trivial⟩ (by decide +kernel)

private theorem q160807 : Nat.Prime 160807 :=
  certify _ 3 18 [2, 3, 26801]
    ⟨Nat.prime_two, q3, q26801, trivial⟩ (by decide +kernel)

private theorem q589933 : Nat.Prime 589933 :=
  certify _ 6 20 [2, 2, 3, 3, 7, 2341]
    ⟨Nat.prime_two, Nat.prime_two, q3, q3, q7, q2341, trivial⟩ (by decide +kernel)

private theorem q634273 : Nat.Prime 634273 :=
  certify _ 5 20 [2, 2, 2, 2, 2, 3, 6607]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q3, q6607, trivial⟩
      (by decide +kernel)

private theorem q2799119 : Nat.Prime 2799119 :=
  certify _ 7 22 [2, 7, 17, 19, 619]
    ⟨Nat.prime_two, q7, q17, q19, q619, trivial⟩ (by decide +kernel)

private theorem q3366463 : Nat.Prime 3366463 :=
  certify _ 3 22 [2, 3, 11, 11, 4637]
    ⟨Nat.prime_two, q3, q11, q11, q4637, trivial⟩ (by decide +kernel)

private theorem q4200883 : Nat.Prime 4200883 :=
  certify _ 5 23 [2, 3, 7, 29, 3449]
    ⟨Nat.prime_two, q3, q7, q29, q3449, trivial⟩ (by decide +kernel)

private theorem q4242929 : Nat.Prime 4242929 :=
  certify _ 3 23 [2, 2, 2, 2, 17, 19, 821]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q17, q19, q821, trivial⟩
      (by decide +kernel)

private theorem q6077821 : Nat.Prime 6077821 :=
  certify _ 2 23 [2, 2, 3, 5, 7, 29, 499]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q7, q29, q499, trivial⟩ (by decide +kernel)

private theorem q8635283 : Nat.Prime 8635283 :=
  certify _ 2 24 [2, 37, 61, 1913]
    ⟨Nat.prime_two, q37, q61, q1913, trivial⟩ (by decide +kernel)

private theorem q17270567 : Nat.Prime 17270567 :=
  certify _ 5 25 [2, 8635283]
    ⟨Nat.prime_two, q8635283, trivial⟩ (by decide +kernel)

private theorem q20198779 : Nat.Prime 20198779 :=
  certify _ 2 25 [2, 3, 3366463]
    ⟨Nat.prime_two, q3, q3366463, trivial⟩ (by decide +kernel)

private theorem q23359121 : Nat.Prime 23359121 :=
  certify _ 3 25 [2, 2, 2, 2, 5, 31, 9419]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q31, q9419, trivial⟩
      (by decide +kernel)

private theorem q67391063 : Nat.Prime 67391063 :=
  certify _ 11 27 [2, 19, 43, 41243]
    ⟨Nat.prime_two, q19, q43, q41243, trivial⟩ (by decide +kernel)

private theorem q103193309 : Nat.Prime 103193309 :=
  certify _ 2 27 [2, 2, 167, 241, 641]
    ⟨Nat.prime_two, Nat.prime_two, q167, q241, q641, trivial⟩ (by decide +kernel)

private theorem q974168807 : Nat.Prime 974168807 :=
  certify _ 5 30 [2, 13, 233, 160807]
    ⟨Nat.prime_two, q13, q233, q160807, trivial⟩ (by decide +kernel)

private theorem q974604857 : Nat.Prime 974604857 :=
  certify _ 3 30 [2, 2, 2, 29, 4200883]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q29, q4200883, trivial⟩ (by decide +kernel)

private theorem q5321983397 : Nat.Prime 5321983397 :=
  certify _ 2 33 [2, 2, 67, 373, 53239]
    ⟨Nat.prime_two, Nat.prime_two, q67, q373, q53239, trivial⟩ (by decide +kernel)

private theorem q5424360421 : Nat.Prime 5424360421 :=
  certify _ 6 33 [2, 2, 3, 5, 83, 349, 3121]
    ⟨Nat.prime_two, Nat.prime_two, q3, q5, q83, q349, q3121, trivial⟩ (by decide +kernel)

private theorem q7682581183 : Nat.Prime 7682581183 :=
  certify _ 3 33 [2, 3, 19, 67391063]
    ⟨Nat.prime_two, q3, q19, q67391063, trivial⟩ (by decide +kernel)

private theorem q1386454024843 : Nat.Prime 1386454024843 :=
  certify _ 5 41 [2, 3, 31, 2663, 2799119]
    ⟨Nat.prime_two, q3, q31, q2663, q2799119, trivial⟩ (by decide +kernel)

private theorem q34211238683872484071 : Nat.Prime 34211238683872484071 :=
  certify _ 3 65 [2, 3, 3, 3, 5, 23359121, 5424360421]
    ⟨Nat.prime_two, q3, q3, q3, q5, q23359121, q5424360421, trivial⟩ (by decide +kernel)

private theorem q324126676587798014251 : Nat.Prime 324126676587798014251 :=
  certify _ 2 69 [2, 3, 5, 5, 5, 37, 661, 18131, 974604857]
    ⟨Nat.prime_two, q3, q5, q5, q5, q37, q661, q18131, q974604857, trivial⟩ (by decide +kernel)

private theorem q1944760059526788085507 : Nat.Prime 1944760059526788085507 :=
  certify _ 3 71 [2, 3, 324126676587798014251]
    ⟨Nat.prime_two, q3, q324126676587798014251, trivial⟩ (by decide +kernel)

private theorem q35005681071482185539127 : Nat.Prime 35005681071482185539127 :=
  certify _ 3 75 [2, 3, 3, 1944760059526788085507]
    ⟨Nat.prime_two, q3, q3, q1944760059526788085507, trivial⟩ (by decide +kernel)

private theorem q413206376851423205773577 : Nat.Prime 413206376851423205773577 :=
  certify _ 6 79 [2, 2, 2, 7, 5321983397, 1386454024843]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q7, q5321983397, q1386454024843, trivial⟩
      (by decide +kernel)

private theorem q17967045656142016805323782787 : Nat.Prime 17967045656142016805323782787 :=
  certify _ 2 94 [2, 3, 11, 17, 20198779, 103193309, 7682581183]
    ⟨Nat.prime_two, q3, q11, q17, q20198779, q103193309, q7682581183, trivial⟩ (by decide +kernel)

private theorem q610879552308828571381008614759 : Nat.Prime 610879552308828571381008614759 :=
  certify _ 13 99 [2, 17, 17967045656142016805323782787]
    ⟨Nat.prime_two, q17, q17967045656142016805323782787, trivial⟩ (by decide +kernel)

private theorem q77492881256315524891109295421807041401 : Nat.Prime 77492881256315524891109295421807041401 :=
  certify _ 3 126 [2, 2, 2, 5, 5, 634273, 610879552308828571381008614759]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q5, q5, q634273, q610879552308828571381008614759,
      trivial⟩ (by decide +kernel)

private theorem q619943050050524199128874363374456331209 : Nat.Prime 619943050050524199128874363374456331209 :=
  certify _ 3 129 [2, 2, 2, 77492881256315524891109295421807041401]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, q77492881256315524891109295421807041401, trivial⟩
      (by decide +kernel)

private theorem q2657624773022493844927030981090502927056089797 : Nat.Prime 2657624773022493844927030981090502927056089797 :=
  certify _ 2 151 [2, 2, 47, 34211238683872484071, 413206376851423205773577]
    ⟨Nat.prime_two, Nat.prime_two, q47, q34211238683872484071, q413206376851423205773577, trivial⟩
      (by decide +kernel)

private theorem q1132148153307582377938915197944554246925894253523 : Nat.Prime 1132148153307582377938915197944554246925894253523 :=
  certify _ 2 160 [2, 3, 71, 2657624773022493844927030981090502927056089797]
    ⟨Nat.prime_two, q3, q71, q2657624773022493844927030981090502927056089797, trivial⟩
      (by decide +kernel)

-- Use the defining equations at numerals to keep the ring goals small.
private theorem prod_zero (t : ℤ) : product 0 t = 1 := rfl
private theorem slope_zero (t : ℤ) : slope 0 t = 0 := rfl
private theorem prod_1 (t : ℤ) : product 1 t = product 0 t * (t - 0) := rfl
private theorem slope_1 (t : ℤ) :
    slope 1 t = slope 0 t * (t - 0) + product 0 t := rfl
private theorem prod_2 (t : ℤ) : product 2 t = product 1 t * (t - 2) := rfl
private theorem slope_2 (t : ℤ) :
    slope 2 t = slope 1 t * (t - 2) + product 1 t := rfl
private theorem prod_3 (t : ℤ) : product 3 t = product 2 t * (t - 6) := rfl
private theorem slope_3 (t : ℤ) :
    slope 3 t = slope 2 t * (t - 6) + product 2 t := rfl
private theorem prod_4 (t : ℤ) : product 4 t = product 3 t * (t - 12) := rfl
private theorem slope_4 (t : ℤ) :
    slope 4 t = slope 3 t * (t - 12) + product 3 t := rfl
private theorem prod_5 (t : ℤ) : product 5 t = product 4 t * (t - 20) := rfl
private theorem slope_5 (t : ℤ) :
    slope 5 t = slope 4 t * (t - 20) + product 4 t := rfl
private theorem prod_6 (t : ℤ) : product 6 t = product 5 t * (t - 30) := rfl
private theorem slope_6 (t : ℤ) :
    slope 6 t = slope 5 t * (t - 30) + product 5 t := rfl
private theorem prod_7 (t : ℤ) : product 7 t = product 6 t * (t - 42) := rfl
private theorem slope_7 (t : ℤ) :
    slope 7 t = slope 6 t * (t - 42) + product 6 t := rfl
private theorem prod_8 (t : ℤ) : product 8 t = product 7 t * (t - 56) := rfl
private theorem slope_8 (t : ℤ) :
    slope 8 t = slope 7 t * (t - 56) + product 7 t := rfl

private theorem gap_2 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 1 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 1 t) (hb : (p : ℤ) ∣ slope 1 t) : False := by
  have hd := stationary_multiple ha hb
    (0)
    (1)
    1 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1] <;> ring)
  exact no_square hp hgt hd []
    trivial (by decide +kernel) (by decide +kernel)

private theorem gap_4 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 2 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 2 t) (hb : (p : ℤ) ∣ slope 2 t) : False := by
  have hd := stationary_multiple ha hb
    (-4)
    (1)
    8 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1, prod_2, slope_2] <;> ring)
  exact no_square hp hgt hd [2, 2, 2]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, trivial⟩ (by decide +kernel) (by decide +kernel)

private theorem gap_6 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 3 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 3 t) (hb : (p : ℤ) ∣ slope 3 t) : False := by
  have hd := stationary_multiple ha hb
    (347 + 324 * t - 216 * t ^ 2 + 27 * t ^ 3)
    (16 + 16 * t - 3 * t ^ 2)
    1957 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1, prod_2, slope_2, prod_3, slope_3]
        <;> ring)
  exact no_square hp hgt hd [19, 103]
    ⟨q19, q103, trivial⟩ (by decide +kernel) (by decide +kernel)

private theorem gap_8 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 4 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 4 t) (hb : (p : ℤ) ∣ slope 4 t) : False := by
  have hd := stationary_multiple ha hb
    (-8148992 - 34541568 * t + 28118016 * t ^ 2 - 7009280 * t ^ 3 + 700672 * t ^ 4 - 24576 * t ^ 5)
    (57872 + 115360 * t - 28432 * t ^ 2 + 1536 * t ^ 3)
    1208182784 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1, prod_2, slope_2, prod_3, slope_3,
        prod_4, slope_4] <;> ring)
  exact no_square hp hgt hd [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 589933]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two,
      Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q589933, trivial⟩
      (by decide +kernel) (by decide +kernel)

private theorem gap_10 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 5 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 5 t) (hb : (p : ℤ) ∣ slope 5 t) : False := by
  have hd := stationary_multiple ha hb
    (321325646371531 + 4182432445656000 * t - 3740126561452800 * t ^ 2 + 1169691736345300 * t ^ 3 -
      176180332886200 * t ^ 4 + 13862357948875 * t ^ 5 - 547497456000 * t ^ 6 + 8554920000 * t ^ 7)
    (234005717936 + 637751140144 * t - 169334326915 * t ^ 2 + 13687175040 * t ^ 3 - 342196800 * t ^
      4)
    1940615701201986869 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1, prod_2, slope_2, prod_3, slope_3,
        prod_4, slope_4, prod_5, slope_5] <;> ring)
  exact no_square hp hgt hd [71, 373, 4242929, 17270567]
    ⟨q71, q373, q4242929, q17270567, trivial⟩ (by decide +kernel) (by decide +kernel)

private theorem gap_12 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 6 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 6 t) (hb : (p : ℤ) ∣ slope 6 t) : False := by
  have hd := stationary_multiple ha hb
    (-43831031193718648421631104 - 2244575944063438554639974400 * t + 2109401301451322044718899200 *
      t ^ 2 - 732055518594886257996340224 * t ^ 3 + 130832322171222987861915136 * t ^ 4 -
      13556933439864370521652480 * t ^ 5 + 845888002320464088565120 * t ^ 6 -
      31274774722536915488256 * t ^ 7 + 629474956936950241728 * t ^ 8 - 5300833165370376192 * t ^ 9)
    (3425268208841994312432 + 10909956412783961094624 * t - 2877083638243822501552 * t ^ 2 +
      269551947109987632064 * t ^ 3 - 10613965070916648688 * t ^ 4 + 147245365704732672 * t ^ 5)
    25569533999308327581180804351104 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1, prod_2, slope_2, prod_3, slope_3,
        prod_4, slope_4, prod_5, slope_5, prod_6, slope_6] <;> ring)
  exact no_square hp hgt hd [2, 2, 2, 2, 2, 2, 2, 457, 12487, 35005681071482185539127]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two,
      Nat.prime_two, q457, q12487, q35005681071482185539127, trivial⟩ (by decide +kernel)
      (by decide +kernel)

private theorem gap_14 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 7 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 7 t) (hb : (p : ℤ) ∣ slope 7 t) : False := by
  have hd := stationary_multiple ha hb
    (-50897646099000083052914496635648893112073 + 13628854546110081651344865585179311975737600 * t -
      13164230678767926932148712057012713594739200 * t ^ 2 +
      4811508461996087162163508326280652335578096 * t ^ 3 -
      935262110395102574600157133280942995496256 * t ^ 4 +
      110547054334281788833088848921816513881240 * t ^ 5 - 8437330002704179176983762755066007008272
      * t ^ 6 + 424653690423076878593061286150744574199 * t ^ 7 -
      13981453308115862239986126082985767424 * t ^ 8 + 289046803212979416242800594970134016 * t ^ 9
      - 3396012914882302792509407136280448 * t ^ 10 + 17256164217466377305840925296256 * t ^ 11)
    (445514910996215794105662312752416864 + 1541506756640341807557995864958981344 * t -
      387695705308069857459171230196646311 * t ^ 2 + 38180744431834624611810605682456064 * t ^ 3 -
      1816599262312563090120398895872512 * t ^ 4 + 41133056683367196082492512501632 * t ^ 5 -
      352166616682987291955937250944 * t ^ 6)
    5866624797240554798903479763906849718651609272073 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1, prod_2, slope_2, prod_3, slope_3,
        prod_4, slope_4, prod_5, slope_5, prod_6, slope_6, prod_7, slope_7] <;> ring)
  exact no_square hp hgt hd [3, 3, 173, 6077821, 619943050050524199128874363374456331209]
    ⟨q3, q3, q173, q6077821, q619943050050524199128874363374456331209, trivial⟩ (by decide +kernel)
      (by decide +kernel)

private theorem gap_16 {p : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * 8 < p)
    (ha : (p : ℤ) ^ 2 ∣ f 8 t) (hb : (p : ℤ) ∣ slope 8 t) : False := by
  have hd := stationary_multiple ha hb
    (26260611699640985858308676498810101470337198093064064502595584 -
      1957559345042935423186824477518638010713521387313590242063155200 * t +
      1919923203702796090169920464510252720677934257982828707001139200 * t ^ 2 -
      719724822811835703757271734105912840034334750022607936937787392 * t ^ 3 +
      145876348041781984780685066292203834830958304614094173003317248 * t ^ 4 -
      18450834728138975215644657996789161461744908583263766612803584 * t ^ 5 +
      1563505339295405426222703289471489174426685276579306919690240 * t ^ 6 -
      91922256924607682318256956908583614303610917646041117360128 * t ^ 7 +
      3797440073479750819785282816951757022539193146627902668800 * t ^ 8 -
      109708686814683249724958942519574162698995384682010378240 * t ^ 9 +
      2165426861916192098670174786547185134611964119146823680 * t ^ 10 -
      27756877223240647444333413827090296473004365135740928 * t ^ 11 +
      207739443630360538491882196053405645855128870191104 * t ^ 12 -
      687499536476477996443099447550121053261502873600 * t ^ 13)
    (1079699987877124222231802681722230818428984158618648576 +
      3908177063670483552967218285603734857339724604948086784 * t -
      917212909981668999268012420589636890857574150110969856 * t ^ 2 +
      90238513242365297316539158168512854058446961295491072 * t ^ 3 -
      4677751238324832355588862366343860412724405271789568 * t ^ 4 +
      131867425033876368888690220526150665649087791497216 * t ^ 5 -
      1892414094286317358438307275970162392877804814336 * t ^ 6 +
      10742180257444968694423428867970641457210982400 * t ^ 7)
    44586688291041921729945627132110503209828376787904036154114024109244416 (by
      simp only [f, prod_zero, slope_zero, prod_1, slope_1, prod_2, slope_2, prod_3, slope_3,
        prod_4, slope_4, prod_5, slope_5, prod_6, slope_6, prod_7, slope_7, prod_8, slope_8]
        <;> ring)
  exact no_square hp hgt hd [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 11, 13691, 974168807, 1132148153307582377938915197944554246925894253523]
    ⟨Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two,
      Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two,
      Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two,
      Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two,
      Nat.prime_two, Nat.prime_two, Nat.prime_two, Nat.prime_two, q11, q13691, q974168807,
      q1132148153307582377938915197944554246925894253523, trivial⟩ (by decide +kernel)
      (by decide +kernel)

/-- None of the eight compressed equations can occur at the specified precision. -/
theorem no_short {p m : ℕ} {t : ℤ} (hp : p.Prime) (hgt : 2 * m < p)
    (hm : 1 ≤ m) (hu : m ≤ 8) (ha : (p : ℤ) ^ 2 ∣ f m t)
    (hb : (p : ℤ) ∣ slope m t) : False := by
  interval_cases m
  · exact gap_2 hp hgt ha hb
  · exact gap_4 hp hgt ha hb
  · exact gap_6 hp hgt ha hb
  · exact gap_8 hp hgt ha hb
  · exact gap_10 hp hgt ha hb
  · exact gap_12 hp hgt ha hb
  · exact gap_14 hp hgt ha hb
  · exact gap_16 hp hgt ha hb

end Brocard.Draft.ReflectedGap
