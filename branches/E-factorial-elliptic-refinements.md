# E6 continuation — Effective heights, persistent deficits, and complex multiplication

**Final handoff:** [E6 closure](../docs/research/E6-finalization.md) links the
registered results, subsequent unreviewed drafts, replayed finite certificates,
and remaining verification obligations. No draft status is promoted by that
handoff.

This continues [E6.1–E6.6](E-factorial-elliptic-denominators.md) from commit
8725131. All conclusions below are unconditional: neither abc nor GRH is
assumed. The full parametrization still uses the recorded Mordell–Weil group
specified in E6.1. No new Brocard index is excluded, and no claim of
mathematical novelty is made.

The curve, point, and notation remain

$$
E:y^2=x^3-36x,\qquad Q=(25/4,-35/8),\qquad
x(rQ)=a_r^2/b_r^2,\qquad H_r=\max(a_r^2,b_r^2)=a_r^2.
$$

The positive primitive tuple satisfies
$a_r^2-6b_r^2=c_r^2$ and $a_r^2+6b_r^2=d_r^2$.
Let $R_n$ be the least positive index with $n!\mid b_{R_n}$,
$k_p(n)=v_p(n!)$, and $\mathcal P(n)=\prod_{p\le n}p$.
The denominator ranks $\rho_p$ and initial valuations
$\lambda_p=v_p(b_{\rho_p})$ are as in E6.2.

| Claim | Result |
| --- | --- |
| E6.7 | A uniform one-sided height error smaller than $\log4/3$; heights strictly increase at every positive index; $R_nQ$ always minimizes the height. |
| E6.8 | For $n\ge8$, $\log R_n>\frac13\log(n!)-2n$, giving an explicit onset for the earlier $2/3-\varepsilon$ height exponent. |
| E6.9 | Exact prime-by-prime deficits and an explicit stabilization threshold. The factor $211$ in $3n!/(\mathcal P(n)R_n)$ persists for every $n\ge422$. |
| E6.10 | Independent local computations extended to every prime at most $100000$; the finite period formula extends to the same bound. |
| E6.11 | Complex multiplication improves the asymptotic coefficient for $\log R_n$ from $1/3$ to $5/12$, and the corresponding height exponent from $2/3$ to $5/6$. |

These are written derivations and finite computations. The new
[Lean source](../lean/FactorialEllipticHeightBounds.lean) verifies auxiliary
algebra and ordered-ring inequalities, not the entire height or complex
multiplication argument.

### E6.7 Explicit height error and exact minima

Normalize

$$
\kappa=\lim_{j\to\infty}4^{-j}h_x(2^jQ),\qquad
h_x(T)=h(x(T)),
$$

where $h$ is the absolute logarithmic Weil height, equal to
$\log\max(|u|,v)$ for a reduced rational number $u/v$ with $v>0$.
Write $h_r=\log H_r$ and $D=\log4/3$.

**Plain statement:** For every $r\ge1$,

$$
0<\kappa r^2-h_r<D,\qquad 3<\kappa<4,\qquad D<\tfrac12. \tag{20}
$$

Consequently $H_s>H_r$ whenever $s>r\ge1$, and for every $n\ge0$,

$$
H_{\min}(n)=H_{R_n},\qquad
\tfrac52R_n^2<\log H_{\min}(n)<4R_n^2. \tag{21}
$$

**Proof idea:** E6.1 proves that the homogeneous doubling formula is already
primitive. It therefore gives an equality of reduced numerators:

$$
H_{2r}=(a_r^4+36b_r^4)^2
       =H_r^4\left(1+36(b_r/a_r)^4\right)^2.
$$

Since $a_r^2>6b_r^2>0$, the multiplicative factor is strictly between
one and four. Thus

$$
h_{2r}=4h_r+\delta_r,\qquad 0<\delta_r<\log4.
$$

Iteration and the canonical-height limit give

$$
\kappa r^2-h_r
=\sum_{j=0}^{\infty}4^{-j-1}\delta_{2^jr},
$$

which is strictly between zero and $D$. The strict upper bound follows,
for example, by retaining the strict gap in the first summand and bounding
all the others by the geometric tail. Canonical-height quadraticity
identifies the limit at $rQ$ with $\kappa r^2$.
[Milne, IV Theorem 4.7 and Proposition 4.9][milne]

At $r=1$ we have $H_1=25$, so
$\log25<\kappa<\log25+D$. The elementary logarithm bounds

