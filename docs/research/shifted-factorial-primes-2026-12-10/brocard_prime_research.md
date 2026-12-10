# Prime structure in the Brocard–Ramanujan problem

Research note — 10 December 2026

## Scope and principal findings

The equation is
\[
n!+1=m^2,\qquad n,m\in\mathbb Z_{>0}.
\]
The known pairs are \((4,5),(5,11),(7,71)\). This note develops the relationship with primes beyond elementary congruences. It combines examination of the supplied repository, primary literature, direct deductions, and finite exact computations.

The central issue is the simultaneous compatibility of three requirements:

1. Every prime through \(n\) occurs, with its exact factorial exponent.
2. Those prime powers divide two coprime integers of almost equal size.
3. Those integers differ by exactly one.

There are complementary ways to express this incompatibility: prime-power allocation, smooth-neighbor height, quadratic-character splitting, repeated-prime mass, Pell units, and elliptic conductors. They retain different parts of the original constraints.

The work below does not prove that no fourth solution exists. No deduction is claimed to be novel in the literature. Written arguments have been independently examined by collaborating mathematical agents, not verified in Lean during this session. The repository's existing formalization statuses describe its own recorded builds; they were not re-established here.

### Evidence map

| Finding | Logical status |
|---|---|
| Consecutive coprime prime-power factors | Exact elementary equivalence |
| Local squareness at every power of every prime at most \(n\) | Unconditional, by Hensel and the 2-adic square criterion |
| Each neighbor requires at least \((2e^{\gamma-1/2}+o(1))\sqrt n/\log n\) distinct primes | Deduction here from standard weighted prime asymptotics |
| High prime powers in both neighbors | Elementary asymptotic deduction; stronger finite classification in Naciri (2025) |
| Two factorial valuations eventually force a prime above \(n\) | Conditional on ordinary integer abc; repository E1.25 |
| Fractional two-prime depth frontier | Direct conditional extension of the same proof |
| \(d_n=1\) or \(d_n>\exp(\sqrt n)\), \(n\ge3000\) | Direct corollary of Lamzouri–Li–Soundararajan under Dirichlet GRH |
| Prime factors occurring once account for almost all logarithmic size of \(n!+1\) | Conditional on ordinary abc; repository E1.24 |
| Smooth-twin maximum of logarithmic size \(2e\sqrt B\) | Prediction conditional on the 2026 paper's stated heuristic |
| Tables and modular examples below | Finite exact computations; no unrestricted conclusion |

The ordinary abc hypothesis used here says that, for every \(\varepsilon>0\), some constant \(K_\varepsilon>0\) satisfies
\[
z\le K_\varepsilon\operatorname{rad}(xyz)^{1+\varepsilon}
\]
for coprime positive \(x+y=z\). A numerical value of \(K_\varepsilon\) is an additional datum. No stronger announced inequality from the repository is required for this note.

## 1. An exact prime-allocation problem

For \(n\ge4\), put
\[
F=n!,\quad N=F/4,\quad
a=(m-1)/2,\quad b=(m+1)/2.
\]
Then
\[
n!+1=m^2
\quad\Longleftrightarrow\quad
ab=N,\quad b=a+1.
\]
Because \(\gcd(a,b)=1\), each complete block \(p^{v_p(N)}\) belongs to exactly one neighbor.

For example,
\[
7!/4=1260=2^2\,3^2\,5\,7=(5\cdot7)(2^2\cdot3^2)=35\cdot36.
\]
The exponent of 2 here is 2. The earlier conversation's graphic displaying \(2^3\) was incorrect.

Writing \(e_p=v_p(N)\) and choosing signs \(\sigma_p\in\{-1,1\}\), the ratio of a candidate pair has
\[
\log(b/a)=\sum_{p\le n}\sigma_p e_p\log p.
\]
Adjacency requires
\[
\log(b/a)=\log(1+1/a)\sim 1/a\sim2/\sqrt{n!}.
\]

Thus the problem asks whether a signed combination of prescribed prime logarithms can achieve an extraordinarily small positive value. The exponents are fixed; only the assignments are variable. A heuristic about typical assignments does not exclude one exceptional assignment.

The total logarithmic size of \(F\) is
\[
\log F=n\log n-n+O(\log n).
\]
The logarithmic size of its radical is
\[
\log\operatorname{rad}(F)=\vartheta(n)\sim n.
\]
This difference between repeated prime powers and distinct prime support is the source of several useful arguments.

### Complete support alone does not force a prime root

Every prime divisor of a Brocard root \(m\) exceeds \(n\): a prime at most \(n\) divides \(n!\), and cannot also divide \(n!+1\).

