# Six branches on the Brocard–Ramanujan problem

15 December 2026 · [Project](../../README.md) · [Index](../../INDEX.md) ·
[Earlier investigations](2026-12-14-web-integration.md)

**No fourth solution has been ruled out.** The problem asks whether
$n!+1=m^2$ has a positive integer solution beyond $n=4,5,7$. Call such
an $n$ a Brown index. For $n\ge4$ put $a=(m-1)/2$ and $b=a+1$. Then
$ab=n!/4$ and each full prime power belongs to just one neighbor.

Five findings change which arguments are worth pursuing.

1. The binary matrix in [the Selmer paper, §19](web-frey-two-selmer-growth.md)
   must have growing rank. The proof works even for coprime splits that
   have approximately equal logarithms and need not be consecutive.
   The next question is whether such large ranks can be incompatible
   with another requirement on a Brown index.
2. The localized class groups in [the division-field paper, §36](web-odd-division-field-maximality.md)
   always have the proposed quotients, including at nonsolutions.
   Even a simultaneous test with several primes cannot exclude an index
   by the absence of these quotients.
3. For many choices of a set of primes, a neighbor containing few
   selected primes can be reconstructed by modular lifting. For the
   nine residue cells below, **any fixed support exponent below one**
   also cuts the count of such Brown indices through $X$ to $O(\log X)$.
   This still allows isolated solutions.
4. A continued fraction gives an exact test at a single index. Even
   sharp leading support, very close balance and a growing list of
   gap congruences together still admit many false assignments.
   With balance and gap congruences alone the leading cost of a fixed
   list of modular guesses is explicit for the test in B8.134.
5. A signed spline lowers the unrestricted cubic coefficient to
   $0.532687$. A finite matrix test indicates at most $0.000013$
   further improvement within this particular method.

## Histories and review decisions

The local merge `c6084ec` has `b8e880e` as first parent and the six tips
below as its other parents. Their 27 source commits remain in the history.
The links give short statements, proof ideas, references to full arguments
and exact declaration names for the translated steps.

| Original branch and tip | Registered work | Review decision |
| --- | --- | --- |
| `feat/lean-structural-lemmas` · `41652a3` | [R3.103–105, U1.19–21, W1.6–8](../../branches/W-structural-drafts.md) | Retain the nine standalone drafts. Close a missing parenthesis in the seven-term proof, make the direction of the chain test precise and identify the positive parameters. |
| `research/web-frey-archimedean-degree` · `4ae04ef` | [E3.52–65, AD1–14](../../branches/E-archimedean-degree.md) | Restrict the area estimate AD3 to its model hypotheses. The final two estimates use an additional symmetric-square zero hypothesis. |
| `research/web-frey-two-selmer-growth` · `25af29b` | [E3.66–75, FS1–10](../../branches/E-selmer-growth.md) | Include the missing interval endpoint in FS6. Keep the two-isogeny here distinct from the one in AD8. The rank question in (19.1) is addressed below. |
| `research/web-full-unit-triple-descent` · `803c094` | [A4.37–51, TD1–15](../../branches/A-full-unit-descent.md) | Require positive integers in TD3 and include modulus one in TD13. The cubic recurrence alone does not impose all the required divisibilities. TD15 uses ordinary abc. |
| `research/web-joint-valuation-residue-support` · `4d8f1d6` | [B8.76–97, JVR.1–22](../../branches/B-valuation-support.md) | Separate the empty selector, specify the bounded and growing cutoff cases, and require uniform error control for moving sets. Give the upper frequency bound used in the joint law. |
| `research/web-odd-division-field-maximality` · `9f28c36` | [E7.27–55, ODF1–29](../../branches/E-division-fields.md) | Distinguish absolute inertia from its restriction to a line field. ODF20 is an open question. The proposed test in §36 requires the qualification below. |

The five papers and nine structural arguments account for 99 entries.
The extensions below add 224. Of the 323 additions, 315 are reviewed
written deductions, seven are finite computations and one is an open
question. The 462 claims already marked formalized keep their status.

## What the rank measures

For a coprime split of $N=n!/4$, let $P$ contain all odd primes of
$a$. Let $Q$ contain the odd primes of $b$ that are $1\bmod4$ or
have odd factorial valuation. An entry in row $p$, column $q$ is
zero if $q$ is a square modulo $p$ and one otherwise. Let $r$ be
the rank over $\mathbb F_2$. With $W=\log N$, call the split
balanced if $\log a/W$ and $\log b/W$ tend to $1/2$.

- **All balanced splits.** For every fixed $\epsilon>0$, eventually
  $r\ge n^{1/4-\epsilon}$, even after deleting $o(W)$ total log weight
  of prime powers. Products of distinct primes turn a single binary row
  class into many equal quadratic signs. A quadratic large sieve bounds
  its size. Both sides must supply enough primes for this argument.
  [E3.76–79, with the sieve statement and source](../../branches/E-cross-residue-rank.md)
- **All sufficiently large Brown indices.** The rate for the rank of the
  full pairing improves to $n^{2-\sqrt3-\epsilon}$ by retaining both an
  invertible minor on regular columns and an even block of exceptional
  columns. Under the descent identification in FS1 and FS7 a nondegenerate
  subspace gives an orthogonal elementary summand of that dimension or
  larger in the two-primary Tate–Shafarevich group of
  $C_m:y^2=x^3-2mx^2+x$. This uses no finiteness hypothesis on the
  whole group. [E3.80–82](../../branches/E-regular-columns.md)