$$
\tfrac23<\log2<\tfrac34,\qquad
\tfrac29<\log(5/4)<\tfrac14
$$

imply $\log25>28/9>3$ and
$\log25+D=2\log(5/4)+(14/3)\log2<4$.
These bounds follow by integrating $1/t$, or from
$2(x-1)/(x+1)<\log x<(x-x^{-1})/2$ for $x>1$,
together with $\log x<x-1$.

For $s>r\ge1$, equation (20) gives

$$
h_s-h_r>\kappa(s^2-r^2)-D>3\cdot3-\tfrac12>0.
$$

All admissible indices are precisely the positive multiples of $R_n$,
by E6.2. Strict monotonicity therefore proves the exact minimum at every
$n$, including $n=0,1,2$. Finally
$h_r>3r^2-\tfrac12\ge(5/2)r^2$ and $h_r<4r^2$.

This also provides certified intervals for the constant:

$$
\frac{\log H_{2^j}}{4^j}
<\kappa<
\frac{\log H_{2^j}+D}{4^j}. \tag{22}
$$

No numerical approximation to $\kappa$ is needed for (20)–(21).

### E6.8 An effective factorial bound

**Plain statement:** For integers $2\le m\le n$,

$$
\log R_n\ge
\left\lfloor\frac nm\right\rfloor\log(m!)
-\frac{m(m+1)(2m+1)}{12}. \tag{23}
$$

For every $n\ge8$ this implies

$$
\boxed{\log R_n>\tfrac13\log(n!)-2n.} \tag{24}
$$

In particular, for $0<\varepsilon\le2/3$, the explicit sufficient condition

$$
n\ge\left\lceil\exp(1+4/\varepsilon)\right\rceil \tag{25}
$$

ensures that every primitive tuple with $n!\mid b$ satisfies

$$
H>\exp\negthinspace\left((n!)^{2/3-\varepsilon}\right).
$$

This onset is deliberately coarse. The stronger $5/6-\varepsilon$ exponent
in E6.11 remains asymptotic; equation (25) is not asserted for that exponent.

**Proof idea:** Since $b_r<a_r$ and $h_r<4r^2$, we have
$\log b_r<2r^2$. For good primes, $\rho_p\le p/2$ from E6.3, and hence

$$
\lambda_p\log p\le\log b_{\rho_p}<p^2/2.
$$

The same upper bound holds at $2$ and $3$ using
$\lambda_2=\lambda_3=1$. The local periods in E6.2 imply

$$
\log R_n\ge
\sum_{p\le m}\bigl(k_p(n)-\lambda_p\bigr)\log p
\ge \sum_{p\le m}k_p(n)\log p-\tfrac12\sum_{p\le m}p^2.
$$

Negative individual summands only weaken this lower bound. The elementary
factorial-block inequality used in E6.4 gives

$$
\sum_{p\le m}k_p(n)\log p
\ge \lfloor n/m\rfloor\log(m!).
$$

Bounding the prime-square sum by $\sum_{j=1}^m j^2$ proves (23).

Now take $m=\lfloor n^{1/3}\rfloor\ge2$. Since
$n<(m+1)^3\le(3m/2)^3$,

$$
\log m>\tfrac13\log n-\tfrac12.
$$

Also

$$
\begin{aligned}
\lfloor n/m\rfloor\log(m!)
&\ge(n/m-1)\log(m!)\\
&\ge(n/m-1)(m\log m-m)\\
&=n\log m-n-m\log m+m.
\end{aligned}
$$

The first line uses $\log(m!)\ge0$, before the possibly negative lower
estimate for $\log(m!)$ is substituted. This ordering matters at $m=2$.
For $m\ge2$,

$$
m\log m\le\tfrac{3}{16}m^3,\qquad
\frac{m(m+1)(2m+1)}{12}\le\tfrac{5}{16}m^3.
$$

For the first inequality, $\log2<3/4$ and the derivative of
$3x^2/16-\log x$ is positive on $x\ge2$.
The second is an integer polynomial inequality, also checked in Lean.
Together they cost at most $n/2$. Substitution in (23) gives
$\log R_n>\frac13 n\log n-2n\ge\frac13\log(n!)-2n$.

Combining (21) and (24), for $n\ge8$,

$$
\log\log H_{\min}(n)>
\tfrac23\log(n!)-4n+\log(5/2). \tag{26}
$$

