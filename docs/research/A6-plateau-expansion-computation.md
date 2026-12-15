# A6 expanded plateau computations: evidence and reproduction

Date: 2026-12-10.

The expansion starts from branch commit
8aad62000781e96b00bcda2db56108b18659f599. The original research branch
started from origin/main commit
fbbc55d9492c906d889f8704c818c675826cd9e4.
This note supports the finite computation claim A6.52. Its mathematical
applications are proved separately in
[the structural note](../../branches/A-pell-structural-plateaus.md) and
[the multiprime note](../../branches/A-pell-multiprime-plateaus.md).

## Retained scope

The [compact manifest](../data/A6-plateau-expansion.json) contains:

| Item | Exact scope |
|---|---|
| Factorial records | Every $4\le n\le50$, including failed hypotheses |
| Distinct imaginary fields | 44 |
| Positive definite reduced primitive forms counted | 2,514,254 |
| Real quadratic orders | 42 |
| Real reduced primitive states counted | 1,960,861 |
| Retained ordinary-cycle representatives and lengths | 4,366 |
| Odd ramified comparisons | 18 specified pairs $(n,p)$ |
| Small mirror controls | $D=5,21,42$, with triadic levels $0,\ldots,4$ |

The 18 ramified pairs are

$$
\begin{split}
&(15,5),(16,5),(18,5),(24,7),(25,7),(26,7),\\
&(30,5),(31,5),(32,5),(34,5),(34,11),\\
&(35,7),(35,11),(38,7),(38,11),(39,7),(39,11),(39,13).
\end{split}
$$

This list is a selected experiment, not an exhaustive search over every
ramified prime for every $n\le50$. The imaginary-field experiment does
cover every factorial index in its stated range.

The manifest is 110,343 bytes, with SHA256
27f3430741225039eb92d7ee10b63e49060415f0e76eeff4df4030ba3696aa76.
The original [85-order evidence](../data/A6-plateau-certificates.json) is
preserved separately. No prior certificate was replaced.

## Orders, fields, and class-number normalization

For squarefree $D>1$, put $F=\mathbb Q(\sqrt D)$. A real record
with relative conductor $f$ refers to

$$
\mathcal O_f=\mathbb Z[f\sqrt D],\qquad
\operatorname{disc}(\mathcal O_f)=4Df^2.
$$

Its conductor relative to the maximal order is $f$ if
$D\not\equiv1\pmod4$, and $2f$ if $D\equiv1\pmod4$. Both conductors
are recorded. This distinction matters, for example, for
$D=1\thinspace077\thinspace205$: the $p=5$ comparison uses maximal-order
conductors two and ten.

The real class numbers are **narrow** class numbers. With $M=Df^2$,
the reduced states are

$$
\alpha=\frac{b+\sqrt M}{a},\qquad
0\le b<\sqrt M,\quad
\sqrt M-b<a<\sqrt M+b,\quad
a\mid M-b^2,
$$

subject to

$$
\gcd\negthinspace\left(a,2b,\frac{M-b^2}{a}\right)=1.
$$

They represent the primitive indefinite forms
$(a,-2b,(b^2-M)/a)$. Ordinary continued-fraction successor has
determinant minus one. Its square gives the proper equivalence relation.
Consequently an ordinary cycle of odd length gives one proper cycle,
while one of even length gives two. The producer uses this parity
formula; the verifier directly counts orbits of the squared successor.
The reduced-irrational and class-orbit interpretation is the one used
in Section 1 of
[Kaneko, Sakata, and Takeuchi](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf)
and in the normalization of A6.39.

The mirror records refer to the **maximal imaginary order**:

$$
q=\begin{cases}-D/3,&3\mid D,\cr-3D,&3\nmid D,\end{cases}
\qquad
\Delta_\ast=\begin{cases}q,&q\equiv1\pmod4,\cr4q,&q\not\equiv1\pmod4.\end{cases}
$$

Their ordinary class number is the number of primitive positive
definite reduced forms of discriminant $\Delta_\ast$, with

$$
|b|\le a\le c,\qquad
b\ge0\text{ if }|b|=a\text{ or }a=c.
$$

These boundary conventions retain each proper class once, including
ambiguous classes. The boundary count is retained as a separate check.

## Producer: enumeration by leading coefficient

[The producer](../../scripts/arithmetic/pell_plateau_expansion.py)
uses integer arithmetic throughout. It obtains prime factors from a
sieve, solves square-root congruences modulo odd primes by
Tonelli--Shanks, lifts roots to prime powers, and combines them by the
Chinese remainder theorem. Powers of two and roots with positive prime
valuation are handled explicitly.

For real states, reduction implies $1\le a<2\sqrt M$.
For each such $a$, the program enumerates every solution of
$b^2\equiv M\pmod a$. The reduced interval for $b$ is

$$
|\sqrt M-a|<b<\sqrt M.
$$

