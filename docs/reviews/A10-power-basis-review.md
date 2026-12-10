# Independent review of the prime powers for signed and upper shifts

**10 December 2026 · ChatGPT GPT-6 Astra Pro · AI referee**

**Verdict.** The proposed A10.57–58 pass as mathematical implications under
[B3.15](../../branches/B-witness-scales.md) for the following statements.
The necessity of the indicated minimum sizes and thresholds is unconditional.
The uniform sufficiency uses GRH through the signed least-prime estimate.

For \(n\ge8,\ 2\le |c|<n\), write \(F=n!+1\). Test the solubility of
\((W^2-c)^2\equiv F\) separately modulo every prime \(q\le n\) and
a fixed family of extra prime powers \(q^e,\ e\ge2,\ q\le n\).
A family succeeds if the survivors are exactly the shifts \(c=u^2\pm1\),
\(u\ge1\). The largest modulus refers only to the extra powers. Each
power counts as one test. Combining distinct prime powers into composite
moduli by CRT would change this counting problem.

| Domain | Fewest extra powers | Smallest possible maximum | All families attaining both minima |
|---|---:|---:|---|
| Signed | 3 | 49 | \(\{25,32,49\}\) |
| Positive (upper) | 2 | 32 | \(\{9,32\},\ \{25,32\},\ \{27,32\}\) |

## Sufficiency and the prime-only threshold

The [earlier independent check](A10-chebotarev-fresh-referee.md)
verified the signed least-prime argument, the scan through
\(|c|=262143\), and the lifting budget for the special forms down to
\(n=8\). With the current numbering these inputs belong to A10.51–56.
For \(n\ge262144\) a nonspecial shift has a witness
\(q<(32\log(|c|+1)+84)^2<n\). Below that range, the signed scan
leaves only eight shifts with least prime witness exceeding
\(\max(32,|c|+1)\). The positive cases, expressed as
\((c,\text{least prime})\), are \((27,41),(34,47),(36,61)\).
The negative cases have largest least prime 73 at \(c=-41\).

Consequently **61 is the sharp uniform prime-only threshold for
positive shifts**. At \(n=60,c=36\) all primes pass, with neither
35 nor 37 square. Here \(W=1\) works modulo every proper divisor
of 16. Modulo 16 the image is \(\{0,9\}\) and \(F\equiv1\).
The signed prime-only threshold is 73, with last failure at
\((72,-41)\).

I independently enumerated \(8\le n\le72,\ 2\le|c|<n\), removing
positive special forms by integer square tests. For each remaining
pair I computed the exact \(F\) and tested every \(W\bmod q\)
until finding a root or proving its absence, for primes \(q\le n\).
The 97 positive and 208 negative surviving pairs gave the following
counts. I calculated each obstruction directly modulo the indicated
power, including when that power does not divide \(n!\).

| Powers failing among 9, 25, 32, 49 | Positive | Negative |
|---|---:|---:|
| 32 | 18 | 43 |
| 25 | 0 | 17 |
| 49 | 0 | 30 |
| 9, 25 | 6 | 27 |
| 9, 32 | 11 | 14 |
| 25, 32 | 30 | 22 |
| 32, 49 | 13 | 0 |
| 9, 25, 32 | 0 | 31 |
| 9, 25, 49 | 12 | 0 |
| 9, 32, 49 | 3 | 0 |
| 25, 32, 49 | 4 | 24 |

Each occupied row meets \(\{25,32,49\}\). Each row with a nonzero
count in the Positive column meets both \(\{9,32\}\) and
\(\{25,32\}\). Failure modulo 9 implies failure modulo 27, so
\(\{27,32\}\) works as well. The special forms pass all supported
powers by the lifting argument.

## Optimality even with arbitrarily large exponents

I checked the following controls by direct residue enumeration. Each
passes every prime test. The table lists every base at which lifting
can fail, giving its **first** failing power. In the last row only the
bases \(2,3,5,7\) are being considered.

| \((n,c)\) | First failures | Purpose |
|---|---|---|
| \((8,-7)\) | 32 | Forces \(2^5\) in the signed family |
| \((8,-6)\) | 25 | Forces \(5^2\) |
| \((23,-22)\) | 49 | Forces \(7^2\) |
| \((17,16)\) | 9, 25 | Forces base 3 or 5 |
| \((28,27)\) | 32, 49, 169 | Forces base 2, 7 or 13 |
| \((10,9)\) | 32, 25 | Forces base 2 or 5 |
| \((8,7)\) | 32, 9 | Forces base 2 or 3 |
| \((13,12)\), bases \(\le7\) | 16 | Forces at least \(2^4\) for a fixed 7-smooth modulus |

