# N4 supplement — uniform terminal signatures and fixed-depth CRT

This supplement preserves the intervening closing commit
60ea73c885df6b5c82a121b2ed01092b4be13f59 and its existing
[N4.36–N4.41 structural chapter](N4-structural-character-crt.md).
The full scan, two-way CRT argument, reciprocity rank bound, and
first-stage small-conductor result are already recorded there.
We add only the stronger deductions: a uniform character signature
lemma in moving power-of-two progressions, signed and later-stage
kernel separation, and the general fixed-depth prefix bound.

Throughout $H=n!/4$, $n\ge4$, $a_p=v_p(H)$, $O$ is the set of
odd primes with odd $a_p$, $O_1,O_3$ partition $O$ by their residue
modulo 4, and $e=v_2(H)$. The signed factor assignment is $DE=H$,
$D$ odd, $E$ even, with target $D-E=s\in\lbrace-1,1\rbrace$.
All deductions are unconditional, but remain heuristic in the
registry until independent hostile review. No new computation
is needed for the supplement; the existing full scan remains
the finite evidence, not a proof of these asymptotic statements.

## N4.42 A uniform terminal-prime character lemma

This subsection makes the analytic input explicit, because
a fixed-modulus prime number theorem alone does not give the
moving-conductor result.

Fix $0<\epsilon<1/4$. There is an absolute $\delta>0$
(depending on $\epsilon$) such that, for all sufficiently
large $n$, put $Q=\lfloor n^\delta\rfloor$, let
$\mathcal P=(n/2,n]\cap\lbrace\text{primes}\rbrace$, and write
$W=\sum_{p\in\mathcal P}\log p$. For every $m=2^k$,
$k\ge1$, $m\le Q$, put $\mathcal P_m=\lbrace p\in\mathcal P: p\equiv1\pmod m\rbrace$ and $W_m=\sum_{p\in\mathcal P_m}\log p$.
Then uniformly in these $m$,

$$
|\thinspace\varphi(m)W_m-W\thinspace|\le\epsilon W.             \tag{3}
$$

For each odd squarefree $d>1$ with
$\max(4,m)d\le Q$,

$$
\sum_{p\in\mathcal P_m}\left(\frac d p\right)\log p
       \le \epsilon W/\varphi(m),               \tag{4}
$$

and therefore

$$
\sum_{\substack{p\in\mathcal P_m\cr(d/p)=-1}}\log p
\ \ge\ \frac{(1-2\epsilon)W}{2\varphi(m)}.       \tag{5}
$$

For $m=2$ the same conclusion applies to nontrivial signed
odd squarefree $d\ne1$, with $4|d|\le Q$.
In particular the nonresidue rows are nonempty; indeed their
fraction of terminal logarithmic weight is at least
$(1-2\epsilon)/(2(1+\epsilon))$. The estimates do not assume
GRH, exclude a possible Siegel zero, or fix the lifting
depth $k$ independently of $n$.

