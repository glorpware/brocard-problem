# N4 — The gcd spectrum of factorial differences of squares

This investigation counts **all positive representations**

$$
\mathcal S_n=\lbrace(m,t)\in\mathbb Z_{>0}^2:m>t,\ m^2-t^2=n!\rbrace,\qquad n\ge4,
$$

according to $g=\gcd(m,t)$. Put

$$
F=n!,\quad H=F/4,\quad
R_n(g)=\operatorname{card}\lbrace(m,t)\in\mathcal S_n:\gcd(m,t)=g\rbrace,\quad
S_n(X)=\sum_{1\le g\le X}R_n(g),\quad B_n=2^{\pi(n)-1}.
$$

Here $g$ is an integer, $X$ is a real cutoff, $\pi$ counts primes,
$\omega$ counts distinct prime factors, $\tau$ counts positive divisors,
and $v_p$ is the prime valuation. All logarithms are natural.
All the results on this page are **unconditional**; the repository's standing
abc hypothesis is not needed. These are written proofs and finite computations,
not a Lean formalization of the spectrum. The evidence and review status are
recorded in [INDEX.md](../INDEX.md) and
[the independent AI review](../docs/reviews/N4-factorial-gcd-spectrum-2026-12-09.md).

The main additions to the earlier N4 statements are a full exact spectrum,
an exact extension to a sharp quadratic range, and a comparison with smooth
numbers that supplies the distribution on every fixed polynomial gcd window.
The [run record](../docs/research-N4-2026-12-09.md) records branch overlap,
verification scope, and reproduction commands. No novelty claim is made.

## Factor pairs and the finite probability space

Bertrand's postulate gives a prime $n/2<p\le n$ for $n\ge2$.
Its valuation in $n!$ is one. Consequently $F$, and every integral quotient
of $F$ by a square, is nonsquare. In particular $H$ is not a square.

Since $4\mid F$, a solution has $m,t$ of the same parity. The maps

$$
u=(m-t)/2,\quad v=(m+t)/2;
\qquad m=u+v,\quad t=v-u
$$

give a bijection between $\mathcal S_n$ and the positive factor pairs
$uv=H$, $u<v$. Hence

$$
|\mathcal S_n|=\tau(H)/2.
$$

Every probability below chooses one element of this finite set uniformly.
It is also possible to choose a positive divisor $u$ of $H$ uniformly and set
$v=H/u$: exchanging $u,v$ preserves the gcd and counts each representation
twice. There are no diagonal pairs.

### N4.8 The complete exact gcd spectrum

Plain statement: for every $n\ge4$ and integer $g\ge1$,

$$
R_n(g)=
\begin{cases}
2^{\omega(F/g^2)-1},&g^2\mid F\text{ and }\bigl(v_2(F/g^2)=0\text{ or }v_2(F/g^2)\ge3\bigr),\\
0,&\text{otherwise}.
\end{cases}
$$

The valuation condition in the first line is evaluated only when $g^2\mid F$.
The integral quotient is always greater than one and nonsquare.

Proof idea: divide a representation by its gcd, then assign each complete
prime-power block of the reduced integer to one of two coprime factors.
The primitive even case requires divisibility by eight.

**Proof.** Write $m=gx$, $t=gy$ with $x>y\ge1$ coprime. Necessarily
$g^2\mid F$, and $x^2-y^2=L=F/g^2$.

If $L$ is odd, $x,y$ have opposite parity. The factors
$A=x-y$, $C=x+y$ are positive, odd, coprime, and satisfy $AC=L$, $A<C$.
Conversely such a factor pair gives $x=(A+C)/2$, $y=(C-A)/2$.
Each distinct prime of $L$ contributes one whole prime-power block that
can be put on either side. There are $2^{\omega(L)}$ ordered assignments;
exchanging the factors pairs them without a fixed point. The count is
$2^{\omega(L)-1}$.

If $L$ is even, primitivity forces $x,y$ both odd. Odd squares are one
modulo eight, so $8\mid L$. Conversely, if $8\mid L$, the change
$A=(x-y)/2$, $C=(x+y)/2$ identifies the primitive solutions with coprime
factor pairs of $L/4$. That integer is even, so its coprime factors have
opposite parity and $\omega(L/4)=\omega(L)$. The same block count applies.
Residual 2-adic valuations one and two are impossible. This proves the formula.

In particular,