Here are checks ensuring that higher powers cannot invalidate the
lower bounds.

- At any odd prime \(q\le n\) a nonzero square among \(c\pm1\bmod q\)
  gives a root with derivative \(4W(W^2-c)\ne0\bmod q\), hence roots
  at every power by Hensel lifting. Only divisors of \(c^2-1\) need
  examination once the prime tests pass. Among these divisors the
  nonsingular alternatives include \(-8\bmod3\) for \(c=-7\),
  \(-5\bmod7\) for \(-6\), \(-23\bmod3\) and \(-21\bmod23\)
  for \(-22\), and \(15\bmod17\) for 16. The corresponding square
  roots can be taken as \(1,3,1,5,7\), respectively.
- For \(c=-6,-22,16\), choose a 2-adic square root \(b\) of \(F\)
  congruent to \(1\bmod8\). It exists since \(16\mid n!\), by
  lifting \(z+4z^2=n!/16\) and setting \(b=1+8z\).
  In the first two cases \(c-b\equiv1\bmod8\), in the third
  \(c+b\equiv1\bmod8\). Each is a 2-adic square. Thus no power of
  2 can replace either required odd base in the signed controls.
- For the listed failures at 32, roots modulo 16 are respectively
  \(0,2,0,0\) for \(c=-7,27,9,7\). Modulo 32 the equation
  requires \(W^2\equiv c\pm1\bmod16\), impossible in each case.
  For \(c=12\), \(W=1\) works modulo 8, while neither \(11\)
  nor \(13\) is square modulo 8, ruling out a solution modulo 16.
- At the odd first failures the forced zero root modulo \(q\)
  requires \(F\equiv c^2\bmod q^2\), which fails by direct reduction.
  For example \(8!+1\equiv21\bmod25\) while \((-6)^2\equiv11\).
  All other listed odd failures have \(F\equiv1\bmod q^2\)
  and \(v_q(c^2-1)=1\).

The three negative controls require separate powers of 2, 5 and 7
of at least the indicated sizes. This proves both signed minima, and
any family containing powers this large at those bases works.

For positive shifts, \((17,16)\) and \((28,27)\) require distinct bases,
with the second requiring a modulus at least 32. In any two-test
family one base is therefore 3 or 5 and the second is 2, 7 or 13.
If the first is 3, \((10,9)\) forces the second to be 2. If the first
is 5, \((8,7)\) does the same. Thus every two-test optimum uses
\(2^e,\ e\ge5\), and either \(3^f\) or \(5^f,\ f\ge2\). Conversely
these all work, by reduction to smaller powers. Imposing a maximum
of 32 forces \(2^e=32\) and leaves precisely \(3^2,3^3,5^2\) as
the second power. For signed shifts no required power can be raised
without exceeding 49. I also enumerated all pairs of proper prime
powers through 32 and all triples through 49 against the respective
97 positive and 305 signed survivors. The table lists every optimum.

## CRT corollary for one additional fixed modulus

Keep every prime test \(q\le n\), and add one fixed positive modulus
\(M\) supported on primes at most 8, so it is admissible at every
\(n\ge8\). A root modulo \(M\) exists exactly when roots exist
separately modulo its maximal prime powers. Exponents equal to one
duplicate tests already present. The same criterion holds if the
single simultaneous modulus is the **least common multiple** of
\(M\) and the primes through \(n\). Multiplying by those primes
without removing overlaps could raise the exponents.

- For signed shifts the necessary and sufficient condition is
  \(39200=32\cdot25\cdot49\mid M\), directly from the three controls.
- For positive shifts the necessary and sufficient condition is that
  **at least one** of \(288,800,176400\) divides \(M\). In particular
  the smallest numerical value is \(288=32\cdot9\). A modulus using
  at least three distinct bases with exponent at least two has size
  at least \(4\cdot9\cdot25=900\).

Indeed, with \(32\mid M\) the control \((17,16)\) forces 9 or 25,
giving respectively \(288\mid M\) or \(800\mid M\). Otherwise
\((8,7),(10,9),(28,27)\) force \(9,25,49\) respectively since 13 is
unavailable. Also \((13,12)\) forces 16 since 11 and 13 are unavailable.
Their product is 176400. For sufficiency in this last case I rechecked
the 97 positive pairs above against \(16,9,25,49\). Every pair failed
at least one, with 59 failing at 16, and the others covered by the
three odd powers. These results concern a fixed **additional** modulus.
The prime tests through \(n\) remain part of the criterion throughout.

This review concerns the stated deductions and independent finite checks.
Its scope excludes formal verification of the analytic and local arguments.
