# E — Algebraic and arithmetic geometry

## E1 The abc conjecture and powers near a factorial

The owner selected the abc direction. The question here is how close a perfect power can
come to a factorial when the base, the exponent and the shift can all vary with the
factorial index.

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
at $n=2,3$), so some prime occurs exactly once in $F$ and $F$ cannot be a $k$th
power. Choose $\varepsilon$ small enough that $a>\max(1/2,1-\eta/2)$. The last
$\lfloor n/2\rfloor$ factors give $F\ge(n/2)^{\lfloor n/2\rfloor}$, so
$\log(F)/n\to\infty$. Since $R\le4^n$, eventually $K^a R\le F^{\eta/2}$.
In E1.2, $g^{1-a}\ge1$ and $H^{a-1/k}\ge F^{a-1/k}$ because $a>1/2$.
All choices depend only on $\eta$.

Lean: `Brocard.eventually_factorial_power_gap_of_abc` uses the factorial exclusion in
`Brocard.GeneralPower.factorial_ne_power` (J1.2). [Lean proof](../lean/Brocard/Geometry/UniformPowerGap.lean)

### E1.4 The distance exponent for a fixed degree

Plain statement: For a fixed integer $k\ge2$, let $d_k(n)$ be the distance from $n!$
to the nearest positive integer $k$th power. Assuming abc,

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

Status: heuristic (proof attempt; independent hostile-referee review not yet available).

Plain statement: Assume abc and let $K\ge1$ be its constant for $\varepsilon=1/999$.
For positive integers $x,y$ and any $k\ge5$, either equation $n!=x^k+y^k$
or $n!+y^k=x^k$ implies
$$n<\max(363058741,\ 125\log K).$$
Thus the possible higher degrees at sufficiently large factorial indices are restricted to
3 and 4, with one threshold for all degrees. This does not classify the small cases.

Proof idea: Remove the common $k$th power of the bases before applying abc. Compare
the resulting factorial quotient's height with its radical. For each prime the exponent
in that quotient is congruent to its factorial valuation modulo $k$, so removing an
additional $k$th power cannot improve the necessary radical-to-height inequality beyond
the least residue. In the prime intervals where the factorial valuation equals $j$, the
explicit Chebyshev estimate gives lower bounds on the logarithmic mass. Separate degrees
5, 6, and the entire range $k\ge7$; rational certificates show that the resulting defect is
greater than $n/125$, contradicting abc when $n$ exceeds the stated bound.

Lean: none yet. The explicit estimate of Dusart is an external theorem, not an additional
conjecture; a future formalization must either establish it or keep it as a clearly
identified theorem input, not a hidden axiom.

**Detailed proof attempt.** Put $F=n!$, $g=\gcd(x,y)$, $u=x/g$, $v=y/g$,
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
This is a candidate refinement of J5.7, not a premise imported from that unreviewed claim.

For a prime $p\le n$, set $e=v_p(F)$, $e'=v_p(T)=e-kv_p(g)$, and
$r=e\bmod k$. Its coefficient in the defect (1) is
$f_b(e')=be'-\mathbf{1}_{e'>0}$, where $b=b_k$. We have $e'=r+hk$ for some
integer $h\ge0$. If $r>0$, monotonicity on the positive integers gives
$f_b(e')\ge f_b(r)$; if $r=0$, the same follows from $bk>1$ when $k\ge5$.
Thus every prime contributes at least $f_b(r)\log p$. The unrestricted tail
contribution per prime is at least $(b-1)\log p$, including $e'=0$.

For an integer $J\ge1$, when $n>(J+1)^2$ all primes in
$(n/(j+1),n/j]$, $1\le j\le J$, exceed $\sqrt n$ and have $e=j$ by
Legendre's formula. Write $\theta(z)=\sum_{p\le z}\log p$. For $k=5,6$ use
$J=100,6$ respectively, $w_j=b_k(j\bmod k)-\mathbf{1}_{j\bmod k>0}$,
and $t=b_k-1$. For every $k\ge7$ use $J=6$, $w_j=b_7 j-1$ and $t=-1$:
here $j<k$, so $e'=e=j$, and $b_k\ge b_7$. In each case
$$
 D_k(T)\ \ge\ \sum_{j=1}^J w_j\bigl(\theta(n/j)-\theta(n/(j+1))\bigr)
             +t\,\theta(n/(J+1)). \tag{2}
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
$n<125a\log K\le125\log K$ whenever $n\ge N_0$, proving the proposed cap.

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
candidate is about large indices and all degrees, not the classification asked in
the original problem. The original paper L30 is not claimed to have been read for
this task.

**Verification and status.** OpenAI ChatGPT wrote this proof attempt and ran
`python3 scripts/geometry/abc_exponent_cap.py`. Two exact arithmetic implementations,
one using fractions and one using integer common denominators and telescoping endpoint
coefficients, agreed on all three margins. They check only the finite coefficient
comparisons, not the analytic proof or abc. The cited statement of Dusart's theorem
was read and its table checked against the page image. The session has no available
fresh-context referee or pinned Lean installation; do not promote the status. No
human review is recorded. Mathlib's current documentation lists `Chebyshev.theta`
and `Chebyshev.tendsto_theta_div_atTop`, and `Nat.Prime.multiplicity_factorial`
expresses Legendre's formula. Availability of the former limit theorem at the pinned
v4.24.0 was not confirmed. Formalization is deferred until the required independent
review and toolchain are available.

Task 14 (owner delegated branch selection): rank candidate directions on leverage,
feasibility, partial-result potential and formalizability, each on a judgment scale
1–5, not probabilities. Equal-power exponent cap (5,4,5,3) was selected over square
offset M5.3 (4,5,4,4) and least modular root R2.9 (4,4,4,3), which already have
related unreviewed statements. Next action: referee E1.6 with special attention to
the normalization, the endpoint errors and uniformity for all $k\ge7$; then explore
the remaining cubic and quartic cases without treating this attempt as established.

## Verification of E1.1–E1.5

OpenAI ChatGPT wrote the research and Lean proofs. A fresh-context AI referee reviewed
the four gap arguments. No human review is recorded. Each of the five declarations
compiled with the pinned Lean 4.24.0 and Mathlib, and each axiom audit reported only
`propext`, `Classical.choice` and `Quot.sound`. The targeted build covers the five
modules and their two project dependencies. The repository reserves `formalized`
for a full-project build and audit. With the pinned dependencies available, these
Lake targets rebuild all five proofs from the repository:

```sh
cd lean
lake build Brocard.Geometry.FixedPowerGap Brocard.Geometry.NearestPowerSquares
```

The claims database records this post-conversion task as response 13.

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
