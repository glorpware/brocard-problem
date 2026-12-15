# H3 — Certified even products of consecutive integers

Write

$$
P_k(a)=\prod_{j=0}^{k-1}(a+j),\qquad F_k(a)=P_k(a)+1.
$$

The domain here is a positive integer start $a$ and an even length $k$.
The square root can be taken in $\mathbb N$: allowing negative integer roots
does not change any exclusion. All results on this page are unconditional;
they do not use the repository's standing abc hypothesis.

The research has two outputs: an explicit bound for every even length at least
six, and substantially smaller exact certificates for particular lengths.
The eight lengths listed in H3.8 were already asserted there; length eighteen
is treated separately below. The work here supplies evidence and reusable
verification; it makes no novelty claim.

## Status of each result

The claims database holds the statuses; this is their state on 2026-12-09.

| Claims | Status | What supports it |
| --- | --- | --- |
| H3.7, H3.19 | derived | A written proof on this page, refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database). Not formalized in Lean |
| H3.9, H3.10, H3.11, H3.12 | formalized | Lean 4.24.0 with the pinned Mathlib: the full build of the project passed, and the axiom audit shows only `propext`, `Classical.choice` and `Quot.sound` |
| H3.18, H3.21 | computed | Two programs that share no code agree on each complete finite range; a third check with other primes and exact square-root tests agrees |
| H3.8, H3.20 | computed | The part beyond a cutoff is a refereed written proof; the starts below it are excluded by the computations H3.18 and H3.21. A claim that needs a computation is computed, not derived |

For lengths ten, twelve and sixteen the whole statement of H3.8, finite part
included, is also checked in Lean (H3.10–H3.12). For lengths 14, 18, 20, 24, 28
and 32 the finite part rests on the programs.

## Relation to the existing results and literature

The length-four identity is exceptional:

$$
P_4(a)+1=(a^2+3a+1)^2.
$$