$$
R_n(1)=B_n,\qquad 0\le R_n(g)\le B_n\quad(g\ge1).
$$

### N4.9 Prime-local distributions, moments, and support

Plain statement: factor $H=\prod p^{a_p}$ and choose a divisor $u$ uniformly.
The exponents $J_p=v_p(u)$ are independent and uniform on
$\lbrace0,\ldots,a_p\rbrace$. With $v=H/u$ and $G=\gcd(u+v,|u-v|)$,

$$
v_p(G)=\min(J_p,a_p-J_p)\quad(p\text{ odd}).
$$

The same formula holds at two except when $a_2=2r$ and $J_2=r$; then
$v_2(G)=r+1$, rather than $r$.

For every real $s$, the exact finite moment sum is

$$
\sum_{(m,t)\in\mathcal S_n}\gcd(m,t)^s
=\frac12\prod_{p^{a_p}\parallel H}L_{p,a_p}(s),
$$

where, for odd $p$,

$$
L_{p,2r}(s)=2\sum_{j=0}^{r-1}p^{sj}+p^{sr},\qquad
L_{p,2r+1}(s)=2\sum_{j=0}^{r}p^{sj}.
$$

At $p=2$ the even-exponent central term is $2^{s(r+1)}$ instead of
$2^{sr}$. Empty sums are zero. The number of distinct gcd values is

$$
\prod_{p^{a_p}\parallel H}\bigl(\lfloor a_p/2\rfloor+1\bigr).
$$

Proof idea: remove $d=\gcd(u,v)$ and use
$\gcd(u/d+v/d,v/d-u/d)\in\lbrace1,2\rbrace$, with two occurring exactly when
the reduced factors are both odd. Then multiply the independent finite
local sums and forget the ordering.

**Proof details.** The common divisor of the reduced sum and difference
divides both twice the reduced factors. Since those factors are coprime,
the common divisor divides two. Opposite parities give one; two odd factors
give exactly two because their sum and difference cannot both be divisible
by four. Equal 2-adic valuations of $u,v$ are exactly the central split.
For odd $p$, a gcd exponent below the midpoint has two preimages and a
central exponent has one. This proves the moment factors. At two, the
central exponent is moved up by one, without changing the support size.
Distinct prime exponent choices give distinct gcds. Taking $s=0$ recovers
$\tau(H)/2$.

### N4.2 The small-gcd classification, with an elementary proof

Plain statement: for every $n\ge12$ and $1\le g\le n$,

$$
R_n(g)=
\begin{cases}
0,&g=p\text{ prime with }n/2<p\le n,\\
B_n/2,&g=p\text{ or }2p\text{ for a prime }n/3<p\le n/2,\\
B_n,&\text{otherwise}.
\end{cases}
$$

Proof idea: in this range two-adic capacity always remains at least three;
an odd prime can disappear from $F/g^2$ only if its factorial valuation
is exactly two. No prime-gap estimate is needed.

**Proof.** Let $k=\lfloor\log_2n\rfloor$. For $12\le n\le15$,
$v_2(F)\ge10\ge2k+3$. For $k\ge4$, monotonicity and Legendre's formula give
$v_2(F)\ge v_2((2^k)!)=2^k-1\ge2k+3$.
As $v_2(g)\le k$, the residual valuation is at least three.

For an odd prime with $a=v_p(g)\ge2$, one has $p^a\le n$ and

$$
v_p(F)\ge1+p+\cdots+p^{a-1}\ge2a+1,
$$

except that $p=3,a=2$ needs the separate observation
$v_3(F)\ge v_3(12!)=5$. To justify the displayed bound, for $a\ge3$
use $1+3(a-1)=3a-2\ge2a+1$; for $a=2,p\ge5$ use $1+p\ge6$.
Thus all such prime factors remain in the quotient.

For $a=1$, valuation one occurs exactly when $n/2<p\le n$, and forces
$g=p$ in this range. Valuation two occurs exactly when $n/3<p\le n/2$;
these primes exceed $\sqrt n$ for $n\ge12$. They can divide $g$ only as
$g=p$ or $2p$. Two such primes cannot both divide $g$, since their product
exceeds $n^2/9>n$. Now apply N4.8. The previous unread Nagura reference is
not an input to this proof.

### N4.3 The exact probability of a small gcd

Plain statement: under uniform sampling from $\mathcal S_n$, for $n\ge12$,

