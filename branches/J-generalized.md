# J The generalized equation n! + A = m^k

Here n ≥ 0, A is any integer shift, m an integer and k ≥ 2 unless said otherwise. Section J4 uses $p$ for a prime shift. In J7, $p=m^k-n!$ can be any integer.
The questions concern the possible indices for a prescribed shift, the smallest shifts in a specified class, and the primes forced to divide them. Claim statuses are in [INDEX.md](../INDEX.md).

## J1 Domain and exceptional values

### J1.1 Negative exponents

Plain statement: if z·m^h = 1 with integers z, m and h > 0, then m = 1 or m = −1.

Proof idea: m divides 1.

Lean: `Brocard.GeneralPower.inverse_power_unit`.

### J1.2 Shift zero

Plain statement: for n ≥ 2 and k ≥ 2, n! is not a k-th power.

Proof idea: a prime in (n/2, n] divides n! exactly once.

Lean: `Brocard.GeneralPower.factorial_ne_power`.

### J1.3 (heuristic)

For k < 0 the base is ±1; for k = 0 any m ≠ 0 works exactly when A = 1 − n!; for k = 1,
m = n! + A; for m ∈ {−1, 0, 1} the shift is m^k − n!. Everything below assumes |m| ≥ 2.

## J2 Valuation obstructions

### J2.1 Valuation lock

Plain statement: let q be prime, q^(t+1) divide F, and q^t divide A while q^(t+1) does not. If m^k = F + A
then k divides t.

Proof idea: F + A has q-adic valuation exactly t.

Lean: `Brocard.PowerShift.valuation_lock`.

### J2.2 Index cap

Plain statement: with q^t exactly dividing A and k not dividing t, any solution of m^k = n! + A has
n < q(t+1).

Proof idea: once q(t+1) ≤ n the factorial contains q^(t+1), and J2.1 applies.

Lean: `Brocard.PowerShift.factorial_index_cap`.

### J2.3 Perfect-power shifts

Plain statement: if k ≠ 0, a^k divides F and m^k = F + a^k, then m = a·z for an integer z with
F = a^k·(z^k − 1).

Proof idea: a^k divides m^k, so a divides m.

Lean: `Brocard.PowerShift.normalize_perfect_shift`.

### J2.4 Solvability at all factorial moduli

Plain statement: Fix an integer shift $p$ and $k\ge2$. The congruence $x^k\equiv p\pmod{n!}$ is soluble for every positive $n$ exactly when $p$ is a $k$-th power in $\mathbb Z$. For positive $p>1$ write $p=\prod q^{e_q}$. At any solution to $n!+p=m^k$ with $n\ge\max_{q\mid p}q(e_q+1)$, the exponent $k$ must divide $\gcd_{q\mid p}e_q$.

Proof idea: Once $q^{e_q+1}\mid n!$, the congruence forces $v_q(x^k)=e_q$. In particular $k\mid e_q$. The threshold displayed above suffices for all prime divisors at once, since there are at least $e_q+1$ multiples of $q$ in the factorial. For $p\ne0$ this gives $|p|=b^k$ with $b>0$, also allowing $|p|=1$. If $p=-b^k$ and $k$ is even, put $t=v_2(|p|)$. At a factorial modulus divisible by $2^{t+2}$, division by $2^t$ would equate an odd even power to the negative of another odd even power modulo four, which is impossible. In all remaining cases an integer $k$-th root solves every congruence, including $p=0$. This criterion concerns local solvability. Exact equality with $n!+p$ imposes the additional restrictions in [J7](J-integer-shifts.md).

For example, $p=12$ gives $n<6$ for every $k\ge2$, since $v_3(12)=1$. Testing prime moduli alone can miss a valuation obstruction, as in G14.

## J3 Higher powers keep away from factorials

### J3.1 Exponent reduction

Plain statement: every k ≥ 3 is divisible by 4 or by an odd prime.

Proof idea: split on the parity of k and of k/2.

Lean: `Brocard.GeneralPower.exponent_cover`.

### J3.2 Square block

Plain statement: if h > 0 and 2h ≤ n, then h² divides n!.

Proof idea: h! twice divides (2h)!.