However, no composite-root solution is known, and the preceding condition does not prove all roots prime. The earlier statement that primality is “not a necessary consequence” was too strong. The correct distinction is between an unproved necessity and a known counterexample.

The relaxed prime-support condition admits
\[
49^2-1=2400=2^5\cdot3\cdot5^2.
\]
Equivalently, \(24,25\) are consecutive 5-smooth numbers and their sum is the composite 49. This is not a Brocard solution: the exponents do not match any relevant factorial.

Dąbrowski's stronger conjecture allows arbitrary positive exponents but requires the support to be exactly the first \(k\) primes. It predicts 28 roots, including 49. Filtering that conjectured list by exact factorial valuations gives the three Brocard pairs. The stronger support-only problem should not be confused with the factorial problem. [1]

## 2. An unconditional quantitative restriction on both factors

Let \(\omega(x)\) be the number of distinct prime divisors of \(x\). Consider any divisor \(x\) of \(n!\), and set \(r=\omega(x)\). Legendre's formula gives
\[
v_p(n!)=\sum_{j\ge1}\left\lfloor n/p^j\right\rfloor
\le \frac{n}{p-1}.
\]
The function \(\log t/(t-1)\) decreases for \(t>1\). If \(p_i\) is the \(i\)-th prime,
\[
\log x
\le n\sum_{p\mid x}\frac{\log p}{p-1}
\le n\sum_{i=1}^{r}\frac{\log p_i}{p_i-1}.
\tag{2.1}
\]

The standard weighted-prime estimate is
\[
\sum_{p\le y}\frac{\log p}{p-1}
=\log y-\gamma+o(1).
\tag{2.2}
\]
For an explicit source, Axler's equations (18)–(19) give the corresponding estimate for \(\sum\log p/p\). Adding the convergent sum \(\sum\log p/[p(p-1)]\) cancels its constant to \(-\gamma\). [2]

For either \(x=m-1\) or \(x=m+1\) along any unbounded sequence of solutions,
\[
\frac{\log x}{n}
=\frac12\log n-\frac12+o(1).
\]
Equations (2.1)–(2.2) therefore imply
\[
p_r\ge\bigl(e^{\gamma-1/2}+o(1)\bigr)\sqrt n.
\]
Using \(\pi(y)\sim y/\log y\),
\[
\boxed{
\omega(m-1),\ \omega(m+1)
\ge
\bigl(2e^{\gamma-1/2}+o(1)\bigr)
\frac{\sqrt n}{\log n}.
}
\tag{2.3}
\]
The constant \(2e^{\gamma-1/2}\) is approximately \(2.16055005736\). The same conclusion holds for the normalized coprime neighbors \(a,b\).

Precisely, for every \(\eta>0\), every sufficiently large solution index satisfies the lower bound with coefficient \(2e^{\gamma-1/2}-\eta\). The asymptotic expression is not a finite numerical lower bound without controlling its error.

This deduction needs no abc or GRH. It explains why hypothetical large solutions must have substantial prime diversity on both sides. It does not use the unit gap beyond its implication for the sizes of the factors, so it does not itself eliminate balanced nonadjacent factorizations.

### Why the square-root scale appears

The total contribution from primes through \(n^\alpha\), for fixed \(0<\alpha<1\), is
\[
\sum_{p\le n^\alpha}v_p(n!)\log p
=\alpha n\log n+O(n)+o(n\log n).
\]
Each neighbor needs approximately half the logarithmic size of the factorial. The transition at \(\alpha=1/2\) is consequently natural. This is a statement about accumulated prime-power size, not about a gap between two consecutive primes.

### Exact finite version

For each listed \(n\), the computation formed all blocks of \(N=n!/4\), sorted them by their exact integer values, and found the least number whose product reaches \(\lfloor\sqrt N\rfloor\).

At a solution \(N=a(a+1)\), \(\lfloor\sqrt N\rfloor=a\). Every subset of \(k\) blocks is at most the product of the \(k\) largest blocks. Hence the following are rigorous necessary lower bounds on the number of primes in each normalized neighbor:

| \(n\) | Available primes | Minimum blocks required in each neighbor by size alone |
|---:|---:|---:|
| 7 | 4 | 2 |
| 100 | 25 | 4 |
| 1,000 | 168 | 10 |
| 10,000 | 1,229 | 26 |
| 100,000 | 9,592 | 66 |

These rows do not assert that solutions exist at the listed indices. They are necessary capacity constraints, not exclusions. The valuations were checked by both the floor-sum and base-\(p\) digit formulas, and the block product was checked against \(n!/4\).

