# How many guesses guarantee reconstruction?

Set $N=n!/4$ for $n\ge4$, $R=\lfloor\sqrt N\rfloor+1$,
$e_p=v_p(N)$, $b_p=e_p\log p/n$ for each prime $p\le n$.
An ordered coprime split $DE=N$ gives signs $\epsilon_p=1$
on $E$, $-1$ on $D$. Fix a positive integer $j$.
One guess at depth $j-1$ as in [B8.130](B-signed-neighbor.md)
chooses a precision $0\le g_p\le j e_p$ and side
$\xi_p\in\lbrace-1,1\rbrace$ at each prime, with all $g_p$ integral.
Put

$$
S(\epsilon)=\sum_{p\le n}\epsilon_p\xi_p
              \frac{g_p}{j e_p} b_p,\qquad
 u_j=\frac{\log(2R)}{jn}.
$$

### B8.134 A covering model for the strict reconstruction test

**Plain statement:** Call a guess successful on a sign pattern
when $|S(\epsilon)|>u_j$. This is exactly the size requirement
of B8.130 for one of the two orientations. For every family of
patterns containing the signs of any consecutive split, a list
covering that family therefore suffices for reconstruction.
A lower bound on the length of such lists concerns this size
guarantee alone.

**Proof idea:** Take the logarithm of the modulus divided by
the square of the erroneous part. Switching orientation reverses
the sign. At a consecutive split the two integral roots represent
its opposite orientations and both have magnitude at most $R$.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.either_size`](../lean/drafts/CoverOrientation.lean) — Equivalence of the logarithmic test and either strict size inequality.
- [`Brocard.Draft.Support.recover_either`](../lean/drafts/CoverOrientation.lean) — Recovery in either orientation given the two congruences and root bounds.

**Proof.** Write $M=\prod_p p^{g_p}$, $T$ for the product of
those powers where $\epsilon_p\ne\xi_p$. Directly
$jn S=\log(M/T^2)$. For the other orientation the error
product is $M/T$. The larger of the two logarithms equals
$jn|S|$. When $M=1$ neither inequality holds and we can
omit that guess. Otherwise the guess fixes one residue $C$
as in B8.130, independent of the actual pattern. For adjacent
factors, if $s=(E-D)E$ then $s(s-1)=N$ and
$1-s=(D-E)D$. The guessed local roots are used for the
same modulus and residue in both cases. Thus one of these
integers is recovered, and testing the equation prevents a
spurious output. No knowledge of the erroneous primes or
the orientation is required.

A list here is fixed before the unknown pattern is supplied.
Every pattern in the specified family must meet the strict
test for some guess. This model deliberately charges for
covering even signs of nonconsecutive factors in that family.
It makes no assertion about general algorithms, the cost of
integer square roots or the number of actual solutions.

### B8.135 Finite comparison with fair signs

**Plain statement:** For $u>0$, use $|S|>u$ and let
$Q_j(u,\mathcal F)$ be the smallest size of a list covering
a nonempty family $\mathcal F$. Write
$p_Y(u)=\Pr(|\sum_{p\le Y}\epsilon_p b_p|>u)$ under independent
fair signs. If $2\le Y\le n$ and $p_Y(u)>0$, we have
$\sum_{p\le n} b_p\ge\sum_{p\le Y} b_p>u$. Thus $p_n(u)>0$ and

$$
\frac{|\mathcal F|}{2^{\pi(n)}\thinspace2p_n(u)}
 \ \le\ Q_j(u,\mathcal F)\space
 \le\left\lceil\frac{(\pi(Y)+1)\log2}{p_Y(u)}\right\rceil. \tag{1}
$$

The upper bound uses only full precision through $Y$ and zero
precision beyond.

**Proof idea:** Sort a guess by the fraction of available
precision used. A weighted sum passing the test implies some
ordinary partial sum passes. The untouched signs preserve its
success with probability at least one half. Conversely a sequence
of random full guesses can cover every assignment at the stated
cost.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Cover.prefix_hit`](../lean/drafts/CoverPrefix.lean) — A crossing forces an untrimmed prefix crossing.
- [`Brocard.Draft.Cover.reflect_hits`](../lean/drafts/CoverReflection.lean) — The counting argument by first crossing and reflection.
- [`Brocard.Draft.Cover.trimmed_count`](../lean/drafts/CoverCube.lean) — One guess on the cube sorted by precision fraction with fixed signs absorbed into the weights.
- [`Brocard.Draft.Cover.covered_count`](../lean/drafts/CoverList.lean) — Necessary size of a list from a bound on each hit set.
- [`Brocard.Draft.Cover.cover_exists`](../lean/drafts/CoverList.lean) — Existence by counting tuples of guesses, given the miss fractions.