The repository already checks lengths two, four, six and eight in Lean.
In particular, length six has exactly the positive start $a=2$, with root 71.
See [H3.1–H3.4](H-variants.md#h3-fixed-length-varying-start).

Three sources give context. No claim on this page depends on any of them.
The first two were read at the cited pages; the third is an unverified lead.

- S. Tengely and M. Ulas (2018), *Power values of sums of certain products of
  consecutive integers and related results*, preprint,
  [arXiv:1809.04304](https://arxiv.org/abs/1809.04304), §4, pp. 6–7 (read).
  They take the polynomial part of the expansion of a square root, clear its
  denominator, and bound the integer solutions by Runge's method, for related
  equations. Their equations do not establish the classifications below.
- W. D. Banks and A. J. van der Poorten (2004), *Squares from products of
  integers*, Australian Mathematical Society Gazette 31, pp. 40–42,
  [issue PDF](https://austms.org.au/wp-content/uploads/2025/01/Mar04-311.pdf),
  §2 and the theorem on p. 41 (read). A product of $2m$ linear factors differs
  from the square of a polynomial by a constant exactly when the factors split
  into two sets of $m$ whose power sums agree up to degree $m-1$. Step 2 of
  H3.7 uses the same factor partition.
- A. Levin (2008), *Variations on a theme of Runge: effective determination of
  integral points on certain varieties*, J. Théor. Nombres Bordeaux 20,
  385–417, [doi:10.5802/jtnb.634](https://doi.org/10.5802/jtnb.634). Only the
  bibliographic data and the abstract were checked. The pointer "Theorem 1.2,
  pp. 386–387" comes from the research run and was not verified in the paper,
  so it is a lead. None of its hypotheses or constants is used here.

The elementary proof of H3.7 below is self-contained. In particular it does not
infer an effective numerical bound from Faltings' theorem.

### H3.7 An effective bound for every even length

Plain statement: if $k\ge6$ is even, $a\ge1$, and $F_k(a)=y^2$, then

$$
\boxed{a<2^{5k}k^{k+1}.}
$$

This strengthens the earlier unreviewed bound $a\le(64k)^{k+2}$. Status:
derived. The written proof below was refereed on 2026-12-09 by a fresh Claude
agent (recorded in the claims database). It is not formalized in Lean.

Proof idea: approximate $\sqrt{P_k(a)}$ by its polynomial part over $\mathbb Q$.
For large $a$, this polynomial is within less than one denominator step of an
integer square root. Equality would then force $a$ to be a root of a fixed
nonzero polynomial. A coefficient bound excludes such a large root.

#### 1. Polynomial approximation and its denominator

Put $k=2r$, $S=k(k-1)/2$, and $D=2^{k-1}$. Define the rational coefficients
$c_\ell$ by the convergent expansion near zero

$$
\prod_{j=0}^{k-1}(1+jz)^{1/2}
=\sum_{\ell\ge0}c_\ell z^\ell,
$$

and put

$$
Q(X)=\sum_{\ell=0}^{r}c_\ell X^{r-\ell}.
$$

For $m\ge1$,

$$
\binom{1/2}{m}=(-1)^{m-1}\frac{C_{m-1}}{2^{2m-1}},
$$

where $C_{m-1}$ is the integral Catalan number. In a product contributing to
$c_\ell$, the denominator therefore divides $2^{2\ell-1}$ when $\ell>0$.
Consequently $DQ\in\mathbb Z[X]$; also $c_0=1$, so $Q$ is monic of degree $r$.

The elementary bound $|\binom{1/2}{m}|\le1$ gives two useful estimates:

$$
|c_\ell|\le S^\ell,
\qquad
|c_\ell|\le k^\ell\binom{k+\ell-1}{\ell}
\le 2^{k+\ell}k^\ell.
\tag{1}
$$

For the first, the sum of absolute contributions is at most the complete
homogeneous polynomial of degree $\ell$ in $0,1,\ldots,k-1$; the multinomial
expansion of $S^\ell$ dominates it term by term. For the second, count the weak
compositions of $\ell$ into $k$ nonnegative parts and bound every factor $j$ by
$k$. These estimates have different purposes: the first controls an infinite
tail, while the second controls polynomial coefficients without introducing an
unwanted factor $k^{2k}$.

For real $a>S$ the expansion is absolutely convergent and gives

$$
|\sqrt{P_k(a)}-Q(a)|
\le\frac{S^{r+1}}{a-S}.
$$

Since $P_k(a)\ge a^{2r}$,

$$
0<\sqrt{F_k(a)}-\sqrt{P_k(a)}
=\frac1{\sqrt{F_k(a)}+\sqrt{P_k(a)}}
\le\frac1{2a^r}.
$$

Thus

$$
|\sqrt{F_k(a)}-Q(a)|
\le\frac{S^{r+1}}{a-S}+\frac1{2a^r}.
\tag{2}
$$

#### 2. The residual is not the zero polynomial

Let $R(X)=P_k(X)+1-Q(X)^2$. Suppose $R=0$. Then

$$
(Q-1)(Q+1)=\prod_{j=0}^{k-1}(X+j).
$$

The monic degree $r$ factors $Q-1$ and $Q+1$ have no common root, because they
differ by 2. They therefore partition the $2r$ distinct rational linear factors
on the right into two sets of $r$ factors. The factor that does not contain $X$
has constant term equal to a product of $r$ distinct integers from
$\lbrace1,\ldots,k-1\rbrace$. This constant term has absolute value at least $r!\ge6$.
But $Q(0)=1$ or $-1$, so that same constant term has absolute value 2. This is
impossible. The argument works over $\mathbb Q[X]$ and does not assume in advance
that $Q$ has integer coefficients.

#### 3. Every residual root has bounded size

Every coefficient of $P_k+1$ is at most $2^k k^k$ in absolute value. By the
second estimate in (1), every coefficient of $Q^2$ is at most
$(r+1)2^{3k}k^k$. Hence every coefficient of $R$ has absolute value at most

$$
H=(r+3)2^{3k}k^k\le2^{3k}k^{k+1},
$$

where the last inequality uses $r+3\le k$ for $k\ge6$.

The polynomial $D^2R$ is a nonzero integer polynomial. If it is nonconstant,
its leading coefficient has absolute value at least 1, so the elementary Cauchy
root bound gives, for every complex root $\alpha$,

$$
|\alpha|\le1+D^2H
\le1+2^{5k-2}k^{k+1}
<B,\qquad B=2^{5k}k^{k+1}.
\tag{3}
$$

A nonzero constant polynomial has no roots, so it causes no exceptional case.
For completeness, the Cauchy bound follows by comparing the leading term to
the geometric sum of the lower terms at $|\alpha|>1+M$, where $M$ bounds the
absolute ratios of all lower coefficients to the leading coefficient.

#### 4. Integer roots contradict the bound

Suppose $a\ge B$. Then $a\ge2S$, and (2) yields

$$
\begin{aligned}
D|\sqrt{F_k(a)}-Q(a)|
&\le\frac{2DS^{r+1}}B+\frac{D}{2B^r}\\
&\le\frac{k}{2^{4k}}+
\frac{2^{-4k-2}}{k^{k+1}}\\
&\le2^{-3k}+2^{-4k-2}<1.
\end{aligned}
$$

Here $S\le k^2$, $B^r\ge B$, and $k\le2^k$ were used. If $F_k(a)=y^2$,
replace $y$ by $|y|$. The quantity $D(y-Q(a))$ is an integer of absolute value
less than 1. It is zero, so $R(a)=0$, contradicting (3). This excludes the
endpoint $a=B$ as well and proves the strict bound.

Finally $B<(64k)^{k+2}$, so the original H3.7 assertion follows too.

### H3.8 Complete exclusions at eight even lengths

Plain statement: for

$$
k\in\lbrace10,12,14,16,20,24,28,32\rbrace,
$$

there are no positive integers $a$ and integer roots $y$ with $P_k(a)+1=y^2$.

Status: computed. The statement has two parts, and they have different
support. For each length the exact polynomial certificate excludes every
$a\ge A_k$; this is a written proof (the
[certificate construction](#certificate-construction-for-a-fixed-length)
below), refereed on 2026-12-09. The starts $1\le a<A_k$ are excluded by the
finite computation H3.18: two programs that share no code, and a third check,
leave no solution. The two parts meet at the explicit endpoint $A_k$, so every
positive start is covered. In each row the bracket really fails at
$a=A_k-1$, so no cutoff can be lowered with this certificate.

| Length $k$ | Denominator $D_k$ | Tail begins at $A_k$ | Finite starts covered | Finite solutions |
| --- | ---: | ---: | ---: | --- |
| 10 | 256 | 20,277 | 20,276 | None |
| 12 | 2 | 88 | 87 | None |
| 14 | 2,048 | 20,606,984 | 20,606,983 | None |
| 16 | 1 | 1,015 | 1,014 | None |
| 20 | 8 | 56,146 | 56,145 | None |
| 24 | 1 | 464,067 | 464,066 | None |
| 28 | 16 | 50,749,689 | 50,749,688 | None |
| 32 | 1 | 397,277,282 | 397,277,281 | None |

The exact coefficients and translated positivity witnesses are in
[`h3-even-product-certificates.json`](../docs/data/h3-even-product-certificates.json).
The separate
[`h3-even-product-verification.json`](../docs/data/h3-even-product-verification.json)
records the second program's check of those identities and of each finite
interval. The bounded part is registered separately as H3.18. Lengths ten,
twelve and sixteen are also checked completely in Lean (H3.10–H3.12).

### H3.9 A scaled square-bracketing certificate

Plain statement: if $D>0$, $Z\ge1$, and integers $D,Z,F$ satisfy

$$
(Z-1)^2<D^2F<Z^2,
$$

then $F$ is not an integer square. For a finite range of starts, a list of
integer roots bracketing each $P_k(a)+1$ supplies a certificate with the same
conclusion at every start in the range.

Proof idea: a hypothetical square $F=y^2$ places the integer $D|y|$ strictly
between $Z-1$ and $Z$. There is no such integer. The finite checker verifies
each strict bracket and its coverage, rather than trusting a root-generating
calculation.

Lean: `Brocard.Windows.not_square_of_scaled_bracket` in
`Brocard/Variants/EvenProductCertificate.lean`. Auxiliary declarations in the
same file establish the finite checker's soundness. In the length-ten and
length-sixteen files a term elaborator proposes the integer root for each
start, in batches of 100, and the Lean kernel checks every strict bracket and
the exact range covered (`decide +kernel`); the proposed roots are not trusted.

## Certificate construction for a fixed length

For a fixed even length, use the polynomial part $Q$ above and take the least
common denominator $D_k$ of its coefficients, which is often much smaller than
$2^{k-1}$. Put $Z_k=D_kQ$ and compute the exact integer polynomial

$$
R_k=D_k^2F_k-Z_k^2.
$$

If $R_k<0$ and $2Z_k-1+R_k>0$, then

$$
(Z_k-1)^2<D_k^2F_k<Z_k^2.
\tag{4}
$$

If the residual has the opposite sign, the analogous upper bracket uses
$0<R_k<2Z_k+1$. The generator checks the required signs exactly after writing
$a=A+t$: nonnegative polynomial coefficients and a strictly positive constant
coefficient prove strict positivity for every $t\ge0$. This is an algebraic
certificate for the infinite tail, not a floating-point root estimate.

### H3.10 Length twelve has no positive starts

Plain statement: for all positive integers $a$ and integers $y$,
$P_{12}(a)+1\ne y^2$.

Proof idea: take $D_{12}=2$ and

$$
Z_{12}(a)=2a^6+66a^5+836a^4+5082a^3+14993a^2+18513a+4851.
$$

The exact residual is

$$
R_{12}(a)=-34749a^4-764478a^3-6017895a^2-19945926a-23532197.
$$

Its coefficients are all negative. After replacing $a$ by $88+t$, the
coefficients of $2Z_{12}-1+R_{12}$, in descending order, are

$$
4,\ 2244,\ 489643,\ 52342422,\ 2755698667,\ 57473352684,\ 8420391840.
$$

They are all positive, so (4) excludes every $a\ge88$. The remaining positive
starts are $1\le a\le87$; direct integer square-root brackets exclude them.

Lean: `Brocard.Windows.twelve_no_solution` in
`Brocard/Variants/ProductsOfTwelve.lean`.

### H3.11 Length ten has no positive starts

Plain statement: for all positive integers $a$ and integers $y$,
$P_{10}(a)+1\ne y^2$.

Proof idea: take $D_{10}=256$ and

$$
Z_{10}(a)=256a^5+5760a^4+46560a^3+162000a^2+219894a+62235.
$$

The exact residual is

$$
R_{10}(a)=-10384000a^4-186912000a^3-1239826500a^2
-3588502500a-3873129689.
$$

After replacing $a$ by $20277+t$, the coefficients of $2Z_{10}-1+R_{10}$,
in descending order, are

$$
512,\ 41536640,\ 1263644525760,\ 17085912659637660,
\ 86634645027565535328,\ 21578478162618102720.
$$

All are positive, while $R_{10}$ has strictly negative coefficients. Thus (4)
excludes every $a\ge20277$. The finite check covers exactly
$1\le a\le20276$.

Lean: `Brocard.Windows.ten_no_solution` in
`Brocard/Variants/ProductsOfTen.lean`.

### H3.12 Length sixteen has no positive starts

Plain statement: for all positive integers $a$ and integers $y$,
$P_{16}(a)+1\ne y^2$.

Proof idea: the square-root polynomial is integral in this case:

$$
\begin{aligned}
Z_{16}(a)={}&a^8+60a^7+1490a^6+19800a^5+151761a^4\\
&+671580a^3+1609180a^2+1741200a+430016.
\end{aligned}
$$

Exact expansion proves $(Z_{16}-1)^2<F_{16}<Z_{16}^2$ for every $a\ge1015$.
The remaining 1,014 positive starts have exact integer square brackets. The
stored certificate contains the residual and translated coefficient lists.

Lean: `Brocard.Windows.sixteen_no_solution` in
`Brocard/Variants/ProductsOfSixteen.lean`.

### H3.18 Independent finite checks for the eight classifications

Plain statement: for each row in the H3.8 table, no integer start in the entire
interval $1\le a<A_k$ makes $P_k(a)+1$ a square. Both methods return the same
empty lists of modular survivors and solutions. This claim concerns those
finite intervals only.

Proof idea: a square integer must be a square modulo each selected prime.
For each length the programs use 64 explicitly listed primes greater than twice
the length. The first 12 give a dense sieve, and the remaining primes filter
its survivors. Every remaining candidate receives an exact integer square
test. The two programs share the certificate data and mathematical target,
but no implementation code:

| Component | Generator and first check | Independent verifier |
| --- | --- | --- |
| Product polynomial | Sequential multiplication | Balanced multiplication tree |
| Translation $a=A+t$ | Binomial coefficient expansion | Horner substitution |
| Modular value | Direct product of factors | Horner evaluation of expanded polynomial |
| Quadratic-residue test | Enumerated square residues | Euler's criterion, with independent primality checks |
| Interval coverage | Segmented byte-stride deletion | Periodic byte masks intersected as integers |
| Traversal | Increasing primes; fixed segment size | Reverse prime order; a different segment size |
| Exact survivor test | Fresh product and `math.isqrt` | Balanced product and binary integer square root |

For smaller finite ranges, full direct-product and sliding-product scans also
agree. As positive and exceptional controls, the programs recover exactly
$(a,y)=(2,71)$ at length six, recover no positive starts at length eight, and
reject length four as an exact polynomial square instead of manufacturing a
strict tail certificate. Tests also reject corrupted coefficients, a shifted
cutoff that fails at its endpoint, invalid prime inputs, and inconsistent
finite coverage.

A third check, [`even_product_third_check.py`](../scripts/variants/even_product_third_check.py),
was added in the referee pass on 2026-12-09. It uses 14 primes that are
disjoint from the 64 above (the primes in $(k,2k]$, then primes above the
largest of the 64), so many starts survive its sieve, and it gives every
survivor an exact integer square-root test: 10,861 starts at length 14,
285,366 at length 28 and 1,890,511 at length 32. It finds no solution in any
of the eight intervals and recovers $(2,71)$ at length six. Its tests confirm
that it strikes no start at length four, where every start is a solution. The
first two programs remove every start of the large intervals modulo some
prime, so their exact tests never run there; the third check closes that gap.

The extra certificate records for lengths 22, 26 and 30 contain `finite: null`.
This explicitly records that a tail certificate alone does not classify the
unexamined smaller starts. Length eighteen is complete through the separate
refinement and finite calculation in H3.19–H3.21.

### H3.19 Keeping the denominator's residue class

Plain statement: suppose $D\ge1$, $Z(X)=\sum_{i=0}^m z_iX^i$ has positive
integer coefficients, $2z_0>D$, and

$$
D^2F(a)=Z(a)^2-\sum_{j=0}^{m-1}b_j a^j,
$$

where the $b_j$ are nonnegative integers and at least one is positive. Define

$$
C=\max_{0\le j<m}\left\lceil\frac{b_j}{2z_{j+1}}\right\rceil,
\qquad
s(a)=1+((Z(a)-1)\bmod D)\in\lbrace1,\ldots,D\rbrace.
$$

If $a\ge1$ and $F(a)$ is a square, then

$$
\boxed{a\thinspace s(a)<C.}
\tag{5}
$$

Proof idea: the possible scaled square root belongs to the lattice $D\mathbb Z$.
The immediately preceding lattice point below $Z(a)$ is $Z(a)-s(a)$, which can
be considerably farther away than the integer $Z(a)-1$.

**Proof.** Write $B(a)=\sum b_ja^j$. Since $a\ge1$ and $B\ne0$, one has
$B(a)>0$. If $F(a)=y^2$, put $q=D|y|$. The displayed identity gives $q<Z(a)$,
and the congruence condition gives $q\le Z(a)-s(a)$. The right side is
nonnegative: it is $D\lfloor(Z(a)-1)/D\rfloor$.

If $a\thinspace s(a)\ge C$, pair each term $b_ja^j$ with
$2s(a)z_{j+1}a^{j+1}$ to obtain

$$
\begin{aligned}
2s(a)Z(a)-s(a)^2-B(a)
&=s(a)(2z_0-s(a))\\
&\quad+\sum_{j=0}^{m-1}a^j
   \bigl(2s(a)az_{j+1}-b_j\bigr)>0.
\end{aligned}
$$

All terms in the sum are nonnegative by the definition of $C$, and the first
term is strictly positive because $s(a)\le D<2z_0$. Thus
$D^2F(a)>(Z(a)-s(a))^2\ge q^2$, a contradiction. This includes the case
$Z(a)\equiv0\pmod D$, where $s(a)=D$ rather than zero.

The condition is periodic apart from the factor $a$. For each residue
$u\in\lbrace0,\ldots,D-1\rbrace$, let $s_u=s(u)$, set the first positive start
$\alpha_u=u$ for $u>0$ and $\alpha_0=D$, and set

$$
M_u=\left\lfloor\frac{C-1}{s_u}\right\rfloor.
$$

The complete finite exceptional set is the union of the disjoint progressions

$$
\alpha_u,\ \alpha_u+D,\ \ldots\ \le M_u.
\tag{6}
$$

Its cardinality in a class is zero when $M_u<\alpha_u$, and otherwise
$1+\lfloor(M_u-\alpha_u)/D\rfloor$. This proves both exhaustiveness and the
strict endpoint convention used by the two implementations.

### H3.20 Length eighteen has no positive starts

Plain statement: for all positive integers $a$ and integer roots $y$,
$P_{18}(a)+1\ne y^2$.

Proof idea: apply H3.19 to the exact square-root numerator at denominator
$D=65{,}536$. Its coefficient domination bound is
$C=153{,}119{,}304{,}160$. The resulting set (6) contains 28,879,693 positive
starts; two independent progression sieves exclude all of them. Every other
positive start is excluded by the algebraic inequality (5).

The ordinary consecutive-square certificate would require checking the whole
interval below 153,119,304,152. Preserving the denominator therefore makes this
classification practical.

Status: computed. The reduction to the exceptional set is the refereed written
proof H3.19. The exclusion of the 28,879,693 exceptional starts is the finite
computation H3.21. Nothing of this length is formalized in Lean.

### H3.21 Independent finite check for length eighteen

Plain statement: no start in the H3.19 exceptional set for length eighteen
makes $P_{18}(a)+1$ a square. Both methods agree on 28,879,693 starts, the largest
153,119,297,181, and empty modular-survivor and solution lists.

Proof idea: enumerate the disjoint progressions (6) and sieve their finite index
intervals. The first implementation evaluates $Z(u)\bmod D$ directly and uses
the floor formula for each class. The independent implementation obtains the
periodic residues by forward differences, uses an equivalent ceiling formula,
and checks the last included and first excluded endpoints. Modular filtering
uses the two separate arithmetic methods described in H3.18, adapted to the
progression $\alpha_u+iD$.

The SHA-256 digest of the ordered progression description agrees between the
implementations:

```
5a937f1d47e2c22be28869629b0ad5e5aee37c074e96367774fb2178e0ff07b2
```

This digest is an integrity check on the compact description, not a substitute
for enumerating and verifying its complete finite ranges.

The third check described under H3.18 also covers this set. It recomputes $C$
and the 65,536 residues from the certificate's coefficients by direct modular
powers, and finds the same count and the same largest start. With 20 disjoint
primes, 379 exceptional starts survive its filter; each gets an exact
square-root test, and none is a solution.

## Reproduction

From the repository root. The first two programs refuse to overwrite a file,
so they write new files, which are then compared with the committed ones.

```sh
uv sync --frozen
uv run python scripts/variants/even_product_certificates.py \
  --lengths 6 8 10 12 14 16 18 20 22 24 26 28 30 32 \
  --residue-class-limit 1000000 \
  --output /tmp/h3-certificates.json
cmp /tmp/h3-certificates.json docs/data/h3-even-product-certificates.json
uv run python scripts/variants/verify_even_products.py \
  docs/data/h3-even-product-certificates.json --output /tmp/h3-verified.json
cmp /tmp/h3-verified.json docs/data/h3-even-product-verification.json
uv run python scripts/variants/even_product_third_check.py
uv run pytest tests/test_even_product_certificates.py
```

On 2026-12-09 both comparisons were byte for byte equal, and the three
programs took about 15, 14 and 21 seconds on one core. The finite ranges hold
469,175,540 starts for the eight lengths of H3.18 and 28,879,693 for length
eighteen. The third program prints one line per length with its primes, the
number of starts it covered, the number it tested exactly and the solutions.
It fails if the solutions differ from those recorded in the certificate file;
the count and largest start at length eighteen are printed for comparison, not
checked by the program. The Lean proofs are rebuilt and audited with the
project's `uv run claims lean-verify`.

## Scope and limitations

The uniform theorem gives an effective algorithm for each fixed even $k\ge6$:
check the finitely many starts below its bound. The sharper per-length
certificates make particular classifications practical. Neither conclusion
excludes $a=1$ as $k$ varies without bound, which is the original Brocard
problem; this is the existing obstacle G9.

The method deliberately omits odd lengths: their square-root expansions have
half-integral leading degree, so the rational polynomial and denominator-grid
argument does not apply. Length four is omitted for the explicit identity
above. Finite computations are only the bounded component of each complete
classification; the infinite component is supplied separately by a polynomial
inequality (the tail certificate, or H3.19 at length eighteen).

The residue refinement is not always faster. For example, at length sixteen
the ordinary tail cutoff is only 1,015, so that certificate is preferable.
At length twenty-two the refined exceptional set still contains
12,460,754,188 starts. Its full finite verification was not run here. The
ordinary tail cutoffs for lengths 22, 26 and 30 are 452,420,485,347,121,
3,897,700,942,901,197,319 and 23,060,745,354,661,304,625,865; the starts below
them were not searched by this method. The original `finite: null` records
remain unchanged. The [multistep extension](H-multistep-even-products.md)
uses separate certificates for lengths 22, 26 and 30 and also excludes
lengths 36, 40, 44 and 48. Its second finite domain covers all possible
square-root gaps above the start cutoff.