### Both sides also need high powers

Let \(K(x)=\max_{p\mid x}v_p(x)\). Since
\[
\log x\le K(x)\vartheta(n),
\]
the same size comparison gives
\[
K(m-1),K(m+1)\ge(1/2+o(1))\log n.
\]
Thus increasing support does not avoid increasing repetitions.

Naciri's 2025 Theorem 1 establishes finite classifications under restrictions of this kind. In particular, if either \(m-1\) or \(m+1\) is 7-free, only the known three pairs remain; if either is a prime power, only \((4,5)\) remains. A new solution would therefore have a prime seventh power dividing each neighbor, potentially at different primes. The numerical classification in that paper uses Berndt–Galway's published search below \(10^9\). [3]

## 3. Why the two primes 2 and 3 already matter under abc

This is a stronger relaxation than simply testing the complete factorial partition.

Let \(a,b=a+1\) be arbitrary positive integers, set
\[
B=ab,\qquad R=\operatorname{rad}(B),\qquad E=B/R.
\]
The factor \(R\) keeps one copy of each prime; \(E\) records the extra copies.

Assuming abc,
\[
b\le K_\varepsilon R^{1+\varepsilon}.
\]
Since \(ab<b^2\),
\[
\boxed{E<K_\varepsilon^2R^{1+2\varepsilon}.}
\tag{3.1}
\]

Now require only
\[
v_2(B)\ge v_2(n!)-2,\qquad
v_3(B)\ge v_3(n!).
\tag{3.2}
\]
There is no upper bound on the height of \(a\) or on any other exponent.

Legendre's formula yields
\[
\log E
\ge
\left(\log2+\frac{\log3}{2}\right)n-O(\log n).
\]
Put
\[
S=\log2+\frac{\log3}{2}=1.242453324894\ldots.
\]

If every prime factor of \(B\) is at most \(n\), then
\[
\log R\le\vartheta(n)=n+o(n).
\]
Taking logarithms in (3.1) would give
\[
Sn-O(\log n)
<
2\log K_\varepsilon+(1+2\varepsilon)(n+o(n)).
\]
Choose a fixed \(\varepsilon>0\) with \(1+2\varepsilon<S\). This is impossible for all sufficiently large \(n\).

More generally,
\[
\boxed{P^+(B)\ge(S-o(1))n,}
\tag{3.3}
\]
where \(P^+(B)\) denotes the largest prime factor. The argument holds uniformly over all \(a\) satisfying (3.2).

This is repository E1.25, whose proof was independently examined in this research. It is conditional on abc. Its qualitative form supplies no computable numerical onset from an unspecified \(K_\varepsilon\). [R1]

### Other small-prime pairs

For a fixed set \(T\) of primes with factorial-sized exponents, the same coefficient is
\[
S_T=\sum_{p\in T}\frac{\log p}{p-1}.
\]
The only two-prime sets with \(S_T>1\) are:

| Primes | \(S_T\) |
|---|---:|
| 2 and 3 | 1.242453324894 |
| 2 and 5 | 1.095506658668 |
| 2 and 7 | 1.017465538736 |

A single prime does not cross 1 by this argument. This is a limit of the argument, not a proof that a single valuation can never give another obstruction.

### A fractional-depth frontier

Fix nonnegative constants \(\alpha,\beta\), and require only
\[
v_2(B)\ge\alpha v_2(n!)-O(1),\qquad
v_3(B)\ge\beta v_3(n!)-O(1),
\]
with fixed error bounds independent of both \(n\) and the chosen pair \((a,b)\). The preceding proof gives
\[
P^+(B)\ge
\left(\alpha\log2+\beta\frac{\log3}{2}-o(1)\right)n.
\]

Therefore, under abc,
\[
\boxed{\alpha\log2+\beta\frac{\log3}{2}>1}
\tag{3.4}
\]
eventually excludes consecutive \(n\)-smooth pairs.

Consequences of the strict inequality:

- If \(\alpha=1\), any fixed \(\beta>0.558618946111\) suffices.
- If \(\beta=1\), any fixed \(\alpha>0.650213790528\) suffices.
- If \(\alpha=\beta=t\), any fixed \(t>0.804859208764\) suffices.

At equality or below it, this argument gives no exclusion. It does not establish existence there. The accompanying plot shows an asymptotic conditional region, not finite experimental data.

### Allocation and finite exceptions

If both required powers divide the same neighbor, their product is bounded directly by \(b\), and abc can be applied with exponent \(1+\varepsilon\), rather than \(1+2\varepsilon\) in the excess inequality. This improves the dependence on an effective constant. The allocations should therefore be studied separately. Repository T1.17 develops this distinction. [R2]