- **Small rank is restrictive.** For any fixed $0<\tau<1/2$, there are
  $O_\tau(\log X)$ Brown indices through $X$ with $r\le n^\tau$.
  Low rank forces almost all eligible weight in a high band onto one
  side, with each prime weighted by $\log p/(p\log n)$. This is a count of exceptions. The argument does not imply
  that an infinite sequence of Brown indices would escape the set.
  [E3.83–86](../../branches/E-rank-spacing.md)
- **With Dirichlet GRH, B3.15.** Every sufficiently large Brown index
  has $r>(11/20)\sqrt n/\log n$. For any fixed $0\le c<A/(8\log2)$
  with $A>19/20$ as defined in E3.88, at most $O_c(\log X)$ indices
  have $r\le c\sqrt n$. The proof uses smoothed prime sums and permits
  zeros at conductor primes. This is a separate hypothesis from the
  symmetric-square condition in AD13–14.
  [E3.88–92, with sources and constants](../../branches/E-character-rank.md)

The [minimality test E3.87](../../branches/E-minimal-models.md)
also shortens the local argument for the signed curve and its degree-two
quotient. A Bézout identity for $c_4^3$ and $\Delta$ has a common weight
of twelve under changes of variables. It proves minimality over a discrete
valuation ring. Computing the conductor still needs reduction theory.

## Looking at both signs of the root

For the two signs $D=1,-1$ use the curves
$C_D:y^2=x(x^2-2Dm x+D^2)$. Thus $C_1$ is the curve denoted
$C_m$ above. An alternating pairing on a binary vector space
splits the calculation into two parts. Its rank $\rho_D$ counts
the dimensions that pair nontrivially in paired directions.
Its radical is the space of vectors pairing trivially with
everything, of dimension $w_D$. Here we use the full dual
isogeny Selmer spaces defined in
[E3.102](../../branches/E-signed-radical.md).

For every sufficiently large hypothetical Brown index put

$$
L=\log n,\quad l=\log L,\quad G=l^2/L^3.
$$

Of the primes $3\bmod4$ through $n$, let $U$ count those of odd
valuation in $n!$ and $Z$ those of even valuation. They have sizes
$(\log 2+o(1))n/(2L)$ and $(1-\log 2+o(1))n/(2L)$.

| Quantity | Lower bound without a hypothesis on zeros |
| --- | --- |
| $\rho_D$ for **each** sign | $\gg n^{2-\sqrt3}l^e/L^{1+e}$, $e=1+1/\sqrt3$ |
| $\rho_++\rho_-$ | At least $U+c n^{1/3}G$ for an absolute $c>0$ |
| $w_++w_-$ | At least $Z+2$ |
| $\rho_D,w_D$ for the **same** sign, which may vary | $\rho_D\gg\sqrt n\thinspace G$ and $w_D\ge Z/2+1$ |

Each rank supplies an orthogonal elementary summand in the
two-primary Tate–Shafarevich group of that curve. Every nonzero
class in the summand is locally soluble and has no rational
representative on its covering. The radical measures what the
pairing leaves unresolved. The image of the four-Selmer group
in the two-Selmer group of $C_D$ has dimension $w_D-1$ and

$$
\sum_{D=\pm1}
 \left(\operatorname{rank} C_D(\mathbb Q)+
       \dim_{\mathbb F_2} 2\operatorname{Sha}(C_D)[4]\right)
 \ge Z-2.
$$

This leaves open how much comes from rational points. No upper
bound in these arguments conflicts with the displayed inequalities.
See the [signed forms and their radicals](../../branches/E-signed-radical.md),
[the two orientations](../../branches/E-pair-of-signs.md) and
[the final estimates](../../branches/E-sign-endpoint.md).
Under the separate assumption of Dirichlet GRH, E3.107 permits
$\rho_D>c\sqrt n$ in the last row for every fixed
$0<c<A/(4\log2)$.

The quantitative step is a [quadratic large sieve](../../branches/E-quadratic-sieve.md).
Cancel the gcd of each pair of indices **before** summing the
character. The extra terms together give a
[sum of squares](../../branches/E-coprime-sieve.md). Removing small
squarefree parts from a Gaussian sum cancels two integrals exactly.
An induction on the shorter length then absorbs the divisor costs
[above a moving threshold](../../branches/E-sieve-threshold.md).
For disjoint sets of odd primes of sizes $\gg n^x/L,\gg n^y/L$
through $n^x,n^y$, respectively, this yields
[rank](../../branches/E-rank-endpoint.md) $\gg n^{xy/(x+y)}G$
when $x,y$ stay in a fixed compact subinterval of $(0,1]$.
The [factorial estimates](../../branches/E-factorial-endpoint.md)
give $r\gg n^{1/4}G$ with balance error $O(n)$ in the logarithms,
allowing deletions of total weight $O(n)$. For weaker balance
the earlier fixed $\epsilon$ result continues to apply.

A [general twist](../../branches/E-twist-pairing.md) changes a
binary diagonal. For a [single auxiliary prime](../../branches/E-prime-twist.md)
the achievable maximum on the specified family is exact. On
the ensuing auxiliary curve one can force dimension at least
$k+c n^{1/3}G$ for some $c>0$, where $k\sim(\log 2)n/L$ counts
all odd primes of odd valuation. One may take $\ell>n$ with
$\log\ell\le(5.18\log2+o(1))n$. Under Dirichlet GRH the bound
on $\log\ell$ becomes $(2(\log2)^2+o(1))n/L$. Neither auxiliary
estimate is a bound for a prescribed twist.

## How far the signed kernel can take the cubic count

