# Ten web investigations of the Brocard–Ramanujan problem

14 December 2026 · [Project status](../../README.md) ·
[Sources, corrections and replay](2026-12-14-web-sources.md) ·
[Proof tree](../brocard-proof-tree.md) · [Claim index](../../INDEX.md)

**The classification remains open.** The only known positive solutions
of $n!+1=m^2$ are $(4,5),(5,11),(7,71)$. We call such an $n$ a Brown
index. This review changes neither the verified search intervals nor
the best reviewed global count. Unconditional finiteness is still open.

The strongest independently reviewed gain is a longer interval of
independent square tests in the Wilson approach. In my assessment the leading
proposal for **one prescribed index** asks whether certain generalized
Bernoulli numbers can all vanish modulo their respective primes.
One nonzero residue in the proposed range would exclude that index.
There is no theorem here supplying that residue.

## Evidence at a glance

The ten histories add 186 entries to the 2,261 on the starting main.
The registry now has 2,447 entries. Its 437 formalized claims are
unchanged. All contributions are AI work. No human verification,
fresh independent referee or Lean build is claimed for this integration.

| Added | Status | Basis |
|---:|---|---|
| 7 | Derived | B3.73–78 and B3.80 arrived with a [separate AI review](2026-12-13-wilson-smooth-density-review.md). B3.77 assumes ordinary abc. |
| 1 | Computed | B3.79 checks two numerical margins in the argument. Both exact reports reproduced, as did the separate review calculation. |
| 176 | Heuristic | Written candidates awaiting independent review, including the later Wilson work. Some have explicit conditional hypotheses. |
| 2 | Conjecture | Open targets [A6.155](../../ai/A6.155.md) and [C5.151](../../ai/C5.151.md). |

Each link below opens a guide to the argument with claim IDs, original
labels, precise hypotheses and manuscript sections. The [source record](2026-12-14-web-sources.md)
traces all 25 replies across eight conversations. The mixed-prefix
and even-reflection papers were reviewed from Git alone.

## What the Wilson result establishes

Fix $0<c<\sqrt{10000/4247}$. For every sufficiently large $N$, set
$H=\lfloor c\sqrt N\rfloor$. Choose either sign $\sigma_j$ for each
$j=N,\ldots,N+H$. By [B3.76](../../branches/B-wilson-smooth-density.md)
**no nonempty product** of the integers

$$
W_j=j!\thinspace(j!+\sigma_j)
$$

is a square. Previously the upper endpoint for $c$ was
$\sqrt{40/17}$. Under ordinary integer abc, B3.77 now allows
$c<\sqrt{20000/4247}$. None of these asymptotic bounds specifies when
it starts.