Lean: `Brocard.GeneralPower.small_square_block`.

### J3.3 Quartic certificate

Plain statement: for naturals: if F < 4g⁴T², g⁴ ≤ A and 2nT² ≤ F, then n < 2A.

Proof idea: n ≥ 2A would give 4g⁴T² ≤ F.

Lean: `Brocard.GeneralPower.quartic_window_certificate`.

### J3.4 Half-index window (heuristic)

**Statement.** For n ≥ 0, |m| ≥ 2 and k ≥ 3: 2·|m^k − n!| > n. So for a fixed shift A all
solutions with k ≥ 3 have n < 2|A|, and the search over n and k is finite. The example
3! + 2 = 2³ reaches n = 2|A| − 1.

**Argument.** Suppose |A| ≤ n/2 and n ≥ 8. Then |A|² divides n! (J3.2), which locks every
prime of A (J2.1): |A| is itself a k-th power. By J3.1 it is enough to treat k = 4 or an
odd prime. For n ≥ 27183 published prime-sum estimates exclude both (J3.5, not read here).
For 8 ≤ n ≤ 27182 a residue sieve leaves nothing (J3.6). Smaller n are checked directly.

The statement stays heuristic until the published inputs are read and the written
reduction is reviewed. No claim of priority or of optimality is made.

- J3.6 (heuristic, scripts removed 2026-12-07): the sieve, over 1,475,609 triples. It
  skips A = −s⁴; there n! − s⁴ = m⁴ would make n! a sum of two squares, impossible for n ≥
  7 (unreviewed argument).
- J3.7 (unreviewed): with k = 2 allowed, 2|A| ≤ n forces k = 2 and A a positive square. The case A = 1
  is the original open problem.
- J3.8 (heuristic, scripts removed 2026-12-07, n ≤ 399): 119 signed solutions with |A| ≤
  200 and k ≥ 3, on 67 shifts. The only one with n ≥ 7 is 7! − 127 = 17³.
- J3.9 (heuristic, scripts removed 2026-12-07): 2n·T(n)² ≤ n! for n ≤ 27182 except n = 1,
  2, 5.

## J4 Prime shifts

### J4.1 Cutoff

Plain statement: if p is prime, k ≥ 2 and n! + p = m^k, then n < 2p.

Proof idea: if n ≥ 2p then p² divides both n! and m^k, hence p.

Lean: `Brocard.PrimeShift.index_lt_twice`.

### J4.2 Rough base

Plain statement: under the same conditions, every prime q dividing m has n < 2q.

Proof idea: a prime q ≤ n dividing m must equal p; then use J4.1.

Lean: `Brocard.PrimeShift.rough_base`.

### J4.3 Middle Wilson condition

Plain statement: if p is prime, k ≥ 2 and (p+r)! + p = m^k, then r! ≡ 1 mod p.

Proof idea: divide by p and apply Wilson's theorem.

Lean: `Brocard.PrimeShift.middle_wilson`.

### J4.4 Reflected condition

Plain statement: if also j + r + 1 = p, then (−1)^j·j! ≡ −1 mod p.

Proof idea: reflect r! through p.

Lean: `Brocard.PrimeShift.upper_wilson`.

### J4.5 Prime powers in the exponent

Plain statement: let p ≠ e be primes, k > 0, e^a divide k and e^(a+1) divide n!. If n! + p = m^k then
p^(e−1) ≡ 1 mod e^(a+1).

Proof idea: p ≡ m^k and Euler's theorem.

Lean: `Brocard.PrimeShift.exponent_prime_power`.

### J4.6–J4.13

- J4.6 (unreviewed): for n ≥ 4 an even exponent forces p > n, since p would otherwise have no quadratic
  nonresidue below itself.
- J4.7 (heuristic, scripts removed 2026-12-07): for p ≤ 1000, over all n and k, 45
  representations; all have n ≤ 6.
- J4.8 (computed): the Wilson quotient is 0 mod p only at 5, 13, 563 and 1 only at 2, 3,
  11, 107, 4931, for p ≤ 10⁶.
- J4.9 (unreviewed): on n = p, p+1, 2p−2 there are five solutions for p < 2·10¹³. Above 10⁶ this uses
  a published Wilson search that was not read or rerun.