The [459-knot spline](../../branches/C-autocorrelation-bounds.md)
in C10.59 gives an unconditional estimate for all Brown indices

$$
\operatorname{card}\lbrace n\le X:n!+1\text{ is a square}\rbrace
 \le 0.532687(\log X)^3+O((1+\log X)^2).
$$

This improves the coefficient $0.532706$ in C10.3. The signed
autocorrelation is a sum of translates of one cubic spline.
Grouping equal shifts before taking absolute values gives a
rational upper bound for the weighted moment in the denominator
of $\rho_f$. The lower bound $\rho_f>0.81073054$ follows by
integer arithmetic. It also applies in the table below.

[The grid argument](../../branches/C-autocorrelation-grid.md)
estimates the best ratio $\rho_\ast$ available in C10.2.
A positive semidefinite matrix with constant diagonals gives
a bound for every profile, by extending it to a sequence of
inner products and averaging over shifted grid cells. Conversely
a separating matrix gives a vector, via real polynomial factorization.
Its step profile gives a lower bound with loss at most $1/(3q^2)$
at grid spacing $1/q$. This gives matching limits with a stated error.

At $q=128$, **assuming the three finite tests of C10.57**, we get
$0.81073054<\rho_\ast\le0.81075$. The infimum of leading coefficients
from C10.2 is then strictly between $0.532674$ and $0.532687$.
This limits that particular argument. It says nothing about a lower
bound on the number of Brown indices. The signed spline estimate
above uses none of these matrix tests.

## How often can one of the dimensions be small?

Let $d_D$
be the dimension constructed in [E3.96](../../branches/E-pair-of-signs.md).
The pairing on that elementary summand is perfect. Its dimension
is at least the number of column primes congruent to three modulo
four with odd valuation, less two. Use $L=\log n$,
$G=(\log L)^2/L^3$ and $\rho_f>0.81073054$ from
[the signed kernel in C10.59](../../branches/C-autocorrelation-bounds.md).

The table bounds the count of Brown indices through $X$ where
$\min(d_+,d_-)$ is at most the stated threshold. Each coefficient
bounds the limit superior after dividing the count by the scale.
The threshold is fixed before taking the limit.

| Threshold | Scale | Upper coefficient |
| --- | --- | --- |
| $C\sqrt n\thinspace G/L^\kappa$, $C,\kappa>0$ | $(\log X)^3/(\log\log X)^2$ | $1/(3\rho_f(2\kappa+1/4)^2)$ |
| $n/L^{1+\delta+o(1)}$, $0<\delta\le1$ | $(\log X)^3/(\log\log X)^2$ | $16/(3\rho_f\delta^2)$ |
| Any prescribed $o(n/L)$ | $(\log X)^3$ | $0$ |
| $n/(2048L)$ | $(\log X)^3$ | strictly below $1/(6\rho_f)<0.206$ |

At every sufficiently large Brown index outside the corresponding
set, both signs have elementary summands above the threshold.
The larger radical also gives a four-to-two Selmer image of
dimension at least $Z/2$ on one of them. These are absolute upper
counts. Even the smallest of the exceptional sets could contain
every Brown index. See [E3.153–156](../../branches/E-count-by-rank.md).

For the first row a [small rank at two cutoffs](../../branches/E-rank-tail.md)
forces a shortfall of prime weight on one side. A
[common test on disjoint prime bands](../../branches/B-moving-band-kernel.md)
picks up both this shortfall and the missing exceptional primes.
One can also bound the number of indices where **some** deletion
of primes of total block weight at most $\lambda n\log L$,
$0\le\lambda<\kappa$, reduces either regular cross rank $j_D$
to the first threshold. The count is at most a fixed multiple of
the first scale. An interval in the original assignment must already
have been biased, whatever the deletion.

For the last row the [exact layers of the factorial](../../branches/B-terminal-projection.md)
avoid a rounding error. Coefficients at exponent $k$ are capped by
$r/k$, so a misplaced prime with many layers still has bounded
cost. B8.154 optimizes the resulting linear test when only a
fractional prime-count constraint is imposed. The numerical example
uses a specified cap and keeps the dyadic coordinate.

## What survives the next pairings?

Let $L_j$ be the image of $2^j$-Selmer in two-Selmer on the
curve $C_D$. The first pairing measures the drop from $L_1$ to
$L_2$. For the next drop, use the neighboring curve $E_D$.
Its [ordinary pairing](../../branches/E-second-pairing.md)
can be evaluated on the first kernel with three conic tangents.
Each pair in a nondegenerate block contributes
[two direct factors of order four](../../branches/E-order-four.md)
in the two-primary Tate–Shafarevich group of $C_D$. This
argument needs no finiteness conjecture.

In the related family $b=B^2$, $a=B^2-1$ the curves are

$$
C_D(B):y^2=x(x^2-2D(2B^2-1)x+1),\quad D=\pm1 .
$$

Here a [simpler local formula](../../branches/E-square-pairing.md)
on the positive sign gives a
[common subspace](../../branches/E-common-second.md) for the two
signs. One [rectangular matrix](../../branches/E-both-orders.md)
then controls summands of both orders. For fixed
$\alpha,\gamma\ge0$ with $0<\alpha+\gamma<1/2$, at least
$X^{1-3(\alpha+\gamma)/2-o(1)}$ integers $B\in[X/2,X]$
have a perfect orthogonal summand

$$
(\mathbb Z/2\mathbb Z)^{s_1}\oplus(\mathbb Z/4\mathbb Z)^{s_2},
 \qquad
 (s_1,s_2)\ \ge\ (\alpha,\gamma)\frac{\log X}{\log\log X}