If (25) holds, then
$\varepsilon\log(n!)\ge\varepsilon(n\log n-n)\ge4n$,
so the requested height bound follows. For $\varepsilon>2/3$ that
bound is immediate from $H\ge25$, without an onset condition.

A secondary asymptotic improvement follows already without complex
multiplication. Use $\sum_{p\le m}p^2=O(m^3/\log m)$ and
$m=\lfloor(n\log n)^{1/3}\rfloor$ in the same proof to obtain

$$
\log R_n\ge
\tfrac13\log(n!)+\tfrac13n\log\log n-O(n). \tag{27}
$$

The prime-sum estimate follows from $\pi(x)=O(x/\log x)$; the latter
is a consequence of the prime number theorem. [NIST DLMF 27.2][pnt]
E6.11 improves both coefficients in (27).

### E6.9 Exact deficits and a correction that persists indefinitely

**Plain statement:** The deficit at each fixed good prime stabilizes at
$\lambda_q-1$ by $n=2q\lambda_q$. If $\lambda_q=2$ and $q\ge17$, its
factor appears at $n=2q$ and persists at every later index. In particular,
the factor 211 persists from $n=422$ onward.

**Proof idea:** Extract each prime exponent from the exact lcm formula,
then show that factorial valuations eventually absorb the contributions
from ranks at other primes. The detailed formulas and proof follow.

For $n\ge3$, define the positive integer

$$
D_n=\frac{3n!}{\mathcal P(n)R_n}.
$$

For each good prime $q\le n$, let

$$
M_q(n)=\max\lbrace v_q(\rho_p):5\le p\le n,\ p\text{ prime}\rbrace,
$$

with an empty maximum equal to zero. Then the exact lcm formula gives

$$
v_q(D_n)=k_q(n)-1-
\max\negthinspace\left((k_q(n)-\lambda_q) _ +,M_q(n)\right), \tag{28}
$$

where $(x) _ +=\max(x,0)$. For $q>n$ the valuation is zero.
At $2$ and $3$, it is also zero.
Consequently only good primes with $\lambda_q>1$ can divide $D_n$, and

$$
0\le v_q(D_n)\le\lambda_q-1. \tag{29}
$$

The contribution $M_q(n)$ is necessary: ranks at other primes can impose
a power of $q$ in the index. Ignoring it is not justified merely by
identifying the initial valuation at $q$.

#### Stabilization at each fixed prime

For every fixed good prime $q$,

$$
\boxed{v_q(D_n)=\lambda_q-1
\quad\text{for every }n\ge2q\lambda_q.} \tag{30}
$$

Indeed $\rho_p\le p/2$ gives $M_q(n)\le\lfloor\log_q(n/2)\rfloor$.
At $n_0=2q\lambda_q$,

$$
k_q(n_0)\ge2\lambda_q,\qquad
\lfloor\log_q(n_0/2)\rfloor
=1+\lfloor\log_q\lambda_q\rfloor\le\lambda_q.
$$

For integral $n\ge2q$, the function
$k_q(n)-\lfloor\log_q(n/2)\rfloor$ is nondecreasing.
The second term jumps only at $n=2q^j$, where the first term jumps by
$j\ge1$. Therefore $M_q(n)\le k_q(n)-\lambda_q$ beyond $n_0$,
and (28) proves (30).

This is a statement for each fixed prime. It does not assert that the
entire integer $D_n$ eventually becomes constant, because new exceptional
primes may enter as $n$ grows.

#### Initial valuation two

If $q\ge17$ and $\lambda_q=2$, then for every $n\ge3$,

$$
\boxed{
v_q(D_n)=
\min\bigl(\max(k_q(n)-1,0),1\bigr).
} \tag{31}
$$

To prove this, suppose $a=v_q(\rho_p)\ge1$. Hasse's bound gives

$$
q^a\le\rho_p\le(p+1+2\sqrt p)/4,
$$

so

$$
p\ge(2\sqrt{q^a}-1)^2>3q^a.
$$

The final inequality holds because $q^a\ge17$.
Thus $k_q(n)\ge\lfloor n/q\rfloor\ge3q^{a-1}\ge a+2$
whenever $p\le n$. Every cross-rank exponent therefore satisfies
$a\le k_q(n)-2$. For $k_q(n)<2$ there can be no such exponent;
otherwise the direct local power $q^{k_q(n)-2}$ already absorbs it.
Equation (28) now gives (31).

