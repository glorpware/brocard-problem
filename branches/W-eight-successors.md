# The exceptional triple of factorial successors

For $t\ge0$ write $F_t=t!+1$. We allow $0!=1!=1$. The span of
$i<j<k$ is $k-i$. We extend the [seven-term argument](../docs/research/2026-12-14-lean-structural-drafts-2.md)
and sharpen [W1.5](W-shifted-factorial-independence.md) at span eight.
The finite audit and the general reductions are separate. The arguments
and code are AI-written. No Lean compilation has been attempted.

### W1.9 Two enumerations through the candidate prime bound

**Plain statement:** For primes $p\le54767$ and $0\le i<j<k<p$
of span at most eight, exactly 29 tuples $(p,i,j,k)$ have
$i!\equiv j!\equiv k!\pmod p$. Just one has common residue $-1$.

**Proof idea:** The first check verifies the integer polynomial
certificates below and evaluates the remaining factorials exactly.
The second sieves all primes through the endpoint and multiplies forward
in each row starting at $0!$. For each residue it follows **all** earlier
occurrences within eight steps. The sorted lists, including residues,
agree. This is finite evidence.

Run from the repository root with

```sh
nice -n 19 ionice -c3 python3 -I scripts/side/factorial_successor_windows.py
```

The [verifier](../scripts/side/factorial_successor_windows.py) prints
the complete common list. The [tests](../tests/test_factorial_successor_windows.py)
include the four equal residues at $0,1,4,8$ modulo 23, a corrupted
identity and a false polynomial interpolating all the sample points.

### W1.10 Eight consecutive successors are optimal

**Plain statement:** A prime divides at most two of any eight consecutive
$F_t$. In nine consecutive terms there is just one exception over all
starting indices. It is $p=23$ at $(i,j,k)=(14,18,22)$.

**Proof idea:** A prime in a triple must exceed the largest index.
Cancel consecutive blocks of factorials and eliminate their common start
by an integer polynomial identity for each gap pair. The prime factors
of the resulting constants leave linear congruences and two quadratic
ones. Of the possible starts just one gives residue $-1$.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.ShortBlocks.Hit.combine`](../lean/drafts/ShortBlockCertificates.lean) — All fifteen integer elimination identities are in this file.
- [`Brocard.Draft.ShortBlocks.exclude_start`](../lean/drafts/FactorialResidueTree.lean) — Modular product tree and cancellation of the linear coefficient.
- [`Brocard.Draft.ShortBlocks.unique_triple`](../lean/drafts/FactorialSuccessorSharp.lean) — The eight-term corollary is eight_term_overlap.

**Reduction.** In fact start with **any** repeated nonzero factorial
residue. Then $p>k$. Write $g=j-i$, $h=k-j$, $s=g+h\le8$ and

$$
P(X)=\prod_{a=1}^g(X+a)-1,\qquad
 Q(X)=\prod_{a=g+1}^s(X+a)-1 .
$$

Cancelling units gives $P(i)=Q(i)=0$ modulo $p$, and conversely.
If $h=1$ this gives $j=0\bmod p$, impossible. If $g=1$ then $i=0$
and $p\mid k!-1\le40319$. The common residue is $1$, distinct
from $-1$ as $p>k\ge2$.

For $g,h\ge2$ the following are exact arithmetic certificates.
For each pair the coefficient lists $U,V$ in the verifier, in
ascending order, satisfy $UP+VQ=D$, with $\deg U<h,\deg V<g$.
One can obtain them by the Euclidean algorithm over the rationals,
clearing denominators. To verify an identity, subtract $D$ and
substitute $X=0,\ldots,s-1$ into this polynomial of degree $<s$.
For instance for $(4,4)$ the identity is

$$
(55225+23093X+3225X^2+150X^3)P
 -(737+1493X+825X^2+150X^3)Q=32752.
$$

Thus $p\mid D$. Here are all the prime factors $p>s$ and the remaining
arithmetic. Each triple in the last column gives $(p,i,i!\bmod p)$.
For $g,h\ge2$ the following gcd argument avoids a search over
indices. The verifier instead scans possible starts after factoring $D$. Divide $P,Q$ modulo the indicated prime to get monic gcd
$X-i$ except in the two specified cases. Since $0\le i<p-s$, a linear
root has at most one possible lift. The last entries can be verified by
multiplying the integers $1,\ldots,i$ modulo $p$, or by splitting
$[1,i]$ into halves recursively and reducing after each product.

| $g,h$ | $D$ | $(p,i,i!\bmod p)$ |
| --- | ---: | --- |
| 2,2 | 2 | none |
| 2,3 | 11 | (11,2,2) |
| 3,2 | 101 | (101,18,26) |
| 2,4 | 398 | (199,60,172) |
| 3,3 | 1041 | (347,322,228) |
| 4,2 | 398 | (199,132,59) |
| 2,5 | 28661 | (28661,9365,26769) |
| 3,4 | 1259641 | (23,1,1), (54767,25406,34844) |
| 4,3 | 730273 | (23,4,1), (31751,29432,29003) |
| 5,2 | 31951 | (89,73,59), (359,99,288) |
| 2,6 | 153752 | (19219,9453,14885) |
| 3,5 | 15968593 | 17 has no root, (347,325,228), (2707,262,1142) |
| 4,4 | 32752 | (23,0,1), (23,14,22), (89,40,34) |
| 5,3 | 172145119 | (3299,1199,900), (52181,31876,30509) |
| 6,2 | 153752 | (19219,9757,13636) |

For $(3,5)$ at 17 the gcd is $X^2+9X+4$, whose discriminant
$14\bmod17$ is a nonsquare. For $(4,4)$ at 23 it is $X(X+9)$.
All other recorded starts satisfy $i+s<p$. Only the start 14 in
the latter quadratic case gives $-1$. Indeed the remainders of
$F_{14},F_{18},F_{22}$ modulo $23^2$ are $23,115,184$ respectively.
In particular the gcd of these three terms is exactly 23, and their
span is eight. This proves both the eight-term assertion and sharpness.

### W1.11 A sharp prime bound and a least common multiple

**Plain statement:** Among triples of span at most eight sharing a
nonzero factorial residue, the largest possible prime is 54767. For a block of
nine consecutive successors with product $A$ and least common multiple
$L$, one has $A\mid L^2$ except at the block starting at 14. There
$A\mid23L^2$ and $A\nmid L^2$.

**Proof idea:** The constants and the unit gap in W1.10 give the prime
bound. The entry $(54767,25406,34844)$ with gaps $(3,4)$ attains it.
For each prime dividing at most two terms the sum of its valuations
is at most twice their maximum. At the exceptional prime there are
exactly three positive valuations, all one, which costs precisely
one further factor of 23.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.ShortBlocks.prime_cutoff`](../lean/drafts/FactorialResidueCutoff.lean) — The equality example is cutoff_attained.
- [`Brocard.Draft.ShortBlocks.nine_product`](../lean/drafts/SuccessorLcm.lean) — The missing factor at start 14 is treated by exceptional_product.

The starting index in the exceptional block is forced since the
triple fills its entire span. A fourth occurrence would give another
triple. This argument concerns shared prime factors and does not
exclude isolated squares.