$$

coordinatewise at **both signs**. The proof counts
[prime minors](../../branches/E-many-minors.md) and
[distinct parameters](../../branches/E-many-order-four.md).
Even among [powers of three](../../branches/E-power-neighbors.md)
the second rank can grow without bound while the first positive
pairing [vanishes](../../branches/E-power-radical.md).

### A case with exact groups

At $B=4096$ both curves have rank zero over the rationals.
Write $X_D$ for the entire two-primary Tate–Shafarevich group.
Here are the multiplicities of its cyclic factors by order.
There are no other factors or divisible parts.

| Curve | 2 | 4 | 8 | 16 | Size of $X_D$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Negative](../../branches/E-4096.md) | 2 | 2 | 0 | 0 | 64 |
| [Positive](../../branches/E-4096-fourth.md) | 2 | 2 | 0 | 2 | 16,384 |

The positive sign requires two more steps. The
[next isogeny](../../branches/E-third-isogeny.md) identifies a
group with $4X_+$. In the [third pairing](../../branches/E-4096-third.md)
the two negative local signs, at three and seven, cancel.
Thus the remaining classes lift from sixteen. The
[fourth pairing](../../branches/E-4096-fourth.md) at a curve
with group $8X_+$ gives a third negative sign at thirteen.
This forces rank zero, and adjointness gives an order-sixteen
pair on $C_+$. The two-torsion count then exhausts the group.
The separate [central-value test](../../branches/E-4096-central.md)
gives another route to rank zero, conditional on a finite
inequality. Neither group calculation uses that test.

These family results do not exclude Brown indices. For an actual
Brown pair with a square upper neighbor one also needs
$4B^2(B^2-1)=n!$. At $B=4096$ the left side is divisible by
$241$ and misses $11$.

## Why the class group test fails

At every $n\ge8$, put $C=n!+1$ and consider
$B_n:y^2=x^3+Cx^2+CNx$. The image on $B_n[M]$ is the full general
linear group for every odd $M>1$. At five a rational stable line would
give $h^5(h-4)=256N(h+1)$ for a rational parameter $h$. Integrality
and a divisor of five exclude this for every positive integer $N$.
At three and seven use inertia when $C$ is nonsquare and the original
image argument up to twist when it is square.
[E7.56–58](../../branches/E-factorial-odd-image.md)

The specified extension in ODF21 still detects squareness by its own
ramification. But over the stated base fields, multiplying its character
by the sign of $\sqrt C$ removes the inertia at the extra primes. The
twisted character remains onto and is trivial at the prescribed places.
Consequently even the degree-twelve field at five always has the requisite
even localized class number. A test of the original character on principal
ideals prime to the squarefree part of $C$ amounts to a quadratic sign
on their absolute norms. [E7.59–62](../../branches/E-class-character-twist.md)

## Reconstructing and counting sparse splits

For fixed $d,h$ a cell specifies a reduced residue of $p$ modulo $d$
and a residue of $v_p(n!/4)$ modulo $h$. Let $\rho$ be the fraction
of the $h\varphi(d)$ cells selected. This measures the share of the
factorial's logarithm carried by the selected prime powers. The share
by prime count can differ. Selecting $p\equiv3,5,7\bmod8$ with
$4\nmid v_p(n!/4)$ takes nine cells, so $\rho=9/16$.

Suppose one neighbor has at most $n^{s+o(1)}$ selected primes, with
a fixed vanishing error envelope. The chosen neighbor may vary.

- For **any** nonempty fixed selection of cells and any fixed
  $0\le s<1$, an integer $k\ge1$ with
  $(k+1)\rho(1-s)>1/2$ suffices for eventual reconstruction. Lift
  modulo a power of the selected high blocks, retaining factors lost
  to a moving denominator. The determinant test proves uniqueness and
  convergents recover the ratio. This does not estimate the practical
  cost of constructing those blocks.
  [B8.98–100](../../branches/B-support-reconstruction.md)
- For the nine cells and $1/9\le s<11/27$, pairs $n<m$ tending to
  infinity satisfy $\liminf m/n\ge27(1-s)/16$. At $s=1/9$ this
  improves the earlier $7/5$ to $3/2$. For $11/27\le s<5/9$ one
  still gets a power lower bound on $m-n$.
  [B8.101–104](../../branches/B-support-spacing.md)
- A different argument treats every fixed $0\le s<1$. A band in
  which the chosen cells form a strict majority gives a common
  positive projection for the rows of signs. Their pairwise correlations
  bound the number in a short multiplicative interval. The result is
  $O(\log X)$, with dependence on the selector and exponent. Any
  prescribed bound $o(n/\log n)$ instead gives $o((\log X)^3)$.
  [B8.105–108](../../branches/B-band-bias.md)

## One continued fraction test for a single index

For any positive factors $N=UV$ with $V>1$, take the **last**
convergent $a/z$ of $\sqrt N/V$ with $z^2<V$. Then $4N+1$ is
square exactly when $a>0$ and $|Va^2-Uz^2|=az$. Even an
approximation within a strict $(\sqrt2-1)/V$ works. For $U<V$,
there is a test on the denominators alone. Somewhere in the
continued fraction three consecutive denominators $d,z,w$ must
satisfy $z(w+d)=2V$. One hit suffices and its position is unique.