**Proof.** For any fixed guess absorb $\xi_p$ into the independent
fair signs. Sort $r_i=g_p/(j e_p)$ in nonincreasing order with
a fixed tie break, writing $m=\pi(n)$ and $r_{m+1}=0$. Let $A_i$
be the sum of the first $i$ terms including $b_p$ and the sign,
before weighting by $r_i$. Then

$$
S=\sum_{i=1}^m (r_i-r_{i+1})A_i,\qquad
 |S|\le\max_{1\le i\le m}|A_i|.
$$

On the event that some $|A_i|>u$, take the first such index.
Conditionally on that prefix the remaining sum is symmetric
and independent of the observed signs. It has the same weak
sign as $A_i$ with probability at least $1/2$. Thus a single
guess covers at most $2p_n(u)$ of all signs. Add these bounds
over any successful list to get the lower bound.

For the upper bound choose independent fair signs for each guess
on the first $\pi(Y)$ primes. Each fixed prefix pattern is covered
with probability $p_Y(u)$ on each try. With $q$ tries, the chance
of any missed prefix is at most $2^{\pi(Y)}\exp(-q p_Y(u))$.
At the stated ceiling this is at most $1/2$, proving existence.
The argument works for any $j\ge1$ and does not use arithmetic
properties of the family.

### B8.136 Optimal size of a single guess

**Plain statement:** Let $u\to\infty$ with
$y=(\pi/4)e^u=o(n)$. Write $\mathcal A$ for all patterns.
Uniformly in $j\ge1$, the largest fraction of $\mathcal A$
covered by a single guess is $(1+o(1))p_n(u)$. For
$Y=\min(y^2,n)$,

$$
\frac{1-o(1)}{p_n(u)}
 \le Q_j(u,\mathcal A)
 \le\frac{(1+o(1))(\pi(Y)+1)\log2}{p_n(u)}. \tag{2}
$$

In particular, with $t,I$ from [I4.28](I4-tilted-splits.md),
$\log Q_j(u,\mathcal A)=I+O(\log y)\sim y/\log y$.

