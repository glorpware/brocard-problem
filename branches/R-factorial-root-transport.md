# R3 Factorial-index transport and the first four-step failure

For $n\ge4$, write $M_n=n!/4$. For a target $N$, its anchor is

$$
h(N)=\min\{h\ge4:M_h^2\ge M_N\}.
$$

A candidate is a **positive** integer $x<M_h$ with

$$
M_h\mid x(x+1),\qquad x(x+1)\le M_N.
$$

It remains the same integer as the factorial modulus grows. It dies at the first
index $s>h$ with $M_s\nmid x(x+1)$. A death delay of four means survival
through $h+3$, followed by failure at $h+4$. A candidate that reaches $N$
must satisfy $x(x+1)=M_N$; then $m=2x+1$ is a Brocard root.

**Result:** every nonsolution candidate dies within four transitions through
$N=137$. The first failure is **$N=138$**, with anchor 80 and death at 85.
The finite minimum is a two-method computation. The explicit counterexample has
a separate Lean statement. This does not resolve the Brocard conjecture.

This branch concerns transport along the factorial index. The separate
[`research/conditional-brocard-synthesis` branch](https://github.com/glorpware/brocard-problem/tree/ca43da34fe7b078b2551b5497f142c7e048567dc)
studies prime-prefix roots in R3.19–R3.24; those identifiers are reserved there.
The new claims here therefore start at R3.25. The abc inequality R3.27 formalizes
a supporting argument already used by that branch; it is not a new analytic
research direction.

[Complete proofs](../docs/research/R3-root-transport-theory.md) ·
[Computations and reproduction](../docs/research/R3-computation.md) ·
[Independent proof review](../docs/research/R3-theory-review.md) ·
[Independent algorithm review](../docs/research/R3-review.md)

### R3.17 Four-step killing through target 137

Plain statement: with the candidate and anchor definitions above, every
nonsolution candidate for $4\le N\le137$ has death delay at most four.
Only the candidates giving $(N,m)=(4,5),(5,11),(7,71)$ survive to their target.

Proof idea: through 134, global CRT enumeration with successive quotient division
and factorial digit lifting with direct factorial divisibility agree on all
canonical roots and every candidate's death. For targets 135–137, a complete
meet-in-the-middle CRT minimum search and an independent exhaustive Gray-code
enumeration agree that no candidate survives four transitions. These are exact
finite checks, recorded as `computed`, not Lean verification of those lists.

The full path computation through 134 covers **8,629,394 candidate-target pairs**:

| Death delay | Candidate-target pairs |
| --- | ---: |
| 1 | 8,493,888 |
| 2 | 133,313 |
| 3 | 2,155 |
| 4 | 35 |
| Survives to the target | 3 |

The original bound through 110 is reproduced as a subset. The target-size
condition is essential: without it, already at $N=h=4$, the root $x=3$
would have no transition on which to fail, although $3\cdot4\ne M_4$.

### R3.25 Soundness of an empty survivor certificate

Plain statement: let $M,A>0$, $A\le M$, and $D\mid A$. Supply a finite
list containing every $0<r<M$ with $M\mid r(r+1)$ and $r(r+1)\le MA$.
If no positive entry satisfying the size bound also satisfies
$D\mid r(r+1)/M$, then $x(x+1)=MA$ has no natural-number solution.

Proof idea: a solution lies below $M$, occurs in the supplied list, and has
quotient exactly $A$, which is divisible by $D$. This contradicts emptiness.
List completeness is an explicit hypothesis. The theorem does not establish
that any particular Python output is complete.

Lean: `Brocard.RootTransport.anchor_survivor_certificate` in
`Brocard/Models/AnchorSurvivorCertificate.lean`.

### R3.26 The unique digit when the growth factor divides the old modulus

Plain statement: for natural $M,N>0$, $N\mid M$,
$x(x+1)=Mj$, and $0\le t<N$, the lift $y=x+tM$ satisfies
$MN\mid y(y+1)$ exactly when $t$ is the least nonnegative residue of
$-j(2x+1)\pmod N$.

Proof idea: expand the consecutive product and cancel $M$. Modulo $N$,
the quadratic term disappears and $(2x+1)^2=1$, so the remaining linear
equation has the displayed unique solution. This is valid for composite growth
factors as well as primes when $N\mid M$.

Lean: `Brocard.RootTransport.composite_lift_digit` in
`Brocard/Models/CompositeLiftDigit.lean`.

### R3.27 A uniform abc lower bound on congruence-root height

Plain statement: assuming ordinary integer abc, for every positive integer
$k$ there is one natural-number constant $K$, valid for all moduli $M$
and positive roots $r$ with $M\mid r(r+1)$, such that

$$
M^{k+1}\le K^k\operatorname{rad}(M)^{k+1}r^{k+1}(r+1).
$$

Proof idea: apply abc with $\varepsilon=1/k$ to the coprime triple
$(r,1,r+1)$. If $r(r+1)=MJ$, then
$\operatorname{rad}(r(r+1))\le\operatorname{rad}(M)J$. Raise the abc
inequality to the integer power $k$, substitute the product identity, and
cancel the positive power of $r+1$. This is a rational-exponent formalization
of the existing abc root argument, with the order of quantifiers explicit.

Lean: `Brocard.RootTransport.root_height_bound_of_abc` in
`Brocard/Models/AbcRootHeight.lean`, with `habc : Brocard.AbcBound` explicit.
No numerical value of $K$, effective cutoff, or lifetime bound follows from
this statement alone.

### R3.28 The exceptional transition to index eight

Plain statement: if $x(x+1)=1260j$ and $0\le t<8$, then

$$
10080\mid(x+1260t)(x+1260t+1)
\quad\Longleftrightarrow\quad
t\equiv-j(2x+5)\pmod8.
$$

The right-hand side specifies the canonical residue in $\{0,\ldots,7\}$.

Proof idea: here $1260\equiv4\pmod8$, so the quadratic term cannot simply
be discarded. The identity $4t^2\equiv4t\pmod8$ gives the linear
coefficient $2x+5$. That coefficient is odd and is its own inverse modulo
eight. The finite ring identity is checked by the Lean kernel.

Lean: `Brocard.RootTransport.exceptional_eight_lift_digit` in
`Brocard/Models/ExceptionalEightLiftDigit.lean`.

### R3.29 Complete factorial-root recurrence

Plain statement: each canonical root modulo $M_{s-1}$, for $s\ge5$, has
exactly two lifts modulo $M_s$ when $s$ is prime and exactly one when $s$
is composite. For $j=x(x+1)/M_{s-1}$, the canonical digits are:

| Step $s$ | Digits modulo $s$ |
| --- | --- |
| Prime $s\ge5$ | $4x$ and $4(x+1)$ |
| Composite $s\ne8$ | $-j(2x+1)$ |
| $s=8$ | $-j(2x+5)$ |

The resulting list is complete and contains $2^{\pi(n)}$ canonical roots at
index $n\ge4$, including zero. Reflection $x\mapsto M_n-1-x$ divides
it into $2^{\pi(n)-1}$ pairs with no fixed point.

Proof idea: Wilson's theorem supplies the two prime-step digits. R3.16 covers
composite steps at least nine, and $6\mid5!/4=30$ handles six. R3.28 supplies
the exceptional step eight. The unique decomposition $y=x+tM_{s-1}$ proves
both completeness and absence of duplicates. Induction from roots
$\{0,2,3,5\}$ modulo six gives the count. The full written assembly passed
independent hostile review; the individual formal lemmas have their own scope.

### R3.30 A five-step candidate at target 138

Plain statement: the integer

```text
8824195153084505919819572064341221899743825966106073977512708946209619265752502587838332831614894079999999999999999999
```

is a positive, size-admissible canonical candidate for target 138 with minimal
anchor 80. It survives through index 84 and fails at 85, giving death delay five.
It is a nonsolution candidate, with $x(x+1)<M_{138}$.

Proof idea: the explicit inequalities
$M_{79}^2<M_{138}\le M_{80}^2$, the candidate size inequalities,
$M_{84}\mid x(x+1)$, and $M_{85}\nmid x(x+1)$ are checked by exact
kernel computation. Divisibility of successive factorials gives survival at
the intermediate indices. The quotient at 84 has remainder 34 modulo 85; its
missing factor is five, since $v_5(x(x+1))=19<20=v_5(85!)$.

Lean: `Brocard.RootTransport.four_step_counterexample_at_138` in
`Brocard/Models/FourStepCounterexample.lean`. This formal statement checks the
explicit witness and anchor inequalities; it does not assert the minimality of
138 among all failing targets.

### R3.31 The first failure is exactly target 138

Plain statement: 138 is the least target $N\ge4$ having a nonsolution
candidate whose death delay exceeds four, for the definitions at the top of this
page.

Proof idea: R3.17 excludes earlier targets. Independently computed minima at
moduli $M_{83}$ and $M_{84}$ verify the boundary 135–138. The two methods
are complete CRT meet-in-the-middle and a full Gray-code enumeration with
direct factorial factorization and extended Euclid inverses. They agree on
both exact least positive roots. R3.30 provides the failing candidate at 138.
The first-failure assertion remains `computed`; the explicit failure witness
has the stronger, separate formal statement.

### R3.32 Generic consecutive-multiplier chains allow arbitrarily long lifetimes

Plain statement: for every pair of integers $h\ge4$ and $L\ge1$, there is
a positive starting modulus $M$, a target $MA\le M^2$, and a positive
canonical nonsolution candidate that survives the successive multipliers
$h+1,\ldots,h+L$ and first fails at $h+L+1$. The constructed starting
modulus is not asserted to be a factorial modulus.

Proof idea: set $P=\prod_{i=1}^{L}(h+i)$, $q=h+L$, $x=2qP-1$,
$M=2x$, and $A=(q+1)P$. Then $x(x+1)=M(qP)<MA$ and $A\le M$.
The quotient is successively divisible by the first $L$ multipliers, leaving
$q$, which fails divisibility by $q+1$. This reviewed construction demonstrates
that the generic anchor and quotient identities alone cannot impose a uniform
lifetime bound. It makes no assertion about unbounded factorial lifetimes.
[Full proof and numerical example](../docs/research/R3-root-transport-theory.md#6-a-limitation-of-the-generic-transport-algebra)

## Reproduce the evidence

```sh
python scripts/models/root_transport.py --through 134 --output docs/evidence/r3-root-transport-134.json
python scripts/models/root_transport_counterexample.py --output docs/evidence/r3-four-step-boundary.json
python scripts/models/root_transport_boundary.py --output docs/evidence/r3-root-transport-boundary.json
```

These commands refuse oversized enumerations instead of silently truncating
them. They use only Python's standard library and exact integer arithmetic.
The finite computation is much smaller than existing Brocard searches; its
purpose is to test candidate lifetime and the completeness of root transport.

## Remaining problem

The four-step extrapolation is false. The results do not decide whether
factorial candidate lifetimes are unbounded, whether a larger uniform bound
exists, or whether every target beyond seven is excluded. A bound about average
roots, a root-count formula, and abc finiteness do not supply such a conclusion.

## Continuation

[R3.33–R3.37: exact lifetime frontiers through target 290, the first six-step
failure at 213, and least-root growth criteria](R-lifetime-frontier.md).
The new finite profile is computed; the written implications await independent
review and the standalone Lean drafts are unbuilt. The prior evidence statuses
remain unchanged.

[Final continuation and closure: R3.38–R3.39](R-lifetime-closure.md).
An exact delay-eight candidate at target 1527 refutes the universal cap
of seven. A written Wilson-spacing proof restricts narrow top-prime
allocations. No additional Brown solution or unrestricted classification
is asserted.