The relaxed condition is strictly weaker than Brocard:
\[
224\cdot225=5(8!/4).
\]
At \(n=8\), the two required valuations occur, but the complete factorial product is wrong. Any theorem concerning only the two depths must allow its finite exceptions.

## 4. All small primes pass every local square test

Let \(L=n!+1\), \(n\ge4\).

For every odd prime \(p\le n\),
\[
L\equiv1\pmod p.
\]
For \(f(X)=X^2-L\), the root \(1\bmod p\) has derivative \(2\) invertible modulo \(p\). Hensel's lemma lifts it to a root in \(\mathbb Z_p\).

For \(p=2\), \(8\mid n!\), so \(L\equiv1\bmod8\), the criterion for an odd 2-adic unit to be a square. Thus
\[
\boxed{n!+1\text{ is a square in }\mathbb Z_p
       \text{ for every prime }p\le n.}
\tag{4.1}
\]
By the Chinese remainder theorem, it is a square modulo every integer supported on those primes. [4]

Increasing the exponent of a small-prime modulus cannot overcome this obstruction. A root modulo \(p\) can change when lifted to \(p^2\); testing only the residues \(+1\) and \(-1\) at every precision would be an invalid restriction.

This does not undermine the exact partition or lattice methods. Those require that locally compatible data come from one ordinary integer in a prescribed finite interval, with all prime exponents matched.

It is also not a failure of a local–global principle for rational squares: the primes above \(n\) have not been tested.

### Finite illustration

The attached program constructed roots modulo \(p^8\) for every prime \(p\le n\), for all \(4\le n\le40\): 292 exact checks.

For \(n=9\), these roots exist at \(2^8,3^8,5^8,7^8\). Nevertheless,
\[
9!+1\equiv2\pmod{11},
\]
and 2 is not a square modulo 11. The obstruction occurs beyond the factorial's prime support.

## 5. Prime gaps, Wilson quotients, and character signs

For \(p=n+k\) prime, Wilson gives
\[
n!(k-1)!\equiv(-1)^k\pmod p.
\]
If \(t=(k-1)!\), then
\[
n!+1\text{ is square mod }p
\quad\Longleftrightarrow\quad
t(t+(-1)^k)\text{ is square mod }p.
\tag{5.1}
\]
A prime near \(n\) creates an inexpensive test. It does not guarantee a negative result.

### Replayed examples

Direct multiplication of \(1,\ldots,n\) modulo \(p\) and the complementary Wilson product gave identical residues for every test in the following examples:

| \(n\) | First prime above \(n\) | Earlier primes with symbol \(+1\) | First prime with symbol \(-1\) | Offset |
|---:|---:|---:|---:|---:|
| 99,888 | 99,901 | 14 | 100,103 | 215 |
| 462,915 | 462,937 | 10 | 463,181 | 266 |

These reproduce existing repository examples; they are not new search records. The first already has a prime at offset 13. The delay is a run of positive quadratic characters, rather than only a large prime gap. [R3]

### The exact Wilson-quotient condition

If \(p=n+1\) is prime, define
\[
W_p=\frac{(p-1)!+1}{p}.
\]
A Brocard solution forces \(p\mid m\), and writing \(m=ps\) gives
\[
\boxed{W_p=ps^2.}
\]
Being a Wilson prime, \(p\mid W_p\), is only the first necessary condition. In particular \(v_p(W_p)\) must be odd; the remaining unit part must also fit a square.

For example,
\[
12!+1=13^2\cdot2{,}834{,}329.
\]
The last factor is prime, as checked by trial division through its square root. Thus Wilson prime 13 does not produce a solution at \(n=12\).

For a hypothetical solution at \(n>4\) with \(n+1\) prime, \(m\) would be composite, since \(n+1\mid m\) and \(m>n+1\). This is a conditional implication, not an assertion that such a solution exists.

### Why fixed windows and averages are insufficient

Arbitrarily long intervals without primes rule out any universally successful fixed-width prime window. More precisely, if \(H=o(\log X)\), the count of indices \(n\in[X,2X)\) with a prime in \((n,n+H]\) is at most
\[
H\bigl(\pi(2X+H)-\pi(X)\bigr)=o(X).
\]
Thus almost every such window contains no candidate prime at all.

Bui–Pratt–Zaharescu's unconditional \(O(X^{33/34})\) bound on solution indices ensures that almost all these misses are nonsolutions, not undiscovered squares. Their result constrains density, not the possibility of a sparse infinite sequence. [5]