Its length is at most $a$. Thus a residue class has at most one
candidate, namely its largest representative at most
$\lfloor\sqrt M\rfloor$. The program checks the exact reduction and
primitiveness inequalities, forms the successor permutation, and
partitions its entire state set into cycles. All comparisons involving
$\sqrt M$ are replaced by integer square comparisons.

For imaginary forms, reduction implies
$1\le a\le\lfloor\sqrt{|\Delta_\ast|/3}\rfloor$. At each $a$, all roots
of $b^2\equiv\Delta_\ast\pmod{4a}$ are enumerated. Representatives in
$[-a,a]$ determine $c=(b^2-\Delta_\ast)/(4a)$; the reduction,
primitiveness, and boundary tests leave precisely the complete
reduced form set.

Neither enumeration constructs a fundamental Pell unit, a regulator,
or an analytic class-number approximation. Real cycle enumeration
does retain infrastructure information, but it does not reconstruct a
class number from a previously computed fundamental-unit coefficient.

## Independent verifier: a sieve over the middle coefficient

[The verifier](../../scripts/arithmetic/verify_pell_plateau_expansion.py)
does not import the producer. It reverses the enumeration order and
uses a different modular-root algorithm, **Cipolla's algorithm**.

For an imaginary discriminant, it runs over

$$
0\le b\le\lfloor\sqrt{|\Delta_\ast|/3}\rfloor,\qquad
b\equiv\Delta_\ast\pmod2,
$$

and simultaneously factors

$$
Q(b)=\frac{b^2-\Delta_\ast}{4}.
$$

For each odd prime $p$ up to
$\lfloor\sqrt{|\Delta_\ast|/3}\rfloor$, Cipolla roots identify exactly
the arithmetic progressions on which $p\mid Q(b)$; all powers of
that prime are removed. Powers of two are removed directly. Since
$Q(b)\le|\Delta_\ast|/3$, any remaining factor greater than one is prime:
otherwise it would have a prime divisor within the completed sieve.
Thus each value is completely factored, without probabilistic
factorization or a primality assumption on an unchecked large factor.

Every divisor $a\mid Q(b)$ satisfying $b\le a\le\sqrt{Q(b)}$
gives $c=Q(b)/a$. Primitiveness is checked. A negative $b$ partner
is added precisely when $0<b<a<c$. This gives all reduced primitive
forms and implements the same boundary convention by a separate path.

For real forms, the verifier instead factors every
$Q(b)=M-b^2$, for $0\le b\le\lfloor\sqrt M\rfloor$, using a
sieve through $\lfloor\sqrt M\rfloor$. The same leftover-prime argument
applies because $0<Q(b)\le M$. It enumerates all divisors $a\mid Q(b)$,
checks the exact reduced interval and primitiveness, constructs all
successors, and counts the proper two-step orbits directly.

