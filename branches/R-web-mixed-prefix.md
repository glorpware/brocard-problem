# Which factorial prefixes can give short roots?

[Paper and proofs](../docs/research/web-R3.83.md) •
[Earlier R3.83](../ai/R3.83.md) •
[Irrational periods in A6](A-web-period.md)

This paper came from Git alone. Its earlier audits concern the material
identified in §§9 and 23. The complete series R3.90–102 is provisional
here. No fresh independent review, human check or Lean build was made.

## A test on a smaller modulus

**Precise equivalence.** Suppose $U$ has at least two different prime
factors and $U\ge9(Q+1)^3$ for an integer $Q\ge1$. For each
$U=AB$ with $A,B>1$ coprime, take the last digit of the finite
continued fraction of $A/B$, using a last digit at least two.
Then R3.99 says $UQ=x(x+1)$ for some positive integer $x$ exactly
when that list contains

$$
\lambda_U(Q)=\left\lfloor\frac{\sqrt{1+4UQ}-1}{2Q}\right\rfloor .
$$

The penultimate convergent identifies a smaller positive root
$x$ of $U\mid x(x+1)$ and its integral multiplier $J=x(x+1)/U$.
The last digit is $\lambda_U(J)$. The size condition separates
the digit at $Q$ from both neighboring multipliers where present.
Monotonicity then handles all more distant multipliers. The digit
list is for a **rational split**. The period in A6 concerns an
irrational square root.

For $N=n!/4$ take $Q$ to be the product of the primes in $(n/2,n]$
and $U=N/Q$. Eventually the size condition holds. One must rule out
a particular digit, not just count how sparse the list is. For
example, an eventual bound $\log L(U)\le(\log U)/2-(1/4+\epsilon)n$
with fixed $\epsilon>0$ for the largest digit would suffice by
(20.10). This estimate is open. The stronger comparison (20.12)
assumes [ordinary abc](../lean/Brocard/Geometry/AbcFiniteness.lean).

## Recovering a short root from its signs

Take $k\ge5$, $t\ge1$, $9\le j=k+t+1\le2k$, $F=(j-1)!$,
$M=j!/4$. A prefix fixes $r\bmod k!$ for $r^2\equiv1\bmod j!$.
At two only the residues $\pm1$ at full prefix precision lift.
Writing $r=2x+1$ gives $M\mid x(x+1)$. The new primes are the
primes $p\in(k,j]$ with offsets $j-p$. In §2 the largest offset
$d$ defines $D=d!/\gcd(4,d!)$ and $E_\ast=\sum_p4/(p(j-p)!)$ on
these primes, with $d=0$ for an empty set. In §13 use the largest
**active** offset in a particular comparison. Replacing it by the
full-set maximum can lose the parity of the carry.

With $C=\cosh(1)$, R3.92 gives at most two positive short roots
$1\le r<F$ per prefix up to sign if $k\ge(C-1/2)t!$. Its proof
retains exceptional offset-three sums at $j=14,20$, including
$21F/11$ at 14, which cannot be a difference in the short interval.
A triple at the weaker threshold in (14.5) has further restrictions
in (21.6). The paper gives necessary conditions for such a triple.

| Claim | Manuscript | Subject |
|---|---|---|
| [R3.90](../ai/R3.90.md) | Prefix decoder §§1–7 (2.3)–(2.6), (7.2)–(7.3) | Exact short-root decoder for one prefix |
| [R3.91](../ai/R3.91.md) | MP.1 §13 (13.1)–(13.13) | Odd signed carry at the largest active offset |
| [R3.92](../ai/R3.92.md) | MP.2 §14 (14.1)–(14.5) | Two oriented roots and the only possible triple |
| [R3.93](../ai/R3.93.md) | MP.3 §15.1 (15.1) | Width of the several-carry decoder |
| [R3.94](../ai/R3.94.md) | MP.4 §15.2 (15.2) | Separation at a larger factorial lag constant |
| [R3.95](../ai/R3.95.md) | MP.5 §16 (16.1)–(16.3) | Redundancy in nested factorial cutoffs |
| [R3.96](../ai/R3.96.md) | MP.6 §17 (17.1)–(17.9) | Least root and largest final continued-fraction quotient |
| [R3.97](../ai/R3.97.md) | MP.7 §18 (18.1)–(18.3) | Compatibility of two complementary phases |
| [R3.98](../ai/R3.98.md) | MP.8 §20.1 (20.1)–(20.6) | Isolation of a large terminal digit |
| [R3.99](../ai/R3.99.md) | MP.9 §§20.2–20.3 (20.7)–(20.11) | Testing a single digit on an earlier modulus |
| [R3.100](../ai/R3.100.md) | MP.10 §20.4 (20.13)–(20.18) | A restriction on the smooth part of a terminal digit |
| [R3.101](../ai/R3.101.md) | MP.11 §21 (21.1)–(21.6) | The two largest active offsets restrict triples |
| [R3.102](../ai/R3.102.md) | MP.12 §22 (22.1) onwards | Almost all anchors allow any fixed number of extra lag levels |

**Limits and next test.** For nested cuts the carry for the largest
removed product determines the others by (16.3). A first-moment
calculation treating them independently would overstate the evidence.
The exception count in R3.102 is relative to starting indices and
holds at any fixed number of extra levels. **Speculation.** Test the
restrictions on the two adjacent terminal digits in §20.4 against the
largest active offset congruence in §21 at a *single* starting index.
First check that the proposed condition survives the exact redundancy
law (20.8).