**Proof idea:** An exponential change of probabilities measures
the loss from any reductions in precision. The full guess
attains the leading probability. Stopping the full guess at
a suitable prefix incurs negligible loss, and reduces the
number of patterns in the upper bound.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Cover.moment_mono`](../lean/drafts/CoverLoss.lean) — Monotonicity in each precision.
- [`Brocard.Draft.Cover.prefix_loss`](../lean/drafts/CoverLoss.lean) — Quadratic bound on truncating the exponential moment.

**Proof.** Use I4.28 with $r_p=\xi_p g_p/(j e_p)$.
The maximal fraction follows immediately by taking all
precisions full and using $\Delta\ge0$ for the upper bound.
This also gives the lower bound for lists by addition. The
truncation to $Y=y^2<n$ loses at most

$$
\Delta=\sum_{Y<p\le n}\log\cosh(t b_p)
 \le \tfrac12 t^2\sum_{p>Y}(\log p/(p-1))^2
 \ll t^2\log Y/Y=o(1)
$$

by integrating $\tanh x\le x$ for $x\ge0$ and using I4.27.
For $Y=n$ there is no loss. Thus $p_Y(u)\sim p_n(u)$.
Apply (1) to obtain (2) and take logarithms, using (3)
of I4.28.

### B8.137 The best guess after filtering by the gap

**Plain statement:** Use $u,y,t,I$ of B8.136 and $ht\to0$.
Keep the family $\mathcal F$ of assignments with

$$
0<X=\log(E/D)/n<h,\qquad \mathcal R=w\bmod B
$$

for either map and any unit target of
[I4.32](I4-tilted-congruences.md). Use its unconditional
range, or its larger range **assuming Dirichlet GRH**.
Let $P_\ast$ be the largest fraction of $\mathcal F$ covered by
one guess at threshold $u$. Uniformly in $j\ge1$,

$$
P_\ast \sim \frac{2\sqrt t\thinspace e^{-I}}{\sqrt{2\pi}\thinspace f(0)}
 \sim \frac{t}{f(0)}p_n(u). \tag{3}
$$

In the unconditional range (3) requires $y\le n^{\alpha/2}$
or $B=1$. Without this extra condition we still have
$P_\ast\le n^{O(1)}e^{-I}$.

**Proof idea:** Weight a pattern exponentially by its score.
The local law bounds how much of the filtered family can
benefit. To attain this bound, reverse a carefully chosen set
of small prime signs in the guess. Under the changed weights
they are almost deterministic. Both orientations then pass
just above the strict cutoff when the split is near balance.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Split.untilt_upper`](../lean/drafts/SplitTilt.lean) — Returning to the original weights on the upper tail.
- [`Brocard.Draft.Split.untilt_lower`](../lean/drafts/SplitTilt.lean) — The opposite inequality when the excess is bounded.

**Proof.** The fair probability of $\mathcal F$ is
$(f(0)+o(1))h/\varphi(B)$ by I4.32, with $f(0)>0$.
For a guess with score $S$ let $\Pr_r$ be the law with
density $e^{tS-K_r(t)}$ relative to the fair signs.
For the positive tail,

$$
\Pr(\mathcal F,\ S>u)\le e^{-I-\Delta}\Pr_r(\mathcal F),
 \qquad \Delta=K_n(t)-K_r(t)\ge0. \tag{4}
$$

For the negative tail negate the guess. In I4.32 use the
scale $y'$ with $t=y'/\log y'$ and $y'>e$, so $y'\sim y$
by I4.28. Its upper bounds give both claimed upper estimates
after division by the fair probability. This argument does
not assume symmetry of $\mathcal F$.

To attain (3) choose a set $P$ through $Z=2y^{3/4}$ by
[I4.33](I4-fine-prefix.md) so that

$$
W=\sum_{p\in P} b_p=u/2+h+o(1/t),\qquad W>u/2+h .
$$

Use full precision, with $\xi_p=-1$ on $P$ and $+1$
elsewhere. For each $\sigma\in\lbrace-1,1\rbrace$ consider separately
the tilt by $t\sigma S$. The probability that every prime
through $Z$ has $\epsilon_p=\sigma\xi_p$ is $1-o(1)$
under this tilt. Indeed each error has probability at most
$e^{-2t b_p}$ and $t b_p\gg y^{1/4}$ there. Conditional on
this exact prefix the mean of $X$ is

$$
\sigma\left(u-2W+\sum_{p\le Z} b_p(1-\tanh(t b_p))\right)
 =o(1/t)
$$

