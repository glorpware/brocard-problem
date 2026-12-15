# Polynomial Jacobi probes and simultaneous gaps in coverage

For $n\ge4$ put $F=n!$ and $L=F+1$. A Jacobi symbol equal to $-1$ excludes a square at this index. The question is how many genuinely different tests a polynomial expression in $n$ and $F$ can provide.

### B3.12 Polynomial Jacobi reduction

**Plain statement:** A polynomial Jacobi probe specializes at the factorial value −1. A quadratic modulus just below the next square isolates at most one prime above the factorial index.

**Proof idea:** Reverse the Jacobi symbol using reciprocity and reduce the polynomial.

For $u\ne0$ let $o(u)$ be the positive odd part of $|u|$. For every $P\in\mathbb Z[X,Y]$ with $P(n,F)P(n,-1)\ne0$,

$$
\left(\frac{L}{o(P(n,F))}\right)
=\left(\frac{L}{o(P(n,-1))}\right).
$$

Both sides can be zero. Since $L\equiv1\pmod8$, quadratic reciprocity permits reversal against each odd denominator, and $(-1/L)=(2/L)=1$ restores its sign and powers of two. One now uses $P(n,F)\equiv P(n,-1)\pmod L$ and reverses again. If $P(n,-1)=0$, then $L\mid P(n,F)$; a nonzero denominator of this form has Jacobi symbol zero. This addresses a character of a composite modulus. The individual prime factors can still carry opposite nonresidue signs. [Quadratic reciprocity and its supplementary laws](https://dlmf.nist.gov/27.9)

For a polynomial depending only on $F$ with fixed nonzero evaluation at $-1$, the symbol is eventually always one. For variable $n$, let $P(n,-1)=n^2+c$, $0<n^2+c<(n+1)^2$. There is at most one prime factor $q>n$, counted with multiplicity. All factors through $n$ contribute one to the symbol. Thus the quadratic probe returns $(L/q)$ if such a prime exists, or $+1$ otherwise. A value of $-1$ certifies a nonsquare through a single outside prime, with no factorization needed to compute the symbol. A value of zero identifies a divisor of $L$; excluding a square then requires checking its valuation. This gives a concrete coverage problem for a growing set of $c$ values.

### B3.13 Simultaneous gaps for linear and quadratic probes

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 confirmed the two factorization identities and the divisibility argument. It did not open Harman's Theorem 1.1 (doi:10.1007/s00013-007-2404-z), on which the positive-density paragraph rests.

**Plain statement:** Every fixed Wilson window together with any finite set of positive fourth-power shifts misses infinitely many indices, even before taking characters.

**Proof idea:** Factor every quadratic probe on one progression of square indices and force the larger factors to be composite.

Fix $H\ge0$ and a finite set of positive integers $a$. There is an arithmetic progression of positive $s$ such that, for every sufficiently large $s$ in it, $n=2s^2$ satisfies

$$
d\mid n!\quad(1\le d\le n+H),\qquad n^2+a^4\mid n!\quad\text{for every specified }a.
$$

Consequently all these moduli give residue one, even before taking a character. At least $\gg_{H,\lbrace a\rbrace}\sqrt X$ such indices occur in $[X,2X)$. Under ordinary abc, all but finitely many are nonsolutions by E1.1. The unconditional coverage statement concerns indices, without requiring a decision on squareness.

**Proof.** The identity

$$
n^2+a^4=(n-2as+a^2)(n+2as+a^2)
$$

holds for $n=2s^2$. Force every polynomial $2s^2+j$ ($1\le j\le H$) and $2s^2+2as+a^2$ to be composite by assigning each a different fixed prime divisor and using the Chinese remainder theorem. To see that suitable distinct primes exist, write one of the polynomials as $As^2+Bs+C$ with $A,C>0$. Given the product $M$ of the primes already used, its value at $s=CMt$, divided by $C$, is $1+BMt+ACM^2t^2$. For large $t$ this exceeds one and is congruent to one modulo $M$, so it has a new prime divisor. Preserve that residue class for $s$ at this prime. Large enough values in the joint progression exceed the assigned divisors.

For large $s$, the smaller factor in the identity belongs to $[1,n]$ and the larger is composite and below $2n$. Each divides $n!$ because any composite $m\le2n$ divides $n!$ for $n\ge8$ (B3.5). If a prime divides both factors, it divides $4as$; if it did not divide $2a$, it would divide $s$ and hence $a^2$, a contradiction. At the finitely many primes $p\mid2a$, the product has valuation $O(\log n)$ while $v_p(n!)\ge\lfloor n/p\rfloor$. The whole product therefore divides $n!$. The composite $n+j$ also divide $n!$. Finally the progression of $s$ has fixed modulus, so counting it between $\sqrt{X/2}$ and $\sqrt X$ proves the lower bound.

One can similarly defeat **any single fixed positive shift $c$**, together with the fixed Wilson window. Take $n=s^2+s+c$. The identity $n^2+c=(n-s)(n+s+1)$ gives two factors on opposite sides of $n$. Force the second and the $n+j$ to be composite as above. Every prime common to $n-s=s^2+c$ and $n+s+1$ divides $2s+1$ and hence $4c+1$. These finitely many primes are again absorbed by $n!$. The argument for simultaneous fourth-power shifts does not establish a simultaneous obstruction for arbitrary different $c$.

**Positive density for the single quadratic $n^2+1$.** Unconditionally, if $H=H(X)=o(\log X)$ is nonnegative and integral, $\gg X$ actual nonsolutions in $[X,2X)$ satisfy $n^2+1\mid n!$ and $d\mid n!$ for every $d\le n+H$. Indeed Harman's Theorem 1.1 and its dyadic proof give $\gg X$ indices here with every prime dividing $n^2+1$ below $X^{9/10}$ (any fixed exponent strictly between $4/5$ and $1$ works). For these primes $v_p(n!)\ge X^{1/10}-1$, while $v_p(n^2+1)=O(\log X)$ uniformly. Remove the $O(HX/\log X)=o(X)$ indices with a prime in $(n,n+H]$ and the $O(X^{33/34})$ actual solutions as in B3.6. This density assertion uses a single quadratic modulus. [Harman, Theorem 1.1 and §2](https://doi.org/10.1007/s00013-007-2404-z) · [Composite divisibility and the published solution count](B-modular.md#b36)

### B3.14 An exact finite comparison of two families

Use $41\le n\le2000$, so every tested $n^2+c<(n+1)^2$.

| $c$ | With a prime above $n$ | Zero symbols | Negative symbols |
|---:|---:|---:|---:|
| 1 | 1586 | 0 | 795 |
| 2 | 1526 | 1 | 777 |
| 3 | 1523 | 0 | 742 |
| 5 | 1470 | 0 | 747 |
| 16 | 1470 | 1 | 711 |
| 81 | 1443 | 0 | 741 |

The six quadratic probes give a negative symbol at 1,855 of 1,960 indices. Primes in the fixed window $(n,n+8]$ give a negative symbol at 896. Combining the tests adds 1,005 indices to the window coverage, for a total of 1,901 and 59 misses. These counts concern negative symbols only. The two zeros are $(n,c,q)=(86,16,109)$ and $(448,2,3041)$; each gives $v_q(L)=1$. The comparison measures the signs at distinct indices. A quadratic probe can access primes of size $O(n^2)$; eight offsets near $n$ offer a smaller search range.

Method one updates the exact factorial and uses binary Jacobi reduction at both $n^2+c$ and $F^2+n^2+c-1$. Method two factors the small modulus, multiplies $1$ through $n$ modulo its unique surviving prime, and uses Euler's criterion there. They agree in all 11,760 cases. Reproduce with `python scripts/modular/quadratic_probe_check.py`. A new proof would require quantitative results on both the existence of a large prime factor and the factorial character at it, or an independent route for indices that all chosen probes miss.
