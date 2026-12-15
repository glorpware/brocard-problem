# E — Algebraic and arithmetic geometry

## E1 The abc conjecture and powers near a factorial

The project takes ordinary integer abc as a standing research assumption. Its established
consequences are available in subsequent arguments, with each theorem’s other hypotheses
retained. For example, E1.1 gives finiteness of the Brocard indices, and E1.3 gives a
single eventual power-gap bound for every degree. E1.6 and the upper-limit part of E1.9
are reviewed written consequences. The lower-limit part of E1.9 and the explicit estimate
in E1.10 are unconditional. Ordinary abc supplies no numerical cutoff for a last Brocard
solution. In particular, Browkin’s stronger quality bound in Theorem 6.1 is a separate input.

The project also assumes the explicit rational abc inequality announced in December 2026, recorded as the hypothesis [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality). It has no published proof. Conditional on it there is a [numerical cutoff](E-conditional-abc.md#e122-an-explicit-last-index-bound). See also the [two-prime reduction](E-two-prime-obstruction.md) and [exact conductor](E-factorial-conductors.md) at the factorial $j$-invariant.

Write $F=n!$. For a positive integer $u$, let $\operatorname{rad}(u)$ be the product of
its distinct prime factors, with $\operatorname{rad}(1)=1$. The branch assumes the
ordinary **abc conjecture**. For every real $\varepsilon>0$, some $K\ge1$ satisfies

$$
C\le K\operatorname{rad}(ABC)^{1+\varepsilon}
$$

for all pairwise coprime positive integers $A+B=C$. The same $K$ works for every such
triple. One may enlarge the constant in the strict-inequality formulation used by
Formal Conjectures and in the Lean file. [Luca, equation (4)](https://hrcak.srce.hr/file/7833)

### E1.1 Brocard finiteness under abc

Plain statement: Assuming the abc conjecture, only finitely many natural numbers
$n$ have the property that $n!+1$ is a square.

Proof idea: At a solution $F+1=m^2$, apply abc to the triple $(F,1,m^2)$ with
$\varepsilon=1/2$. Its radical is at most $Rm$, where
$R=\operatorname{rad}(F)=\prod_{p\le n}p\le4^n$ and $p$ ranges over primes.
For an integer $B\ge K$, squaring the abc inequality and cancelling $m^3$ gives
$m\le B^2 R^3$. Hence $n!<B^4(4^6)^n$, whereas a factorial eventually exceeds that
exponential. Luca's Proposition 1 also gives finiteness by setting $P(X)=X^2-1$ for
$n>0$, and $0!+1=2$. [Luca, Proposition 1](https://hrcak.srce.hr/file/7833) · [Novaković, Theorem 1.5](https://doi.org/10.3336/gm.60.1.02)

Lean: `Brocard.finite_factorial_add_one_square_of_abc`. Its argument
`habc : Brocard.AbcBound` states the conjecture. The conclusion uses the same set of
indices as the project's Brocard conjecture. [Lean proof](../lean/Brocard/Geometry/AbcFiniteness.lean)

The original A1.1 route also explains finiteness. For a solution with $n\ge4$ write
$F=4u(u+1)$. The coprime triple $(1,u,u+1)$ has radical at most $R$, hence abc
bounds $u+1$ by an exponential in $n$, while $u+1>\sqrt{F}/2$.

### E1.2 A bound that includes the common divisor

Plain statement: Assuming abc, the distance from a factorial to a distinct positive
perfect power has a lower bound depending on their size, common divisor and the primes
up to the factorial index. For every $\varepsilon>0$ there is a single $K\ge1$ that
works for every $n\ge0$, $m\ge1$, $k\ge2$ below.

Set $X=m^k\ne F$, $D=|X-F|$, $g=\gcd(F,X)$, $H=\max(F,X)$ and
$a=1/(1+\varepsilon)$. Then

$$
D\ \ge\ \frac{g^{1-a}H^{a-1/k}}{K^aR}.
$$

Proof idea: Divide $\min(F,X)+D=H$ by $g$. The two original endpoints become
coprime, so their positive difference is coprime to each. Every prime dividing $F/g$
occurs in $R$, every prime dividing $X/g$ divides $m$, and the radical of $D/g$ is at
most $D/g$. Therefore $(H/g)^a\le K^a Rm(D/g)$. Substituting $m\le H^{1/k}$
and rearranging gives the formula, on either side of $F$.

Lean: `Brocard.factorial_power_gap_of_abc`. [Lean proof](../lean/Brocard/Geometry/AbcPowerGap.lean)

### E1.3 A single threshold for every base and exponent

Plain statement: Assume abc and choose any real $\eta>0$. There is an index $N_\eta$
such that, for every $n\ge N_\eta$, every positive integer $m$ and every integer
$k\ge2$,

$$
|m^k-n!|\ \ge\ (n!)^{1-1/k-\eta}.
$$

Proof idea: For $n\ge2$, Bertrand's postulate gives a prime in $(n/2,n]$ (use $2$
at $n=2,3$), so some prime occurs exactly once in $F$ and $F$ cannot be a $k$-th
power. Choose $\varepsilon$ small enough that $a>\max(1/2,1-\eta/2)$. The last
$\lfloor n/2\rfloor$ factors give $F\ge(n/2)^{\lfloor n/2\rfloor}$, so
$\log(F)/n\to\infty$. Since $R\le4^n$, eventually $K^a R\le F^{\eta/2}$.
In E1.2, $g^{1-a}\ge1$ and $H^{a-1/k}\ge F^{a-1/k}$ because $a>1/2$.
All choices depend only on $\eta$.

Lean: `Brocard.eventually_factorial_power_gap_of_abc` uses the factorial exclusion in
`Brocard.GeneralPower.factorial_ne_power` (J1.2). [Lean proof](../lean/Brocard/Geometry/UniformPowerGap.lean)

### E1.4 The distance exponent for a fixed degree

Plain statement: For a fixed integer $k\ge2$, let $d_k(n)$ be the distance from $n!$
to the nearest positive integer $k$-th power. Assuming abc,

$$
\lim_{n\to\infty}\frac{\log d_k(n)}{\log(n!)}=1-\frac1k .
$$

Proof idea: Put $x=F^{1/k}$ and $r=\lfloor x\rfloor$. For $n\ge2$, J1.2 ensures
$d_k(n)\ge1$. Factoring $x^k-r^k$ and using $0\le x-r<1$ gives
$d_k(n)\le F-r^k\le kx^{k-1}=kF^{1-1/k}$. After taking logarithms and
dividing by $\log F$, the constant contributes a term tending to zero for fixed $k$.
E1.3 gives a lower limit at least $1-1/k-\eta$ for every $\eta>0$.

Lean: `Brocard.tendsto_log_nearestPowerGap_of_abc`. [Lean proof](../lean/Brocard/Geometry/FixedPowerGap.lean)

For $k=2$ this concerns the nearest-square distance $P(n)$
in branch M5. The quantity $K(n)$ in M5.3 measures a shift that is itself a square.

### E1.5 The closest perfect power on each side

Plain statement: Assuming abc, for all sufficiently large $n$, the nearest positive
perfect powers strictly below and above $n!$ are the squares of
$\lfloor\sqrt{n!}\rfloor$ and $\lceil\sqrt{n!}\rceil$, respectively. Each of
these squares has no representation as a power with exponent at least three.

Proof idea: Put $r=\lfloor\sqrt F\rfloor$. The two squares are consecutive and
each lies within $2r+1\le2\sqrt F+1$ of $F$. Take $\eta=1/12$ in E1.3. For every
$k\ge3$ the distance is at least $F^{7/12}$, which exceeds $2\sqrt F+1$ once
$F^{1/12}>3$. This excludes every higher power between $F$ and either square,
including both endpoints.

Lean: `Brocard.eventually_square_bracket_of_abc`. [Lean proof](../lean/Brocard/Geometry/NearestPowerSquares.lean)

Related problem, **precise**. The question L120 asks for
both conclusions at every $n\ge8$. E1.5 covers all indices beyond an unspecified
threshold under abc. [Original question](https://math.stackexchange.com/q/3739723)

### E1.6 Conditional exponent cap for sums and differences of powers

Status: derived under abc. The independent review is recorded below.

Plain statement: Assume abc and let $K\ge1$ be its constant for $\varepsilon=1/999$.
For positive integers $x,y$ and any $k\ge5$, either equation $n!=x^k+y^k$
or $n!+y^k=x^k$ implies

$$
n<\max(363058741,\ 125\log K).
$$

Thus the possible higher degrees at sufficiently large factorial indices are restricted to
3 and 4, with one threshold for all degrees. This does not classify the small cases.

Proof idea: Remove the common $k$-th power of the bases before applying abc. Compare
the resulting factorial quotient's height with its radical. For each prime the exponent
in that quotient is congruent to its factorial valuation modulo $k$, so removing an
additional $k$-th power cannot improve the necessary radical-to-height inequality beyond
the least residue. In the prime intervals where the factorial valuation equals $j$, the
explicit Chebyshev estimate gives lower bounds on the logarithmic mass. Separate degrees
5, 6, and the entire range $k\ge7$; rational certificates show that the resulting defect is
greater than $n/125$, contradicting abc when $n$ exceeds the stated bound.

Lean: none yet. The explicit estimate of Dusart is an external theorem, not an additional
conjecture; a future formalization must either establish it or keep it as a clearly
identified theorem input, not a hidden axiom.

**Proof.** Put $F=n!$, $g=\gcd(x,y)$, $u=x/g$, $v=y/g$,
$T=F/g^k$, and $H=\max(T,u^k,v^k)$. The triple consisting of $T,u^k,v^k$ is
positive and pairwise coprime; in the difference case the larger power is the sum
of $T$ and the smaller power. Let $a=999/1000$ and $b_k=a-2/k$. Apply the abc
inequality as stated in Luca, L11, equation (4), to this triple:

$$
H^a \le K^a\operatorname{rad}(T)\operatorname{rad}(u)\operatorname{rad}(v)
 \le K^a\operatorname{rad}(T)H^{2/k}.
$$

For $k\ge3$, $b_k>0$; in particular

$$
D_k(T):=b_k\log T-\log\operatorname{rad}(T)\le a\log K.
 \tag{1}
$$

This first inequality also bounds the primitive bases: $H^{b_k}\le K^a\operatorname{rad}(T)$.
Since $\operatorname{rad}(T)\le\operatorname{rad}(F)\le4^n$, it gives
$\log(g^k)\ge\log F-(a\log K+n\log4)/(a-2/3)$ uniformly in $k\ge3$.
This gives a conditional estimate for the common divisor studied in J5.7.

For a prime $p\le n$, set $e=v_p(F)$, $e'=v_p(T)=e-kv_p(g)$, and
$r=e\bmod k$. Its coefficient in the defect (1) is
$f_b(e')=be'-\mathbf{1} _ {e'>0}$, where $b=b_k$. We have $e'=r+hk$ for some
integer $h\ge0$. If $r>0$, monotonicity on the positive integers gives
$f_b(e')\ge f_b(r)$; if $r=0$, the same follows from $bk>1$ when $k\ge5$.
Thus every prime contributes at least $f_b(r)\log p$. The unrestricted tail
contribution per prime is at least $(b-1)\log p$, including $e'=0$.

For an integer $J\ge1$, when $n>(J+1)^2$ all primes in
$(n/(j+1),n/j]$, $1\le j\le J$, exceed $\sqrt n$ and have $e=j$ by
Legendre's formula. Write $\theta(z)=\sum_{p\le z}\log p$. For $k=5,6$ use
$J=100,6$ respectively, $w_j=b_k(j\bmod k)-\mathbf{1} _ {j\bmod k>0}$,
and $t=b_k-1$. For every $k\ge7$ use $J=6$, $w_j=b_7 j-1$ and $t=-1$:
here $j<k$, so $e'=e=j$, and $b_k\ge b_7$. In each case

$$
D_k(T)\ \ge\ \sum_{j=1}^J w_j\bigl(\theta(n/j)-\theta(n/(j+1))\bigr)
             +t\thinspace\theta(n/(J+1)). \tag{2}
$$

Dusart (L152, Theorem 4.2, p. 237, row with degree 2 and coefficient 0.2)
gives $|\theta(z)-z|<0.2z/(\log z)^2$ for $z\ge3594641$.
For such $z$, $\log z>21\log2>21(56/81)$, whose square exceeds 200.
Therefore $|\theta(z)-z|<z/1000$. Set $N_0=101\cdot3594641=363058741$.
For $n\ge N_0$ all endpoints of (2) meet this bound and $n>101^2$.
Accounting for either sign of each weight in (2), we get $D_k(T)\ge nL$ with

$$
L=\sum_{j=1}^J\frac{w_j}{j(j+1)}+\frac{t}{J+1}
 -\frac1{1000}\left(\sum_{j=1}^J|w_j|
       \left(\frac1j+\frac1{j+1}\right)+\frac{|t|}{J+1}\right).
$$

The following lower bounds on $L$ are rational numbers, not floating-point estimates.

| Degrees | J | Certified floor of $10^6L$ |
| --- | ---: | ---: |
| 5 | 100 | 8833 |
| 6 | 6 | 81112 |
| all at least 7 | 6 | 131778 |

All exceed 8000, so $D_k(T)>n/125$. Together with (1), this gives
$n<125a\log K\le125\log K$ whenever $n\ge N_0$.

**Boundary checks and obstruction.** No coprimality of $x,y$ is assumed, and
$u=1$ or $v=1$ is permitted. Equal bases in the sum case are covered; equal bases
in the difference case cannot yield positive $F$. Zero bases are excluded in the
statement. Integer signs reduce to the two positive-base cases whenever both
magnitudes are nonzero. The same constant $K$ is chosen before the degree $k$.
For degree 5, discarding the information from the residual radical and bounding it
by the full primorial loses the sign of the desired margin; retaining the residual
valuation is essential to this estimate. The argument does not exclude degrees 3
and 4 and does not compute the value of the abc constant. In particular the
displayed number $N_0$ is not an unconditional or numerical cutoff independent of $K$.

**Precise link to Erdős problem 399.** For the two positive-base equations see
[L95, the Formal Conjectures statement](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB399%C2%BB/).
The known counterexample $10!=48^4-36^4$ is consistent with the cap. This
bound concerns large factorial indices. E1.7 below uses the square case in the
original paper L30.

**Verification.** Two fresh-context AI referees (ChatGPT, then Claude) checked both
signs, zero valuation residues, interval endpoints, uniformity in the degree, and the
primary-source statements. Both independently recomputed the three margins. Run
`python3 scripts/geometry/abc_exponent_cap.py` to reproduce the two exact
arithmetic evaluations. E1.6 has an informal proof under abc and no Lean declaration.

### E1.7 Factorials that are sums of two positive even powers

Plain statement: For every even integer $k\ge4$, the only solution of
$n!=x^k+y^k$ in nonnegative indices $n$ and positive bases $x,y$ is
$n=2$, $x=y=1$. This holds unconditionally.

Proof idea: Write $k=2m$, so the summands are the squares of $x^m,y^m$.
Erdős and Obláth excluded positive square sums for $n=3,4,5$ and $n\ge7$,
before imposing coprimality on their subsequent results. At $n=6$, the sum
is divisible by 3. Squares modulo 3 are 0 and 1, so both bases are divisible
by 3, forcing $3^k\mid6!$ although $v_3(6!)=2$. Finally $0!=1!=1$ is too
small for two positive summands, and $2!=1+1$ forces both bases to be 1.
[Erdős and Obláth, introduction, pp. 241–242](https://www.renyi.hu/~p_erdos/1937-09.pdf) · [Liu, Theorem 3.12](https://researchcommons.waikato.ac.nz/server/api/core/bitstreams/0f8185a1-1b08-4012-9edb-96f16ac09900/content#page=39)

Lean: no declaration.

### E1.8 The factorial quotient by its largest power divisor

Plain statement: Fix $k\ge2$. Let $G_k$ be the largest integer whose $k$-th
power divides $n!$, and put $C_k=n!/G_k^k$. Then

$$
\frac{\log C_k}{n}\longrightarrow\log k,\qquad
\frac{\log\operatorname{rad}(C_k)}n\longrightarrow
s_k=\sum_{\substack{j\ge1\cr k\nmid j}}\frac1{j(j+1)}.
$$

For $k=3,4$ this quotient satisfies the scalar abc bound from E1.6 for every
sufficiently large $n$, even at the formal endpoint $a=1$.

Proof idea: For a prime $p$, write $v_p$ for its exponent in an integer. Its
exponent in $C_k$ is $v_p(n!)\bmod k$. Fix $J$ and take $n>(J+1)^2$.
Primes in $(n/(j+1),n/j]$ then have factorial valuation $j$ for $1\le j\le J$.
By the prime number theorem their total logarithmic weight divided by $n$ tends
to $1/[j(j+1)]$. The remaining primes contribute at most
$(k-1)\theta(n/(J+1))$ to $\log C_k$, and at most $\theta(n/(J+1))$ to
its log radical. Divide by $n$, take the limit with $J$ fixed, then let $J$
grow. [Dusart, Theorem 4.2](https://doi.org/10.1007/s11139-016-9839-4)

Lean: no declaration.

To evaluate the first series, let $r_j=j\bmod k$ and $H_m=\sum_{i=1}^m1/i$,
with $H_0=0$. Since $r_j-r_{j-1}=1-k\mathbf 1_{k\mid j}$, summation by parts gives

$$
\sum_{j=1}^M\frac{r_j}{j(j+1)}
=H_M-H_{\lfloor M/k\rfloor}-\frac{r_M}{M+1}\longrightarrow\log k.
$$

For the radical, weights are $\mathbf 1_{k\nmid j}$. Its first $k-1$ terms
give $s_k\ge1-1/k$. The limiting defect
$[(1-2/k)\log C_k-\log\operatorname{rad}(C_k)]/n$ is therefore strictly
negative for $k=3,4$, using $\log3<2$ and $\log2<3/4$. The latter follows
from $1+3/4+(3/4)^2/2>2$. Reducing $a$ from 1 can only decrease the
defect $(a-2/k)\log C_k-\log\operatorname{rad}(C_k)$. Consequently this
admissible quotient satisfies the necessary scalar inequality with $K=1$ for
all $0<a\le1$ simultaneously once $n$ is large. The existence of such a quotient
alone gives no bases $x,y$. The quartic difference $10!=48^4-36^4$ gives a
small example that realizes the quotient, with $G_4=\gcd(48,36)=12$ (J5.6).

### E1.9 The common divisor in cubic representations

Plain statement: Suppose $n!=x^3+y^3$ or $n!=x^3-y^3$ with positive bases.
Write $G=G_3$, $C=C_3$, $g=\gcd(x,y)$ and $h=G/g$. Along every sequence of
representations with $n\to\infty$,

$$
\liminf\frac{\log h}{n}\ge\frac{\log3}{6}.
\qquad
\text{Under abc,}\quad\limsup\frac{\log h}{n}\le1-\frac{\log3}{3}.
$$

Proof idea: Let $I(z)=\prod_{p\equiv2\bmod3}p^{v_p(z)}$, the part of $z$
supported on primes congruent to 2 modulo 3. Divide the bases by $g$ to obtain
coprime $u,v$ and $T=u^3\pm v^3=Ch^3$. All primes of $I(T)$ occur in
$u\pm v$, whose cube is at most $dT$, with $d=4$ for a sum and $d=1$ for
a difference. It follows that

$$
\frac{h}{I(h)^3}\ \ge\ \frac{I(C)}{(dC)^{1/3}}.
$$

The valuation bands in E1.8 carry half their limiting prime mass in the class
$2\bmod3$, giving $\log I(C)/n\to(\log3)/2$. Taking logs proves the stated
lower bound, even with $h/I(h)^3$ in place of $h$.
[Bennett, Martin, O’Bryant and Rechnitzer, Corollary 1.7](https://arxiv.org/abs/1802.00085)

Lean: no declaration.

Indeed $g^3\mid n!$ gives $g\mid G$. For $p\equiv2\bmod3$ dividing $T$,
both primitive bases are units modulo $p$. Cubing permutes those units because
$\gcd(3,p-1)=1$, so $u\equiv\mp v\bmod p$. The quadratic factor
$u^2\mp uv+v^2$ then reduces to $3v^2$, a unit even at $p=2$. Thus $I(T)$
divides the positive linear factor with full multiplicity. For sums,
$4T-(u+v)^3=3(u+v)(u-v)^2$. For differences,
$T-(u-v)^3=3uv(u-v)$. The exact bound follows by substituting
$I(T)=I(C)I(h)^3$. For example, $5!=2^3\cdot15$ has $G=2$, $I(C)=5$.
Both possible values $h=1,2$ give $h/I(h)^3\le1$, while $5^3>4\cdot15$.
Thus both cubic equations fail at $n=5$.

For the conditional upper bound fix $2/3<a=1/(1+\varepsilon)<1$. Apply abc
to the primitive triple of height $H=\max(T,u^3,v^3)$. Since $uv\le H^{2/3}$
and every prime dividing $T$ is at most $n$, we have
$T^{a-2/3}\le H^{a-2/3}\le K_\varepsilon^a\exp(\theta(n))$, where
$\theta(z)=\sum_{p\le z}\log p$. Use $3\log h=\log T-\log C$ and
$\theta(n)/n\to1$. The resulting limit superior is at most
$[1/(a-2/3)-\log3]/3$ for each fixed $a$. Letting $a$ tend to 1 gives
the stated constant. This order of limits allows $K_\varepsilon$ to depend
on $\varepsilon$. [Luca, equation (4)](https://hrcak.srce.hr/file/7833)

### E1.10 An explicit upper bound on the common divisor of the two bases

Plain statement: For every $n\ge7{,}000{,}000$, either cubic representation
in E1.9 requires $g<G\exp(-n/10)$. More precisely,
$h/I(h)^3>\exp(n/10)$. Both estimates are unconditional.

Proof idea: For $i=1,2$, let $\theta_i(z)$ sum $\log p$ over primes $p\le z$
with $p\equiv i\bmod3$. For $z\ge10^6$, Corollary 1.7 gives
$|\theta_i(z)-z/2|<0.024z/\log z<z/500$, since $\log(10^6)>12$.
Set $B=(2\theta_2-\theta_1)/3$, so $|B(z)-z/6|<z/500$. In
$D=\log I(C)-(\log C)/3$, primes above $n/7$ have residual weights
$1,2,0,1,2,0$ across six valuation bands. The smaller primes contribute at
least $-2(\theta_1(n/7)+\log3)/3$, allowing for the prime 3 explicitly.
Inserting these bounds into the exact inequality in E1.9 gives the result.
[Bennett et al., Corollary 1.7, pp. 433–434](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=8)

Lean: no declaration.

In detail, the six bands contribute $\sum_{d=1}^6 c_d B(n/d)$, with
$(c_1,\ldots,c_6)=(1,1,-2,1,1,-2)$ and zero coefficient at $n/7$.
The sums of $c_d/d$ and $|c_d|/d$ are $19/20$ and $59/20$ respectively.
All endpoints satisfy $n/d\ge10^6$, including the tail endpoint $d=7$.
Using the weaker sum constant 4 for both signs gives

$$
\log\frac h{I(h)^3}
\ \ge\space
n\left[\frac{19}{120}-\frac{59}{10000}
-\frac{2}{21}\left(\frac12+\frac1{500}\right)\right]-\frac{\log36}{3}.
$$

The coefficient is $21971/210000>1/10+1/250$, and $n/250>2>\log(36)/3$.
Run `python3 scripts/geometry/cubic_gcd_bound.py` to check the coefficient
both from the collected weights and by minimizing over the endpoints of the
six error intervals.

## Coupled systems with factorial divisibility

The four forms $U,V,U-6V,U+6V$ give finite families with a cube and infinite families
with four squares. Ordinary abc yields uniform finiteness across all higher exponents
and a height bound at the four-square boundary. Elliptic duplication supplies primitive
points with any prescribed factorial in the denominator. [E1.18–E1.21, hypotheses and proofs](E-factorial-binary-forms.md)

## Explicit constants after the verified search

Let $P(n)=\prod_{p\le n}p$ denote the primorial. The project assumes ordinary
integer abc, which supplies a constant at exponent $3/2$. Here we ask **how
large that constant may be** while still proving that the three known pairs
are all the solutions. The sufficient bound below is $10^{163347}$.
Its numerical hypothesis is additional to ordinary abc.

### E1.11 A bound on consecutive triples

**Plain statement:** For a natural number $K$, suppose every integer $a\ge1$ satisfies

$$
(a+1)^2\le K^2\operatorname{rad}(a(a+1))^3.
$$

Every Brocard solution of index $n\ge2$ then satisfies
$n!<4K^2P(n)^3\le4K^2 64^n$.

**Proof idea:** By A1.1, $n!=4a(a+1)$ with $a>0$. Every prime of $a(a+1)$
divides $n!$, and $a(a+1)<(a+1)^2$. For the last bound use $P(n)\le4^n$.
If $C$ is an admissible real abc constant at $\varepsilon=1/2$, applying
abc to $(a,1,a+1)$ and squaring proves the displayed hypothesis for any
integer $K\ge C$. Ordinary abc therefore supplies *some* such $K$.

**Lean:** `Brocard.factorial_lt_of_abc_unit_primorial`. The same file defines
`AbcHalfBound C` for the full real inequality and `AbcUnitBound K` for its
squared restriction to consecutive triples. [Proof and definitions](../lean/Brocard/Geometry/ExplicitAbcBound.lean)

### E1.12 A factorial tail with an adjustable constant

**Plain statement:** For natural numbers $s$ and $n\ge100001+s$,
$4(10^{137979}\cdot39^s)^2\thinspace64^n<n!$.

**Proof idea:** At $s=0$ and $n=100001$, Lean compares two integers exactly,
evaluating the factorial as a balanced product. At each subsequent index, the
new factorial factor exceeds $64\cdot39^2=97344$. This pays for both the
factor $64$ and a factor $39$ in the unsquared constant. Additional steps
with the constant held fixed preserve the inequality.

**Lean:** `Brocard.explicit_factorial_abc_threshold_shift`. [Proof](../lean/Brocard/Geometry/FactorialAbcThreshold.lean)

### E1.13 Classification or a residual search interval

**Plain statement:** If an admissible $C$ at $\varepsilon=1/2$ satisfies
$C\le10^{137979}$, the only indices are $4,5,7$. More generally, given
$C\le10^{137979}\cdot39^s$, any additional index must lie in
$100001\le n<100001+s$.

**Proof idea:** Above the stated threshold E1.11 and E1.12 give opposite strict
inequalities. P4 classifies all pairs through $100000$. For example, a constant
at most $39\cdot10^{137979}$ leaves just $n=100001$ beyond that search.

**Lean:** `Brocard.conjecture_of_abc_half_137979` and
`Brocard.solution_index_lt_of_abc_half`. [Classification](../lean/Brocard/Geometry/ExplicitAbcClassification.lean) · [P4](P-problem.md#p4-proof)

### E1.14 Thirty indices suffice to control the exact primorial tail

**Plain statement:** Put $Q(n)=n!/(4P(n)^3)$. For every $n\ge30$,
$Q(n+30)>Q(n)$. Hence a lower bound valid on $B,\ldots,B+29$ holds for
every $n\ge B$ whenever $B\ge30$.

**Proof idea:** At a new prime $p$, $Q(p)=Q(p-1)/p^2$, so a one-index
monotonicity argument fails. Over thirty successive integers larger than
30, at most eight can be prime: reduction modulo 30 is injective on the
block, and only eight residue classes are coprime to 30. Thus the cubed
primorial grows by at most $(n+30)^{24}$. The factorial grows by at least
$(n+1)^{30}$, and
$(n+30)^{24}\le2^{24}(n+1)^{24}<(n+1)^{30}$ since $n+1>16$.
Induction in steps of 30 covers every residue class.

**Lean:** `Brocard.factorial_primorial_block_growth` and
`Brocard.primorial_tail_of_window`. [Proof](../lean/Brocard/Geometry/PrimorialBlock.lean)

### E1.15 An exact lower bound throughout the initial window

**Plain statement:** For $100001\le n\le100030$ one has $Q(n)>10^{326694}$.

**Proof idea:** A product upper bound for the primorial keeps the small primes
through 316, then keeps each succeeding integer coprime to a fixed divisor
of $316!$. Every prime larger than 316 is retained. Lean checks a base
inequality at $100000$ with a factor of two to spare. Over the next $i\le30$
integers it verifies that the cube of the retained product is at most twice
the factorial growth. Multiplication cancels this safety factor and
establishes the strict inequality throughout the window.

**Lean:** `Brocard.sharp_primorial_window`. [Kernel certificate](../lean/Brocard/Geometry/SharpPrimorialWindow.lean)

### E1.16 The explicit primorial criterion

**Plain statement:** If a real abc constant $C\le10^{163347}$ is valid at
$\varepsilon=1/2$, then $n!+1=m^2$ has exactly the three known positive
solutions. The restricted inequality in E1.11 with $K=10^{163347}$ also
suffices on its own.

**Proof idea:** E1.14 propagates E1.15 to every $n\ge100001$. This gives
$n!>4K^2P(n)^3$, contradicting the necessary bound in E1.11. P4 closes the
finite range. Independently of abc, a fourth solution would give the specific
integer $a=(m-1)/2$ with
$(a+1)/\operatorname{rad}(a(a+1))^{3/2}>10^{163347}$.
Browkin's Theorem 6.1 obtains the same classification from his $abc(1.8)$
hypothesis using the triple $(1,n!,m^2)$. The argument here keeps a free
constant on $(a,1,a+1)$. [Browkin, §2 and Theorem 6.1](https://doi.org/10.7169/facm/1229696557)

**Lean:** `Brocard.conjecture_of_abc_half_163347` proves the conditional
classification. `Brocard.exceptional_unit_triple_of_solution` proves the
inequality for the pair supplied by any further solution. [Proofs](../lean/Brocard/Geometry/PrimorialAbcClassification.lean)

### E1.17 Where this particular comparison stops

Two integer computations locate the unique minimum of $Q$ on the initial
window at $n=100003$. One uses a prime sieve and a factorial recurrence.
The other uses trial division, independent interval products and Legendre's
valuation formula. They agree on all 30 relative ratios and give

$$
10^{326694}<Q(100003)<10^{326696}.
$$

Together with E1.14 this is the unique minimum on the entire tail.
Thus $10^{163347}$ is the largest **whole power of ten** certified by
the comparison $Q(n)>K^2$ starting at $100001$. The next power fails that
comparison already at $100003$. A better inequality or a longer verified
search could permit a larger constant. The proof of E1.16 uses the separate
Lean certificate E1.15. The minimum's location and upper bracket are recorded
as a finite computation. Reproduce it with
`python3 -I scripts/geometry/abc_primorial_threshold.py`. [Exact calculation](../scripts/geometry/abc_primorial_threshold.py)

## Review and scope of task 15

The owner selected the abc branch and delegated the next subproblem. Scores
for leverage, feasibility, partial results and formalization were respectively
$(5,5,5,3)$ for refereeing E1.6, $(5,4,5,2)$ for the remaining degrees in
K64, and $(3,4,3,3)$ for sharpening the constants in K65. The task pursued the
first two. Fresh-context AI referees passed the proofs of E1.6–E1.10: first
ChatGPT referees, then, on 2026-12-07, independent Claude referees that also
recomputed the constants and opened the cited theorems. The claims database
records the scope and findings of each review. No human review or Lean
verification of these five claims is recorded. In pinned Mathlib,
`Nat.pow_dvd_iff_dvd_floorRoot` expresses the divisibility property of $G_k$.
The analytic steps use quantitative prime estimates from the cited papers.

**Precise link to Erdős problem 399.** Under abc, at sufficiently large $n$
the remaining cases with degree at least three are cubic sums, cubic differences
and quartic differences. The cubic bounds restrict their possible common
divisors. Finiteness for these three families remains open here. [Problem 399](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB399%C2%BB/)

## Verification of E1.1–E1.5

OpenAI ChatGPT wrote the research and Lean proofs. A fresh-context AI referee reviewed
the four gap arguments. No human review is recorded. On 2026-12-07 the whole Lean
project built with the pinned Lean 4.24.0 and Mathlib, and the axiom audit
(`claims lean-verify`) reported only `propext`, `Classical.choice` and `Quot.sound` for
all five declarations, so the five claims are `formalized`. This checks the Lean
statements; that each matches its plain statement above was checked by reading, not by
a machine.

## What the bounds leave open

Taking $k=2$ and $\eta=1/4$ in E1.3 makes a gap of one impossible for all sufficiently
large $n$. The argument supplies no numerical $K$ or $N_\eta$ and therefore cannot
decide whether another Brocard solution occurs above 7. Browkin's Theorem 6.1 excludes
such solutions under his additional $abc(1.8)$ hypothesis. [Browkin, §2 and Theorem 6.1](https://doi.org/10.7169/facm/1229696557)

An attempt to apply abc directly to $F+D=X$ can fail even when $D>0$. For example,
$4!+12=6^2$ has common divisor 12. E1.2 first divides through by this divisor.
Trying to range over $k$ using Luca's Proposition 1 alone also fails, because its
polynomial must be fixed. E1.3 chooses the constant before quantifying over $k$.

**Precise link to M1.10.** With $k=3$ the lower bound eventually exceeds $n^2/4$,
conditional on abc. The unconditional cubic estimate in branch M is a separate claim.

## Other directions (no result yet)

S-unit equations (E2: bounds depend on a prime set that grows with n); Frey curves
y² = x(x − a)(x + 1), whose conductor involves only primes up to n (E3, **speculation**);
Chebyshev-factorial equations as hyperelliptic curves (E4, see A6.3); norm forms (E5,
Takeda 2021).

[Unit-generated factorial orders and class numbers](E-factorial-orders.md)


## Constructive factorial divisibility on a fixed elliptic curve

[E6](E-factorial-elliptic-denominators.md) follows up E1.21 with exact denominator
periods, explicit constructions, unconditional height bounds for every primitive
tuple in the fixed coupled-square system, and a perfect-power denominator
finiteness corollary. The general abc-based binary-form statements are separate.
