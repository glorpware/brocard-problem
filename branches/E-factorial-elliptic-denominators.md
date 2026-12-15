# E6 — Constructive factorial divisibility on the coupled-square curve

**Final handoff:** [E6 closure](../docs/research/E6-finalization.md) links the
registered results, subsequent unreviewed drafts, replayed finite certificates,
and remaining verification obligations. No draft status is promoted by that
handoff.

**Continuation:** [E6.7–E6.11](E-factorial-elliptic-refinements.md) give explicit
height constants and an onset, identify the least-height tuple at every index,
prove the permanent correction at 211, extend the finite local data to 100,000,
and improve the asymptotic height exponent from $2/3$ to $5/6$ using complex
multiplication. The original statements and finite certificate below remain
valid with their stated ranges.

This branch studies the fixed system from E1.21:

$$
a^2-6b^2=c^2,\qquad a^2+6b^2=d^2,\qquad
a,b,c,d>0,\qquad \gcd(a,b)=1. \tag{1}
$$

It gives an exact algorithm for imposing $n!\mid b$, proves unconditional
height bounds for **every** primitive tuple in (1), and applies a published
theorem to the additional condition that $b$ is a perfect power. None of these
conclusions assumes abc. The standing abc hypothesis remains relevant to the
more general binary-form systems in E1.18–E1.20.