For a more ambitious growing window, the missing estimate is on the moving character
\[
\left(\frac{n!+1}{p}\right),
\]
not only on the number of primes. A positive average number of negative witnesses does not give a witness for every individual \(n\).

## 6. Two squarefree kernels, two different quadratic fields

Use separate symbols:
\[
n!=D_nu_n^2,\qquad n!+1=d_nr_n^2,
\]
where \(D_n,d_n\) are positive and squarefree.

| Kernel | Prime divisors | Associated arithmetic |
|---|---|---|
| \(D_n\) from \(n!\) | All at most \(n\) | Pell equation with prescribed coordinate \(u_n\) |
| \(d_n\) from \(n!+1\) | All greater than \(n\) | Quadratic splitting field; Brocard is exactly \(d_n=1\) |

Every prime \(n/2<p\le n\) occurs once in the factorial and divides \(D_n\). Such primes ramify in \(\mathbb Q(\sqrt{D_n})\). A Brocard solution must be a Pell solution
\[
m^2-D_nu_n^2=1
\]
at the specific coordinate imposed by the factorial. The existence of infinitely many Pell solutions in a fixed field does not supply that coordinate.

On the other side, \(n!+1\equiv1\bmod8\), so \(r_n\) is odd and \(d_n\equiv1\bmod8\). When \(d_n>1\), it is the discriminant of \(\mathbb Q(\sqrt{d_n})\). For every odd prime \(p\le n\),
\[
d_nr_n^2\equiv1\pmod p
\quad\Rightarrow\quad
(d_n/p)=1.
\]
The prime 2 splits too, by \(d_n\equiv1\bmod8\). Thus every prime through \(n\) splits in this second field.

This is the precise link between prime distribution and nonsquareness: a nonsquare creates a nontrivial quadratic field in which an unusually long initial segment of primes all splits.

### A sharper GRH corollary

Assume GRH for Dirichlet \(L\)-functions. Then for \(n\ge3000\),
\[
\boxed{d_n=1\quad\text{or}\quad d_n>\exp(\sqrt n).}
\tag{6.1}
\]

Proof. Suppose \(d=d_n>1\). Its prime factors exceed \(n\), so \(d>n\ge3000\). Since \(d\equiv1\bmod8\), its quadratic character is nonprincipal, and its kernel is a proper subgroup of the units modulo \(d\).

If \((\log d)^2\le n\), no prime below \((\log d)^2\) divides \(d\). Theorem 1.1(2) of Lamzouri–Li–Soundararajan then gives a prime \(\ell\le(\log d)^2\le n\) outside that subgroup, contradicting the splitting of every prime through \(n\). [6]

This is a direct conditional refinement of the repository's \(\exp(\sqrt{n/3})\) bound. No originality is claimed. It gives a gap between the trivial squarefree part and a nontrivial one; it does not exclude the value 1.

The corrected arXiv v3 is the version used. Its asymptotic Theorem 1.2 has the corrected constant 0.8. Older drafts give obsolete constants; Theorem 1.1 used above is unaffected.

### A witness bound that must not be used circularly

Under GRH, if \(L=n!+1\) is already assumed nonsquare, the nonprincipal Jacobi character modulo \(L\) and Bach's subgroup bound provide a prime
\[
n<p\le3(\log L)^2,\qquad (L/p)=-1.
\]
The scale is \(O(n^2(\log n)^2)\).

This is an efficient existence bound for a certificate conditional on nonsquareness. It is not a proof of nonsquareness for all \(n>7\). Nonprincipality is exactly the missing condition.

Using only the primitive character of \(d_n\) introduces another subtlety: an inert prime can divide the square cofactor \(r_n\), giving \(L\equiv0\bmod p\). Using the unit group modulo \(L\) avoids that issue by requiring \(p\nmid L\).

## 7. Under abc, simple prime factors dominate the shifted factorial

The previous section looks at the squarefree part as either 1 or nontrivial. Ordinary abc predicts much more.

Put \(L=n!+1\), and decompose
\[
L=UV,
\]
where \(U\) is the product of the primes occurring exactly once in \(L\), and \(V\) contains the full powers of all primes occurring at least twice.

