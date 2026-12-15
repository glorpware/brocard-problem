# A11 — Joint prime support of dyadic factorial kernels

This continuation studies the squarefree kernels of
$n!, (2n)!, \ldots, (2^{s-1}n)!$. It proves statements about their
joint prime support, with explicit constants and finite error bounds. It does
not assume independence of the parity patterns and does not infer a Brocard
exclusion from a support estimate.

**Verification:** the written arguments in Sections 2–7, and those of the two
proof notes named below, were refereed on 2026-12-09 by a fresh Claude agent
(recorded in the claims database). They have `derived` status. No person has
checked them. The Lean arithmetic lemmas A11.6–A11.12 are `formalized`: the
full project build and axiom audit passed on 2026-12-09 (Lean 4.24.0, pinned
Mathlib; only `propext`, `Classical.choice` and `Quot.sound`). The analytic
theorems below are not thereby Lean-verified. The finite computation A11.21
and its reproduction command are recorded in Section 9.

Three proofs are in separate notes: A11.3 in the
[block-mass note](../docs/research/A11-block-mass.md), and A11.19 and A11.20
in the [growing-profile note](../docs/research/A11-growing-profiles.md).
No novelty claim is made. Ordinary integer abc is the repository's standing
hypothesis, but none of the arguments in this continuation needs it.

## 1. Scope, notation, and the published analytic input

For a positive integer $m$, let

$$
\operatorname{sf}(m)=\prod_{\substack{p\ {\rm prime}\cr v_p(m)\ {\rm odd}}}p,
\qquad D_n=\operatorname{sf}(n!).
$$

Fix an integer $s\ge1$ and write

$$
A=2^{s-1},\qquad q=2^s=2A,\qquad T=An.
$$

The increasing-order parity profile of a prime is

$$
\varepsilon(p;n,s)=
\bigl(v_p(n!)\bmod2,\ v_p((2n)!)\bmod2,\ldots,
v_p((An)!)\bmod2\bigr).
$$

Encode a binary profile $\varepsilon=(\varepsilon_0,\ldots,\varepsilon_{s-1})$
by

$$
r(\varepsilon)=\sum_{i=0}^{s-1}\varepsilon_i2^{s-1-i},
\qquad 0\le r<q.
$$

Thus the smallest factorial supplies the most significant bit. A Lean
statement that instead lists $T!, (T/2)!,\ldots$ uses the reverse coordinate
order, with the same integer $r$.

For a real cutoff $0<\lambda\le A$, define the logarithmic support weight

$$
W_{s,r}(n;\lambda)=
\sum_{\substack{p\le\lambda n\cr r(\varepsilon(p;n,s))=r}}\log p.
\tag{1}
$$

The **restricted universe** is $\lambda=1$, consisting of the primes up to
the smallest factorial index. The **full universe** is $\lambda=A$, consisting
of the primes up to the largest index. Both conventions are useful; their
constants are different. The all-zero profile counts primes whose valuations
in all the listed factorials are even. It must not be discarded from the
partition of a prime universe.

We use

$$
\theta(x)=\sum_{p\le x}\log p,\qquad \theta(x)=0\quad(0\le x<2).
$$