$$
\Pr(G\le n)=
\frac{[n-\pi(n)+\pi(\lfloor n/3\rfloor)]\thinspace2^{\pi(n)}}{\tau(n!/4)}.
$$

Its logarithm is

$$
\log\Pr(G\le n)
=-\bigl(c_0-\log2+o(1)\bigr)\frac n{\log n},\qquad
c_0=\sum_{j=2}^{\infty}\frac{\log j}{j(j-1)}\approx1.25775.
$$

Proof idea: sum N4.2 and divide by the exact total $\tau(H)/2$;
then use the published factorial-divisor asymptotic and the prime number theorem.

**Proof.** The forbidden primes contribute $\pi(n)-\pi(n/2)$ missing
copies of $B_n$. Each prime in $(n/3,n/2]$ contributes two half-count
strata, hence one missing copy of $B_n$. Their sum is
$\pi(n)-\pi(\lfloor n/3\rfloor)$. This gives the exact probability.
Theorem 1 of Erdős–Graham–Ivić–Pomerance [EGIP96] gives
$\log\tau(n!)=(c_0+o(1))n/\log n$. If $E=v_2(n!)$, then

$$
\frac{\tau(n!/4)}{\tau(n!)}=\frac{E-1}{E+1},
$$

so the same leading term holds for $\tau(H)$. Combine this with
$\pi(n)\sim n/\log n$ and $\log n=o(n/\log n)$.

More generally, for every real $1\le X\le n$, summing N4.2 gives

$$
\frac{S_n(X)}{B_n}=\lfloor X\rfloor
-\sum_{n/2<p\le X}\left\lfloor\frac Xp\right\rfloor
-\frac12\sum_{n/3<p\le\min(n/2,X)}\left\lfloor\frac Xp\right\rfloor.
$$

All sums on this page are over primes. For every **integer**
$1\le K\le\lfloor n/3\rfloor$, the conditional distribution of $G$ given
$G\le K$ is exactly uniform on $\lbrace1,\ldots,K\rbrace$.

### N4.10 A sharp quadratic range for the two-prime-band formula

Plain statement: for every $n\ge12$ and every real $1\le X\le n^2/25$,

$$
\boxed{\frac{S_n(X)}{B_n}=\lfloor X\rfloor
-\sum_{n/2<p\le X}\left\lfloor\frac Xp\right\rfloor
-\frac12\sum_{n/3<p\le\min(n/2,X)}\left\lfloor\frac Xp\right\rfloor.}
$$

The first sum includes primes greater than $n$ when $X>n$.
Equivalently, for each integer $1\le g\le n^2/25$, the count is zero if a
prime greater than $n/2$ divides $g$, half of $B_n$ if a prime in
$(n/3,n/2]$ divides $g$, and $B_n$ otherwise. At most one such prime
can occur, with exponent one. The constant $1/25$ is asymptotically
optimal for this same classification.

Proof idea: every smaller prime requires a gcd larger than $n^2/25$
before its factorial block can be exhausted. The first omitted layer is
$g=p^2$ at factorial valuation four, giving the sharpness family.

**Odd-prime threshold.** Put $e_p=v_p(F)$ and
$q_p=p^{\lceil e_p/2\rceil}$ for odd $p\le n/3$.
Writing $k=\lfloor n/p\rfloor\ge3$, we have $e_p\ge k$ and
$n<(k+1)p$. For every $k\ge3$,

$$
3^{\lceil k/2\rceil-2}\ge (k+1)^2/25.
$$

Check $k=3,4$. Advancing $k$ by two multiplies the left side by three,
whereas the ratio on the right is at most $9/4$. Since $p\ge3$,

$$
q_p\ge p^{\lceil k/2\rceil}
\ge\frac{(k+1)^2p^2}{25}>\frac{n^2}{25}.
$$

**Two-adic threshold.** Put $q_2=2^{\lfloor(v_2(F)-1)/2\rfloor}$.
For $n=12,13,14,15$ its values are $16,16,32,32$, respectively, all
greater than $n^2/25$. Four consecutive integers contain a multiple of
four and another even integer, so $v_2((n+4)!)-v_2(n!)\ge3$ and
$q_2(n+4)\ge2q_2(n)$. Since $((n+4)/n)^2\le16/9<2$ for $n\ge12$,
induction in each residue class modulo four proves $q_2>n^2/25$.