Applying abc to \(1+n!=L\) gives
\[
\operatorname{rad}(L)
\ge \frac{(L/K_\varepsilon)^{1/(1+\varepsilon)}}{\prod_{p\le n}p}.
\]
For each repeated factor \(p^e\), \(e\ge2\) implies \(e\le2(e-1)\), so
\[
V\le\left(\frac{L}{\operatorname{rad}(L)}\right)^2
\le K_\varepsilon^{2/(1+\varepsilon)}
\left(\prod_{p\le n}p\right)^2
L^{2\varepsilon/(1+\varepsilon)}.
\]
Since \(\vartheta(n)=o(\log L)\), taking \(n\to\infty\) with \(\varepsilon\) fixed and only then \(\varepsilon\to0\) yields
\[
\boxed{\frac{\log U}{\log L}\to1,\qquad
       \frac{\log V}{\log L}\to0.}
\tag{7.1}
\]
This is the argument recorded in repository E1.24. It is conditional and has no practical numerical onset without further information. [R4]

In particular, \(\log d_n/\log L\to1\). A Brocard solution would have \(U=1,d_n=1\), so it is incompatible with the eventual conclusion.

The statement concerns logarithmic size, not the number of prime factors. It permits only a few primes to carry most of the size, and it does not say that every sufficiently large \(L\) is squarefree.

There is also a location consequence. The total logarithmic weight of all primes through \(y\) is \(\vartheta(y)\sim y\). Hence at least one prime occurring exactly once must eventually exceed
\[
(1-o(1))\log L=(1-o(1))n\log n.
\]
A single such prime would certify nonsquareness via its odd valuation. Locating a simple prime is therefore a different research target from locating a quadratic nonresidue prime.

## 8. Smooth-neighbor height and current research

Let \(H(B)\) be the largest lower member of a pair of consecutive positive \(B\)-smooth integers.

Størmer's theorem establishes \(H(B)<\infty\) for each fixed \(B\). The modern Pell and computational perspective is described by Conrey–Holmstrom–McLaughlin. The prime set grows with \(n\), so fixed-\(B\) finiteness does not itself settle Brocard. [7]

Brocard requires
\[
H(n)\ge\frac{\sqrt{n!+1}-1}{2},
\]
so
\[
\log H(n)\ge\tfrac12n\log n-\tfrac12n+O(\log n)
\]
along solution indices.

Under abc,
\[
H(B)+1\le K_\varepsilon
\left(\prod_{p\le B}p\right)^{1+\varepsilon},
\]
and therefore
\[
\log H(B)\le(1+\varepsilon)B+o(B)+\log K_\varepsilon.
\]
That scale is enough for conditional finiteness.

### The recent lattice connection

Mulder–Sterner–van Woerden's paper, published 21 November 2026, develops searches for large smooth twins using short vectors in lattices constructed from prime logarithms. Its Theorem 1.1 explicitly assumes Heuristic 3.1 and predicts
\[
\log H(B)\sim2e\sqrt B.
\]
The authors distinguish proved optimality through \(B=100\) from heuristic larger catalogues and records. [8]

At \(B=n\), compare the three scales:

| Scale | Meaning |
|---|---|
| \(\tfrac12n\log n\) | Required logarithmic size of a Brocard neighbor |
| \(O(n)\) | Upper scale supplied by ordinary abc |
| \(2e\sqrt n\) | Recent heuristic prediction for the largest smooth twin |

The heuristic separation is substantial, but an asymptotic prediction cannot supply a theorem or a finite cutoff. It may inform where to search for a stronger argument.

It would also settle a broader issue that the basic abc comparison does not settle: complete initial prime support requires logarithmic height at least \(\tfrac12 B+o(B)\). This is compatible with an \(O(B)\) upper bound but incompatible with an \(O(\sqrt B)\) upper bound. That helps explain why Dąbrowski's support-only problem is stronger than the factorial one.

### How far an unconditional generic estimate reaches

Pasten's Corollary 1.5 gives
\[
P^+(xy(x+y))
\gg\frac{(\log\log y)^2}{\log\log\log y}
\]
for coprime positive \(x<y\). Taking \(x=1,y=a\), and inserting Brocard-sized \(a\), gives only
\[
P^+(a(a+1))
\gg\frac{(\log n)^2}{\log\log n}.
\]
This is far below \(n\), and so is compatible with factorial smoothness. The comparison identifies a concrete gap between a verified unconditional bound and the bound needed here. It does not assert that this paper is the last word on all possible specialized bounds. [9]

## 9. Two further structural routes

### Pell units and simultaneous local orders

Write \(n!=D u^2\). If a Brocard solution is the \(k\)-th power of the fundamental positive integral norm-one unit, its coordinate and height bound the possible \(k\).

For any verified positive integral norm-one global unit \(\gamma=x+y\sqrt D\), consider its order modulo a prime power after quotienting by scalar units. If \(s\mid u\), a solution requires that scalar order to divide \(k\). Indeed, if \(\varepsilon\) is the fundamental positive norm-one unit, write \(\gamma=\varepsilon^j\). Then \(\gamma^k=(\varepsilon^k)^j=(m+u\sqrt D)^j\) is scalar modulo \(s\). The candidate need not itself be a power of \(\gamma\). Combining orders at different primes can be stronger than either one separately.