by $K_n'(t)=u$ and $\sum_{p\le Z} b_p=O(\log y)$.
With this prefix, I4.32 gives the conditional probability
of $\mathcal F$ as $(1+o(1))h\sqrt{t/(2\pi)}/\varphi(B)$
since $Z=o(y')$. Applying the local law **after prescribing
the prefix** avoids subtracting an error larger than the
small window probability.

On this intersection $\sigma S=2W+\sigma X$ lies strictly
above $u$ with excess $o(1/t)$. Returning to the fair law
therefore multiplies its probability by $(1+o(1)) e^{-I}$
since $\Delta=0$. The two intersections are disjoint. Adding
their contributions attains both upper bounds in (4) to
leading order, proving (3).

### B8.138 The price of covering all surviving assignments

**Plain statement:** Let $u\to\infty$ and $y=(\pi/4)e^u=o(n)$.
Take all patterns or the filtered family of B8.137 with
$ht\to0$, in the entire unconditional range or the larger
range **under Dirichlet GRH**. Uniformly in $j\ge1$,

$$
\log Q_j(u,\mathcal F)=I+O(\log y)\sim y/\log y. \tag{5}
$$

At the actual reconstruction threshold $u=u_j$ for positive
integers $j=o(\log n)$ this yields

$$
\log Q_j(u_j,\mathcal F)
 \sim \frac{\pi j}{2}e^{-1/(2j)}
       \frac{n^{1/(2j)}}{\log n}. \tag{6}
$$

The filtered example with $E-D\equiv1\bmod B$ and
$h=e^{-a H_1}$ in the unconditional range includes the
oriented signs of any Brown split for large $n$.

**Proof idea:** The fraction hit by one guess bounds the
number required from below. Where the sharper estimate needs
an extra restriction, the weaker polynomial factor is still
affordable on the logarithmic scale. A list covering every
pattern gives the upper bound in both cases.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Cover.rate_from_cover`](../lean/drafts/CoverRate.lean) — Logarithmic cost from an upper bound on each fraction covered.

**Proof.** Use (2) for the upper bound and the unrestricted
case. In (3) the reciprocal of the covered fraction gives
a lower bound with logarithm $I-O(\log y)$. In the remaining
range use the upper bound $P_\ast\le n^{O(1)}e^{-I}$ and
$\log n\le(2/\alpha)\log y$. This proves (5) since
$\log y=o(I)$. The factorial integral estimate gives
$\log(2R)/n=(\log n-1+o(1))/2$. Thus at the stated threshold
$\log y\sim(\log n)/(2j)$ and
$y\sim(\pi/4)e^{-1/(2j)}n^{1/(2j)}$, giving (6).
For adjacent factors ordered by size,
$0<\log(E/D)/n\le 1/(nD)$ with $D\sim\sqrt N$,
much smaller than the specified $h$. Neither (5) nor (6)
requires the existence of such factors.

### B8.139 The depth needed for a given list size

**Plain statement:** Allow at most $Q$ guesses, with
$q=\log Q\to\infty$ and $q\log q=o(n)$. Put

$$
U_\ast=\log q+\log\log q+\log(4/\pi).
$$

Take all patterns or the filtered family of B8.138 with
$h q\to0$, observing the **Dirichlet GRH** assumption in its
larger range. For any fixed $\epsilon>0$ and all sufficiently
large $n$, coverage is possible if $u_j\le U_\ast-\epsilon$ and
impossible if $u_j\ge U_\ast+\epsilon$. In particular if
$Q=\lfloor n^a\rfloor$ for fixed $a>0$, the least admissible
$j$ satisfies

$$
j=\frac{\log n-1}{2(\log\log n+\log\log\log n+\log(4a/\pi)+o(1))}.
$$

The lift depth is $j-1$.

**Proof idea:** Evaluate the list cost just above and below
the proposed threshold. The leading logarithms differ from
the budget by fixed factors. Comparing at the same depth
allows an arbitrary sequence of integer depths.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Cover.depth_bracket`](../lean/drafts/CoverDepth.lean) — The two-sided bracket with integer rounding, given uniform threshold tests.

**Proof.** At $u=U_\ast\pm\epsilon$ the scale $y$ in (5) equals
$e^{\pm\epsilon}q\log q$. Thus $t\sim e^{\pm\epsilon} q$
and $ht\to0$ in the filtered case. By (5) the required
logarithm of the list size is $(e^{\pm\epsilon}+o(1))q$.
For fixed $j$ the size is nondecreasing in $u$, so uniformity
in $j$ proves both assertions without comparing the precision
grids at distinct depths. For polynomial $Q$, write
$L=\log n$ and $M=\log L$. We have
$U_\ast=M+\log M+\log(4a/\pi)+o(1)$.
The least $j$ is greater than $\log(2R)/(n(U_\ast+\epsilon))$
and at most $\lceil\log(2R)/(n(U_\ast-\epsilon))\rceil$.
Rounding costs $O(M^2/L)=o(1)$ in the denominator after
inversion. Now let $\epsilon$ decrease to zero.