The proof uses a constraint on integers with no prime factor above
$H$. A square relation would yield many such integers, with no two
consecutive, in the block. Bounding the second moment of the weights
from small primes limits the density of that selection to
$4247/10000+o(1)$. The [numerical certificate](2026-12-14-web-sources.md#certificate-replay)
checks the positive gap between the two moment estimates. The
conversion to a statement about all late blocks is a written argument.

**Why this leaves Brocard open.** For a prime $p>n$ set $j=p-n-1$.
Wilson's theorem relates the square test for $n!+1$ at $p$ to the
row $W_j$ with $\sigma_j=(-1)^{j+1}$. Independence gives a density
for sign patterns as the prime varies with the rows fixed. To reject
a given $n$ one must vary the row with the prime so that $p-j-1=n$.

[B3.81–99](../../branches/B-wilson-valuation-rank.md) ask for independence
modulo every power. Some of these proposals add auxiliary factorial
rows to the prime valuation matrix. Removing those rows may lower
the rank. For the actual Wilson signs, B3.98 proposes full integral
rank for every sufficiently late start through width
$(1-\eta)\log N/\log\log N$, for fixed $0<\eta<1$, and through
$T=o(X^{1/3})$ at almost all starts in $[X,2X]$. A typical-start
estimate still allows an exceptional index.

## What one more solution would require

The following sections describe **provisional** arguments. Write
$F=n!=Ds^2$ with $D$ squarefree. For $n\ge4$ a solution gives
$A=(m-1)/2$ and $B=(m+1)/2$. Then $AB=F/4$ and $B-A=1$.
The factors are coprime, so each full prime power of $F/4$ goes
to one side. The hard step is keeping the gap exactly one.

### Test the unit at many primes

In the maximal order of $\mathbb Q(\sqrt D)$ write
$m+\sqrt F=\eta^h$ for the least totally positive unit $\eta>1$.
The reviewed [A6.116–119](../../branches/A-signed-exponents.md) give
$h\in\lbrace1,2,3,6\rbrace$ and upper cutoffs for the cases divisible by three.

- **The order of the unit.** [A6.147–170](../../branches/A-web-factorial-order.md)
  pass from the class group of the order $\mathbb Z[\sqrt F]$ to
  local constraints. For $n\ge16$ consider primes $p\ge5$ with
  $(n+2)/4<p\le n/3$, so $v_p(F)=3$. Let $H_n$ be the explicit
  upper bound on $h$ in [equation (1.6)](web-factorial-order-exponent.md).
  Remove the ramified $p$-factor from the quadratic character of
  discriminant $\Delta$ of this field, leaving the primitive
  character $\psi$ of conductor $\Delta/p$. A6.158 predicts that
  at a solution every such $p>H_n$ satisfies
  $B_{(p-1)/2,\psi}\equiv0\bmod p$.
  The character depends on the index and the prime.
- **The exact coefficient.** [A6.128–146](../../branches/A-web-period.md)
  use adjacent short returns of the continued fraction of $\sqrt D$.
  Along any unbounded Brown sequence of fixed $h$ its period $\ell$
  would satisfy $\ell\ge(8000/(4429h\log 2)-o(1))\log n$.
  Long periods do not contradict the equation. At $n\ge7$ and
  $h=1,2$ the proposed stronger test takes the convergent $P/Q$
  at index $\ell-1$ and requires $s=Q$ or $s=2PQ$, respectively.
- **The signs.** A6.165–167 at $n\ge64$ seek a bounded fraction
  for the narrow class number divided by $h$. A congruence at two
  leaves at most one candidate. Scaled residues at the odd primes
  assign the blocks to $A$ and $B$. The scaling matters when the
  numerator is divisible by the prime. One must still check $B-A=1$.
  A precision bound alone does not give a fast algorithm.

These arguments use the same unit. Agreement about its coefficient
depth at ramified primes cannot be counted twice as evidence.

### Measure the support of both neighbors

Two manuscripts impose restrictions on how the prime powers can be
split. Their different counting units matter.

| Test | What it would force on **each** side for large $n$ | Limitation |
|---|---|---|
| [E2.44](../../branches/E-web-residual-mass.md) | For each fixed $r\ge3$ and $\epsilon>0$, at least $n^{(r-2)/(2(r-1))-\epsilon}$ distinct primes have exponent not divisible by $r$. | The same reasoning works for any coprime split with logarithmic shares tending to one half. It gives no positive exponent at $r=2$. |
| [B8.62](../../branches/B-web-character-distance.md) | The product of the full powers of primes $2\bmod3$ exceeds $\exp(n/6)$. For primes $3,5\bmod8$ it exceeds $\exp(n/500)$. | One small prime with high exponent can carry substantial weight. |
| [B8.71–72](../../branches/B-web-character-distance.md) | For a fixed union of reduced residue classes of prime density $d>1/2$, the number of distinct primes in it has a lower bound of order $n^\alpha/\log n$, $\alpha=1-1/(2d)$. | This formula stops at $d=1/2$. Relaxed splits with any one fixed gap congruence can attain the leading constant while missing adjacency. |

For example, at $r=3$ the first prediction is $n^{1/4-\epsilon}$.
It uses the earlier reviewed [B8.23](../../ai/B8.23.md). Even assigning
every exponent divisible by three to one side supplies only about
one third of the total log weight. Giving it every remaining prime
up to $n^\alpha$ still leaves a deficit for $\alpha<1/4$.
The proof must count the blocks supplying that deficit above $n^\alpha$.

E2.32–43 also study polynomial families whose values might realize
factorials. A fixed polynomial with no real simple root faces a
terminal-prime obstruction. The explicit cutoff for one particular
cubic image assumes Dedekind GRH. The height comparison under ordinary
abc concerns the wider power-free inequality. Neither conditional
comparison is needed for E2.44.

### Keep track of the modulus and the field

[R3.90–102](../../branches/R-web-mixed-prefix.md) ask how short a root
can be after some factorial factors are omitted. In R3.99 take
$F/4=UQ$ with $U\ge9(Q+1)^3$ and at least two distinct prime factors
in $U$. The proposed test looks for one **last digit** of the rational
continued fractions of proper coprime splits of $U$. To exclude the
index one must show that every split misses the prescribed digit.
A bound at almost all starting indices cannot do that job. These
finite fractions differ from the irrational period in A6.

Two root-field papers illustrate a second distinction. If an element
is a square then its principal ideal is square, and that forces its
rational norm to be square. The equation supplies only the norm.

- [V5.81–97](../../branches/V-web-odd-kummer.md) study a root of
  $\prod_{j=1}^n(X-j)-1$ in odd degree. For odd $n\ge401$ with
  $(\alpha)=J^2$, V5.89 would detect the actual class of $J$ in
  the ordinary class group modulo the primes above two and force
  2-rank at least two. V5.95 retains a weaker alternative when
  parity is unknown. The root-field statements do not require
  alternating containment in the Galois group.
- [V5.98–110](../../branches/V-web-even-reflection.md) pair factors
  at even $n\ge6$. The reflected element would always be nonsquare.
  Its norm could still be square. For $n\equiv6\bmod8$, $n\ge14$,
  the units already force positive localized 2-rank. This defeats
  the paper's initial attempt to use rank zero in that range.
  Results in a smaller order also retain a possible loss on passage
  to the maximal order.

## What several solutions would require

**A shared divisor at gap three.** [C5.110–130](../../branches/C-web-cubic-collision.md)
separate the case when the roots at $n$ and $n+3$ have a common
prime $P$. Then $P>n+3$ and $(n+2)^3-(n+2)-1=hP^2$ for an integer
$h\le n$ unrelated to the unit exponent above. A narrow ideal test
can decide the primitive norm equation. The generators still have
to meet an interval of relative width $1/(2n!)$. A separate
character argument forces a zero near one in a list of seven
Dirichlet functions. This necessary condition has no GRH premise.
The argument leaves the coprime case open, including the type of
the known pair with roots 5 and 71.

**Clusters and small multipliers.** [C5.131–151](../../branches/C-web-higher-intersections.md)
propose at most $(1/(2\log 2)+o(1))\log N$ Brown indices in
$[N,N+H]$ when $H=o(N/\log N)$. The same coefficient is proposed
for the number of $m>1$ with $m^2-1=R N!$, $1\le R\le U$ integral
and $\log U=o(N)$. The matrix recording which side gets each prime power would
retain full row rank after keeping any fixed share above half of the
log weight. Full rank
does not bound the smallest eigenvalue of the relevant Gram matrix.
The reviewed global upper bound remains
$0.532706(\log X)^3+O((1+\log X)^2)$ ([C10.3](../../ai/C10.3.md)).
Even a sharper count could allow one isolated fourth index.

## Next tests

This order reflects research judgment. The first two questions address
individual solutions. The last two concern stronger
structural bounds. Independent review of each candidate is the
first step before relying on it.

1. **Look for a rejecting prime for the actual unit.** Keep the
   [B6.32 distinguished relation](../../branches/B-placement-comparison.md)
   as the reviewed reference. Audit the Euler factor and removed
   character in A6.158. Compare the use of $p>H_n$ with the
   reviewed restriction $h\mid6$ at $p\ge5$. The challenge is
   uniform nonvanishing for at least one eligible prime, even on
   an explicit infinite subfamily.
2. **Keep adjacency through the last step.** Check whether the order
   of the returns in A6.146 restricts the realized final denominator
   in A6.138. Compare with the actual signs in A6.166. A result
   that uses only the logarithmic size of the two factors should
   first confront the relaxed constructions E2.45 and B8.72.
3. **Remove the auxiliary Wilson rows.** For signs forced by Wilson,
   determine whether the remaining quotient generators in B3.97
   can survive at every large start on a wider block. Separately
   identify what would force a rejecting prime with $p-j-1=n$.
4. **Measure the size of the sign sums.** Test the precise real-weight
   inequality in C5.151. Bounds for integer multiplicities can lose
   the gain under rounding. Compare any proposed improvement with
   C10.3 before changing the global summary.

[Further questions K129–134](../../parking-lot.md) ·
[Previous PRO assessment](2026-12-12-pro-integration.md) ·
[How to reproduce the numerical check](2026-12-14-web-sources.md#certificate-replay)