For \(n=10\), \(10!=7\cdot720^2\), and the unit \(8+3\sqrt7\) has scalar orders 2 modulo 16 and 3 modulo 9. A simple height bound gives \(k\le4\), but their least common multiple is 6. This excludes the index. The attached program checks the ring orders and the height comparison exactly.

Repository A6.37–A6.39 connects these orders to the factorial depths at 2 and 3 and to class numbers of quadratic orders. A local unit chosen without a global lift is not an admissible replacement. The missing uniform step is a global unit whose local orders contradict the height bound at every remaining index. [R5]

### The same shifted kernel appears in elliptic conductors

For \(n\ge8\), put \(N=n!/4\), \(n!+1=dr^2\), and
\[
j_n=256(N+1)^3/N^2.
\]
Repository E3.1 gives the minimum conductor among rational elliptic curves with this \(j\) as
\[
\left(\prod_{p\le n}p\right)d^2.
\]
One model is obtained from
\[
y^2=x^3+drx^2+Nd\,x.
\]
Its quadratic factor has discriminant \(d\), so its full 2-torsion is defined over \(\mathbb Q(\sqrt d)\). After integral normalization its invariants are
\[
c_4=d(N+1),\qquad
\Delta=N^2d^3/256.
\]

At primes through \(n\) the model has multiplicative reduction; each prime of \(d\) is above \(n\) and contributes an additional conductor factor \(q^2\). The repository supplies the local minimality and twisting argument for the minimum.

This is a written repository result, not a conductor theorem formally rebuilt in this session. It reformulates Brocard as the existence of a curve in a specified family with no bad prime above \(n\). Factoring \(n!+1\) to compute \(d\) first would merely solve the original square test by another route; a useful advance would force an extra bad prime independently. [R6]

## 10. Concrete research targets

### A. Make the two-prime obstruction effective

For arbitrary consecutive \(n\)-smooth \(a,b\), define
\[
T_{2,3}(a,b)
=(v_2(ab)-1)\log2+(v_3(ab)-1)\log3.
\]
A Brocard pair requires
\[
T_{2,3}(a,b)
\ge Sn-2\log n-4\log2-2\log3.
\]
For \(n\ge100001\), this is greater than \(1.2421n\).

A sufficient research target is therefore:
\[
T_{2,3}(a,b)\le1.2421n
\]
for every consecutive \(n\)-smooth pair and all \(n\ge100001\). Together with the repository's recorded certified range through 100000, this would give the classification.

This is a proposed estimate, not an established theorem. It is broader than Brocard because it drops the height and all other prescribed exponents. It should be split by allocation of the two powers and checked against finite counterexamples.

### B. Preserve the exact exponent vector in a certified lattice problem

For \(N=\prod p^{e_p}\), the unknowns are binary allocations, not arbitrary exponents. Research should combine:

- exact block sizes and the support bounds in Section 2;
- congruences encoding consecutive factors;
- the very narrow logarithmic interval corresponding to gap one;
- a certificate that covers every binary allocation.

Lattice reduction can find useful bases and certificates, but lack of a short vector in a heuristic search is not a proof. The repository's R3.23 interval certificate gives an existing example of a successful exact-verification design. [R7]

A further theorem must control a family of such lattices uniformly, or connect a finite certificate range to an effective analytic bound. A statement about typical shortest vectors does not handle exceptional indices.

### C. Control witness failures, rather than only the mean count

Define
\[
R(n,H)=\#\{n<p\le n+H:p\nmid n!+1\},
\]
\[
S(n,H)=\sum_{n<p\le n+H}\left(\frac{n!+1}{p}\right).
\]
Then the number of negative witnesses is exactly
\[
N_-(n,H)=\frac{R(n,H)-S(n,H)}2.
\]
A pointwise bound \(S(n,H)<R(n,H)\) would exclude the index. Prime-gap information addresses availability in \(R\), not the necessary character cancellation in \(S\).

Correlations and second moments can quantify failures in growing windows. They constitute progress, but a remaining exceptional set still needs another argument.

### D. Seek one simple prime factor uniformly

An effective theorem guaranteeing a prime \(q\) with \(v_q(n!+1)=1\) beyond a manageable cutoff would suffice. This is weaker than controlling the entire factorization, but much stronger than finding a large prime divisor of unspecified multiplicity.

The abc mass theorem explains why this target is natural. It does not currently make it unconditional or supply a practical constant.