The exact computation $\lambda_{211}=2$ from E6.5 therefore implies

$$
\boxed{v_{211}(D_n)=1\quad\text{for every }n\ge422,} \tag{32}
$$

and hence the unconditional improvement

$$
\boxed{
R_n\mid \frac{3n!}{211\thinspace\mathcal P(n)}
\quad(n\ge422).
} \tag{33}
$$

No bound on future primes, and no extrapolation of the finite data, is
used in (32)–(33). Other exceptional primes could cause additional factors.

### E6.10 Extended exact local computation

The [extension script](../scripts/geometry/elliptic_factorial_local_extension.py)
and its [certificate](../docs/computations/elliptic-factorial-local-extension.json)
extend the checked local range to all 9,592 primes at most 100,000.
The two bad primes remain explicit special cases. The complete local
record still has exactly one initial valuation greater than one:

$$
(p,\rho_p,\lambda_p)=(211,53,2).
$$

Combining these finite records with E6.3 and E6.9 yields the exact
finite-range formula

$$
R_n=
\begin{cases}
1,&0\le n\le2,\\
3n!/\mathcal P(n),&3\le n\le421,\\
3n!/(211\thinspace\mathcal P(n)),&422\le n\le100000.
\end{cases} \tag{34}
$$

Equation (34) is a consequence of the certified local table and the
proved assembly rules. It is not a claim that every very large integer
$R_n$ was separately enumerated or that the equality holds beyond 100,000.
Equation (33), by contrast, is an unbounded divisibility theorem.

The computation avoids forming enormous exact rational multiples at
the new ranks. One rank computation uses the explicit complex-multiplication
point count and reduction of a candidate order; another uses group
operations with a baby-step/giant-step search independent of that count.
Two modular division-sequence implementations check the initial
valuations. Their precise independence, boundary cases, regression
tests, and certificate identifiers are recorded in the computation review.
[Walsh, Theorem 2.1][walsh] · [Sutherland, point-order algorithms][bsgs]

| Check | Recorded range or count |
| --- | --- |
| Two independent good-prime rank methods | 9,590 primes |
| Two modular initial-valuation recurrences | 9,589 primes |
| Explicit valuation witnesses outside those recurrences | $b_1=2$ at 2; $b_2=140$ at 5 and 7 |
| Bad-prime denominator interpretation | Reuses E6.2 and the exact $b_3=2639802$ witness at 3 |
| Quotients assembled by prime exponents | Every $3\le n\le100000$, 99,998 indices |
| Independent direct-lcm quotient checks | Every $3\le n\le1000$, 998 indices |
| Agreement with the original certificate | All 168 local rows and 40 selected periods |

The new certificate's SHA-256 is

    23d50f3bf622c91ea7860fcd8d47c794156e0166ed70064314aff56d29d5f966

Its canonical local-table digest is

    a6080a45831b046ff889546251d55e8b2e82045dc3c971d677b1ce7a5cb634c7

Reproduce with the repository's Python environment:

    python3 scripts/geometry/elliptic_factorial_local_extension.py \
      --bound 100000 --output /tmp/elliptic-factorial-local-extension.json
    cmp /tmp/elliptic-factorial-local-extension.json \
      docs/computations/elliptic-factorial-local-extension.json

In this range, 21 good-prime ranks are divisible by 211.
The first occurs at $p=2531$, where $\rho_p=211$ and
$\operatorname{card}E(\mathbb F_p)=2532$. Thus cross-rank contributions really occur;
the proof in E6.9 explains why they do not remove the denominator
correction at 211.

### E6.11 Complex multiplication improves the leading exponent

**Plain statement:** At split good primes $p\equiv1\pmod4$,

$$
\lambda_p\log p=O(p). \tag{35}
$$

At inert good primes $p\equiv3\pmod4$, the established bound is
$O(p^2)$. Combining the two gives

$$
\boxed{
\log R_n\ge
\tfrac5{12}\log(n!)+\tfrac5{12}n\log\log n-O(n).
} \tag{36}
$$

Consequently

$$
\boxed{
\log\log H_{\min}(n)\ge
\tfrac56\log(n!)+\tfrac56n\log\log n-O(n),
} \tag{37}
$$

and, for every fixed $\varepsilon>0$, all sufficiently large $n$ satisfy