- J4.10 (unreviewed): strips n = p + r (2 ≤ r ≤ 11) and n = 2p − j (3 ≤ j ≤ 12).
- J4.11 (conjecture): with n and k fixed, m^k − n! is prime infinitely often.
- J4.12 (unreviewed): an unconditional version with at most two prime factors, from Iwaniec.
- J4.13 (unreviewed): finite prime counts are close to the Bateman–Horn prediction.

## J5 Shifts that are powers

Now n! = m^k − a^k. Common factors of m and a matter: 10! = 48⁴ − 36⁴.

### J5.1 Primes of the cofactor

Plain statement: for primes r, q and distinct nonzero u, v modulo r with u^q = v^q: q divides r − 1.

Proof idea: u/v has order q.

Lean: `Brocard.EqualPowers.homogeneous_order_support`.

### J5.2 The ramified prime

Plain statement: for an odd prime q dividing u − v but not u, the power of q in u^q − v^q is one more
than in u − v.

Proof idea: lifting the exponent.

Lean: `Brocard.EqualPowers.ramified_prime_once`.

### J5.3 Cube gap

Plain statement: for integers a ≤ m: (m − a)³ ≤ 4(m³ − a³).

Proof idea: the difference is 3(m − a)(m + a)².

Lean: `Brocard.EqualPowers.signed_cube_gap`.

### J5.4 Cubic mass

Plain statement: if a ≤ m, 0 ≤ M ≤ 3g²(m − a) and F = m³ − a³, then M³ ≤ 108g⁶F.

Proof idea: cube the first bound and apply J5.3.

Lean: `Brocard.EqualPowers.cubic_mass_bound`.

### J5.5 Quartic mass

Plain statement: if F = (gu)⁴ − (gv)⁴ and u² + v² ≤ 2T, then F ≤ 4g⁴T².

Proof idea: u⁴ − v⁴ ≤ (u² + v²)².

Lean: `Brocard.EqualPowers.quartic_mass_bound`.

### J5.6 Barfield's example

Plain statement: 10! + 36⁴ = 48⁴ and gcd(36, 48) = 12.

Proof idea: arithmetic.

Lean: `Brocard.EqualPowers.barfield_example`.

### J5.7–J5.10

- J5.7 (unreviewed): along solutions the gcd of the bases grows like a power of n!, so a fixed shift
  has finitely many indices over all k ≥ 3 (the quantitative input is analytic).
- J5.8 (heuristic, scripts removed 2026-12-07): through n = 30 the only cube or
  fourth-power differences are 2! = 1³ − (−1)³ and 10! = 48⁴ − 36⁴.
- J5.9 (heuristic: sources not read): the literature is reported to show that n! + 1 = m^k
  has no solution with k ≥ 3.
- J5.10 (unreviewed): a large solution of n! + a⁴ = m⁴ would need a⁴ > 4^n. The rational inequality
  behind it is checked by one program; the limit proof is unreviewed.

For cubic differences, E1.10 bounds the common divisor in the opposite direction.
If $G^3$ is the largest cube dividing $n!$, every positive-base cubic difference
with $n\ge7{,}000{,}000$ satisfies $\gcd(m,a)<G\exp(-n/10)$ unconditionally.
E1.9 also gives a conditional lower bound on the common divisor through its
upper bound on $G/\gcd(m,a)$. [Cubic bounds](E-geometry.md#e19-the-common-divisor-in-cubic-representations)

## J6 A random shift

These are exact probabilities over a uniform choice of the shift. They say nothing about
a prescribed shift such as +1.

- J6.1 (unreviewed): Möbius inversion counts perfect powers in an interval.
- J6.2 (heuristic, scripts removed 2026-12-07): of the shifts 0 ≤ p < 10!, 831 give a
  power with k ≥ 2 and 53 with k ≥ 3; no |p| ≤ 100 does.

## J7 Arbitrary integer shifts under abc

For prescribed, composite and powerful shifts, J7.1–J7.6 give uniform bounds and sharp asymptotics. [Proofs and hypotheses](J-integer-shifts.md)
