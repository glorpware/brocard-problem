# Prime exponents in both neighbors of a Brown root

**Research integration, 10 December 2026.** This note combines an elementary
factorial size bound with a classical explicit prime-product estimate. The
10-free classification uses the published finite search P2.1. It is independent
of abc and of the December announcement hypotheses.

### H5.7 A maximum-exponent bound and the 10-free classification

**Plain statement:** At any solution $n!+1=m^2$ with $n\ge4$, and for either
$d=m-1$ or $d=m+1$, put

$$
K(d)=\max_{p\mid d}v_p(d),\qquad
 \vartheta(n)=\sum_{p\le n}\log p.
$$

Then

$$
K(d)\ge\frac{\log(n!)-\log2}{2\vartheta(n)}
 \gt\frac{\log n-1-(\log2)/n}{2.03248}.
 \tag{1}
$$

In particular $K(d)\ge10$ for both neighbors if $n\ge10^9$. Combining this
tail with Berndt–Galway's published search, the only positive solutions for
which at least one of $m-1,m+1$ is 10-free are $(4,5),(5,11),(7,71)$.
Here 10-free means that no prime tenth power divides the integer.

The same exponent-ten conclusion holds for each normalized neighbor
$d=a,a+1$, where $a(a+1)=n!/4$, at every hypothetical solution with
$n\ge10^9$. Its corresponding lower bound is

$$
K(d)\ge\frac{\log(n!)-3\log2}{2\vartheta(n)}
 \gt\frac{\log n-1-3(\log2)/n}{2.03248}.
 \tag{2}
$$

**Proof idea:** Each $d$ divides $n!$, so it is $n$-smooth and

$$
\log d=\sum_{p\mid d}v_p(d)\log p\le K(d)\vartheta(n).
$$

For $d=m-1\ge2$, $n!=d(d+2)\le2d^2$. For $d=m+1$,
$n!=d(d-2)<d^2\le2d^2$. Thus
$\log(n!)\le\log2+2\log d$, proving the first inequality of (1).

Rosser–Schoenfeld's Theorem 9, equation (3.32), gives
$\vartheta(x)<1.01624x$ for every $x>0$. Also
$\log(n!)\ge n(\log n-1)$, for example by comparing the sum of logarithms
with its integral. Substitution gives the second inequality of (1). Its right
side is increasing in $n$ and exceeds $9.704$ at $10^9$. Since $K(d)$ is an
integer, it is at least ten at every larger index. P2.1 covers the finite
complement and P1 supplies the three actual solutions, whose neighbors are
10-free.

For the normalized factors, $a+1\le2a$ gives $a^2\ge n!/8$. Thus
$\log d\ge\frac12\log(n!)-\frac32\log2$, and the same upper bound
$\log d\le K(d)\vartheta(n)$ gives (2). The cutoff does not depend on rounding
the displayed decimal evaluations: $\log10>23/10$ and $\log2<1$ show that for
$n\ge10^9$ the numerator of the weaker (2) exceeds

$$
\frac{197}{10}-\frac{3}{10^9}>9\cdot2.03248.
$$

Hence its lower bound is already strictly greater than nine. This also certifies
the unnormalized cutoff in (1).

The two primes supplying the required high powers need not coincide. This is a
necessary feature of each neighbor, not a contradiction with
$\gcd(m-1,m+1)=2$. In particular, the neighbor with 2-adic valuation one must
contain an odd prime to exponent at least ten.

The general inequality (1) can be reused with another independently justified
finite endpoint. For example, its right side exceeds $16.501$ at $10^{15}$.
**If** the larger publicly reported range in P2 is added as an input, the same
argument gives the analogous 17-free classification. That sentence has P2's
extra evidence dependency; it is not part of the unconditional 10-free
classification established from the published P2.1 range.

## Relation to prior work and verification

Naciri's Theorem 1(a) classifies the 7-free case. The calculation here obtains
the displayed 10-free consequence by combining a stronger explicit prime-product
constant with the published $10^9$ search. No claim of priority is made. The
written argument was independently checked during this integration. It is not
newly kernel-verified in Lean, and the historic finite search was not rerun.

- J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime
  numbers*, Illinois Journal of Mathematics 6 (1962), Theorem 9, equation (3.32),
  p. 71. [DOI](https://doi.org/10.1215/ijm/1255631807),
  [primary scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
- B. C. Berndt and W. F. Galway, *On the Brocard–Ramanujan Diophantine Equation*
  $n!+1=m^2$, The Ramanujan Journal 4 (2000), 41–42.
  [Publisher abstract](https://link.springer.com/article/10.1023/A:1009873805276),
  [P2.1](P-problem.md).
- A. M. Naciri, *On the Brocard–Ramanujan Equation with 7-Free Integers and Prime
  Powers*, Integers 25 (2025), A71, Theorem 1(a).
  [Journal paper](https://math.colgate.edu/~integers/z71/z71.pdf).