### E. Use finite computations to separate three failure modes

For every attempted exclusion, record whether the obstacle is:

1. missing candidate primes in the chosen window;
2. candidate primes all returning nonnegative quadratic characters;
3. surviving prime allocations despite size and congruence constraints.

These correspond to distinct mathematical problems and should not be aggregated into a single numerical success rate.

## 11. Reproduction and limits

The accompanying Python script uses the standard library for arithmetic. It produces:

- exact support-capacity rows;
- modular witness replays by two different factorial calculations;
- 292 local square checks;
- the Wilson-13 factorization and its simple-prime certificate;
- the \(n=10\) combined Pell-order example;
- numerical coefficients for the conditional depth frontier.

To run:
~~~bash
python reproduce.py --output-dir results
~~~

To regenerate the plot, install matplotlib and numpy in an appropriate environment and add:
~~~bash
python reproduce.py --output-dir results --plot
~~~

No repository branch was modified. No Lean build was run. No new exhaustive search bound or new global theorem is asserted. The support and GRH refinements are direct deductions with proofs supplied above; a literature novelty claim would need a separate systematic review.

## Primary references

[1] A. Dąbrowski, “On the Brocard–Ramanujan problem and generalizations,” Colloquium Mathematicum 126 (2012).
https://www.impan.pl/shop/publication/transaction/download/product/87889
https://doi.org/10.4064/cm126-1-7

[2] C. Axler, “Effective estimates for some functions defined over primes,” Integers 24 (2024), A34; especially p. 5, equations (18)–(19).
https://math.colgate.edu/~integers/y34/y34.pdf

[3] A. Makki Naciri, “On the Brocard–Ramanujan equation with 7-free integers and prime powers,” Integers 25 (2025), A71, Theorem 1.
https://math.colgate.edu/~integers/z71/z71.pdf

[4] K. Conrad, “Hensel's Lemma,” author lecture notes.
https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf

[5] H. M. Bui, K. Pratt, A. Zaharescu, “Power savings for counting solutions to polynomial-factorial equations,” Advances in Mathematics 422 (2023), 109021.
https://arxiv.org/abs/2204.08423
https://doi.org/10.1016/j.aim.2023.109021

[6] Y. Lamzouri, X. Li, K. Soundararajan, “Conditional bounds for the least quadratic non-residue and related problems,” corrected arXiv version 3; Theorem 1.1(2).
https://arxiv.org/html/1309.3595v3

[7] J. B. Conrey, M. A. Holmstrom, T. L. McLaughlin, “Smooth neighbors.”
https://arxiv.org/pdf/1212.5161
https://doi.org/10.1080/10586458.2013.768483

[8] E. Mulder, B. Sterner, W. van Woerden, “Large smooth twins from short lattice vectors,” Research in Number Theory 12, 115, published 21 November 2026. Theorem 1.1 explicitly assumes Heuristic 3.1.
https://link.springer.com/article/10.1007/s40993-026-00821-3

[9] H. Pasten, “The largest prime factor of \(n^2+1\) and improvements on subexponential ABC,” Corollary 1.5.
https://arxiv.org/html/2312.03566v1

## Repository sources examined

[R1] Two-prime excess argument:
https://github.com/glorpware/brocard-problem/blob/main/branches/E-two-prime-obstruction.md

[R2] Allocation and prescribed smooth neighbors:
https://github.com/glorpware/brocard-problem/blob/main/branches/T-depth-allocation.md
https://github.com/glorpware/brocard-problem/blob/main/docs/prescribed-smooth-neighbours.md

[R3] Modular witnesses and scale:
https://github.com/glorpware/brocard-problem/blob/main/branches/B-modular.md
https://github.com/glorpware/brocard-problem/blob/main/branches/B-witness-scales.md

[R4] Simple-prime mass and explicit conditional formulations:
https://github.com/glorpware/brocard-problem/blob/main/branches/E-conditional-abc.md

[R5] Local orders of global Pell units:
https://github.com/glorpware/brocard-problem/blob/main/branches/A-pell-order-witnesses.md

[R6] Elliptic conductor construction:
https://github.com/glorpware/brocard-problem/blob/main/branches/E-factorial-conductors.md

[R7] Prime-prefix roots and lattice certificates:
https://github.com/glorpware/brocard-problem/blob/main/branches/R-prime-prefix-roots.md

General synthesis and arithmetic:
https://github.com/glorpware/brocard-problem/blob/main/docs/conditional-synthesis.md
https://github.com/glorpware/brocard-problem/blob/main/branches/A-arithmetic.md

