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

## Verification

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