**Analytic input actually inspected.** Montgomery and Vaughan,
*Multiplicative Number Theory III*, author-hosted draft,
[Theorem 28.19 (Gallagher), printed pp. 229–230](https://personal.science.psu.edu/rcv4/571s25/Vol3.pdf#page=237).
The complete statement, including the continuation of the
exceptional-zero error on the following page, was read and
visually checked. It gives an aggregate prime-character error
bound for all primitive characters of conductor at most $Q$
when $Q^{6c}\le x$ for absolute $c\ge1$.
With fixed $\kappa\ge\kappa_0$, the ordinary bound is of size

$$
x\exp(-\log x/(\kappa\log Q))
       +x(\log x/\log Q)^2/Q.
$$

The possible exceptional real primitive character has
$1-\beta<1/(\kappa\log Q)$, its term is corrected by adding
$x^\beta/\beta$, and the exceptional-case aggregate error
is bounded, up to a constant, by

$$
(1-\beta)\log x\thinspace
  \big[x\exp(-\log x/\log Q)+x\log x/(Q\log Q)\big].
$$

We use this theorem, not an asserted new zero-density estimate.
The original Gallagher 1970 paper's publication record
[DOI 10.1007/BF01403187](https://doi.org/10.1007/BF01403187)
was located but its full text was not read here.

Choose $\kappa$ once and take $\delta<1/(12c)$ sufficiently
small. Use the same $Q$ at $x=n$ and $x=n/2$, so the exceptional
character and zero, if present, are the same in both estimates.
For large $n$, $\log x/\log Q$ is between $1/(2\delta)$
and $2/\delta$. Dividing the ordinary bound by $n$ gives
a bound tending, as $\delta\downarrow0$, to zero, plus
$O(\delta^{-2}/Q)$. In the exceptional case
$(1-\beta)\log x\le2/(\kappa\delta)$ and the same conclusion
holds with exponential term $\exp(-1/(2\delta))$.
Take $\delta$ small first, then $n$ large. The ordinary PNT
gives $W\sim n/2$. By subtracting the two endpoint
estimates and taking their aggregate absolute errors,
we can therefore arrange

$$
\sum_{\substack{\chi\ {\rm primitive,\ nonprincipal}\\
                 \operatorname{cond}\chi\le Q}}
 |E_\chi|\le\epsilon W, \quad
\sum_{p\in\mathcal P}\chi(p)\log p
 = -\mathbf1_{\chi=\chi_\ast}B+E_\chi,              \tag{6}
$$

where $B=(n^\beta-(n/2)^\beta)/\beta\ge0$ if the exceptional
character $\chi_\ast$ exists; omit the term otherwise.
The $\epsilon$ in (6) can be made the one in (3)–(5) by
the preceding choice of constants. We may also assume
$Q<n/2$. Primes in $\mathcal P$ then divide none of the
moduli used below, so replacing an imprimitive character
by its inducing primitive character preserves all its values
in this interval.

By character orthogonality the weight in $\mathcal P_m$ is
$\varphi(m)^{-1}$ times the sum over characters modulo $m$
of their prime-character sums on $\mathcal P$. Each such
character corresponds to a distinct primitive inducing
character of conductor dividing $m$. Its exceptional term
is absent for all sufficiently large $n$: every real character
modulo a power of 2 factors through modulus at most 8
(the units congruent to 1 mod 8 are squares). There are
only finitely many primitive real characters of these
conductors, each nonprincipal one's $L$-function is nonzero
at 1. Thus none can have a real zero in the shrinking
exceptional interval $1-\beta<1/(\kappa\log Q)$ for large
$Q$. The principal character contributes exactly $W$.
This proves (3).

For odd squarefree $d>1$, let $\chi_d$ be the primitive quadratic
character of the fundamental discriminant associated with $d$:
the discriminant is $d$ for $d\equiv1\bmod4$, and $4d$
otherwise. Its odd conductor part is $d$. For $p\in\mathcal P$
it equals $(d/p)$. To restrict the $\chi_d$ sum to
$p\equiv1\bmod m$, average the products $\chi_d\psi$ over
all characters $\psi$ modulo $m$. These products are
characters modulo $\operatorname{lcm}(|\Delta_d|,m) \le\max(4,m)d\le Q$ and none is principal, since the
odd conductor part $d>1$ cannot cancel against a 2-primary
character. The induced primitives are distinct: two different
$\psi$ give different characters on the units of the common
modulus by CRT. Thus the sum of their errors from (6) has
absolute value at most $\epsilon W$. The possible exceptional
term is **negative**, with coefficient $1/\varphi(m)$,
because the progression is 1 mod $m$. This proves (4)
after averaging. When $m=2$ there is no nontrivial twist,
and the same reasoning works for signed $d$ including $-1$.
Since no terminal prime divides $d$, the negative-weight
sum is half the difference between $W_m$ and the character
sum. Apply (3) and (4) to obtain (5).

**Simultaneous signatures.** Let $S$ be any set of odd primes
with $\max(4,m)\prod_{q\in S}q\le Q$. The set can depend
on $n$. For each $p\in\mathcal P_m$ form its signature
$v(p)=(\lambda_p(q)) _ {q\in S}\in\mathbf F_2^{|S|}$.
Every nonzero linear combination of these columns takes
the value 1 on the weight in (5), so the column matrix has
full rank and stays full rank if rows of strictly less
than that weight are deleted. More precisely, for each
nonempty subset $T\subseteq S$, $d_T=\prod_{q\in T}q$
is distinct and the primitive characters inducing all
$\chi_{d_T}\psi$ over the different pairs $(T,\psi)$
are distinct: their odd conductor parts identify $T$,
then their 2-primary component identifies $\psi$.
Hence the aggregate error bound in (6), not a sum of
separate uniform estimates, applies to this entire family.
If one twist is exceptional, at most one nonzero vector
$x_\ast$ of subsets carries its contribution. Binary Fourier
inversion gives, for the weight $W_v$ of signature $v$,

$$
2^{|S|}W_v =
 W_m - \frac B{\varphi(m)}(-1)^{x_\ast\cdot v}
           {}+ E_v,\qquad |E_v|\le\epsilon W/\varphi(m). \tag{7}
$$

Omit the exceptional term if no twist in the family is
exceptional. The principal Fourier coefficient is the
actual $W_m$, not an approximation. In the nonexceptional
case all signatures occur, and in the exceptional case
at least all signatures with $x_\ast\cdot v=1$ occur.
For $m=2$ we may also add the $-1$ column, since the signed
squarefree products give distinct nonprincipal quadratic
characters except for the empty positive product.
For $m\ge4$ do not add this column: it is identically zero
on the progression. Equation (7) gives a quantitative
small-prime signature theorem even as the number of columns
grows; no assertion that all prime symbols are independent.

## N4.43 Conductor separation throughout the character hierarchy

At the first stage, let $x,x'$ be the odd-exponent parts of
two signed projected core assignments with signs $s,s'$. Put
$d=\prod_{p\in O:x_p\ne x' _ p}p$. If the signed cores differ,
then either their odd-exponent parts or their signs differ:
with the same sign and projected coordinates the forced
even coordinates are uniquely reconstructed. For every
terminal prime outside the support of $x+x'$, subtracting
the two projected rows gives

$$
\left(\frac{ss' d}{p}\right)=1.                 \tag{8}
$$

Indeed the row at $p$ has exponent one and is retained;
its diagonal term disappears in the difference if that
coordinate is zero. The off-diagonal coefficients are the
Legendre symbols of the support. The sign difference is
exactly the character of $ss'$. If $4d\le Q<n/2$, no
terminal prime belongs to the support, and $ss'd\ne1$ for
distinct signed cores. Equation (8) contradicts N4.42.
Thus every pair of distinct signed cores satisfies

$$
4d>Q.                                        \tag{9}
$$

In particular every nonzero homogeneous projected kernel word
has support product $>Q/4$. Decreasing $\delta$ absorbs the
fixed factor 4, giving a polynomial lower bound $n^{\delta'}$
for some $\delta'>0$. This also forbids small nontrivial
squarefree parts directly: on a signed candidate the
odd squarefree part $d_D$ of $D$ must satisfy $4d_D>Q$
unless $s=+1,d_D=1$. The analogous statement for $E$
uses its squarefree part, possibly even, and the character
of $-s d_E$; its conductor is at most $4d_E$, and the same
untwisted argument (6) works for even squarefree integers.
The exception is $s=-1,d_E=1$. These are restrictions on
character-compatible assignments, not evidence that the
large-squarefree-part cases cannot occur.

At a later lifting level $k\ge2$, use the projected low
group $L_k$ from N4.32, whose active exponents have exact
2-adic valuation $k-1$. At every terminal prime
$p\equiv1\pmod{2^k}$ its row has sufficient character
order, and its own exponent is one, so its own coordinate
is already fixed, not active. Thus there is no high
active diagonal in this row and it survives projection.
Dividing by $2^{k-1}$ reduces the coefficient of a low
column $q$ to the additive Legendre symbol $\lambda_p(q)$,
because $a_q/2^{k-1}$ is odd and the least significant bit
of a primitive power-of-two character is the quadratic
character. High active columns have zero coefficient.
For any nonzero homogeneous kernel word in this projected
system the product $d$ of its supporting primes must be
a quadratic residue at every such terminal prime. N4.42
therefore gives

$$
\boxed{2^k d>Q}\quad(k\ge2).                    \tag{10}
$$

If $2^k>Q$ the inequality is automatic. Otherwise (10)
is a uniform obstruction, even for growing $k$ in the
range permitted by the conductor budget. For fixed $k$
it supplies the same polynomial conductor lower bound
after a decrease of $\delta$. No unprocessed diagonal
row or unknown character bit is assumed to vanish.

**Rank and information-set consequences.** At stage $k\ge2$
any set of low columns whose prime product is at most
$Q/2^k$ is linearly independent on the terminal rows;
N4.42 even gives a deletion-resilient rank bound. Hence
$q_k\le |L_k|-|S|$ for each such set $S\subseteq L_k$.
At stage 1 any set of odd-exponent primes with product
at most $Q/4$ is similarly independent (diagonals do not
interfere on the terminal interval, which is disjoint from
these primes). By (9), projecting the signed cores onto
the complement of such a set is injective **across both
signs**. In particular all sign and small-prime information
is determined by a compatible assignment on the other
odd-exponent coordinates, if one exists. If $S$ is chosen
among $O_1$, using the self-orthogonal projection from
N4.36 and rank-nullity gives the slightly sharper

$$
q_1\le |O_1|-|S|+\lfloor |O_3|/2\rfloor
$$

when the mod-4 sign row is included ($e\ge2$).
Indeed the kernel of projection onto $O_3$ embeds into
the coordinates $O_1\setminus S$ by (9), and the image
dimension is at most $\lfloor r/2\rfloor$.
By PNT a prime prefix of size $c_0\log n$ for sufficiently
small fixed $c_0>0$ has total prime product below $Q/4$.
We do not claim a uniform number of odd-exponent columns
in that prefix. The weighted minimum distance is in
$\sum\log p$ on the support, not in the much larger
block weights $\sum a_p\log p$. These bounds still do not
establish $q_1=o(\pi(n))$ or a uniform exclusion of all
large-conductor words.


### Additional binary-code structure

Recall the self-orthogonal projection $C$ of the homogeneous
kernel onto $O_3$ from N4.36 (with the mod-4 row imposed).
For any subcode supported on a subset $S\subseteq O$, its
dimension is at most $|S\cap O_1|+\lfloor |S\cap O_3|/2\rfloor$,
by projecting to $S\cap O_3$ and bounding the kernel by
the number of remaining coordinates.

If $C$ has dimension $d$, choose an information set of $d$
coordinates and row-reduce a generator matrix to $[I_d\mid A]$.
Self-orthogonality gives $AA^{\mathsf T}=I_d$, so $A$ has
rank $d$ and a second information set disjoint from the first.
This is a structural restriction on variations of the core,
not a bound on the maximal weighted support of a core.
A self-orthogonal code can contain an all-ones vector.
Moreover the skew identity by itself cannot force rank
larger than half the skew rank: in a symplectic basis for
an alternating form of rank $2h$, take the rank $h$ upper
off-diagonal block $\begin{pmatrix}0&I_h\cr0&0\end{pmatrix}$
and zero on the radical, then change basis by congruence.
This gives a matrix attaining the rank bound for that
skew form. It need not satisfy the factorial's prescribed
diagonal or the remaining rows. Thus (1) is a real universal
rank bound, but not a full-rank theorem.


## N4.44 Fixed-depth prefix modulus dominance

Use the repository's independently AI-reviewed fixed valuation
mass theorem B8.23 (the $d=1$ progression-modulus case).
The same fixed-residue statement appears in Ma Yicen's
research draft [arXiv:2609.37460, Theorem 1.1](https://arxiv.org/abs/2609.37460),
whose theorem and full HTML proof were inspected again.
The PDF was inaccessible here. We use the existing
B8.23 derivation, not a claim that the preprint has
passed external peer review.

For every fixed integer $h\ge2$, $0\le\alpha\le1$,
$L=\log H$,

$$
\sum_{\substack{p\le n^\alpha\cr h\mid a_p}}a_p\log p
     =(\alpha/h+o(1))L.
$$

The total mass up to $n^\alpha$ is $(\alpha+o(1))L$.
The $p=2$ change from $v_2(n!)$ to $a_2$ is already
allowed by B8.23 and in any case costs only $O(n)$ mass.
The assertion at $\alpha=0$ is interpreted with empty
prime prefix. Keep $h,\alpha$ fixed when taking limits.

At any fixed stage $k\ge1$, set $h=2^k$. All free
exponents are divisible by $h$. Uniformly for every
possible free set of that kind,

$$
\log V\le(1/h+o(1))L.
$$

All blocks with exponent not divisible by $h$ are fixed.
Choose the product $M_\alpha$ of the fixed blocks at primes
$p\le n^\alpha$, including the 2-block when in the prefix.
The valuation mass theorem gives

$$
\log M_\alpha\ge(\alpha(1-1/h)+o(1))L.
$$

Thus the strict dominance $M_\alpha^2>V$ holds for every
sufficiently large $n$ (uniform in the cores and free
sets) whenever

$$
\boxed{\alpha>\frac1{2(2^k-1)}}.                 \tag{12}
$$

For the full modulus $M=AB=H/V$ this gives
$M^2>V$ after even the first quadratic stage:
$V^3<H^2$ eventually. The logarithmic margin is at
least $(1/2+o(1))L$ in $2\log M-\log V$ at $k=1$.
The prefix cutoff (12) is $\alpha>1/2$ at the first
stage, $\alpha>1/6$ at the second, and $\alpha>1/14$ at
the third. These thresholds refer to sufficient
logarithmic mass, not an effective cutoff or the
exact smallest prefix. No growing $k$ claim follows
from the fixed-modulus valuation mass theorem.


The exact recovery mechanism is N4.38 in the existing structural
chapter; the first-stage parameterized complexity is N4.39.
The new content here is the fixed-depth threshold, not a stronger
asymptotic nullity estimate or a faster square-root algorithm.

## Evidence and scope

The initial research work used two exact CRT paths and a complete
scan through 3000, plus focused tests. During that work the research
branch advanced from 162ac4e81b5cfda908a844864237a7c14edf1338
to 60ea73c885df6b5c82a121b2ed01092b4be13f59, which already contains
the same script and CSV (matching their Git blob hashes) and a
closing record. Their existing claim IDs, data, tests and Lean
source are preserved. This supplement does not replace or
re-number them. It records only the additional written deductions.

Self-audit: the common conductor budget must bound the inducing
primitive conductors of all the twists, not only the original
quadratic conductor. Distinct odd support products identify
distinct odd conductor parts. In the progression $1$ the exceptional
main term has the favorable sign; in an arbitrary reduced class
the sign need not be favorable. Power-of-two primitive real
characters have bounded conductor. At a later stage the terminal
coordinate is fixed already, so the diagonal cannot enter the
low-column kernel calculation. The threshold for the CRT modulus
is strict; fixed $k$ and fixed $\alpha$ are essential for the
valuation mass estimate. A large-conductor kernel word may still
exist. No numerical $\delta$, eventual full rank or exclusion of
all Brown pairs has been obtained.

No independent subagent interface or pinned Lean toolchain was
available. The new analytic and code-structure arguments have
not undergone independent hostile-referee review or formalization;
the full project test suite and Lean audit were not run.
The N4.41 small-side inequality subsequently passed the pinned project build and axiom audit.