This is a follow-up to the existence argument in
[E1.21](E-factorial-binary-forms.md#e121-the-four-square-boundary-is-attained).
It does not exclude any new index in $n!+1=m^2$. No claim of novelty is made.
The complete proofs below use standard published elliptic-curve results and
the recorded Mordell–Weil group of one specified curve.

## Setup and results

Put

$$
E:\ y^2=x^3-36x,\quad P=(12,36),\quad
Q=2P=(25/4,-35/8).
$$

For $r\ge1$, write $x(rQ)=a_r^2/b_r^2$ with $a_r,b_r>0$ coprime. Define
$c_r,d_r$ as the positive square roots in (1), and put
$H_r=\max(a_r^2,b_r^2)$. These objects exist by E6.1.
The symbol $b_r$ means the square root of the reduced denominator of $x(rQ)$,
not the denominator of $y(rQ)$.

Let $R_n$ be the smallest positive $r$ such that $n!\mid b_r$, and write
$\mathcal P(n)=\prod_{p\le n}p$, with an empty product equal to one.

| Result | Scope |
| --- | --- |
| E6.1 | Every primitive positive tuple in (1) occurs at exactly one positive index $r$, up to the sign of the elliptic ordinate. |
| E6.2 | An explicit least common multiple of local ranks gives $n!\mid b_r\iff R_n\mid r$. |
| E6.3 | $R_n\mid n!$ for all $n\ge0$, and $R_n\mid 3n!/\mathcal P(n)$ for $n\ge3$. |
| E6.4 | $\log R_n\ge\frac13\log(n!)-O(n)$. Every tuple with $n!\mid b$ has $H\ge\exp((n!)^{2/3-\varepsilon})$ eventually, for each $\varepsilon>0$. |
| E6.5 | Exact local data through $p=1000$ and periods through $n=1000$, with independent arithmetic checks. |
| E6.6 | Only finitely many primitive tuples have $b$ a perfect power, uniformly over all exponents at least two. The argument gives no numerical cutoff. |

E6.1–E6.4 and E6.6 are written proofs whose review status is recorded in the
claims database. E6.5 is a finite computation. The standalone
[Lean source](../lean/FactorialEllipticDenominators.lean) checks algebraic
identities and finite-lcm assembly; it does not formalize the full elliptic,
valuation, or height arguments.

### E6.1 All primitive tuples are in one doubled orbit

**Plain statement:** The tuples in (1) are precisely
$(a_r,b_r,c_r,d_r)$, $r\ge1$. In particular every such tuple has even $b$,
and $\gcd(a,6)=1$.

**Proof idea:** First, $P$ has infinite order: $Q=2P$ is nonintegral, whereas
Lutz–Nagell makes every rational torsion point integral on this integral short
Weierstrass model. For each of the three roots $e=0,6,-6$, the usual doubling
identity is

$$
x(2T)-e=
\left(\frac{(x(T)-e)^2-(e-e')(e-e'')}{2y(T)}\right)^2,
\tag{2}
$$

where $e',e''$ are the other roots. Apply this to $T=rP$. The denominator
is nonzero, and none of the three squares vanishes, since that would make
$2rP$ a point of order two. Thus $x(rQ)>6$, and the reduced coordinates yield
a positive primitive tuple. A rational number whose square is an integer is
an integer. This proves existence of the four integer roots.
[Milne, II §2 and Theorem 5.1][milne]

For the converse, start with any tuple in (1), and set

$$
S=a^2+ac+ad+cd,\qquad T=(a+c)(a+d)(c+d).
$$

The elementary factorizations

$$
\begin{aligned}
S&=(a+c)(a+d),\\
S-6b^2&=(a+c)(c+d),\\
S+6b^2&=(a+d)(c+d)
\end{aligned}
$$

give $T^2=S^3-36Sb^4$. Hence
$V=(S/b^2,T/b^3)$ is a rational point of $E$. Positivity ensures $bT\ne0$.
Two further identities,

$$
3S^2-36b^4=2T(a+c+d),\qquad
(a+c+d)^2-2S=a^2,
$$

show that the tangent slope at $V$ is $(a+c+d)/b$ and that
$x(2V)=a^2/b^2$. Therefore the point associated with the tuple lies in
$2E(\mathbb Q)$, with either choice of the sign of its ordinate.
More explicitly, $(a+c+d)(S-a^2)-T=acd$ gives
$2V=(a^2/b^2,acd/b^3)$; using $-V$ changes the ordinate sign.
The standalone Lean source checks the halving construction's curve
and $x$-coordinate identities.

The necessary global input is the **full** Mordell–Weil group, not just the
existence of a nontorsion point. The LMFDB entry 576.c3 (Cremona 576h2) records

$$
E(\mathbb Q)=\mathbb ZG\oplus
\langle(0,0),(6,0)\rangle,\qquad G=(-3,9),
$$

with torsion group $(\mathbb Z/2\mathbb Z)^2$ and rank bounds $[1,1]$.
Its reliability documentation describes rigorous rank and generator
computations for this range of conductors. We use this published database
input; we do not claim to have rerun a Mordell–Weil saturation calculation.
Direct addition gives $P=G+(0,0)$, so $2E(\mathbb Q)=\mathbb ZQ$.
This proves completeness. Since $Q$ is nontorsion, equal $x$ coordinates mean
opposite multiples; exactly one index is positive.
[Curve and generators][lmfdb] · [Underlying data][lmfdb-data] ·
[Reliability][lmfdb-reliability]

For the parity statements, if $b$ were odd, primitivity and (1) modulo eight
would require a square congruent to $3$, $6$, or $7$, a contradiction.
Thus $b$ is even and $a,c,d$ are odd. If $3\mid a$, then $3\nmid b$ and
$a^2-6b^2$ has 3-adic valuation one, again impossible for a square.

An additional useful recurrence requires no fraction reduction. From any
tuple in (1), define

$$
\begin{aligned}
A&=a^4+36b^4,& B&=2abcd,\\
C&=a^4-12a^2b^2-36b^4,&
D&=a^4+12a^2b^2-36b^4.
\end{aligned}
$$

Then $A^2-6B^2=C^2$ and $A^2+6B^2=D^2$. Taking $|C|,|D|$ gives
the tuple at the doubled index. To check primitivity, a prime dividing
$A$ and $B$ cannot divide $a$ or $b$ unless it divides $6$; if it divides
$c$ or $d$, the equations imply $A\equiv72b^4\pmod p$, with the same
conclusion. But $\gcd(A,6)=1$, by the parity and 3-adic observations.
Thus $\gcd(A,B)=1$. The square identities, rather than this entire gcd
argument, are the part checked in Lean.

### E6.2 Exact local periods and the factorial period

**Plain statement:** Let $\rho_p$ be the least $r\ge1$ with $p\mid b_r$,
and put $\lambda_p=v_p(b_{\rho_p})$. For every prime and positive $r$,

$$
v_p(b_r)=
\begin{cases}
0,&\rho_p\nmid r,\\
\lambda_p+v_p(r/\rho_p),&\rho_p\mid r.
\end{cases} \tag{3}
$$

At the bad primes,

$$
(\rho_2,\lambda_2)=(1,1),\quad
(\rho_3,\lambda_3)=(3,1),\quad
v_2(b_r)=1+v_2(r),\quad v_3(b_r)=v_3(r).
\tag{4}
$$

For $p\ge5$, $\rho_p$ is the order of $Q$ in $E(\mathbb F_p)$ and

$$
\rho_p\mid\operatorname{card}E(\mathbb F_p)/4,\qquad
\rho_p\le(p+1+2\sqrt p)/4<p. \tag{5}
$$

Writing $k_p(n)=v_p(n!)$, the exact period is

$$
R_n=\operatorname{lcm}\left(
2^{\max(k_2(n)-1,0)},\ 3^{k_3(n)},\space
\left\lbrace\rho_p p^{\max(k_p(n)-\lambda_p,0)}:5\le p\le n\right\rbrace
\right).
\tag{6}
$$

The set in braces ranges over primes. Then

$$
n!\mid b_r\quad\Longleftrightarrow\quad R_n\mid r. \tag{7}
$$

In particular $R_0=R_1=R_2=1$ and $R_n\mid R_{n+1}$.

**Proof idea:** Denominators of multiples form a strong divisibility
sequence. Thus a prime dividing both $b_r$ and $b_{\rho_p}$ divides
$b_{\gcd(r,\rho_p)}$; minimality of $\rho_p$ gives $\rho_p\mid r$.
Nowroozi–Siksek, Proposition 5 and its following paragraph, give exact
valuation lifting for every prime when the integral model has even
$a_1$. Here $a_1=0$. This includes $p=2$ and does not assume good
reduction. It proves (3). [Nowroozi–Siksek][nowroozi]

Direct rational addition gives
$b_1=2$, $b_2=140$, $b_3=2639802$, with $v_3(b_3)=1$.
These first three terms establish both minimal ranks in (4), so no
good-reduction assertion at $3$ is needed. Equivalently, the reduction of
$Q$ at $3$ is the nonidentity smooth point $(1,2)$ on the cuspidal cubic,
whose smooth group has order three.

At a good prime $p\ge5$, reduction identifies $\rho_p$ with the order
of $Q$. The four rational 2-torsion points remain distinct, and $Q=2P$.
The image of doubling has size $\operatorname{card}E(\mathbb F_p)/4$, so Lagrange's theorem
and Hasse's bound give (5). This is where the factor four enters.
[Milne, II §3 and IV Theorem 9.4][milne]

For $p^k$ with $k\ge1$, equation (3) is equivalent to
$\rho_p p^{\max(k-\lambda_p,0)}\mid r$. For $k=0$ the local constraint
is empty, with period one. Taking the finite least common multiple gives
(6)–(7). The Lean file checks this last lcm assembly with the local
equivalences as explicit hypotheses.

There is **no assumption that $\lambda_p=1$**. E6.5 finds
$\lambda_{211}=2$, which changes the least period.

### E6.3 Universal and compressed explicit constructions

**Plain statement:** For every $n\ge0$, $R_n\mid n!$. For every $n\ge3$,

$$
\boxed{R_n\mid 3\thinspace\frac{n!}{\mathcal P(n)}.} \tag{8}
$$

Consequently $(n!)Q$ constructs a tuple with $n!\mid b$ for every $n$;
the multiple $[3n!/\mathcal P(n)]Q$ also does so for $n\ge3$.
The first possible positive index is $R_n$.
Moreover,

$$
\log R_n\le\log(n!)-n+o(n). \tag{9}
$$

If all good primes $p\le n$ have $\lambda_p=1$, equality holds in
$R_n=3n!/\mathcal P(n)$ for $n\ge3$.

**Proof idea:** From $\rho_p<p$, we get $\rho_p\mid(p-1)!\mid n!$
and $\gcd(\rho_p,p)=1$. The local $p$-power factor in (6) also divides
$n!$. Their product therefore divides $n!$. The two bad-prime factors
divide $n!$ as well, proving the first assertion.

For the sharper result, put $A_n=n!/\mathcal P(n)$ and observe the
elementary absorption lemma

$$
1\le m\le n/2\quad\Longrightarrow\quad m\mid A_n. \tag{10}
$$

Indeed, $q^a\mid m$ implies $n\ge2q^a$. Legendre's formula then gives

$$
v_q(n!)\ge\sum_{j=1}^a2q^{a-j}\ge2a\ge a+1,
$$

so $v_q(A_n)\ge a$. At $p\ge7$, (5) implies $\rho_p\le p/2$.
At $5$, direct reduction gives $\rho_5=2\le5/2$.
Thus every good rank $\rho_p$ divides $A_n$. Also
$p^{\max(k_p-\lambda_p,0)}\mid A_n$ since $\lambda_p\ge1$.
Their coprimality proves that every good local period divides $A_n$.
The factor at $2$ divides $A_n$, and the factor at $3$ divides $3A_n$.
This proves (8), including $n=3,4,5$.

Taking logarithms yields
$\log R_n\le\log(n!)-\vartheta(n)+\log3$.
The prime number theorem, equivalently $\vartheta(n)=n+o(n)$, gives
(9). The exact divisibility statement (8) needs no prime-distribution
theorem. [NIST DLMF, §27.2(i), equation 27.2.3][pnt]

If every good $\lambda_p=1$, the mandatory prime-power factors in (6)
already have least common multiple $3A_n$; (8) gives the reverse
divisibility. This sufficient condition is not an asserted universal law.

### E6.4 Unconditional height bounds for every primitive tuple

**Plain statement:** There is a constant $C_E>0$ such that

$$
\log R_n\ge\tfrac13\log(n!)-C_E n
\quad\text{for all sufficiently large }n. \tag{11}
$$

Let $H_{\min}(n)$ be the least $\max(a^2,b^2)$ among all tuples (1)
with $n!\mid b$. It is defined for every $n$, and

$$
\tfrac23\log(n!)-O(n)
\ \le\ \log\log H_{\min}(n)
\ \le\ 2\log(n!)-2n+o(n). \tag{12}
$$

In particular, for every $\varepsilon>0$, all such tuples at sufficiently
large $n$ satisfy

$$
\boxed{\max(a^2,b^2)\ge
\exp\big((n!)^{\thinspace2/3-\varepsilon}\big).} \tag{13}
$$

For this fixed system, this proves an unconditional form of the height
barrier that E1.21 obtained from abc. The assertion is asymptotic:
no numerical onset is supplied.

**Proof idea:** Normalize the canonical height by

$$
\kappa=\lim_{j\to\infty}4^{-j}h_x(2^jQ)>0,\qquad
h_x(x)=\log\max(|\operatorname{num}(x)|,\operatorname{den}(x)).
$$

The bounded difference between naive and canonical height, and the
quadraticity of the latter, give a fixed $C_0$ with

$$
|\log H_r-\kappa r^2|\le C_0\qquad(r\ge1). \tag{14}
$$

This explicit normalization avoids the factor-of-two convention in other
references. [Milne, IV Theorem 4.7 and Proposition 4.9][milne]
In particular $\log b_r\le C r^2$ for a fixed $C>0$. Thus, at a good prime,

$$
\lambda_p\log p\le\log b_{\rho_p}\le C\rho_p^2\le Cp^2. \tag{15}
$$

For any $5\le m\le n$, equation (6) implies

$$
\begin{aligned}
\log R_n
&\ge\sum_{5\le p\le m}(k_p(n)-\lambda_p)\log p\\
&\ge \sum_{p\le m}k_p(n)\log p
 -n(\log2+\tfrac12\log3)-C\sum_{p\le m}p^2.
\end{aligned}
\tag{16}
$$

Negative terms on the first right-hand side cause no problem. We used
$k_2(n)\le n$ and $k_3(n)\le n/2$. For each prime power,

$$
\left\lfloor\frac{n}{p^j}\right\rfloor
\ge\left\lfloor\frac nm\right\rfloor
  \left\lfloor\frac{m}{p^j}\right\rfloor,
$$

so

$$
\sum_{p\le m}k_p(n)\log p
\ge\left\lfloor\frac nm\right\rfloor\log(m!).
$$

Also $\sum_{p\le m}p^2\le m(m+1)(2m+1)/6$. We obtain the useful
finite structural inequality

$$
\log R_n\ge
\left\lfloor\frac nm\right\rfloor\log(m!)
-n(\log2+\tfrac12\log3)
-C\thinspace\frac{m(m+1)(2m+1)}6. \tag{17}
$$

Choose $m=\lfloor n^{1/3}\rfloor$ and use
$\log(m!)=m\log m-m+O(\log m)$. The first term is
$\frac13n\log n-O(n)$, and the last two terms are $O(n)$.
This proves (11). It requires neither abc nor a statistical assumption
about the exceptional initial valuations.

By E6.1 and (7), every admissible tuple comes from $r=jR_n$, $j\ge1$.
Equation (14) therefore proves

$$
\log H_{\min}(n)=\kappa R_n^2+O(1). \tag{18}
$$

The lower estimate follows by bounding every $j$ below by one; the upper
estimate uses the particular point $R_nQ$. Applying (8) and (11) gives
(12), hence (13). In fact the point at $R_nQ$ attains the minimum for all
sufficiently large $n$: any $j\ge2$ increases the canonical contribution
by at least $3\kappa R_n^2$, whereas the two bounded errors cost at most
$2C_0$. We do not claim that naive heights increase at every small index.

### E6.5 Reproducible finite local data

**Plain statement:** Through $p=1000$, the two local-rank computations
agree at all 167 odd primes. The dyadic rank is supplied by the proved
formula (4) and checked by the initial rational denominator, giving
168 local records in total. The only prime in this range with
$\lambda_p>1$ is

$$
p=211,\qquad \rho_{211}=53,\qquad \lambda_{211}=2.
$$

The exact periods through $n=1000$ satisfy

$$
R_n=
\begin{cases}
1,&0\le n\le2,\\
3n!/\mathcal P(n),&3\le n\le421,\\
3n!/(211\mathcal P(n)),&422\le n\le1000.
\end{cases} \tag{19}
$$

These ranges describe the checked data, not an unbounded pattern.
$R_{1000}$ has 2151 decimal digits.

**Proof idea:** The script uses affine addition over the prime field and,
independently, the first zero of a division polynomial to compute each
local rank. It counts all points over each good prime field and checks
the order bound (5). Adaptive evaluation modulo prime powers obtains
the initial valuations; an exact integer elliptic-divisibility
recurrence checks them again.

The modular recurrence uses $\psi_r$ for odd $r$ and $\psi_r/(2y)$
for even $r$, with division-free transformed recurrences. This matters
at $p=5,7$, where $2y(Q)$ is not a unit. At $2$ the known formal-group
case is supplied explicitly, and at $3$ the smooth-cusp group agrees
with the direct rational calculation.
[Sutherland, §5.5, Theorem 5.21 and Lemma 5.24][division]

For $1\le r\le100$, exact rational group addition and the integer
recurrence agree on the reduced $x$ coordinate and its positive square
roots $(a_r,b_r)$. This does not compare the sign of the elliptic ordinate.
The run also checks the two
square equations, primitivity, and all 16,800 combinations of these
indices with the 168 recorded primes against (3). An exhaustive
rational search through $r=72$ separately verifies the least periods
for $0\le n\le7$.

| $n$ | $R_n$ |
| --- | ---: |
| $0,1,2$ | 1 |
| 3 | 3 |
| $4,5$ | 12 |
| $6,7$ | 72 |
| 8 | 576 |
| 9 | 5184 |
| 10 | 51840 |
| 20 | 752467968000 |

The depth-two prime is observable at a specific boundary: its exponent
in $n!$ first reaches two at $n=422$. Assuming all $\lambda_p=1$ would
therefore give an incorrect least period from that index onward in
the checked range.

Reproduce from the repository root:

    python3 scripts/geometry/elliptic_factorial_denominators.py \
      --prime-bound 1000 --factorial-bound 1000 --direct-bound 100 \
      --output /tmp/elliptic-factorial-denominators.json
    cmp /tmp/elliptic-factorial-denominators.json \
      docs/computations/elliptic-factorial-denominators.json

The [certificate](../docs/computations/elliptic-factorial-denominators.json)
contains all local records, selected exact periods, and a SHA-256 digest of
the complete sequence $R_0,\ldots,R_{1000}$. It is produced by
[the script](../scripts/geometry/elliptic_factorial_denominators.py).
The [tests](../tests/test_elliptic_factorial_denominators.py) include both
bad primes, the nonunit division-polynomial cases, the exceptional prime,
and missing-prime coverage.

### E6.6 Perfect-power denominators occur only finitely often

**Plain statement:** Only finitely many primitive positive tuples in
(1) have $b=u^k$ with integers $u\ge2$ and $k\ge2$, across all such
exponents together. Consequently there is an unspecified $N$ such
that no such tuple with a perfect-power $b$ satisfies $n!\mid b$
for $n\ge N$.

**Proof idea:** Apply Nowroozi–Siksek, Theorem 3, to the denominator
sequence associated with $Q$. Its three extra hypotheses all hold:
$Q$ is nonintegral, the discriminant is
$2^{12}3^6>0$, and $Q$ belongs to the real identity component because
$x(Q)=25/4>6$. The theorem gives finitely many perfect-power terms
$b_r$, uniformly over the exponents. E6.1 transfers this to all the
tuples. Also $b_r\ge2$ by (4), so a base-one exception cannot produce
infinitely many exponent labels. Each fixed $b$ admits only finitely
many factorial divisors. [Nowroozi–Siksek, Theorem 3][nowroozi]

This application does not classify the exceptional terms and does not
bound their indices numerically. It applies to $b$ itself, not to
$b/n!$, to a merely powerful integer, or to the numerator.

## Limitations and next questions

The construction proves that factorial divisibility in this fixed
coupled-square family is always attainable. It is therefore useful
for understanding the zero-defect boundary in E1.19, and cannot by
itself furnish an obstruction to the original Brocard equation.

The strongest unresolved quantitative question here is the growth
of $R_n$. The original proof above gives a lower coefficient $1/3$
and an upper coefficient $1$ relative to $\log(n!)$.
[E6.11](E-factorial-elliptic-refinements.md#e611-complex-multiplication-improves-the-leading-exponent)
now raises the lower coefficient to $5/12$ by improving the local
valuation bound at split primes. The upper coefficient remains one.
No density assumption about elliptic Wieferich primes has been used.

The full-group input is essential to the statements about **every**
primitive tuple. Without it, the local-period and construction
proofs remain valid, but the height and perfect-power conclusions
would initially apply only to the orbit of $Q$. A self-contained
2-descent and saturation certificate would remove this external
database dependency.

[E6.7–E6.8](E-factorial-elliptic-refinements.md) now provide explicit
canonical-height error bounds, an onset for the earlier factorial
height barrier, and the minimum at every index. The stronger CM
bound still has no numerical onset, and E6.6 still has no numerical
perfect-power cutoff. Each finite certificate retains its recorded range.

## Verification and provenance

Branch selection, literature scope, commands, reviewer decisions and
the initial empty remote publication are recorded in
[the research audit](../docs/research-e6-audit.md).
The source at the branch base was the repository's main commit
0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d.

[nowroozi]: https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.13135
[milne]: https://www.jmilne.org/math/Books/ectext6.pdf
[lmfdb]: https://www.lmfdb.org/EllipticCurve/Q/576/c/3
[lmfdb-data]: https://www.lmfdb.org/EllipticCurve/Q/data/576.c3
[lmfdb-reliability]: https://www.lmfdb.org/EllipticCurve/Q/Reliability
[division]: https://math.mit.edu/classes/18.783/2025/LectureNotes5.pdf
[pnt]: https://dlmf.nist.gov/27.2.E3