For example $7!/4=20\cdot63$. The three columns are
$1/2,4/7,9/16$. We have $7(16+2)=126$ and the two factors are
$4\cdot9=36$ and $7\cdot5=35$. These tests allow shared prime
factors of $U,V$ and terminating expansions.
[B8.109–112, 120](../../branches/B-middle-convergent.md)
give the boundary cases and finite comparison.
[The period criterion B8.113](../../branches/B-central-period.md)
treats $U>V$ when $N$ is nonsquare. The period it detects can be
a multiple of the least period.

## How many mistakes can reconstruction correct?

One pair of integers supplies both local roots of $t(t-1)=N$
at each prime of $N$, including two. After $k$ steps choose any
modulus $M$ dividing $N^{k+1}$, with $M>1$. Guess which neighbor
each prime divides and combine the chosen roots into a residue
$C\bmod M$. Let $T$ be the product of the prime powers of $M$ at
the incorrect guesses. For $R=\lfloor\sqrt N\rfloor+1$ the
strict bound $2RT^2<M$ recovers a signed neighbor uniquely from
a convergent of $C/M$. Check the proposed integer directly.
[Binary powering and finite tests](../../branches/B-binary-lift.md) ·
[Exact error and correction, B8.128–131](../../branches/B-signed-neighbor.md)

For $N=29\cdot30$ and $k=2$ guess that all four primes divide
$30$. No cube of a divisor passes this sufficient test against
one arbitrary mistake. Choosing $8,27,25,29$ gives $M=156600$
and $C=129630$. The fraction $24/29$ recovers
$129630-156600(24/29)=30$.

How much precision to keep at each prime also has an asymptotic
answer. Let $K$ bound the number of mistakes among selected
primes and allow *every* placement of those errors. For fixed
$k\ge1$ and $b=1-1/(2\rho(k+1))>0$, the critical value of
$K\log n/n^b$ for the sufficient test using whole blocks is

$$
C_k=\frac{\rho}{4b}\exp\negthinspace\left(\frac{\kappa+1/(2(k+1))}{\rho}\right),
$$

with the selector constant $\kappa$ of JVR (6.1). Using partial
prime powers **doubles** this value. Roughly, trim the heaviest
blocks to the weight at position $2K$. Strictly below the
threshold in limsup suffices. Strictly above it in liminf defeats
the guarantee. Equality is unresolved. A given placement may be
much easier, and the model only considers this sufficient test.
[B8.114–119](../../branches/B-optimal-cutoff.md) ·
[B8.121–125](../../branches/B-partial-powers.md)

## How many guesses give a guarantee?

Let a list of guesses be fixed before seeing the prime assignments.
Charge it for covering every assignment in a given family by
$2RT^2<M$ in **either** orientation. Both orientations use the same
guessed residue. This gives a sufficient reconstruction procedure
if the family includes all possible consecutive splits. The lower
bounds below concern this guarantee. The family also contains
nonconsecutive splits, and an algorithm can use other information.

Put $L=\log n$, $M_1=\log L$ and $j=k+1$. A prime block has weight
$v_p(N)\log p/n$. A guess earns the weight times the fraction
of available precision used, positive when correct and negative
otherwise. Let $Z$ be the absolute sum of these signed scores.
The test is exactly $Z>u_j=\log(2R)/(jn)$.
[B8.134–135](../../branches/B-reconstruction-cover.md)

For example, restrict to coprime splits $DE=N$ with

$$
0<\log(E/D)/n<h,\quad E-D\equiv1\bmod B,\qquad
 h=\exp(-L^{5/2}/(1000M_1^{3/2})).
$$

Take $B$ the least common multiple of the integers through $LM_1/2$
and $2^{\lfloor L^2/(32M_1\log2)\rfloor}$. These conditions retain
any consecutive split ordered by size for large $n$. For this
example and also with **no filters** the following hold.

- If $j=o(L)$, the smallest list size $Q$ has

  $$\log Q\sim \frac{\pi j}{2}e^{-1/(2j)} \frac{n^{1/(2j)}}{\log n}.$$

- With a budget of $\lfloor n^a\rfloor$ guesses for fixed $a>0$,
  the least sufficient $j$ is

  $$\frac{L-1}{2(M_1+\log M_1+\log(4a/\pi)+o(1))}.$$

The key change occurs for **short lists**. With one guess, reversing
just the assignment at two in a constant guess uses the balance
condition to nearly double the guaranteed score. The least $j$
drops from $\sim L/(2\log2)$ to $\sim L/(4\log2)$.
Two guesses give no further leading improvement on the filtered
family. Three already do. For arbitrary fixed list size, a finite
optimization approximates the limiting filtered score with
a proved truncation error as $j\to\infty$.
[B8.136–139](../../branches/B-reconstruction-cover.md) ·
[B8.140–144](../../branches/B-small-lists.md)

The counting argument changes the sign probabilities to make
a large score typical. At threshold $u\to\infty$ with
$y=(\pi/4)e^u=o(n)$ the logarithm of the full-precision tail
probability is asymptotic to $-y/\log y$. The same leading cost
persists after the filters, although they can increase the share
covered by one guess. Reversing carefully selected small primes
attains the sharp filtered probability unconditionally for
$y\le n^{\alpha/2}$ or $B=1$, with $\alpha$ as in I4.31, and
throughout the wider range under Dirichlet GRH. Elsewhere in
the unconditional range B8.137 gives an upper bound with a
polynomial loss, enough for the leading list cost.
These are probabilities for random assignments at a **fixed**
index. They do not estimate the chance of another solution.
[I4.27–28](../../branches/I4-tilted-splits.md) ·
[I4.31](../../branches/I4-phase-bounds.md) ·
[I4.32, 34](../../branches/I4-tilted-congruences.md) ·
[I4.33](../../branches/I4-fine-prefix.md)