The published analytic input is J. Barkley Rosser and Lowell Schoenfeld,
*Approximate formulas for some functions of prime numbers*, Illinois Journal
of Mathematics **6** (1962), 64–94,
[DOI](https://doi.org/10.1215/ijm/1255631807).
The statements on printed page 71 were read from the rendered original paper:
Theorem 9, equation (3.32), gives $\theta(x)<Cx$ for $x>0$, with
$C=1.01624$; Theorem 11, equations (3.33)–(3.34), gives, for $x\ge2$,

$$
|\theta(x)-x|<x\epsilon(x),\qquad
\epsilon(x)=\sqrt{\log x}\exp\left(-\sqrt{\frac{\log x}{R}}\right),
\qquad
R=\frac{515}{(\sqrt{546}-\sqrt{322})^2}.
\tag{2}
$$

In particular $\theta(x)/x\to1$. We use these established bounds for a
transparent error calculation; no claim that they are the sharpest available
estimates is needed. The fixed $s$ limits below need only $\theta(x)\sim x$.

## 2. Exact quotient cells and the small-prime correction

### 2.1 Binary digits above the square-root cutoff

**Statement.** If $p^2>T$, then

$$
r(\varepsilon(p;n,s))=
\left\lfloor\frac{T}{p}\right\rfloor\bmod q.
\tag{3}
$$

**Proof.** Legendre's formula has only its first term for every factorial
index $2^i n\le T$:

$$
v_p((2^i n)!)=\left\lfloor\frac{2^i n}{p}\right\rfloor.
$$

If $k=\lfloor T/p\rfloor$, then, for $0\le i<s$,

$$
\left\lfloor\frac{2^i n}{p}\right\rfloor
=\left\lfloor\frac{k}{2^{s-1-i}}\right\rfloor.
$$

Taking parity reads bit $s-1-i$ of $k$. The first $s$ bits of $k$ encode
$k\bmod 2^s$, proving (3). The strict hypothesis $p^2>T$ is important:
at or below the cutoff the higher terms in Legendre's formula may change
the profile. ∎

### 2.2 An exact formula valid before taking a limit

Put

$$
u_k=\min(\lambda n,T/k),\qquad
\ell_k=\min(\lambda n,T/(k+1)),\qquad k\ge1.
$$

Define the quotient-model sum

$$
Q_{s,r}(n;\lambda)=
\sum_{\substack{k\ge1\cr k\equiv r\pmod q}}
\bigl(\theta(u_k)-\theta(\ell_k)\bigr).
\tag{4}
$$

The sum is finite in effect: both terms vanish once $k>T/2$.
The interval is $(T/(k+1),T/k]$, with its lower endpoint excluded and upper
endpoint included. These endpoint conventions exactly express
$\lfloor T/p\rfloor=k$, including when an endpoint itself is prime.

Let $b=\min(\lambda n,\sqrt T)$. Then

$$
W_{s,r}(n;\lambda)=Q_{s,r}(n;\lambda)+\Delta_{s,r}(n;\lambda),
\tag{5}
$$

where the correction is explicitly

$$
\Delta_{s,r}(n;\lambda)=
\sum_{p\le b}
\left(
\mathbf1_{\lbrace r(\varepsilon(p;n,s))=r\rbrace}
{}-
\mathbf1_{\lbrace\lfloor T/p\rfloor\equiv r\pmod q\rbrace}
\right)\log p.
\tag{6}
$$

Consequently

$$
|\Delta_{s,r}(n;\lambda)|\le\theta(b)
\le C\sqrt{An}.
\tag{7}
$$

There is a single copy of $\theta(b)$ in this bound: the difference of the
two indicators has absolute value at most one. Formulas (4)–(7) are exact
finite identities and inequalities; their content is stronger than an
asymptotic floor approximation.

## 3. Fixed-dimensional support laws

For $0<\lambda\le A$ define

$$
C_{s,r}(\lambda)=
\sum_{\substack{k\ge1\cr k\equiv r\pmod q}}
\left(
\min(\lambda,A/k)-\min(\lambda,A/(k+1))
\right).
\tag{8}
$$

All summands are nonnegative. They form a subseries of a telescoping series
with total $\lambda$, so the definition converges absolutely and

$$
\sum_{r=0}^{q-1}C_{s,r}(\lambda)=\lambda.
\tag{9}
$$

### 3.1 The support theorem

**Statement.** For every fixed $s\ge1$, fixed $0<\lambda\le A$, and
$0\le r<q$,

$$
W_{s,r}(n;\lambda)
=C_{s,r}(\lambda)n+o(n)
\qquad(n\to\infty).
\tag{10}
$$

Every coefficient in (8) is positive.

**Proof.** Retain first the finitely many cells $1\le k<K$ in (4).
For any fixed nonnegative $a$, $\theta(an)/n\to a$; this includes $a=0$.
The prime number theorem therefore replaces each endpoint by its multiple
of $n$ and gives the corresponding finite partial sum of (8).

Every omitted cell has $p\le T/K=An/K$. The omitted actual weight is at most
$\theta(An/K)$, and the omitted coefficient is at most $A/K$. For fixed $K$
the upper limit of the actual tail divided by $n$ is at most $A/K$.
The error (7), divided by $n$, tends to zero because $A$ is fixed.
Now let $K\to\infty$. This proves (10) without interchanging an uncontrolled
infinite sum and a limit.

For positivity, choose any $k>A/\lambda$ in the residue class $r\bmod q$.
The corresponding term in (8) is
$A(1/k-1/(k+1))>0$. ∎

The limits concern the prime-support measure $\log p$. They do not establish
the complete-block mass assertion A11.3, which uses
$v_p(n!)\log p$ and a total mass of order $n\log n$. The separate
[block-mass proof](../docs/research/A11-block-mass.md) establishes that
fixed $s$ assertion by a weighted Fourier argument.

### 3.2 Restricted and full formulas

Write

$$
c_{s,r}=C_{s,r}(1),\qquad d_{s,r}=C_{s,r}(A).
$$

For the restricted universe, let

$$
k_0=
\begin{cases}
r,& A\le r<2A,\\
2A+r,& 0\le r<A.
\end{cases}
\tag{11}
$$

This is the least integer $k\ge A$ in the residue class $r\bmod q$.
Then

$$
c_{s,r}
=A\sum_{j=0}^{\infty}
\frac{1}{(k_0+qj)(k_0+qj+1)}.
\tag{12}
$$

For the full universe use instead $k_0=r$ if $r>0$, and $k_0=q$ if $r=0$,
in the same series. In particular,

$$
\sum_r c_{s,r}=1,\qquad \sum_r d_{s,r}=A.
\tag{13}
$$

The relationship between the conventions is especially simple:

$$
d_{s,r}-c_{s,r}=
\begin{cases}
A/(r(r+1)),&1\le r<A,\\
0,&r=0\text{ or }A\le r<2A.
\end{cases}
\tag{14}
$$

Only the single cell $k=r<A$ is removed by restricting primes to $p\le n$.
For $n\ge A$, formula (14) has an exact finite precursor: the difference
between the corresponding weights is
$\theta(An/r)-\theta(An/(r+1))$ in the first case and zero otherwise.
Indeed every prime $p>n$ then satisfies $p^2>An$, so no small-prime
correction occurs in the removed cells.

### 3.3 Finite rational enclosures for every coefficient

For either series (12), let its first $J\ge1$ terms have sum $P_J$, and put
$K=k_0+qJ$. Then

$$
P_J+\frac{1}{2K}
\le
A\sum_{j=0}^{\infty}
\frac{1}{(k_0+qj)(k_0+qj+1)}
\le
P_J+\frac{1}{2(K-q+1)}.
\tag{15}
$$

Thus exact rational arithmetic gives a certified enclosure, without numerical
evaluation of a logarithm, a trigonometric constant, or an infinite sum.
Its width is exactly

$$
\frac{q-1}{2K(K-q+1)}.
\tag{16}
$$

**Proof.** For each remaining $k=K+qj$,

$$
\frac1{k(k+q)}
\le\frac1{k(k+1)}
\le\frac1{(k-q+1)(k+1)}.
$$

The lower and upper bounding sums telescope because

$$
\frac1{k(k+q)}=\frac1q\left(\frac1k-\frac1{k+q}\right),
\quad
\frac1{(k-q+1)(k+1)}
=\frac1q\left(\frac1{k-q+1}-\frac1{k+1}\right).
$$

Multiplying by $A=q/2$ proves (15). All denominators in the upper bound
are positive because $J\ge1$. ∎

The lower comparison also works with no terms removed. Since the restricted
first index satisfies $k_0\le3A-1$ and $q>1$, it gives the useful uniform bound

$$
c_{s,r}>\frac1{2k_0}\ge\frac1{2(3A-1)}>\frac1{6A}.
\tag{17}
$$

An equivalent integral representation, obtained by integrating the
nonnegative geometric series term by term, is

$$
A\sum_{j\ge0}\frac1{(k_0+qj)(k_0+qj+1)}
=A\int_0^1\frac{x^{k_0-1}(1-x)}{1-x^q}\thinspace dx.
\tag{18}
$$

This is convenient for symbolic evaluation at small $s$. Formula (15) is
preferable when the goal is a purely rational finite certificate.

## 4. The one-factorial and two-factorial constants

For $s=1$, the odd and even profile constants are

$$
c_{1,1}=\log2,\qquad c_{1,0}=1-\log2.
\tag{19}
$$

In particular $\log D_n\sim n\log2$.

For $s=2$, the profile notation in the following table is
$(v_p(n!)\bmod2,v_p((2n)!)\bmod2)$:

| Profile | Restricted coefficient $c_{2,r}$, primes $p\le n$ | Full coefficient $d_{2,r}$, primes $p\le2n$ |
|---|---|---|
| $00$ | $2-\pi/4-\tfrac32\log2$ | $2-\pi/4-\tfrac32\log2$ |
| $01$ | $\pi/4+\tfrac12\log2-1$ | $\pi/4+\tfrac12\log2$ |
| $10$ | $\pi/4-\tfrac12\log2$ | $\pi/4-\tfrac12\log2$ |
| $11$ | $\tfrac32\log2-\pi/4$ | $\tfrac32\log2-\pi/4$ |

The restricted coefficients are approximately
$(0.1748810658,0.1319717537,0.4388245731,0.2543226074)$.
These decimal displays are explanatory; (15) provides rational enclosures.

**Evaluation.** In (18), $A=2,q=4$, and
$(1-x)/(1-x^4)=1/((1+x)(1+x^2))$. For the full profile $11$ the first
index is $k_0=3$, and

$$
\frac{2x^2}{(1+x)(1+x^2)}
=\frac1{1+x}+\frac{x-1}{1+x^2}.
$$

Integration gives $\tfrac32\log2-\pi/4$. For full profiles $10$ and $01$,
respectively, use

$$
\frac{2x}{(1+x)(1+x^2)}
=-\frac1{1+x}+\frac{x+1}{1+x^2},
$$

$$
\frac{2}{(1+x)(1+x^2)}
=\frac1{1+x}+\frac{1-x}{1+x^2}.
$$

The full $00$ coefficient follows by subtracting the other three from $2$.
Restricting to $p\le n$ subtracts the cell $k=1$ of coefficient one from
$01$, and changes no other profile. The $s=1$ formulas follow from
$\int_0^1(1+x)^{-1}dx=\log2$ and the sum-to-one identity. ∎

### 4.1 The precise fixed-dimensional part of A11.4

A prime divides $\gcd(D_n,D_{2n})$ exactly when its profile is $11$.
Such a prime is already at most $n$. Therefore

$$
\log\gcd(D_n,D_{2n})
=\left(\frac32\log2-\frac\pi4\right)n+o(n).
\tag{20}
$$

One can obtain (20) directly from the cells

$$
\frac np\in[2j+3/2,2j+2),\qquad j\ge0,
$$

whose coefficient sum is
$\sum_{j\ge0}(1/(2j+3/2)-1/(2j+2))$.

At the starting commit, A11.4 also contained a clause about all $2^s$ profiles
occurring when $s$ grows with $n$. This continuation separates that clause
into A11.19. Equation (20) proves no such clause.
Its proof uses two fixed coordinates. Growing-profile realization requires
its own quantifiers and prime-interval input; see the separate continuation
on that topic. Section 6 below proves a different, weaker-range
growing-dimensional statement about the entire mass distribution.

### 4.2 Consequences for gcd, lcm, and a consecutive product

Using (19) at $n$ and $2n$, and (20), gives

$$
\log\operatorname{lcm}(D_n,D_{2n})
=\left(\frac32\log2+\frac\pi4\right)n+o(n).
\tag{21}
$$

For the product of consecutive integers
$P_n=(n+1)(n+2)\cdots(2n)=(2n)!/n!$, valuation parity gives the exact identity

$$
\operatorname{sf}(P_n)
=\frac{D_nD_{2n}}{\gcd(D_n,D_{2n})^2}.
\tag{22}
$$

Indeed subtracting exponents and adding exponents agree modulo two.
Consequently the logarithmic size of its squarefree kernel is

$$
\log\operatorname{sf}(P_n)=\frac{\pi}{2}n+o(n).
\tag{23}
$$

This quantifies a feature of a long consecutive product. It is not a
classification of products that are squares, and no new Brocard exclusion
is inferred from it.

### 4.3 Marginalization and scaling checks

For $s\ge2$ and $0\le t<2^{s-1}$, merging the two possible last bits yields
the exact identity

$$
W_{s,2t}(n;1)+W_{s,2t+1}(n;1)=W_{s-1,t}(n;1).
\tag{24}
$$

Hence $c_{s,2t}+c_{s,2t+1}=c_{s-1,t}$. More generally, summing over any
unspecified coordinates gives the corresponding joint-support weight.
The cutoff convention must be retained when taking these marginals.

For any fixed positive integer $b$, replacing $n$ by $bn$ multiplies the
leading weight by $b$:

$$
W_{s,r}(bn;\lambda)=b\thinspace C_{s,r}(\lambda)n+o(n).
\tag{25}
$$

For example (23) at the scale $bn$ has coefficient $b\pi/2$.

## 5. Explicit transfer from a theta-error estimate

### 5.1 A finite endpoint formula with no hidden asymptotic constant

Suppose a nonnegative function $E$ satisfies
$|\theta(x)-x|\le E(x)$ at the endpoints used below. For an integer $K\ge1$,
let $C_{s,r}^{<K}(\lambda)$ be (8) restricted to $k<K$. Equations (4)–(7)
and the tail bound give

$$
\begin{split}
|W_{s,r}(n;\lambda)-nC_{s,r}(\lambda)|
\le{}&
\theta(\min(\lambda n,\sqrt{An}))\\
&+\sum_{\substack{1\le k<K\cr k\equiv r\pmod q\cr u_k>\ell_k}}
\bigl(E(u_k)+E(\ell_k)\bigr)\\
&+\theta(\min(\lambda n,An/K))
+n\min(\lambda,A/K).
\end{split}
\tag{26}
$$

All quantities are explicit and finite. The first term accounts for the
failure of the single-floor valuation model at small primes. The second
accounts for the prime-counting discrepancy at retained endpoints.
The final two terms bound the actual and predicted tails. A tighter
coefficient-tail bound from (15) can replace the last term when convenient.

For example (2) permits
$E(x)=x\epsilon(x)$ for $x\ge2$, and $E(x)=x$ for $0\le x<2$.
Equation (26) then gives an unconditional numerical error bound after the
elementary functions and any retained prime sums are evaluated rigorously.
Floating-point evaluation without an enclosure is not a certificate.

### 5.2 A uniform bound for the restricted universe

**Statement.** Let $n,s\ge1$, and let $M\ge2$ be an integer. Suppose
$\theta(x)\le Cx$ for $x>0$ and

$$
|\theta(x)-x|\le\delta x
\quad\hbox{for all } n/M\le x\le n.
\tag{27}
$$

Then, simultaneously for every $0\le r<2A$,

$$
\left|\frac{W_{s,r}(n;1)}n-c_{s,r}\right|
\le
C\sqrt{\frac An}
+\delta(2+\log M)
+\frac{C+1}{M}.
\tag{28}
$$

Combining with (17) gives the relative bound

$$
\left|\frac{W_{s,r}(n;1)}{nc_{s,r}}-1\right|
<
6A\left(
C\sqrt{\frac An}
+\delta(2+\log M)
+\frac{C+1}{M}
\right).
\tag{29}
$$

**Proof.** In (26), take $\lambda=1$ and $K=AM$. Only cells $k\ge A$
have nonzero clipped length. For retained such cells, their endpoints are
$An/k$ and $An/(k+1)$, both between $n/M$ and $n$.
Their total endpoint error is at most

$$
2\delta An
\sum_{\substack{A\le k<AM\cr k\equiv r\pmod{2A}}}\frac1k.
$$

If the sum is nonempty, its first term is at most $1/A$. For subsequent
terms the decreasing-function integral bound on the arithmetic progression
of step $2A$ gives

$$
\sum_{\substack{A\le k<AM\cr k\equiv r\pmod{2A}}}\frac1k
\le\frac1A+\frac{\log M}{2A}.
$$

The same bound holds for an empty sum. The endpoint contribution is therefore
at most $\delta n(2+\log M)$. The small-prime correction is at most
$C\sqrt{An}$, and the two tails total at most $(C+1)n/M$.
Division by $n$ proves (28), and (17) proves (29). ∎

When $n/M\ge e^R$, the function $\epsilon(x)$ in (2) decreases throughout
$[n/M,n]$. This follows by differentiating
$\log\epsilon(e^t)=\tfrac12\log t-\sqrt{t/R}$; its derivative is nonpositive
for $t\ge R$. Thus a concrete admissible choice is

$$
\delta=
\sqrt{\log(n/M)}
\exp\left(-\sqrt{\frac{\log(n/M)}R}\right),
\qquad C=1.01624.
\tag{30}
$$

This displays the exact hypotheses required by the effective estimate.

## 6. A uniform growing-dimensional mass law

Fixed-dimensional convergence alone does not permit substitution of
$s=s(n)$. The explicit estimate above does permit a stated growing range.

**Statement.** Fix a real constant $0<c<1/\sqrt R$. Then

$$
\sup_{\substack{s\ge1,\ A=2^{s-1}\le
\exp(c\sqrt{\log n})\cr0\le r<2A}}
\left|
\frac{W_{s,r}(n;1)}{nc_{s,r}}-1
\right|\longrightarrow0.
\tag{31}
$$

In particular every profile occurs for all sufficiently large $n$ throughout
this range, and its logarithmic support has its own explicit main term.
The convergence is a relative one, even though the number of profiles grows
and their individual coefficients decrease.

**Proof.** Set $L=\log n$, choose any fixed $d>c$, and take
$M=\lceil\exp(d\sqrt L)\rceil$. For large $n$, $n/M\ge e^R$.
Use (29) and (30). Uniformly for $A\le\exp(c\sqrt L)$, the first error term
after multiplication by $A$ tends to zero because

$$
A\sqrt{A/n}\le
\exp\left(\frac{3c}{2}\sqrt L-\frac L2\right).
$$

The tail tends to zero because
$A/M\le\exp((c-d)\sqrt L)$.
For the remaining term,

$$
\log(n/M)=L-d\sqrt L+o(1),
$$

and therefore

$$
\sqrt{\frac{\log(n/M)}R}
=\frac{\sqrt L}{\sqrt R}-\frac{d}{2\sqrt R}+o(1).
$$

It follows that

$$
A\delta(2+\log M)
=O_{c,d,R}\left(
L\exp\left((c-1/\sqrt R)\sqrt L\right)
\right)\longrightarrow0.
$$

All three bounds are independent of $s$ and $r$ within the stated range,
which proves (31). ∎

This is not the power-size growing range mentioned in the earlier A11.4.
It is a rigorously specified consequence of the explicit theta error used
here. A short-interval prime theorem can give a larger range for mere
existence without supplying the relative mass conclusion (31).

### 6.1 Prime counts, rather than logarithmic weights

Let $N_{s,r}(n;1)$ count the primes in (1). For fixed $s$,

$$
N_{s,r}(n;1)\sim c_{s,r}\frac n{\log n}.
\tag{32}
$$

The same relative asymptotic is uniform over the range in (31).
For completeness, this count conclusion can be derived from the mass proof
without another quantitative prime-counting estimate.

Use the same $M$ as in that proof and split primes at $n/M$. On the upper
part, every $\log p$ lies between $\log n-\log M$ and $\log n$, whose ratio
tends to one. The omitted logarithmic weight is at most $Cn/M$, negligible
relative to $nc_{s,r}$ by (17) and $A/M\to0$. The omitted prime count is at
most $n/M$, negligible relative to $nc_{s,r}/\log n$ because
$A\log n/M\to0$. Equation (31) now proves the uniform version of (32).
Its fixed $s$ case follows by restricting this uniform statement.

## 7. The common kernel across a growing dyadic chain

Define

$$
G_s(n)=\gcd(D_n,D_{2n},\ldots,D_{An}).
$$

The common-kernel profile is all ones, with $r=q-1$. Put

$$
g_s=c_{s,q-1}
=A\sum_{\ell=1}^{\infty}
\left(\frac1{q\ell-1}-\frac1{q\ell}\right)
=\frac1{2q}\sum_{\ell=1}^{\infty}
\frac1{\ell(\ell-1/q)}.
\tag{33}
$$

Thus for fixed $s$,

$$
\log G_s(n)=g_sn+o(n).
\tag{34}
$$

For every $q=2^s\ge2$,

$$
\frac{\pi^2}{12q}
<g_s
\le\frac{\pi^2}{12(q-1)}.
\tag{35}
$$

Indeed
$1/\ell^2<1/(\ell(\ell-1/q)) \le 1/((1-1/q)\ell^2)$, and
$\sum_{\ell\ge1}\ell^{-2}=\pi^2/6$.
In particular

$$
qg_s\longrightarrow\frac{\pi^2}{12}
\qquad(s\to\infty).
\tag{36}
$$

Combining (31) and (36), for any sequence $s=s(n)\to\infty$ with
$2^{s(n)-1}\le\exp(c\sqrt{\log n})$ for a fixed $c<1/\sqrt R$, gives

$$
\log G_{s(n)}(n)
\sim\frac{\pi^2}{12}\frac n{2^{s(n)}}.
\tag{37}
$$

This simultaneous limit is justified by the relative uniform estimate;
it does not follow merely by applying the fixed $s$ theorem repeatedly.

## 8. What these statements settle, and what they do not

The continuation provides a proof route for the fixed two-factorial constant
already recorded in A11.4, an exact finite correction to the quotient model,
the complete fixed-dimensional support law, rational constant enclosures,
an explicit transfer inequality, and a growing-dimensional relative law in
a stated range. The two-factorial table additionally gives (23).

The following limitations remain part of the mathematical statement:

- The support arguments use $\log p$. A11.3's complete-block
  equidistribution for $v_p(n!)\log p$ is established separately in the
  [block-mass proof](../docs/research/A11-block-mass.md), for fixed $s$.
- Fixed $s$ limits and growing $s$ statements are distinct. The numerical
  exponent $19/40$ attached to the older A11.4 uses the separate
  [short-interval-prime proof](../docs/research/A11-growing-profiles.md) and its
  stated constants and threshold.
- Asymptotic support relations do not prescribe how prime-power blocks must
  be divided between the adjacent factors of a Brocard solution.
- A rigorous finite error bound may be too large to decide a desired
  numerical example. Its validity and its usefulness at a cutoff are
  separate matters.
- Rational coefficient certificates establish real-number enclosures.
  A finite valuation computation checks selected $n$ and $s$; it does not
  establish the limiting theorems.
- The AI referee pass of the written analytic arguments and the Lean build and
  axiom audit of A11.6–A11.12 are separate checks, recorded separately in the
  claims database. The primary-source bounds in (2) are external published
  input, not theorems formalized by this continuation.

## 9. Claim catalogue and formal statement translations

The statements below connect the proofs above, the short-interval
[continuation](../docs/research/A11-growing-profiles.md), the claims database
and the Lean declarations. `formalized` applies only after the recorded pinned
build and axiom audit; it never includes an unstated prime-distribution input.
A11.6–A11.12 are `formalized`: the full project build and the axiom audit
passed on 2026-12-09 (Lean 4.24.0, pinned Mathlib; axioms `propext`,
`Classical.choice` and `Quot.sound` only).

### A11.3 Equal complete-block masses at fixed dimension

Plain statement: for each fixed $s\ge1$, the complete prime-power blocks
of $n!$ in any one dyadic parity profile carry
$(2^{-s}+o_s(1))\log(n!)$ of logarithmic mass. More precisely, over
$n^a<p\le n^b$ the mass divided by $\log(n!)$ tends to $(b-a)/2^s$,
uniformly over $0\le a\le b\le1$ and the finitely many profiles.

Proof idea: on each fixed interior prime power band, all $s$ factorial
valuations have a fixed number $J$ of Legendre terms. Their profile is
the bitwise XOR of $J$ dyadic cell labels. Each profile occupies exactly
$2^{-s}$ of the corresponding torus. Sander's exponential-sum Theorem 2
and a direct weighted Fourier argument give the required distribution.
Replacing $v_p(n!)$ by $n/p$ costs only $O(n)$ over any prime subset;
controlled band truncation and a monotone cumulative-distribution argument
finish the proof. The result uses Sander (1992), Theorem 2, as published
input; that theorem was read in the source and not re-proved. The complete
argument, source caveat, limit order and fixed $s$ restriction are in the
[block-mass note](../docs/research/A11-block-mass.md). This uses a different
measure from A11.13 and is compatible with its unequal support coefficients.
Section 10.1 shows how slowly the shares approach their limit.

### A11.4 Shared primes of two factorial squarefree kernels

Plain statement: with $D_n=\operatorname{sf}(n!)$,
$\log\gcd(D_n,D_{2n})=(3\log2/2-\pi/4)n+o(n)$.

Proof idea: the common odd-valuation primes above $\sqrt{2n}$ occupy the
cells in Section 4.1. The fixed-dimensional support law and the integral
evaluation in Section 4 give the constant. The discarded prime weight is
$o(n)$. This is a reviewed written argument, not a Lean analytic theorem.

### A11.5 Equality of factorial squarefree kernels

Plain statement: for integers $2\le a<b$,

$$
D_a=D_b\quad\Longleftrightarrow\quad
b=a+1\ \text{and}\ b\ \text{is a square}.
$$

Proof idea: the positive integer $Q=b!/a!=(a+1)\cdots b$ satisfies
$v_p(Q)=v_p(b!)-v_p(a!)$. Equality of the two squarefree kernels is
therefore equivalent to every $v_p(Q)$ being even, hence to $Q$ being an
integer square. If $b-a\ge2$, Erdős–Selfridge (1975), Theorem 1 on printed
p. 292, excludes that square: apply its introductory equation (1) with
$n=a$, $k=b-a$ and exponent $\ell=2$. All its hypotheses
$n\ge0$, $k\ge2$, $\ell\ge2$ hold. Consequently $b=a+1$, and in that
case $Q=b$ is a square exactly in the stated cases. Conversely,
multiplication of $a!$ by the square $b$ preserves all valuation parities.

The first pairs are $(3,4)$, $(8,9)$ and $(15,16)$. For every $j\ge2$,
$j!$ is nonsquare by the same published theorem, so $D_j>1$ and these
kernels identify genuine quadratic fields $\mathbb Q(\sqrt{D_j})$.
Thus the statement also justifies the original claim's Pell-field title.

This is a consequence of a classical published theorem, refereed on 2026-12-09
by a fresh Claude agent (recorded in the claims database). The source's
statement and parameter restrictions were read on the primary page; its full
proof is not re-proved or formalized here.
[Primary paper](https://www.renyi.hu/~p_erdos/1975-46.pdf).

### A11.6 Binary profiles encode one residue

Plain statement: for natural numbers $x,r,s$ with $r<2^s$, all first $s$
binary digits of $x$ and $r$ agree if and only if $x\bmod2^s=r$.

Proof idea: equality of the bits determines the residue; higher bits of both
bounded representatives vanish. This statement also covers $s=0$.

Lean: `Brocard.Dyadic.binary_profile_iff_residue`.

### A11.7 Factorial profiles above the square-root boundary

Plain statement: if $p$ is prime and $T<p^2$, the valuation parities of
$\lfloor T/2^i\rfloor!$, for $0\le i<s$, match the bits of $r<2^s$
if and only if $\lfloor T/p\rfloor\bmod2^s=r$.

Proof idea: A11.1 reads each bit from the quotient; A11.6 assembles the bits.
The formal order starts at $T!$ and descends, as specified in Section 1.

Lean: `Brocard.Dyadic.factorial_profile_iff_residue`.

### A11.8 Realizing every profile from prime cells

Plain statement: suppose each $r<2^s$ has a prime $p$ satisfying $T<p^2$
and $(2^s+r)p\le T<(2^s+r+1)p$. Then every length $s$ profile occurs at
a prime with $T<2^{s+1}p$ and $2^sp\le T$.

Proof idea: the quotient is $2^s+r$, so A11.7 supplies its profile. The
inequalities also place all the witnesses in one common interval. The
existence of a prime in each cell is an explicit hypothesis.

Lean: `Brocard.Dyadic.all_profiles_of_prime_cells`.

### A11.9 Exact rational endpoints

Plain statement: for natural $T,j,p$ with $j>0$, the integer inequalities
$jp\le T<(j+1)p$ are equivalent to $T/(j+1)<p\le T/j$ over the rationals.

Proof idea: multiply by the positive denominators, retaining the strict
lower and closed upper endpoint.

Lean: `Brocard.Dyadic.quotient_cell_iff_rational_interval`.

### A11.10 Residue three detects the common odd valuations

Plain statement: for prime $p$ with $2n<p^2$, both $v_p(n!)$ and
$v_p((2n)!)$ are odd exactly when $\lfloor2n/p\rfloor\bmod4=3$.

Proof idea: A11.1 reads the two low bits; both are one precisely in residue
class three. The strict boundary excludes the additional Legendre term.

Lean: `Brocard.Dyadic.pair_odd_iff_residue_three`.

### A11.11 Integer cells for the common kernel

Plain statement: under the hypotheses of A11.10, both valuations are odd
if and only if some natural $j$ satisfies
$(4j+3)p\le2n<(4j+4)p$.

Proof idea: write the quotient with remainder three modulo four and use
the integer division inequalities. This is the exact arithmetic part of
the interval argument in A11.4.

Lean: `Brocard.Dyadic.pair_odd_iff_quotient_cells`.

### A11.12 An integer cell-width margin

Plain statement: for natural $q,T,k$ with $q>0$, $k<2q$ and
$(2q)^{59}\le T^{19}$, one has $k^{19}(k+1)^{40}<T^{19}$.

Proof idea: bound $k+1\le2q$ and keep the strict inequality in the positive
nineteenth power of $k$. This is the denominator-cleared margin used for
the exponent $21/40$ in A11.19; no prime-distribution theorem is asserted.

Lean: `Brocard.Dyadic.quotient_cell_power_margin`.

### A11.13 Joint support at every fixed number of scales

Plain statement: for fixed $s\ge1$ and $0<\lambda\le2^{s-1}$, every profile
has logarithmic prime weight $nC_{s,r}(\lambda)+o(n)$. The positive
coefficients are the explicit series (8), and their sum is $\lambda$.

Proof idea: use the exact quotient cells with a small-prime correction,
apply $\theta(x)\sim x$ to finitely many cells, and then bound the remaining
tail. Sections 2–3 specify both prime universes and all endpoints.

### A11.14 Explicit transfer of prime-counting error

Plain statement: under the hypotheses (27), the restricted support error
is bounded by the additive expression (28), and (29) bounds relative error.
The finite bound (26) also handles arbitrary clipped cutoffs.

Proof idea: separate small primes, retained endpoint errors and two tails.
The reciprocal sum over one arithmetic progression costs $2+\log M$ after
normalization. Section 5 gives the explicit Rosser–Schoenfeld substitution.

### A11.15 Uniform masses and counts for growing dimension

Plain statement: for every fixed $0<c<1/\sqrt R$, the ratios of the actual
profile masses and prime counts to their stated main terms tend uniformly
to one for $2^{s-1}\le\exp(c\sqrt{\log n})$, over every profile. Here
$R=515/(\sqrt{546}-\sqrt{322})^2$ and the prime universe is $p\le n$.

Proof idea: choose $M=\lceil\exp(d\sqrt{\log n})\rceil$, $d>c$, in A11.14.
The three relative-error terms all vanish uniformly. Removing primes below
$n/M$ then converts logarithmic weights to counts. See Section 6.

### A11.16 Rational enclosures for the support constants

Plain statement: the first $J\ge1$ terms of each series (12), together
with the rational tail bounds in (15), enclose the full constant. The width
is (16). Every restricted coefficient is greater than $1/(6A)$.

Proof idea: compare each omitted term to the two telescoping rational
series in Section 3.3. Neither transcendental evaluation nor a finite
floating-point convergence test enters this bound.

### A11.17 The two-scale table and a consecutive-product consequence

Plain statement: the four restricted and full profile constants are the
table in Section 4. Consequently
$\log\operatorname{sf}((2n)!/n!)\sim\pi n/2$ and
$\log\operatorname{lcm}(D_n,D_{2n})\sim(3\log2/2+\pi/4)n$.

Proof idea: integrate the four rational functions in (18), keeping the
different prime cutoffs explicit. The squarefree quotient identity (22)
and the gcd/lcm identity give the two consequences.

### A11.18 The common kernel of a growing factorial chain

Plain statement: with $q=2^s$, the coefficient $g_s$ for the gcd of all
$s$ kernels satisfies $\pi^2/(12q)<g_s\le\pi^2/(12(q-1))$. If $s(n)$
tends to infinity within the range of A11.15, then the logarithm of that
gcd is asymptotic to $\pi^2n/(12\cdot2^{s(n)})$.

Proof idea: the common kernel is the all-one profile. Bound the exact
series (33) by multiples of $\sum_{\ell\ge1}\ell^{-2}$, then use the
relative uniform estimate to justify the simultaneous limit. See Section 7.

### A11.19 Growing profiles from short prime intervals

Plain statement: suppose every $x>X_0$ has a prime in $[x-x^\alpha,x]$,
where $0<\alpha<1$. If $n\ge\max(4,4X_0)$ and
$2^s\le2^{2\alpha-3}n^{1-\alpha}$, all profiles occur at distinct primes
in $(n/4,n/2]$. Baker–Harman–Pintz supplies $\alpha=21/40$, giving
$2^s\le2^{-39/20}n^{19/40}$, equivalently $2^{78}(2^s)^{40}\le n^{19}$.
The published input supplies no numerical $X_0$ used here.

Proof idea: use the cells with quotients $2^s+r$. Their widths exceed the
prime-interval width strictly, including at the stated bound's equality
case. The same hypotheses imply $p^2>T$. The complete proof and
the derivation of the earlier delta-loss version are in
[the growing-profile note](../docs/research/A11-growing-profiles.md),
Sections 1–3. Section 10.2 records a finite check with no threshold.

### A11.20 Many witnesses for every nonempty selected-factorial product

Plain statement: under A11.19, the squarefree part of every nonempty
product of the $s$ selected factorials has at least $2^{s-1}$ distinct
prime factors in $(n/4,n/2]$, and exceeds $(n/4)^{2^{s-1}}$.

Proof idea: choose one prime for each profile. A nonzero binary linear
functional is one on exactly half the profiles. Those distinct primes
have odd valuation in the chosen product. See Section 4 of the
[growing-profile note](../docs/research/A11-growing-profiles.md).

### A11.21 Reproducible exact profile tables

Plain statement: two independent methods agree on every per-profile prime
list for $1\le n\le300$, $1\le s\le5$, both prime universes (3,000 cases),
and nine larger tables with $n\in\lbrace1000,10000,100000\rbrace$, $s\in\lbrace2,3,5\rbrace$,
and $p\le n$. They also agree with the quotient identity above its cutoff.

Proof idea: one method uses Eratosthenes and Legendre division; the other
uses a linear smallest-prime-factor sieve and multiplies successive
integers while updating parity. Complete prime lists are compared before
summarizing. The program also records exact rational coefficient
enclosures and integer logarithm bounds; decimal values are diagnostic.

Reproduce from the repository root with
`python scripts/arithmetic/dyadic_profiles.py --output
docs/data/a11-dyadic-profiles.json`. The run takes a few seconds and rewrites
[the record](../docs/data/a11-dyadic-profiles.json) byte for byte (checked on
2026-12-09 with Python 3.14.6). Its SHA-256 is
`7d3f517504a363374aad9fa4513b6ed3e6efa03fa0a4bf074d5b6e4f3e8bb2ed`.
That whole-file checksum also covers the floating-point diagnostic fields
`log_mass_over_n_approx` and `midpoint_approx`, so a platform with a different
logarithm routine can change it without changing any exact value. The exact
certificate is the `complete_lists_sha256` value of each table, which depends
on integers only.

The record holds, for each of the nine larger tables, the prime count of every
profile, a hash of the complete prime lists (taken after the two methods' lists
were compared), and integer bounds on $128\log_2$ of the product of the
profile's primes. It also holds rational enclosures of the restricted
coefficients for $s=1,2,3,5$, from 4,096 terms and the tail bounds (15), with
denominators dividing $2^{80}$. In every case each prime with
$p^2>2^{s-1}n$ also satisfies the quotient identity (3). The tests in
`tests/test_dyadic_profiles.py` compare small cases with literal factorials
and trial division and check the strict boundary $p^2=T$.

## 10. Numerical observations

The two observations below come from finite runs of
`scripts/arithmetic/dyadic_profile_observations.py`. They prove nothing about
a limit. The first is not a claim of the database; the second is the computed
claim A11.22. Reproduce both from the
repository root, in a few seconds, with
`PYTHONPATH=src python scripts/arithmetic/dyadic_profile_observations.py`.

### 10.1 Observation: the block-mass shares of A11.3 converge slowly

For each $n$ and $s$ the table gives the least and the largest share of
$\log(n!)$ carried by the complete prime-power blocks of one profile, over
the $2^s$ profiles. The values are floating-point diagnostics from a single
method.

| $n$ | $s=1$ | $s=2$ | $s=3$ | $s=5$ |
| --- | --- | --- | --- | --- |
| $10^4$ | 0.4416–0.5584 | 0.2190–0.2935 | 0.0878–0.1659 | 0.0060–0.1011 |
| $10^5$ | 0.4856–0.5144 | 0.1932–0.3052 | 0.0695–0.1876 | 0.0124–0.0830 |
| $2\cdot10^6$ | 0.4192–0.5808 | 0.1885–0.3099 | 0.0850–0.1836 | 0.0159–0.0975 |
| limit (A11.3) | 0.5 | 0.25 | 0.125 | 0.03125 |

The shares do not approach their limits monotonically, and at
$n=2\cdot10^6$ the two shares for $s=1$ are still 0.42 and 0.58. This does
not contradict A11.3, whose proof gives no rate.

A heuristic reading, not proved here: one small prime $p$ carries about
$n\log p/(p-1)$ of the mass, all of it in a single profile, and that profile
changes with $n$. The prime 2 alone carries about $n\log2$, which is about
5% of $\log(n!)$ at $n=2\cdot10^6$. This suggests an error of order
$1/\log n$ (about 0.07 at $n=2\cdot10^6$) and no better. Whether
$O_s(1/\log n)$ holds is open; it is recorded in the parking lot.

### 10.2 A11.22: every profile occurs in $(n/4,n/2]$ for $n\le60000$ (computed)

For every $4\le n\le60000$ and every $s\ge1$ with
$2^{78}(2^s)^{40}\le n^{19}$, each of the $2^s$ quotient cells
$(T/(k+1),T/k]$, $2^s\le k<2^{s+1}$, $T=2^{s-1}n$, contains a prime, and
every prime of the band $(n/4,n/2]$ satisfies $p^2>T$. So every profile
occurs at a prime of that band, as in the conclusion of A11.19. There are
266,955 such pairs $(n,s)$; the range starts at $n=75$ for $s=1$ and reaches
$2^s=32$.

The check uses exact integers and two methods. The first decides each cell of
each pair from two values of the prime-counting function. The second walks
over the primes of the band at the largest admissible $s$ of each $n$; that
covers the smaller $s$, because a cell at $s$ scales is the union of two
cells at $s+1$ scales.

This is data, not a consequence of A11.19 and not an input to it: A11.19
gives the conclusion only for $n\ge\max(4,4X_0)$ with a threshold $X_0$
that the published prime-interval theorem does not make numerical.