These are classical complete enumeration designs. The official
[FLINT documentation](https://flintlib.org/doc/algorithms/number-theory/binary-quadratic-forms.html)
describes the same leading-coefficient and middle-coefficient approaches
for imaginary forms, under qfb_reduced_forms_large and
qfb_reduced_forms. The programs here are independent standard-library
implementations, with the exhaustion arguments given above; they do
not call FLINT or depend on a software class-group oracle.

## Manifest semantics and finite inequalities

Each complete imaginary form set is sorted numerically by $(a,b,c)$.
Each real state set is sorted numerically by $(a,b,a',b')$, where
$(a',b')$ is its successor. A row is serialized as comma-separated
base-ten integers followed by a single ASCII newline, with no spaces.
SHA256 is applied to the concatenated rows. Thus a real hash commits
to both the state set and the successor map.

The manifest retains counts and these complete-set fingerprints,
plus all ordinary-cycle representatives and lengths. It does **not**
retain the millions of full form rows. It is therefore a compact
reproduction manifest: verification still regenerates the complete
sets. The independently computed class counts are checked directly,
and agreement of the canonical hashes checks the normalized form sets.
For real orders, the retained cycle cover is also checked against every
independently regenerated state.

The verifier enforces the exact schema keys, experiment scope, field
and order references, conductors, discriminants, class counts, hashes,
cycle cover, and strict finite inequalities. It extracts $D,s$ by
direct division of the full factorial; the producer uses Legendre
valuations instead. For

$$
c=\lceil\sqrt{D+1}\rceil,\qquad
K=\max\lbrace j:T_j(c)^2\le n!+1\rbrace,
$$

the producer uses the Chebyshev recurrence. The verifier uses the
independent identity

$$
T_j(c)=\sum_{i=0}^{\lfloor j/2\rfloor}
 \binom j{2i}c^{j-2i}(c^2-1)^i.
$$

Every claimed exclusion retains and verifies both exact endpoints

$$
T_K(c)^2\le n!+1<T_{K+1}(c)^2
$$

and a certified divisor strictly greater than $K$. Large integers in
the JSON are decimal strings, so reproduction does not depend on
floating-point JSON number handling.

## Results and controls

The mirror criterion and its finite inequality exclude exactly

$$
9,20,21,22,24,25,29,30,31,32,38,39,41,42,45,50
$$

within the retained range. This list describes this particular
criterion's output; a row without an exclusion can fail either its
arithmetic hypothesis or the strict finite inequality.

For example, at $n=50$,

$$
D=71\thinspace661\thinspace341\thinspace518,\quad
\Delta_\ast=-859\thinspace936\thinspace098\thinspace216,\quad h(\Delta_\ast)=445\thinspace952.
$$

Here $D\not\equiv6\pmod9$, $3\nmid h(\Delta_\ast)$,
$v_3(s)=11$, and the applicable loss is one. The certified divisor is
$3^{10}=59\thinspace049$, while $K=5$. The exact retained bracket is

$$
\begin{split}
c&=267\thinspace697,\\
T_5(c)&=21\thinspace995\thinspace685\thinspace615\thinspace468\thinspace031\thinspace732\thinspace430\thinspace873\thinspace137,\\
T_6(c)&=11\thinspace776\thinspace358\thinspace104\thinspace366\thinspace808\thinspace205\thinspace942\thinspace939\thinspace443\thinspace793\thinspace601.
\end{split}
$$

The verifier checks their squared comparison with $50!+1$.
The largest imaginary discriminant actually counted is the
nonmember at $n=43$:
$\Delta_\ast=-7\thinspace715\thinspace029\thinspace533\thinspace640$, with class number $543\thinspace744$
divisible by three.

Sixteen of the 18 ramified pairs have initial class equality and
satisfy the strict finite exclusion. In every such pair both
one-order sufficient tests also hold:

$$
p\nmid h^+(4Dp^2),\qquad h^+(4Dp^2)<pG_0,
$$

where $G_0$ is the narrow genus divisor specified in the multiprime
note. The two retained negative controls are

$$
\begin{array}{c|c|c|c}
n&p&h^+(4D)&h^+(4Dp^2)\cr \hline
34&11&384&4224=11\cdot384\\
39&13&128&1664=13\cdot128.
\end{array}
$$

No exclusion is asserted from those failed initial-equality tests.

The small controls retain

| $D$ | $\Delta_\ast$ | $h(\Delta_\ast)$ | $(H_{3,0},\ldots,H_{3,4})$ | $r_3$ | $b_3$ |
|---:|---:|---:|---|---:|---:|
| 5 | $-15$ | 2 | $(1,2,6,6,6)$ | 2 | 2 |
| 21 | $-7$ | 1 | $(2,6,6,6,6)$ | 1 | 1 |
| 42 | $-56$ | 4 | $(4,4,12,36,36)$ | 3 | 3 |

The first two controls show why the conductor-two loss cannot simply
be omitted. The third shows why the excluded ramified residue
$D\equiv6\pmod9$ remains necessary despite a mirror class number
prime to three.

## Exact reproduction and verification status

Run from the repository root:

~~~sh
python3 --version
python3 -I scripts/arithmetic/pell_plateau_expansion.py \
  --output /tmp/A6-plateau-expansion-replay.json
cmp docs/data/A6-plateau-expansion.json \
  /tmp/A6-plateau-expansion-replay.json
python3 -I scripts/arithmetic/verify_pell_plateau_expansion.py \
  docs/data/A6-plateau-expansion.json --check-corruptions
python3 -I -O scripts/arithmetic/verify_pell_plateau_expansion.py \
  docs/data/A6-plateau-expansion.json --check-corruptions
sha256sum docs/data/A6-plateau-expansion.json
~~~

The initial producer and independent verifier completed under
**Python 3.12.16**, using only the standard library. The verifier
reported all 44 imaginary fields and 42 real orders verified, with
the counts above. Its six deliberate corruptions were rejected:
incorrect imaginary class count, incorrect complete form hash,
incorrect absolute conductor, omitted real cycle, ignored
$D\equiv6\pmod9$ exception, and incorrect Chebyshev cap. All validation
uses explicit exceptions, so Python's -O does not remove checks.
The independent referee also completed the optimized verifier run.
The final producer replay matched the retained manifest byte for byte.

One measured producer replay under Python 3.12.16 took **26.843 seconds**
elapsed and reported **323,384 KiB** peak child resident memory, using
Python subprocess timing and resource.getrusage. These are observations
from this execution environment, not portable performance claims.
The initial runs did not retain elapsed time or peak memory.
Both algorithms retain working arrays and complete form/state sets;
the compact size of the committed manifest is not a bound on
verification memory. The longest real set contains 534,618 states,
for $D=1\thinspace531\thinspace628\thinspace098,f=13$.

The repository's declared development interpreter is Python 3.14 or
later. These standalone scripts also run in the available 3.12
interpreter; this does not assert that the full pinned development
suite was installed or run. The computations are **computed** evidence,
not Lean-formalized results. They use neither abc nor GRH.
They establish no density or infinitude statement for factorial
indices satisfying the structural mirror condition.