## How close can a false assignment get?

Fix any selector of fraction $\rho>1/2$ and use the **same**
$B$ and $h$ as above. For every sufficiently large $n$ and
every unit $w\bmod B$, many coprime splits $DE=N$ attain the
sharp leading support count of B8.86 and simultaneously satisfy

$$
B\mid D,\qquad E-D\equiv w\bmod B,\qquad h<\log(E/D)<2h.
$$

For $w=1$ this passes every gap test through $LM_1/2$ and
the deep power of two on the same assignments. The relative
error is smaller than every fixed inverse power of $n$, yet
**the absolute gap tends to infinity**. For the nine cells
the log count is at least $(1-o(1))nM_1/L^2$.
The proofs also cover fixed positive exchange parameters in B8.86.

The first construction uses products of primes and
[Ford's Corollary 2A](https://www.ford126.web.illinois.edu/wwwpapers/zetabd.pdf#page=4)
to reach very small intervals. It requires short products equal to
one in the unit group. The long power of two above violates its
bound on the Davenport constant. The stronger construction reserves
a second band of primes to adjust residues. This leaves a quotient
of bounded exponent in which the initial ratio can be tuned cheaply.
[I4.24–26](../../branches/I4-product-sums.md) ·
[B8.132–133](../../branches/B-sharp-balance.md) ·
[I4.36–39](../../branches/I4-two-bands.md) ·
[B8.146–147](../../branches/B-quotient-tuning.md)

**Under Dirichlet GRH, B3.15**, the nine-cell example reaches all
gap tests through $\sqrt n/32$ and a relative error of order
$\exp(-\sqrt n/32)$ together. A translated triangular weight in
[Montgomery and Vaughan, Theorem 12.13](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/16.0_pp_397_418_Explicit_formulae.pdf#page=14)
bounds the character sums for primes in the top half of the
factorial. B8.145 uses an unselected class there. This extra
hypothesis on the selector excludes some of the unconditional
cases above.
[I4.29–30](../../branches/I4-terminal-characters.md) ·
[I4.35](../../branches/I4-prime-subsets.md) ·
[B8.145](../../branches/B-terminal-balance.md)

## Multiplicity at a unit target

Write $N>1$ as a product of pairwise coprime blocks greater than
one. Choose primitive nonzero coordinates $u,v$ prime to $N$ for
a target, and let $H=\max(|u|,|v|)$ be their height. A split
$ab=N$ into whole blocks is accepted if $a\mid vb-u$ and $b\mid ua+v$.
The following bounds hold for $H\ge2$.

| Number of distinct assignments required | Necessary size bound | Source |
| --- | --- | --- |
| One | $N\le(H^2-H+1)(H^3-2H^2+3H-1)$, sharp | [A4.44](../../branches/A-full-unit-descent.md) |
| Two | $N^3<H^{13}$, then $N^7<H^{30}$ | [A4.54–56](../../branches/A-double-height.md), [A4.57–59](../../branches/A-third-exchange.md) |
| Two, asymptotically | $N^{34}\ll H^{145}$, then $N^{163}\ll H^{695}$ | [A4.60–63](../../branches/A-further-height.md), [A4.64–66](../../branches/A-fifth-exchange.md) |
| Two, with a specified constant | $N<2H^{(21+\sqrt{21})/6}$ | [A4.67](../../branches/A-exchange-integrality.md), [A4.68](../../branches/A-exchange-growth.md), [A4.69–70](../../branches/A-endpoint-height.md) |
| Two, constant one | $N<H^{(21+\sqrt{21})/6}$ | [A4.71–72, 75](../../branches/A-unit-constant.md), [A4.73](../../branches/A-height-reduction.md), [A4.74](../../branches/A-height-logarithms.md) |
| Two, assuming ordinary abc | $N\ll_\epsilon H^{839/197+\epsilon}$ for every $\epsilon>0$ | [A4.76–79](../../branches/A-height-abc.md) |
| Three | $N<H^4$ | [A4.52–53](../../branches/A-unit-height.md) |

At or above $H^4$, two quotients of the same sign would determine
the same product in a short residue interval. A cubic identity excludes
that coincidence. For opposite signs, iterating the divisibilities
requires keeping common factors. The next quotients bound those factors.
Two fourth-power congruences control the case of opposite signs at the
next step. A further reduction bounds the common factor by two
different products and uses the smaller estimate. Neither asymptotic
bound specifies a constant.

The unconditional bound with constant one controls **all** further divisions, even at
primes shared by the initial data. A violation would give a pair of
positive integers at each step, or two zeros at once. Separation of
rational logarithms excludes the two zeros. When the coefficients
grow, the mean of the two logarithms would eventually become negative.
When the coefficients have magnitude one, the ratio between the larger
and smaller entries increases while the maximum strictly decreases.
The finite cases matter for the factor of one. For instance $h=j=2$
and $p=d=1$ would make both distinct moduli greater than one divide
the prime $2\cdot2^4-1=31$. The target $1$ has minimum
height one. The two-assignment bound gives no obstruction there.
The empty assignment is always present.

The conditional improvement uses two nearly equal pairs of products.
In the first pair the logarithmic errors fix the sign of the difference.
If the second pair were equal, a rational fourth power would lie too
close to one. These two nonvanishing statements are unconditional.
Applying ordinary integer abc to the two differences gives the smaller
exponent, with no numerical estimate for its constant.

**How small can the exponent be?** For nested assignments the
sharp growth is quadratic. Complementary assignments follow one
explicit recursion. For another family, let $k\ge1$ with
$k\not\equiv2\bmod5$, $C=k(k+1)$, $B=C+1$, $G=B^2C+1$. At
$N=BGC$, a target with exactly two assignments has minimum height
$H=B(k+1)^2+k$ and $N/H^{5/2}\to1$. For instance $k=3$ gives
the target $211/(-113)$ modulo $316524$, with $b=52$ and
$b=8116$. Thus a bound with any smaller exponent fails in
general. These moduli need not be factorials.
[A4.80–83](../../branches/A-boundary-pairs.md) ·
[A4.84–86](../../branches/A-pair-coefficients.md)

## Sharp short windows and arbitrary spans

A prime divides at most two of any **eight consecutive** numbers $i!+1$.
For nine consecutive numbers, the only violation is 23 at indices
14, 18 and 22. Therefore the product of nine divides the square of
their least common multiple, with exactly one starting index requiring
an additional factor of 23. For equal nonzero residues of $i!$ at
three indices of span at most eight, the sharp prime bound is 54,767.
[W1.9–11](../../branches/W-eight-successors.md)

For positive $m$, a prime $p$ and a fixed nonzero residue, the number
of hits of $(i!)^m$ on an integer interval of span $H$ is at most

$$
1+\tfrac{3^{2/3}}2 m^{1/3}H^{2/3}.
$$

At each gap $d$ a polynomial bounds the number of pairs by $md$.
Overlapping translates of the hit set then give the result, including
the rounding for short intervals. The finite inequality also bounds
the power of the least common multiple needed for a product of
$(i!)^m+1$. [W1.12–14](../../branches/W-long-successors.md)

There is also a bound across **all starting positions**. Fix $m$ and
let $H=o(N^{1/5})$. For all but $o(N)$ starts in $[N,2N)$, every unit
residue at every prime power occurs at most twice in that window if
$6\nmid m$, and at most three times if $6\mid m$. The same exponent
suffices for the least common multiple. A single integer depending only
on $m,H$ is divisible by the product of the missing factors over all
starts. To see this, charge each triple to a determinant for its two
gaps. Its different evaluation rows contribute their full prime powers.
When both gaps are one and $6\mid m$, the determinant vanishes and
there are triples beyond every starting bound. The examples use
arbitrary unit residues. [W1.15–19](../../branches/W-global-windows.md)

## Reflected endpoints

For an odd prime $p$, consider $x\le(p-1)/2$ for which $p^2$ divides
both $x!+1$ and $(p-1-x)!+1$. Two such $x$ are **at least 18 apart**,
including when one is the midpoint. This is a lower bound. No example
at 18 is asserted. For an even gap $2m$ pair the outer factors of the
intervening block. The two reflected blocks give a common root of the
compressed polynomial modulo $p^2$ whose derivative vanishes modulo $p$.
Each such start contributes two powers of $p$ to one discriminant.
For the first eight even gaps all repeated factors are too small.
[U1.22–26](../../branches/U-reflected-gap.md) also give a bound for
growing gaps and explain why the harmonic and central conditions alone
can admit a gap of four at $p=11$.

## Evidence and how to inspect it

**AI work, with no human verification recorded.** The source papers
identify their authors and earlier checks. The integration, its further
proofs, code and independent AI reviews used `gpt-6.3-astra`, the
model ID supplied by the owner. Fresh referees considered the arguments
with their stated inputs. The registry records a review per deduction.
For external theorems use the exact references in the linked manuscripts
and extensions. The checks included the quadratic large sieve, smoothed
explicit formula, local reduction and reciprocity inputs, the fixed and
moving prime estimates, and the revised modular degree estimate. This
was not a reproof of the external literature or a check of every
numerical constant in it.

The **251 Lean files** under [drafts](../../lean/drafts) in this change
include the original nine and 242 follow-ups. The guides and registry
sources link 326 declaration references for 207 claims. Some links cover
one finite step only. For example, the five-isogeny draft starts with
cleared duplication identities, the rank drafts take analytic bounds
as arguments, and the final unconditional height draft uses the unit
descent but assumes the initial estimates and the growing-coefficient
obstruction. The conditional draft assumes the extraction of the
limiting exponents and uses the project's ordinary abc hypothesis.
The short-window proof uses finite kernel reductions whose cost and
success are unknown. The initial valuation
case split also uses many arithmetic tactics. The
[continued fraction drafts](../../lean/drafts/MiddleBrown.lean)
state equivalences directly for the project's `Brocard.IsSolution`.
The fine interval estimates and counting limits remain written
arguments. The [sign cube comparison](../../lean/drafts/CoverCube.lean)
and [character count](../../lean/drafts/SubsetCharacters.lean) translate
finite parts of the list and residue arguments. The
[diagonal optimization](../../lean/drafts/MaximumDiagonal.lean)
and the [coordinate version](../../lean/drafts/CoordinateMaximum.lean)
treat binary forms. The [Jacobi identity](../../lean/drafts/CoprimeJacobi.lean),
[Gaussian summation](../../lean/drafts/GaussianFourier.lean),
[Mellin inversion](../../lean/drafts/MellinRemainder.lean) and
[induction](../../lean/drafts/UniformInduction.lean) are separate steps.
The inputs include the Gauss sum and quantitative analytic bounds.
The [order of a lifted pairing](../../lean/drafts/PairingOrder.lean),
[conic arithmetic](../../lean/drafts/FourthResidues.lean) and
[local signs](../../lean/drafts/FourthSigns.lean) give finite parts
of the descent at 4096. The [positive-series draft](../../lean/drafts/CentralPositive.lean)
takes the series identity, normalized coefficient bound and
finite prefix test as inputs. The [cutoff argument](../../lean/drafts/CutoffTransition.lean)
uses closed sublevel sets. The [odd-band estimate](../../lean/drafts/OddSignalBound.lean)
assumes the integral bound and attempts a direct sum through 64.
The [matrix margin](../../lean/drafts/TriangularMargin.lean),
[translated rows](../../lean/drafts/TranslatedRows.lean),
[extension](../../lean/drafts/ExtendToeplitz.lean) and
[coefficient interval](../../lean/drafts/CoefficientInterval.lean)
cover steps in the grid argument. The numerical data, cell identities
and existence of the polynomial factor remain separate inputs.
All 251 are source drafts. **No Lean or Lake command, build or axiom audit was run** at the
owner's request. The audited entry points have no imports from this work.

For the finite result W1.9 run this from the project repository.

```sh
nice -n 19 ionice -c3 python3 -I scripts/side/factorial_successor_windows.py
```

A polynomial elimination and an independent factorial-row scan report
the same 29 tuples including residues. The row scan covers all 5,571
primes through 54,767 and all indices from zero through $p-1$ in each
row. The [tests](../../tests/test_factorial_successor_windows.py) also
introduce wrong coefficients, an excessive degree, a lowered endpoint
and an omitted triple. This is separate from the written proof for
unbounded primes.

For U1.25 run `python3 -I scripts/modular/reflected_gap.py`. The two
determinants agree on all eight cases. The script also checks the
integer polynomial identities and the 84 prime witnesses in the
[certificate](../data/u-reflected-gap.json). The
[tests](../../tests/test_reflected_gap.py) corrupt the polynomial,
degree, factor lists, witness order and modular arithmetic separately.
The proof of U1.26 needs only the identities and the certified factors.

For B8.120 and B8.127 run the following from the repository root.

```sh
nice -n 19 ionice -c3 python3 -I scripts/modular/middle_convergent.py
nice -n 19 ionice -c3 python3 -I scripts/modular/partial_power_check.py
```

- The integer continued fraction and enumeration of consecutive
  products agree on all 1,122,751 inputs $1\le U<V\le1499$.
  They give 6,348 hits including 2,528 with shared primes.
  [Tests](../../tests/test_middle_convergent.py)
- For five primes with exponents up to $(5,4,3,2,2)$ and budgets
  zero through five, the optimizer agrees with exhaustive search in
  all 1,440 cases. For $1\le h\le500$, all divisors $V>1$ of
  $h(h+1)$, both orientations and depths one through four, the
  integral and modular calculations agree on 127,456 lifts.
  There are 34,817 recoveries, including 14,010 with nonunit
  residue. Flooring the numerator height in the sufficient test
  gives eight more recoveries, two of them with nonunit residue.
  [Tests](../../tests/test_partial_power_check.py)

For E3.141 run `nice -n 19 ionice -c3 python3 -I scripts/geometry/frey_central_sum.py`.
The minimum of the 12,800 floored partial sums is 4096 and the last
is 33509. The two methods compare every coefficient and partial
sum, using point counts and direct polynomial extraction. The
[tests](../../tests/test_frey_central_sum.py) include changed signs,
a missing last entry and a common error that violates the lower bound.
E3.142 keeps the inequality as an explicit premise.

To regenerate the [spline heights](../data/c-signed-spline.json)
on standard output, run
`nice -n 19 ionice -c3 python3 -I scripts/analytic/spline_search.py`
in Python 3.14.6. The output matched the JSON byte for byte.
The [search tests](../../tests/test_spline_search.py)
check the gradient inputs independently by differences.

For C10.58 and C10.60 run

```sh
nice -n 19 ionice -c3 python3 -I scripts/analytic/autocorrelation_grid.py
python3 -I scripts/analytic/signed_spline.py
```

C10.58 checks 13,284 lags and all 152,940 residuals required by
the triangular test, both directly and by polynomial multiplication.
The [grid tests](../../tests/test_autocorrelation_grid.py) include
a changed last lag that passes the individual interval test.
C10.60 compares all 459 autocorrelation coefficients, the signed
control and the three moments using direct shifts and a polynomial
square. The [spline tests](../../tests/test_signed_spline.py)
include a short zero-integral example. Both finite calculations
have their own registry entries.

## Next tests

These are research priorities judged by the integrating agent. High,
medium and low refer to the specific next step, not to the probability
of settling the conjecture.

| Priority and next step | Leverage | Feasibility | Partial payoff | Lean feasibility |
| --- | --- | --- | --- | --- |
| 1. Evaluate the second pairing of E3.126 for general Brown splits, starting with classes supported on one neighbor. | High | Low | High | Medium for finite matrices |
| 2. Strengthen the fixed-list tests using the exact middle digit or gap equation. The cost for the filters in B8.138 is settled to leading order. | High | Medium | High | High for integral steps |
| 3. Use a character specific to the extension in ODF21. Any argument using only the abstract quotient in §36 fails by E7.60. | High | Low | Medium | Low |
| 4. Narrow the gap between A4.86 and A4.75 by bounding both quotients in the coefficient criterion A4.84. | Medium | Medium | High | High for divisibilities |
| 5. After build authorization, start with the small algebraic files, then assess kernel cost for the sharp successor proof. | Medium | High | High | High except for finite reductions |

For further context see the [Lean notebook](lean-ideas.md) and the
[proof tree](../brocard-proof-tree.md).