Thus $g\le n^2/25$ leaves a positive exponent at every odd $p\le n/3$
and leaves a 2-adic exponent at least three. Two prime factors exceeding
$n/3$, even two copies of the same prime, would have product
greater than $n^2/9$. A single prime above $n/2$ makes $g^2\nmid F$;
a single prime in $(n/3,n/2]$ removes exactly one prime from the radical.
N4.8 proves the individual counts. The exceptional sets of multiples are
disjoint, so summing proves the formula with no inclusion-exclusion terms.

For $12\le n\le24$, $n^2/25<n$. N4.2 supplies the larger linear window
at those indices; it is not being deduced from this quadratic statement.

**Sharpness.** For any prime $p\ge5$, take $n=5p-1$ and $g=p^2$.
Then $p^2>n$, $v_p(n!)=4$, and $p<n/3$. The two-band formula would
give $B_n$, but removing $g^2=p^4$ removes exactly the prime $p$, so
$R_n(g)=B_n/2$. Since

$$
\frac{p^2}{(5p-1)^2}\longrightarrow\frac1{25}\quad\text{from above},
$$

every fixed constant greater than $1/25$ eventually includes these
counterexamples. This limits this classification, not every possible
counting formula. For instance, at $n=24,g=25$, the actual count is
$128$, while an extrapolation gives $256$.

### N4.11 A uniform comparison with smooth numbers

Plain statement: write
$\Psi(X,y)=\operatorname{card}\lbrace1\le g\le X:\text{every prime divisor of }g\text{ is at most }y\rbrace$,
including $g=1$. With $q_2,q_p$ as above, define

$$
\mathcal E_n=\frac1{q_2}
+\sum_{3\le p\le n/3}\frac1{q_p}
+\frac12\sum_{n/3<p\le n/2}\left(\frac1p+\frac1{p^2}\right).
$$

For every $n\ge12$ and every real $X\ge1$,

$$
\boxed{0\le\Psi(X,n/2)-\frac{S_n(X)}{B_n}\le X\mathcal E_n.}
$$

Moreover,

$$
\mathcal E_n=\frac{\tfrac12\log(3/2)+o(1)}{\log n}.
$$

Proof idea: the exact normalized multiplicity is a product of local weights
in $[0,1]$. Large primes force weight zero; every departure from weight one
among the remaining integers is charged to a prime-power divisor.

**Proof.** If $g$ contains a prime above $n/2$, N4.8 gives $R_n(g)=0$.
For an $n/2$-smooth $g$, put $j=v_p(g)$. At an odd prime the local
factor of $R_n(g)/B_n$ is $1$, $1/2$, or $0$ according as
$2j<e_p$, $2j=e_p$, or $2j>e_p$. At two it is $1$ when $E-2j\ge3$,
$1/2$ when $E-2j=0$, and zero otherwise, including negative residuals.
Their product is exactly the normalized count.

For a low odd prime, the local loss is at most $1_{q_p\mid g}$;
at two it is at most $1_{q_2\mid g}$. For a prime in $(n/3,n/2]$,
the valuation is two and the loss is exactly

$$
\tfrac12 1_{p\mid g}+\tfrac12 1_{p^2\mid g}.
$$

The second term is needed: a gcd containing $p^2$ is impossible, rather
than having half multiplicity. Apply $1-\prod_i w_i\le\sum_i(1-w_i)$
for $0\le w_i\le1$, sum over $g\le X$, drop the smoothness restriction
in the upper bound, and use $\lfloor X/d\rfloor\le X/d$.

The threshold proof gives the explicit estimate

$$
\mathcal E_n\le\frac12\sum_{n/3<p\le n/2}\frac1p
+\frac{25\pi(n/3)}{n^2}+\frac{9\pi(n/2)}{2n^2}.
$$

The prime number theorem and partial summation give
$\sum_{n/3<p\le n/2}1/p\sim\log(3/2)/\log n$.
The other terms are $O(1/n)$, even using only $\pi(z)\le z$.
Since the half reciprocal-prime sum is also a lower bound for
$\mathcal E_n$, its asserted asymptotic follows.
This is a uniform **absolute** error; it need not be a relative estimate
when $\Psi(X,n/2)$ is very small compared with $X$.

### N4.12 Polynomial gcd windows and their conditional law

Plain statement: let $\rho$ be the Dickman function, defined by
$\rho(u)=1$ for $0\le u\le1$ and
$u\rho'(u)+\rho(u-1)=0$ for $u>1$. For every **fixed** $\alpha>0$,