$$
\boxed{
n!\mid b\quad\Longrightarrow\quad
H\ge\exp\negthinspace\left((n!)^{5/6-\varepsilon}\right)
} \tag{38}
$$

for every primitive tuple in the family. The constants and onset in
(35)–(38) are not made numerical here.

**Proof idea:** A Gaussian annihilator of the reduced point has norm
less than $p$. Unit formal endomorphisms transfer the initial valuation
to that point, and its height bounds the valuation linearly in $p$.
Separate prime cutoffs then combine this improvement at split primes
with the existing quadratic bound at inert primes.

#### A short annihilating endomorphism

Work over $K=\mathbb Q(i)$ and $\mathcal O=\mathbb Z[i]$.
The curve has the explicit automorphism

$$
[i\rbrack(x,y)=(-x,iy).
$$

At a split good prime choose a prime ideal $\mathfrak p$ above $p$;
the residue field is $\mathbb F_p$. Reduction makes
$E(\mathbb F_p)$ an $\mathcal O$-module. Let

$$
I_p=\lbrace\alpha\in\mathcal O:[\alpha]\overline Q=O\rbrace.
$$

This is a nonzero ideal, since it contains the integer $\rho_p$.
The Gaussian integers are Euclidean for $a^2+b^2$: rounding the real
and imaginary parts of a quotient gives a remainder of norm at most
half the divisor's norm. Thus $I_p=(\alpha_p)$ for some nonzero
$\alpha_p$. The additive quotient and its orbit give

$$
N(\alpha_p)=[\mathcal O:I_p]
=|\mathcal O\overline Q|
\le |2E(\mathbb F_p)|
=\operatorname{card}E(\mathbb F_p)/4<p. \tag{39}
$$

Here the orbit lies in $2E(\mathbb F_p)$ because $Q=2P$, and the
automorphism commutes with doubling. The index of the principal
Gaussian ideal generated by $a+bi$ is $a^2+b^2$, the determinant of
its multiplication matrix. Since $0<N(\alpha_p)<p$, $\alpha_p$
is a unit at $\mathfrak p$.

This construction uses neither a choice of a Frobenius lift nor a
classification of ordinary endomorphism rings.

#### Preserving the initial local valuation

Both $[\alpha_p]Q$ and $[\rho_p]Q$ reduce to the identity.
They are nonzero points because $Q$ is nontorsion and every nonzero
endomorphism has finite kernel. For the formal parameter $t=-x/y$,

$$
v_{\mathfrak p}\bigl(t([\rho_p]Q)\bigr)=\lambda_p.
$$

A formal endomorphism with unit linear coefficient preserves the
valuation of a parameter in the maximal ideal: all higher terms
have strictly larger valuation. Here $[\rho_p]$ has coefficient
$\rho_p$, a unit because $\rho_p<p$, while $[\alpha_p]$ has coefficient
$\alpha_p$, also a unit. The latter follows directly from
$t([i]T)=it(T)$ and the integral formal addition law.

Using commutativity,

$$
[\rho_p][\alpha_p]Q=[\alpha_p][\rho_p]Q,
$$

therefore gives

$$
v_{\mathfrak p}\bigl(t([\alpha_p]Q)\bigr)=\lambda_p.
\tag{40}
$$

These are the unit cases of the formal-group valuation results in
Streng, Chapter III and Chapter VI Lemma 1.4. In the present unramified
case $p\ge5$, positive integral valuation also exceeds $1/(p-1)$,
as required by the latter formulation. [Streng][streng]

#### Converting the local valuation to a height estimate

Use the absolute height normalized by $1/[K:\mathbb Q]=1/2$.
Equation (40) gives
$v_{\mathfrak p}(x([\alpha_p]Q))=-2\lambda_p$.
Its single-place contribution to this height is therefore
$\lambda_p\log p$.

The bounded difference between naive and canonical height over the
fixed number field is uniform in the point. Canonical height satisfies

$$
\widehat h_x([\alpha]Q)=N(\alpha)\kappa.
$$

One may obtain this from the degree formula for endomorphisms
[Streng, VI Lemma 3.1 and Corollary 3.2][streng].
For this particular curve it also follows from quadraticity:
complex conjugation fixes $Q$ and sends $[i]Q$ to $-[i]Q$, so their
height pairing is zero; $h_x([i]T)=h_x(T)$ shows that both have
canonical height $\kappa$.

For a fixed constant $C_K$ it follows that

$$
\lambda_p\log p
\le h_x([\alpha_p]Q)
\le \kappa N(\alpha_p)+C_K
\le \kappa\thinspace\operatorname{card}E(\mathbb F_p)/4+C_K.
$$

Hasse's bound proves (35). The field degree and the factor two in
the denominator valuation have both been included; no comparison
between differently normalized heights is implicit.

#### Summing the split and inert contributions

For either $a=1$ or $a=3$, the fixed-progression Mertens estimate is

$$
\sum_{\substack{p\le m\cr p\equiv a\ (4)}}\frac{\log p}{p-1}
=\tfrac12\log m+O(1). \tag{41}
$$

For completeness, ordinary Mertens and the bounded sum
$\sum_{p\le m}\chi_{-4}(p)\log p/p=O(1)$ give (41) with $p$
in place of $p-1$. The replacement changes the sum by a bounded
absolutely convergent series. Zhao, sections 1.1–1.2, records these
ordinary and twisted estimates. The twisted $o(1)$ error stated
before Theorem 3 is unconditional; the later GRH equivalence in
that theorem is not used. [Zhao][zhao]

Legendre's formula also gives, uniformly for $2\le m\le n$,

$$
\sum_{\substack{p\le m\cr p\equiv a\ (4)}}k_p(n)\log p
=n\sum_{\substack{p\le m\cr p\equiv a\ (4)}}\frac{\log p}{p-1}
+O(\pi(m)\log n). \tag{42}
$$

Each floor error costs at most $\log n$ per prime, and the remaining
geometric tail costs $O(\log p)$ per prime. Removing $p=3$ from the
inert sum changes it by only $O(n)$.

Choose

$$
m_1=\lfloor(n\log n)^{1/2}\rfloor,\qquad
m_3=\lfloor(n\log n)^{1/3}\rfloor.
$$

Apply the mandatory local prime powers from E6.2 to split primes
through $m_1$ and inert primes through $m_3$. Their initial-valuation
losses are bounded by

$$
O\negthinspace\left(\sum_{p\le m_1}p\right)
 +O\negthinspace\left(\sum_{p\le m_3}p^2\right)
=O\negthinspace\left(\frac{m_1^2}{\log m_1}
          +\frac{m_3^3}{\log m_3}\right)=O(n).
$$

The elementary upper bound $\pi(x)=O(x/\log x)$ suffices for these
two losses, and the errors in (42) are $o(n)$ at the chosen cutoffs.
Equations (41)–(42) now yield

$$
\begin{aligned}
\log R_n
&\ge \tfrac n2(\log m_1+\log m_3)-O(n)\\
&=\tfrac5{12}n\log n+\tfrac5{12}n\log\log n-O(n).
\end{aligned}
$$

Since $\log(n!)=n\log n-O(n)$, this is (36).
Equation (21) proves (37), and (38) follows because
$\varepsilon\log(n!)$ eventually dominates the $O(n)$ loss.

## What remains unresolved

The leading lower coefficient for $\log R_n/\log(n!)$ is now $5/12$;
the upper coefficient remains one. The new local improvement applies
to split primes. At inert primes, $i$ is not defined over $\mathbb F_p$,
so the module argument in (39) cannot be repeated with that same
finite group. The proof retains the quadratic bound there.

For each fixed exceptional prime, E6.9 controls the eventual deficit
exactly. It does not bound the number or total weight of new exceptional
primes, and the finite computation does not establish that 211 is the
only exceptional prime globally.

The least-height solution is now identified at every factorial index,
and the earlier $2/3-\varepsilon$ bound has an explicit onset. The
stronger $5/6-\varepsilon$ bound has no numerical onset in this run.
Perfect-power denominator finiteness remains as in E6.6, with no
exception list or effective cutoff.

The [continuation audit](../docs/research-e6-continuation-audit.md)
records the completed checks and independent reviews. The complete
elliptic and analytic arguments remain written derivations.

[milne]: https://www.jmilne.org/math/Books/ectext6.pdf
[pnt]: https://dlmf.nist.gov/27.2
[streng]: https://pub.math.leidenuniv.nl/~strengtc/mthesis.pdf
[zhao]: https://link.springer.com/content/pdf/10.1007/s40993-025-00640-y.pdf
[walsh]: https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_55_from184to188.pdf
[bsgs]: https://math.mit.edu/classes/18.783/2021/LectureNotes7.pdf
