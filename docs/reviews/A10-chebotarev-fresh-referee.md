# Independent mathematical referee report: signed shifts

**10 December 2026 · ChatGPT GPT-6 Astra Pro · fresh AI referee**

*Editorial scope note: this is the signed part of an independent review.
The separate exceptional-prime argument was removed after a concurrent
lower-square branch appeared. Claim numbers have been updated. The
negative-sign calculation below is part of the check of A10.52.*

## Analytic input (A10.51)

I inspected the rendered pp. 1720 and 1729 of Bach and Sorenson,
[*Explicit bounds for primes in residue classes*](https://doi.org/10.1090/S0025-5718-96-00763-6),
Math. Comp. 65 (1996), 1717–1735
([published PDF](https://www.researchgate.net/profile/Jonathan-Sorenson-2/publication/220576951_Explicit_bounds_for_primes_in_residue_classes/links/55100ea70cf2ac2905afbceb/Explicit-bounds-for-primes-in-residue-classes.pdf)).
Theorem 5.1 permits a specified Artin symbol, with norm at most
\((4\log D_L+2.5[L:\mathbb Q]+5)^2\). This is an explicit bound, with
no large-discriminant threshold. The Artin symbol is at an unramified
prime of the extension; over \(\mathbb Q\) its norm is a rational prime.
Conjugacy causes no ambiguity in an abelian group.

Section 2 requires the zero-free half-plane \(\Re z>1/2\) for the top
and rational zeta functions. For these abelian fields (2.2) factors
the former into **primitive** Dirichlet factors, including \(\zeta\).
B3.15 covers the open critical strip, including the conductor-one
character. The usual unconditional nonvanishing on \(\Re z=1\) and
Euler products to its right cover the rest (the pole at 1 is not a
zero). Equation (2.3) over the rational base gives the absolute
discriminant as a product of conductors; for an elementary abelian
2-group each nonidentity character contributes the absolute discriminant
of its quadratic field. I use Theorem 5.1 as published; I did not
reproduce the authors' numerical proof.

## Negative shifts in A10.52 — PASS

For \(a=s-1,b=s+1\) with \(s\ge2\), both negatives are nonsquares
and \((s-1)^2<ab<s^2\) rules out dependence. The degree is four
before adjoining \(\sqrt{2R}\), where \(R=\operatorname{rad}_{\rm odd}(ab)\).
It is four or eight afterwards; for example \(s=3\) gives degree
four and \(R=1\). The auxiliary quadratic discriminant is \(8R\);
ramification persists up the tower, covering **every** divisor prime
of \(2ab\), even if its exponent in \(ab\) is even.

Write \(h=[L:\mathbb Q]\). For each odd \(\ell\mid R\), valuation
parity on the squareclass span is onto via \(2R\). Exactly \(h/2\)
classes have odd valuation, all nontrivial, each contributing one
power of \(\ell\) to the discriminant. Other odd primes contribute
nothing. The \(h-1\) quadratic discriminants contribute at most
\(3(h-1)\) powers of 2. Hence \(D_L\le2^{21}R^4<2^{21}(s+1)^8\).

Complex conjugation itself realizes the required simultaneous negative
signs, fixing the real auxiliary square root regardless of dependence.
The prime supplied by A10.51 is coprime to \(2ab\), so these signs
apply to the original integers. If \(q\le n\), reduction gives
\(m=\pm1\bmod q\), forcing a square congruent to \(-a\) or \(-b\),
impossible. Thus
\[
 \sqrt n<\sqrt q\le4\log D_L+2.5h+5
 <32\log(s+1)+84\log2+25<32\log(s+1)+84 .
\]
The atanh series bounds \(\log2<2/3+1/36=25/36\), giving
\(84\log2+25<250/3<84\). Exponentiation preserves strictness.
No lower bound on \(n\) or upper bound on \(s\) was used.

**Verification boundary.** This is an AI review of written conditional
implications, not a Lean build or axiom audit. The separate scalar
lemmas do not certify the analytic theorem, the number fields or the
full Brocard deductions. The argument excludes neither \(s=0,1\) nor
all possible further solutions.

## Supplement: classification for signed shifts — PASS under B3.15

I separately checked the following extension: if \(n\ge32\) and
\(2\le |c|<n\), then
\((W^2-c)^2\equiv n!+1\pmod M\) is soluble for every positive \(M\)
supported on primes \(\le n\) if and only if \(c=u^2\pm1\) for a
positive integer \(u\). The root can depend on \(M\).

**Necessity.** Outside the exceptional forms neither \(c-1\) nor
\(c+1\) is a rational square, and \(c^2-1\) lies strictly between
\((|c|-1)^2\) and \(|c|^2\). This gives the same degree-four starting
field and discriminant estimate after adjoining the square root of
twice the odd radical as above. For positive \(c\) complex
conjugation does **not** give the required signs. Use independence of
the two classes to negate both generators, then lift by surjectivity
of restriction. The prime obtained satisfies
\(q<(32\log(|c|+1)+84)^2<n\) for \(n\ge262144\) by A10.53.
Neither \(c-1\) nor \(c+1\) is square modulo \(q\), precluding a root.

I also checked the finite range independently with a residue sieve.
For each odd prime \(q<1000\) in descending order, mark every signed
integer \(c\) in the interval \([-262143,262143]\) outside the classes
\(\{W^2\pm1\bmod q\}\) with \(q\), overwriting larger labels.
After removing \(|c|<2\), integer square tests identified 1,022
exceptional forms, all unmarked. All 523,262 other shifts were marked;
the largest least witness was 263. For exactly the following eight,
the least prime exceeded \(N=\max(32,|c|+1)\). I enumerated all
\(W\bmod M\) in each row: the displayed \(M\) divides \(N!\) and
\((W^2-c)^2\not\equiv1\bmod M\) for every residue.

| \(c\) | \(N\) | Least prime witness | Obstructing \(M\) |
|---:|---:|---:|---:|
| −12 | 32 | 41 | 16 |
| −14 | 32 | 37 | 9 |
| −22 | 32 | 43 | 49 |
| −36 | 37 | 61 | 16 |
| −41 | 42 | 73 | 9 |
| 27 | 32 | 41 | 32 |
| 34 | 35 | 47 | 9 |
| 36 | 37 | 61 | 16 |

These obstructions persist for every \(n\ge N\). The final failure
of the prime-only test is \((n,c)=(72,-41)\), since \(q=73\)
first enters at 73.

**Sufficiency.** Here \(1\le u\le\sqrt n\). For \(u\ge2\) the
distinct entries \(2,2u,4u\) of \(n!\) have product \((4u)^2\);
indeed \(4u\le4\sqrt n\le n\). Any odd prime \(q\le n\) is another
entry. For \(q=2\), one of 4 and 6 is unused since \(4u\ge8\).
For \(u=1\), use \(4\cdot8=32\) and append \(q\) when odd.
Thus \((4u)^2q\mid n!\) for every \(q\le n\) prime, with no
small-index exception. The proposed alternative via \(H=\lfloor n/2\rfloor\)
also works: \(4u\le H\) for \(n\ge64\), and I checked
\(16u^2\mid16!\) for \(1\le u\le7\). Then \(H!^2\mid n!\)
covers \(q\le H\), and larger primes are coprime to \(H!\).
Apply [simple_branch_lifts](../../lean/Brocard/Arithmetic/SimpleBranchLifts.lean)
with \(F=n!\) and prime base \(q\), then CRT. The weaker wrapper
requiring \(12u\le n\) alone would not suffice.

### Sharpening to \(n\ge8\) — PASS; 8 is sharp

I checked all 840 pairs for \(8\le n\le31,\ 2\le|c|<n\).
After excluding the 158 positive special pairs by integer square
tests, I tested the remaining 682 against the following ordered
list, skipping any modulus whose underlying prime exceeds \(n\):
\[
 2,3,5,7,11,13,17,19,23,29,31,9,16,25,27,32,49.
\]
For each retained modulus \(M\) I compared the actual
\((n!+1)\bmod M\) to the set of \((W^2-c)^2\bmod M\) for all
\(0\le W<M\). In list order the first-obstruction counts were
\(0,0,0,129,136,92,74,51,9,9,2,56,59,37,10,9,9\);
their sum is 682. This directly covers prime powers that need not
divide the factorial.

For sufficiency the preceding entry argument still applies to
\(u=1,2\) and to \(u\ge4\), since then \(4u\le u^2\le n\).
For \(u=3\) one has \(n\ge9\), and \(4\cdot8\cdot9=288=2(4u)^2\)
comes from distinct entries, all composite. Every odd prime \(q\le n\)
is another entry. This proves the required budget in the remaining
case; I also checked \(144q\mid n!\) individually for \(9\le n\le11\).

At \(n=7,c=3=2^2-1\), the image of \((W^2-3)^2\bmod32\)
is exactly \(\{1,4,9\}\), whereas \(7!+1\equiv17\bmod32\).
Thus a special shift fails at a supported prime power, and no smaller
uniform lower threshold is possible.