$$
\frac{S_n(n^\alpha)}{B_n n^\alpha}
=\rho(\alpha)+O_\alpha(1/\log n),
$$

and consequently

$$
\Pr(G\le n^\alpha)=
\frac{2^{\pi(n)}n^\alpha}{\tau(n!/4)}
\left[\rho(\alpha)+O_\alpha(1/\log n)\right].
$$

Here $\rho(\alpha)=1$ for $0<\alpha\le1$ and
$\rho(\alpha)=1-\log\alpha$ for $1\le\alpha\le2$.
For each such fixed $\alpha$,

$$
\log\Pr(G\le n^\alpha)
=-\bigl(c_0-\log2+o(1)\bigr)n/\log n,
\qquad
\left.\frac{G}{n^\alpha}\ \right|\ G\le n^\alpha
\ \Longrightarrow\ \operatorname{Uniform}[0,1].
$$

Proof idea: combine the uniform local-loss estimate with the published
smooth-number theorem for bounded $\log X/\log y$; use exact normalization
and the factorial-divisor asymptotic for the rarity exponent.

**Proof.** Theorem 1.1 and equation (1.8) in Hildebrand–Tenenbaum [HT93]
give $\Psi(x,y)=x\rho(u)[1+O(\log(u+1)/\log y)]$ in a range containing
every bounded $u\ge1$ as $y\to\infty$, where $u=\log x/\log y$.
For $x=n^\alpha,y=n/2$ and $\alpha\ge1$,
$u=\alpha+O_\alpha(1/\log n)$. Local Lipschitz continuity of $\rho$
gives the required smooth-number estimate. For $\alpha<1$,
eventually $x<y$ and $\Psi(x,y)=\lfloor x\rfloor$.
Apply N4.11 and divide by $x$, then divide $S_n(x)$ by $\tau(H)/2$.
The positivity of $\rho(\alpha)$ for every finite $\alpha$ and [EGIP96]
give the logarithmic formula as in N4.3.

For any fixed $0<s\le1$, the same argument at $x=s n^\alpha$ gives
$S_n(s n^\alpha)/S_n(n^\alpha)\to s$; when $x<y$, including the
boundary case $\alpha=1$ with small $s$, use $\Psi(x,y)=\lfloor x\rfloor$.
The conditional distribution
function at zero is zero, and the values outside $[0,1]$ are automatic.
This proves the conditional weak limit. Constants may depend on the fixed
$\alpha$ and fixed $s$; no assertion is made for $\alpha=\alpha(n)\to\infty$.

There is also a simpler, wider logarithmic statement. N4.8 gives
$B_n\le S_n(T)\le\lfloor T\rfloor B_n$ for $T\ge1$. Thus the same
leading logarithmic rarity exponent holds for every sequence $T_n\ge1$
with $\log T_n=o(n/\log n)$, without using Dickman's theorem.
The positive constant $c_0-\log2$ is approximately $0.5646$;
positivity also follows from
$c_0=\sum_{k\ge1}\log(1+1/k)/k>\log2$.

### N4.13 Auxiliary scalar inequality

Plain statement: for every natural number $r$,

$$
(2r+5)^2\le25\cdot3^r.
$$

Proof idea: induction starting at $r=0$; the next quadratic is bounded
by three times the preceding one. This supplies the scalar inequality
used in the odd-prime threshold proof, after splitting $k$ by parity.

Lean: `Brocard.GcdSpectrum.band_growth`, in
`lean/Brocard/Side/GcdBandGrowth.lean`, passed the pinned project build
and axiom audit. It proves neither the whole
threshold argument nor the counting or asymptotic theorems above.

### N4.1 Reproduced computations and boundary cases

The [reproduction script](../scripts/side/factorial_gcd_spectrum.py) and
[compact exact report](../docs/computations/N4-factorial-gcd-spectrum.json)
distinguish these scopes:

| Scope | Exact checks | Methods |
| --- | ---: | --- |
| Entire gcd spectrum, $4\le n\le30$ | 3,376,424 actual representations | Direct divisor-pair gcds; independent valuation-product distribution; reduced-quotient formula |
| Entire spectrum, $4\le n\le10$ | Additional check | Direct testing of $m^2-n!$ for being a positive square |
| $4\le n\le5000$, every $1\le g\le n$ | 12,502,494 count comparisons | Reduced-quotient valuations versus the prime-interval classification; factorial valuations independently checked by incremental trial factorization |
| $12\le n\le1000$, every $g\le\lfloor n^2/25\rfloor$ | 13,352,924 count comparisons | Reduced-quotient formula versus independent sieving of exceptional prime multiples |
| $n=5p-1$, $g=p^2$, primes $5\le p\le1000$ | 166 sharpness witnesses | Exact quotient count versus the extrapolated two-band count |

The large scans compare exact counts; they do not enumerate every individual
representation at $n=5000$ or $n=1000$. At $n=30$, complete enumeration
gives 1,080,000 representations and 4,992 distinct gcd values.
At $n=1000$, among the 40,000 tested gcds, 19,268 have count zero,
2,707 have count $B_n/2$, and 18,025 have count $B_n$.

Every initial index $4,\ldots,11$ fails the N4.2 table. These are all its
mismatches for $g\le n$, written as actual count / predicted count:

| $n$ | Exceptional $g$: actual / predicted |
| --- | --- |
| 4 | 2: 0/1; 4: 0/1 |
| 5 | 2: 0/2; 4: 0/2 |
| 6 | 2: 0/4; 4: 2/4; 6: 0/2 |
| 7 | 2: 0/8; 4: 4/8; 6: 0/4 |
| 8 | 8: 0/8 |
| 9 | 8: 0/8; 9: 4/8 |
| 10 | 8: 0/8; 9: 4/8 |
| 11 | 8: 0/16; 9: 8/16 |

Run the complete calculation with:

```sh
uv run python scripts/side/factorial_gcd_spectrum.py \
  --output docs/computations/N4-factorial-gcd-spectrum.json
```

The JSON records the parameters, definitions, complete-spectrum hashes,
selected counts, and boundary witnesses. All arithmetic deciding a result
is exact integer arithmetic. The Python 3.12 and pinned Python 3.14 runs
agreed on the canonical mathematical output.

## Relation to Brocard and limits

The gcd-one stratum has exactly $2^{\pi(n)-1}$ representations for **every**
$n\ge4$. Brocard requires that one particular shift, $t=1$, occurs in this
stratum. None of the counts locates the least shift or controls the spacing
of the underlying coprime factors. The smooth-number theorem is a theorem
about multiplicities of gcd values, not a probability that a fixed $n$ is
a Brocard solution.

The independent active I4 work studies logarithmic sizes and local laws
under sampling of coprime splits. This investigation does not reproduce
that analysis. The earlier N4.4 joint law at its natural large scale was outside the scope
of this initial run; see the [joint-law continuation](N4-factorial-gcd-joint-law.md)
for its subsequent written proof and finite checks. N4.5–N4.7 about sums of
two squares remain outside both runs.
The sharpness family shows exactly where a new prime-square layer must be
included in a larger exact formula. The uniform smooth-number bound remains
valid there, but relative asymptotics for growing exponents would require
additional control.

## Sources read

- **[EGIP96]** P. Erdős, S. W. Graham, A. Ivić, C. Pomerance,
  *On the number of divisors of n!*, Analytic Number Theory,
  Progress in Mathematics 138 (1996), 337–355,
  DOI [10.1007/978-1-4612-4086-0_19](https://doi.org/10.1007/978-1-4612-4086-0_19).
  [Author-hosted manuscript](https://math.dartmouth.edu/~carlp/factorial.pdf):
  Section 2, equation (3) and Theorem 1, PDF page 3. The theorem and constant
  were read in text and visually checked against that page. This manuscript
  has 16 pages; the repository's older L126 digest used a different 19-page copy.
- **[HT93]** A. Hildebrand and G. Tenenbaum, *Integers without large prime factors*,
  Journal de théorie des nombres de Bordeaux 5(2) (1993), 411–484,
  DOI [10.5802/jtnb.101](https://doi.org/10.5802/jtnb.101).
  [Journal archive PDF](https://www.numdam.org/item/JTNB_1993__5_2_411_0.pdf):
  printed pages 414–415, equations (1.5), (1.6), (1.8), and Theorem 1.1,
  read in text and visually checked. Only its bounded-parameter consequence
  is used here.

The exact factorization, local weights, threshold and sharpness arguments
are supplied in full above. The standard prime number theorem is used only
for the explicitly labeled asymptotic conclusions.
