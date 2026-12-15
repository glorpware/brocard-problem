# N4 continuation — full free-block mass and sharp prefix thresholds in density

Continuation of N4.45–N4.49 on research/n4-factor-assignment-obstruction.
Base of this continuation: 0dea7f2164ed2ae3ba08b37838fc51df00f29dc5.
The original branch base is fbbc55d9492c906d889f8704c818c675826cd9e4.
The prior three-prime refinement is replaced below by a statement about the
entire free set, not just free blocks on prescribed small primes.

Status discipline: N4.50–N4.55 are written proofs awaiting a separate hostile
referee, hence heuristic in claims.sql. N4.56 is dual finite computation;
N4.57 is the Lean-checked scalar step. No claim is promoted by
self-review. The mathematical arguments below use no abc or GRH. The density
law in N4.51 uses the previously reviewed B8.23; its first-moment predecessor
N4.50 and count result N4.55 do not require that theorem. None supplies a
uniform full-rank theorem or an unconditional classification of all Brown
pairs. No mathematical priority claim is made.

## Setup

Write $H=n!/4$, $L_n=\log H$, $a_p=v_p(H)$, and $B_p=p^{a_p}$; throughout
$n\ge4$. For odd $p$, $a_p=v_p(n!)$. Define the stripped factorial unit
$U_p(n)=\prod_{j=1}^n j/p^{v_p(j)}$, regarded modulo $p$ when used in
characters. Put $e=a_2$ and $B_2=2^e$. At a fixed lifting depth $k\ge1$,
let $d_{p,k}=\gcd(2^k,p-1)$ and $F_k(n)$ be the independently free coordinates
of N4.32, including optional dyadic rows truncated to $k$ bits. Set

$$
V_k(n)=\prod_{p\in F_k(n)}B_p,\qquad
 V_k(n;a,b)=\prod_{\substack{p\in F_k(n)\cr n^a<p\le n^b}}B_p.
$$

The notation $V_1$ agrees with the original N4.25 free product.
Let $M_k(n;y)$ denote the product of **fixed** blocks at primes at most $y$,
including the 2-block when $y\ge2$; $M_k(n;n)=H/V_k(n)$.
No fixed block here means that its *side* has been chosen uniformly: only
that within each given signed core its side is prescribed.

For a real sequence indexed by integers, convergence in natural density to
$c$ means the number of indices at most $X$ deviating from $c$ by more than
any fixed positive tolerance is $o(X)$. A local version below holds uniformly
on integer intervals $I\subset[X,2X]$ of length $N\ge X^{1-\eta(X)}$ for
any specified $\eta(X)\to0$. This is an assertion about the counting measure
on indices, not a random model of factorial block assignments.

### N4.50 Exact free-column criterion and averaged mass at every fixed depth

Plain statement: For any fixed $k\ge1$, the full zero-column set is

$$
p\in F_k(n)\iff p\text{ odd},\ p\le n,\ 2^k\mid a_p,\quad
      -U_p(n)/4\in(\mathbb F_p^\times)^{d_{p,k}}. \tag{50.1}
$$

For each fixed $0\le a<b\le1$ and the intervals $I$ above,

$$
\frac1N\sum_{n\in I}\frac{\log V_k(n;a,b)}{L_n}
      \longrightarrow (b-a)c_k,\qquad
c_k=\frac{1+2\thinspace4^{-k}}{3\thinspace2^k}. \tag{50.2}
$$

This first-moment assertion alone gives a positive lower density of
indices satisfying $V_1^3\le H$: at least $1/4$. The stronger density-one
conclusion is N4.51.

Proof idea: At depth $k$, N4.31–32 truncate the row at $p$ to modulus
$d_{p,k}$. If $2^k\mid a_p$, every off-diagonal entry in that column and
every optional dyadic coefficient vanishes at this precision. Its own
diagonal is zero precisely when the truncated character of
$-1/(H/B_p)$ vanishes. This is equivalent to the character of
$-H/B_p$ vanishing, by inversion. Since $H/B_p=U_p(n)/4$ for odd $p$,
this is (50.1). Induction on the depth gives membership in every earlier
free set as well. If the exponent is not divisible by $2^k$, N4.32 fixes
that coordinate, even when its truncated column would otherwise be zero.
The factor 4 cannot in general be discarded from the higher-character
condition (it is a square but need not be a fourth power).

Analytic source actually inspected: M. Z. Garaev, F. Luca, I. E. Shparlinski,
*Character Sums and Congruences with n!*, Trans. Amer. Math. Soc. 356
(2004), 5089–5102, DOI 10.1090/S0002-9947-04-03612-8;
[arXiv:math/0403422](https://arxiv.org/pdf/math/0403422), Theorem 1 and
its proof, printed pp. 4–6 (PDF indices 3–5; the mixed Weil bound on printed
p. 5 was inspected in the page image). The theorem for nonprincipal
multiplicative characters gives an interval bound
$O(N_0^{3/4}p^{1/8}(\log p)^{1/4})$ for factorial characters on
$0\le r<p$ (add the $r=0$ term if needed). In particular all such interval
sums are $O(p^{7/8}(\log p)^{1/4})$, uniformly in the character.
We use this result, not a claim that the source already studies N4 columns.

For a fixed odd prime $p$, divide the index interval into $p$-blocks
$n=tp+r$, $0\le r<p$. On each, $a_p=t+v_p(t!)$ is constant and
$U_p(n)\equiv (-1)^t U_p(t)r!\pmod p$. This is the stripped-factorial
recurrence in N4.26. The power-residue condition in (50.1) is the
character average over the $d_{p,k}$ characters of order dividing
$d_{p,k}$; its principal term is $1/d_{p,k}$.

Among any interval of consecutive complete $p$-blocks, with length
$T\asymp N/p$, the residue $t+v_p(t!)$ modulo $2^k$ is uniform up to
$O(T/p+1)$ in each residue count, because on each aligned length $p$
interval of $t$ the factorial valuation $v_p(t!)$ is constant and $t$
runs consecutively. Thus the number of blocks with valuation divisible
by $2^k$ is $T/2^k+O(T/p+1)$. Two incomplete endpoint blocks cost at most
$2p$ indices. Combining this with the factorial character estimate gives

$$
\frac1N\sum_{n\in I}\mathbf1_{p\in F_k(n)}
 =\frac{1}{2^k d_{p,k}}+
 O_k\negthinspace\left(p^{-1/8}(\log p)^{1/4}+p^{-1}+p/N\right) \tag{50.3}
$$

uniformly for $X^\delta\le p\le X^{1-\delta}$, for each fixed
$0<\delta<1/2$ and $N\ge X^{1-\delta/2}$. These primes are all at most
the index $n$. Formula (50.3) is not asserted for $p$ near $n$.

Weight replacement holds uniformly over every subset of primes:

$$
\sum_{p\le n}\left|v_p(n!)-\frac np\right|\log p=O(n).
$$

Indeed, the summand without the log is bounded by
$1+n/[p(p-1)]$, and $\theta(n)=O(n)$ and
$\sum_p\log p/[p(p-1)]<\infty$. The difference of two powers at 2 is
$O(1)$. Stirling gives $L_n\sim n\log n$. Write $w_p=\log p/p$.
Replacing $n^a,n^b$ by $X^a,X^b$ in a band costs $O(n)$ in mass,
by the prime harmonic estimate $\sum_{p\le y}w_p=\log y+O(1)$.
Restrict to the inner range $X^\delta\le p\le X^{1-\delta}$;
the two tails contribute at most $(2\delta+o(1))\log X$ in $w_p$.
On the inner range all the errors in (50.3) tend to zero uniformly.
The PNT in fixed prime progressions, by partial summation, gives for
each fixed reduced class modulo $2^k$ the weight $(b-a)\log X/ \varphi(2^k)+o(\log X)$ on a fixed power band. Let $\delta$ decrease
after taking the limit.

Among the odd residues modulo $2^k$, the exact valuation
$v_2(p-1)=j$ for $1\le j<k$ has fraction $2^{-j}$, and the final
class $p\equiv1\bmod2^k$ has fraction $2^{1-k}$. Therefore the mean
of $1/d_{p,k}$ over these classes is

$$
\mu_k=\sum_{j=1}^{k-1}4^{-j}+2^{1-2k}
     =\frac{1+2\thinspace4^{-k}}3,\qquad c_k=2^{-k}\mu_k.
$$

This proves (50.2) with the stated interval uniformity. Summing dyadic
intervals (discard any fixed initial segment, then use a geometric
partition) gives the global Cesàro limit $c_k$. At depth one, Markov's
inequality bounds the fraction of indices with $\log V_1/L_n>1/3$
by $3/4+o(1)$. Thus the independent arithmetic property $V_1^3\le H$
defines infinitely many indices even without B8.23.

An elementary fallback avoids the character-sum input altogether at
depth one. The signs $\chi_p(r!)$, $0\le r<p$, change exactly
$(p-1)/2$ times: each change is a nonresidue multiplier $r$.
Each sign therefore occurs at least $(p-1)/4$ times, since a minority
position is incident to at most two changes. In any complete $p$-block
with even exponent, the fraction satisfying the free condition is at
most $(3p+1)/(4p)$. The even-block fraction is
$1/2+O(1/p+p/N)$ by the preceding count. Thus the same averaging and
weight replacement give the limsup mean free mass at most $3/8$,
without B8.23 or Weil. It follows that $V_1^2<H$ has lower natural
density at least $1/4$. More conservatively, $V_1^{16}\le H^7$ has
lower density at least $1/7$. These are first-moment bounds, not
concentration. They also show that (50.2) is not merely an extrapolation
of a finite histogram.

### N4.51 Density-one logarithmic free-block mass via two-prime correlations

Plain statement: For every fixed $k\ge1$ and $0\le a<b\le1$,

$$
\frac{\log V_k(n;a,b)}{L_n}\longrightarrow(b-a)c_k
\quad\text{in natural density}. \tag{51.1}
$$

More precisely, for any fixed tolerance the exceptional fraction is $o(1)$
uniformly in the intervals $I$ of N4.50. This result uses the unconditional
fixed-parameter valuation mass theorem B8.23. It is not a pointwise
asymptotic, and it gives no effective cutoff for the full band.

Proof idea: Control the nonprincipal character contribution in mean square;
the principal contribution is B8.23. The two-prime estimate is proved by
differencing the **stripped factorial**, not by assuming independent
characters at varying primes. This is why the factorial unit and exponent
can vary with $n$ without destroying the estimate.

Write $h_0=2^k$, $d=d_{p,k}$, and choose a character $\chi_p$ of exact
order $d$. For $p\le n$ let

$$
Z_p(n)=\mathbf1_{h_0\mid a_p(n)}
 \frac1d\sum_{j=1}^{d-1}\chi_p^j(-U_p(n)/4).
$$

Then the free indicator is $\mathbf1_{h_0\mid a_p}/d+Z_p$, with
$Z_p$ real and $|Z_p|\le1$. Expand the divisibility indicator as the
average of the $h_0$ additive exponent characters
$\exp(2\pi i\ell a_p/h_0)$. Thus $Z_p$ is a linear combination of
unit-modulus sequences of the form

$$
g_{p,j,\ell}(n)=\chi_p^j(-U_p(n)/4)
               \exp(2\pi i\ell a_p(n)/h_0),\quad 1\le j<d.
$$

The sum of absolute coefficients is at most 1; each multiplicative
character here is nonprincipal. Constant phases such as $-1/4$ do not
affect the autocorrelation.

Fix $0<\delta<1/2$, and distinct primes $p,q$ in
$[X^\delta,X^{1-\delta}]$. For arbitrary indicated choices of characters
and exponent phases, let $f(n)=g_p(n)g_q(n)$ (conjugated choices are
allowed). For $1\le h<\min(p,q)$ put
$P_h(T)=\prod_{i=1}^{h}(T+i)$. If no multiplier $n+i$ is divisible
by $p$ or $q$, both valuations are unchanged and

$$
f(n+h)\overline{f(n)}
       =\psi_p(P_h(n))\psi_q(P_h(n)), \tag{51.2}
$$

where $\psi_p,\psi_q$ are the respective nonprincipal multiplicative
characters. The factors at indices that cross a prime multiple are
not given by (51.2); extend characters to zero at zero, and pay the
explicit count at most $h(N/p+1)+h(N/q+1)$. This step is essential:
the factorial unit at a crossing is not an ordinary zero factorial.

The polynomial $P_h$ has $h$ distinct simple roots modulo each prime,
so it is not a power of the order of either nonprincipal character.
Use the mixed Weil bound in the proof of Theorem 1 of the source above:
for every additive frequency $t$ modulo $p$,

$$
\left|\sum_{x\bmod p}\psi_p(P_h(x)) e^{2\pi i tx/p}\right|
       \ll h\sqrt p.
$$

The same holds for $q$. The bound includes frequency zero
(the usual multiplicative estimate). It is uniform in the indicated
degree, with $h<p,q$. By CRT the Fourier coefficients of the product
function modulo $Q=pq$ factor into such prime coefficients: the additive
frequency at $p$ is multiplied by $q^{-1}$ and vice versa. Hence every
coefficient is $O(h^2\sqrt Q)$. For an interval of length $N$, split
into whole periods and one remainder; the latter is bounded by Fourier
completion, using the geometric-progression estimate
$Q^{-1}\sum_{t\bmod Q}|\sum_{n\in J}e^{2\pi i tn/Q}|\ll1+\log Q$
for $|J|<Q$. This proves

$$
\left|\frac1N\sum_{n\in I}f(n+h)\overline{f(n)}\right|
 \ll h^2\left(Q^{-1/2}+\frac{\sqrt Q\log(2Q)}N\right)
      +h\left(p^{-1}+q^{-1}+N^{-1}\right). \tag{51.3}
$$

The bound is uniform for shifted intervals too. It is important to
complete the mixed sums: just using complete-period cancellation would
require $pq\ll N$ and would stop near the square-root prime scale.

For $N\ge X^{1-\delta/2}$ the right side is
$O(h^2X^{-\delta/2}\log X)$. Use shifts $0\le j<J$,
$J=\lfloor X^{\delta/8}\rfloor$. For a unit-bounded sequence,
shifting its interval sum by $j$ changes it by at most $2j$.
Average the shifted sums and apply Cauchy–Schwarz. The diagonal terms
contribute $O(1/J)$ to the squared normalized sum and the off-diagonal
terms are bounded by (51.3) for $1\le h<J$, after translating the
interval. The shift error is $O((J/N)^2)$. Consequently

$$
\left|\frac1N\sum_{n\in I}f(n)\right|^2
       \ll_\delta X^{-\delta/8},
\qquad
\left|\frac1N\sum_{n\in I}Z_p(n)Z_q(n)\right|
       \ll_{k,\delta} X^{-\delta/16}. \tag{51.4}
$$

In the second inequality expand the two character averages as above;
the absolute coefficient mass is at most 1. This is a pair-correlation
bound for **nonprincipal terms**, not for the valuation indicators alone.

For any fixed subset of inner-band primes $\mathcal P$ independent of
$n\in I$, expand the square to obtain

$$
\frac1N\sum_{n\in I}\left|
 \sum_{p\in\mathcal P}w_p Z_p(n)\right|^2
 \ll \sum_{p\in\mathcal P}w_p^2+
       X^{-\delta/16}\left(\sum_{p\in\mathcal P}w_p\right)^2
 \ll_{k,\delta} X^{-\delta/16}(\log X)^2. \tag{51.5}
$$

For the diagonal, use $\max w_p\ll X^{-\delta}\log X$.
This gives a power-saving exceptional fraction at any fixed normalized
tolerance on this truncated band. It does not give a rate for the full
free mass because the next principal contribution is only qualitative.

Apply weight replacement and the band-endpoint comparison of N4.50.
The discarded tails contribute at most $2\delta+o(1)$ after division by
$\log X$; choose $\delta$ below the desired error tolerance before letting
$X\to\infty$. Thus the nonprincipal contribution is $o(1)$ in density,
uniformly on the specified long intervals. For the principal term,
sum B8.23 with valuation modulus $h_0=2^k$, valuation residue zero,
prime-progression modulus $2^k$, and the fixed band $(a,b]$.
For each fixed residue class, multiply its mass by the corresponding
$1/d_{p,k}$. This gives the pointwise asymptotic $(b-a)c_k L_n$.
Combining with (51.5) proves (51.1). Global natural density follows
by a dyadic partition; the proof supplies the stated local version.

The derivation does not assume independent prime valuations, independent
columns, or absence of exceptional zeros. Its two-prime correlations
use complete sums and elementary Fourier completion; the only additional
analytic input for the principal term is the already recorded B8.23.
In particular no assertion about the distribution of matrix rank follows.

### N4.52 Sharp least-prefix scales in density, including one-way reconstruction

Plain statement: Let $P_{k,r}(n)$ be the least prime cutoff for which
$M_k(n;P)^r>V_k(n)$, for $r=1,2$ (use $+\infty$ when absent). Then

$$
\frac{\log P_{k,r}(n)}{\log n}
\longrightarrow\frac{c_k}{r(1-c_k)}
\quad\text{in natural density}. \tag{52.1}
$$

The same holds with the local interval convention of N4.51. At $r=2$
this is N4.38's two-way threshold; at $r=1$ the residue of $u$ alone
reconstructs the only possible $u$ in the complete free-factor range.
For almost all indices the **full fixed modulus** exceeds $V_k$ at
every particular fixed depth $k$.

Proof idea: By B8.23 summed over a fixed set of residue classes (or
the full factorial mass estimate) and N4.51, for every fixed
$0<\alpha\le1$,

$$
\log M_k(n;n^\alpha)/L_n
       \longrightarrow (1-c_k)\alpha
       \quad\text{in density}.
$$

The 2-block contributes $O(n)=o(L_n)$.
The normalized logarithm of $M_k^r/V_k$ tends to
$r(1-c_k)\alpha-c_k$. For $\alpha$ strictly above or below the
displayed threshold this has a strict sign off a density-zero set.
Monotonicity of the prefix product sandwiches the least cutoff
between $n^{\alpha_-}$ and $n^{\alpha_+}$ for any fixed two such
exponents. This gives (52.1), including existence on the good set.
It does not prove a bound at the limiting exponent itself or a
uniform eventual cutoff.

| Depth | Free mass | Two-way exponent | One-way exponent |
| --- | --- | --- | --- |
| 1 | 1/4 | 1/6 | 1/3 |
| 2 | 3/32 | 3/58 | 3/29 |
| 3 | 11/256 | 11/490 | 11/245 |
| 4 | 43/2048 | 43/4010 | 43/2005 |

These are sharper density-one statements than the earlier worst-case
fixed-depth sufficient cutoff in N4.44. The latter is not refuted and
has different quantifiers. At $r=1$, all actual cofactors lie in
$[1,V_k]$ strictly below the modulus, so the unique canonical residue
$r_u$ must itself equal $u$. If it is a unitary divisor of $V_k$,
the opposite residue is exactly $V_k/r_u$, by the CRT product identity.
Testing both orientations is unnecessary at this larger threshold.
This is a statement about CRT-congruent completions, not the exact gap.

### N4.53 Full fixed-modulus gap dichotomy and complete empty-core exclusion

Plain statement: For any signed core let $H=ABV$, $A,B,V$ pairwise
coprime, $B$ even and $D=Au$, $E=Bv$, $uv=V$ unitary.
Use the **full** fixed modulus $m=AB$. Suppose $H>V(V+1)$.
Every congruence survivor $D-E\equiv s\pmod m$, $s=\pm1$, satisfies

$$
D-E=s\iff \min(D,E)>V. \tag{53.1}
$$

In particular at most one completion can survive this full modulus,
and any survivor with both fixed sides $A,B>V$ is already an exact
gap-one pair. No rank or probabilistic hypothesis is involved.

Define the explicit arithmetic family

$$
\mathcal S=\lbrace n\ge8:V_1(n)^3\le n!/4\rbrace. \tag{53.2}
$$

Membership uses only prime valuations and the digit criterion (50.1),
not a CRT outcome or the square test for Brocard. N4.50 proves it has
lower density at least $1/4$, and N4.51 proves it has natural density
one. For every $n\in\mathcal S$ the entire **original** positive empty
core has no nontrivial completion at the full fixed modulus. For
$n\in\mathcal S$, $n\ge256$, the canonical negative core
$A=H/(2^eV_1),B=2^e,s=-1$ also has no completion at that modulus.
This latter core is the negative complement of the empty core when
$e$ is even (by N4.25), but the arithmetic rejection holds for that
specified allocation even if its character rows are not feasible.

Proof idea: For (53.1), $H>V(V+1)$ gives $m>V+1$, so there is at most
one completion by one-way reconstruction. If the signed integer gap
differs from $s$ then its absolute value is at least $m-1$. As both
factors are positive, the larger is at least $m$, hence the smaller
is at most $H/m=V$. Conversely if the signed gap is exact,
$H=x(x+1)>V(V+1)$ with $x=\min(D,E)$ gives $x>V$. This proves the
equivalence, not just one necessary implication. Strictness is
necessary: the abstract $A=1,B=10,V=9$ has $D=9,E=10,s=-1$ and
$H=V(V+1)$; an exact gap has $\min(D,E)=V$. The trivial positive
completion $D=1,E=H$ is a nonexact congruence survivor; (53.1)
identifies its small factor explicitly.

For $n\in\mathcal S$, $H>V(V+1)$ with $V=V_1$ (if $V=1$ use $H\ge6$;
otherwise ${V^3>V(V+1)}$). In the positive empty core $A=1,B=H/V=m>V$,
the two residues are $(1,V)$. If $V>1$ the second fails $r^2\le V$;
if $V=1$ the orientations coincide. This rejects every nontrivial
completion of the original core, not a refined subcube. Its only
survivor $D=1$ cannot give the exact gap.

For the specified negative allocation $B=2^e$, a full-modulus
survivor would have $E=Bv\equiv1\pmod A$. For $n\ge256$,

$$
B^6\le2^{6(n-2)}<H.
$$

For an exact elementary base, split $256!$ into blocks
$(2^j,2^{j+1}]$, $1\le j\le7$, plus 1 and 2. Their powers of two
give $256!\ge2^{1538}$, hence $256!/4\ge2^{1536}> 2^{6(256-2)}$. Induct by multiplying the factorial by $n+1>64$.
Combining $B^6<H$ and $V^3\le H$ gives $(BV)^6<H^3$,
so $(BV)^2<H$ and $A=H/(BV)>BV$. But $2\le Bv\le BV<A$,
contradicting $Bv\equiv1\pmod A$. This is an actual factorial block
capacity and divisibility argument. It does not exclude other
negative cores, in particular the affine cores that may occur when
$e$ is odd.

There is also a shorter-prefix corollary. Fix $1/3<\alpha\le1$.
By N4.51–52, for a density-one set of indices,

$$
M_1(n;n^\alpha)>2^{2e} V_1(n),
$$

because the normalized logarithmic margin tends to
$3\alpha/4-1/4>0$ and $2e\log2=o(L_n)$.
In the positive empty core this prefix exceeds $V$, so its
secondary residue fails size unless $V=1$, just as for the full
modulus. In the canonical negative core, the odd part
$m_A=M_1(n;n^\alpha)/2^e$ exceeds $2^e V$; the congruence
$2^e v\equiv1\pmod{m_A}$ is then impossible. This is exclusion of
both specified **original** cores at any fixed prefix exponent
strictly above $1/3$, in density. It is not a theorem that their
nontrivial completions already fail at the least two-way prefix
of exponent $1/6$.

### N4.54 Required mass and support of fixed sides for any surviving core

Plain statement: At each fixed depth $k$, outside a density-zero set
of indices, both fixed side products of any Brown-compatible core
must have normalized logarithmic mass between
$1/2-c_k-o(1)$ and $1/2+o(1)$, with the errors interpreted in
density. Furthermore, for every fixed

$$
0<\alpha<\frac{1/2-c_k}{1-c_k},
$$

the set of indices allowing a Brown-compatible core with either fixed
side supported on at most $n^\alpha$ distinct primes has density zero.
This conclusion is independent of the rank or number of cores.
The same statements hold with the long-interval density convention.

Proof idea: At an exact Brown pair, both neighbors have
$\log D,\log E=\tfrac12 L_n+O(1)$ and $1\le u,v\le V_k$.
The inequalities $\log D-\log V_k\le\log A\le\log D$ and their
counterparts for $B$ give the mass interval by N4.51.
For the support claim fix $\gamma$ strictly between $\alpha$ and
$(1/2-c_k)/(1-c_k)$. Any fixed side with at most $n^\alpha$ primes
has mass at most

$$
\log M_k(n;n^\gamma)+
 O(n^{1+\alpha-\gamma}\log n).
$$

The first term includes all fixed primes below the cutoff; each
remaining prime has $a_p\log p\le n\log n/(p-1)$ by Legendre.
The error is $o(L_n)$; the prefix mass tends in density to
$(1-c_k)\gamma L_n$. Adding at most the free mass $c_k L_n$ leaves
strictly less than $\tfrac12 L_n$ with a fixed positive margin.
Thus the corresponding complete side cannot reach a Brown neighbor.
The proof bounds actual block products, not just support cardinalities
or rank. The limiting exponent for the fixed sides is $1/3$ at level 1,
$13/29$ at level 2, $117/245$ at level 3, and $981/2005$ at level 4.
It does not say that the number of admissible cores tends to zero.
Quantifiers: for each fixed $\alpha$ below threshold the bad set has
density zero, not a uniform assertion for varying $k,\alpha$.

### N4.55 First-moment count law at every fixed depth (not concentration)

Plain statement: Define
$\beta_d=\sum_{j\ge1}1/[dj(dj+1)]$ as in N4.33. For fixed $k\ge1$,

$$
\frac1N\sum_{n\in I}\frac{|F_k(n)|}{\pi(n)}
       \longrightarrow \beta_{2^k}\mu_k.
$$

Here $I\subset[X,2X]$ may have length $N\ge X^{7/8+\epsilon}$ for
any fixed $\epsilon>0$. At depth one the mean is
$(1-\log2)/2$. The global Cesàro limit is the same.

Proof idea: Remove primes $p\le\varepsilon_0X$ at cost
$O(\varepsilon_0)$ in normalized cardinality for fixed
$\varepsilon_0>0$. For every larger prime $p\le2X$ and sufficiently
large $X$, $p^2>2X$; the valuation is $\lfloor n/p\rfloor$.
On each of at most $O(1/\varepsilon_0)$ intersecting $p$-blocks
with positive exponent divisible by $2^k$, apply the factorial
character bound of Theorem 1 cited in N4.50 to the possibly incomplete
$r$-interval. The nonprincipal sum is
$O(p^{7/8}(\log p)^{1/4})$ uniformly, and partial summation with the
monotone weight $1/\pi(n)$ bounds its weighted contribution by
$O(p^{7/8}(\log p)^{1/4}/\pi(X))$. Sum over $O(X/\log X)$ primes;
the normalized error is
$O_{\varepsilon_0,k}(X^{7/8}(\log X)^{1/4}/N)=o(1)$.
For the principal count at a given $n$, sum $1/d_{p,k}$ over the
valuation bands $(n/(j+1),n/j]$ with $2^k\mid j$ and over fixed
prime classes modulo $2^k$. For each fixed band, eventually its
valuation equals $j$, and the PNT in fixed progressions gives its
normalized count $1/[j(j+1)]$ times the prime-class fraction.
The tail beyond band number $J$ has count at most $\pi(n/(J+1))$;
take $n\to\infty$ and then $J\to\infty$. This principal term has
limit $\beta_{2^k}\mu_k$. Let $\varepsilon_0$ decrease last.
Summing dyadic intervals gives the global version.
This is a count mean, not a bound for the expected exponential runtime,
nor a density-one count law: primes near $n$ dominate cardinality and
are precisely the regime not covered by the two-prime power-band estimate.

### N4.56 Exact two-method free-set and prefix audit through 8000

Plain statement: For all 7997 indices $4\le n\le8000$, all odd primes
$p\le n$ (4,310,442 index-prime cells), and depths 1 through 4, two
independent constructions agree on all 17,241,768 free-membership
decisions. Both use the same mathematical characterization (50.1).
Method A uses Legendre sums, base $p$ digits and factorial residue
tables, then Euler power-residue tests. Method B accumulates each
$p$-free unit and exponent by stripping the actual factorial
multipliers, and enumerates all $d_{p,k}$-th powers to mark the
allowed units $-4x^{d_{p,k}}$ directly. Prime generation is cross-checked
by sieve and trial division. The two-way minimal prefixes are
independently checked by squared product and product of half blocks;
the one-way prefix uses exact integer comparisons and its preceding
prefix is checked. Full products divide the actual factorial.
There are 662,421 checks of the stripped-unit shift identity
for primes at most 97 and shifts 1 through 4, with 85,214 crossing
cases deliberately skipped. Every one of the 2997 original N4.40
rows agrees on the first-level free count and minimal two-way prefix.

The exact finite results are separate from all asymptotic claims:

| Index range | Mean log free-mass ratio, depth 1 | Depth 2 | Depth 3 | Depth 4 |
| --- | ---: | ---: | ---: | ---: |
| 8–100 | .181464 | .049556 | .019658 | .005935 |
| 101–1000 | .212130 | .072297 | .029099 | .012426 |
| 1001–3000 | .216024 | .077018 | .033268 | .014770 |
| 3001–8000 | .219386 | .079152 | .034323 | .015079 |
| Candidate limiting constants | .250000 | .093750 | .042969 | .020996 |

The mean ratios are rounded floating diagnostics (computed from
leading bits of exact products), not inputs to any decision. All
7997 indices have $V_1^2<H$ and the full modulus exceeds $V_k$ for
each depth checked. At depth 1 the least two-way and one-way cutoffs
exist throughout and their largest values are 113 and 1223 respectively;
these maxima are finite, not uniform bounds. At depths 2,3,4 the maxima
for two-way are 11,7,2 and for one-way 53,17,17 respectively
(the latter includes earlier indices). All 5000 indices 3001–8000
satisfy $V_1^2<H$; 4877 satisfy $V_1^3\le H$. Across 8–8000, 7712 of 7993 satisfy that arithmetic family condition. The mean cardinality fractions at depths 1–4 over 3001–8000 are .16427154, .03843470, .01054377 and .00296686. These support the count-law experiment but are not an asymptotic verification.

The canonical negative allocation is checked at all 3999 indices with
even $e$: 3956 fail the direct bound $A>BV$, and the remaining 43 are
tested at the full fixed modulus. A second construction independently uses a Hensel/Newton
inverse $i_A=A^{-1}\pmod B$, computes $v_0=(1+tA)/B$ with
$t=-i_A\bmod B$ (and $v_0=0$ when $A=1$), then
$v=v_0+A((-AV-v_0)i_A\bmod B)$. This gives the full canonical
residue without extended-Euclidean CRT. It tests unitary divisibility
by extracting complete free blocks rather than using a gcd.
All 3999 negative decisions agree. Only $n=7$ survives with unitary
cofactors and exact gap, giving $(D,E)=(35,36)$, $m=71$.
N4.56 covers the canonical cores at these indices. The subsequent N4.64 scan covers all signed cores through 8000.
The positive empty core is excluded at every scanned index by $V_1^2<H$.
The known solutions $(4,5),(5,11),(7,71)$ are explicitly retained
as integer-square-root controls through 50; the first two are not in the checked canonical negative
class. The code does not assert that other cores at 3001–8000 fail.

For the earlier exceptional negative core at $n=1440$, the minimal
prefix consists of primes $2,13,31,37,41,43$. Reconstructing the
original canonical residues from the new full free product agrees
exactly with both recorded N4.45 residues. The $u$-residue is
divisible by 283 and the $v$-residue by 53. Both are **forbidden**
prime factors: their factorial exponents are respectively 5 and 27,
since both primes exceed $\sqrt{1440}$, so neither block is free.
This supplies short certificates of ordinary nondivisibility without
factoring the huge residues. Independently the odd fixed-side modulus
$A$ has 6259 bits, $V$ has 5344 bits, and the least inverse
$(2^e)^{-1}\bmod A$ has 6255 bits and is greater than $V$; since
$A>V$, no residual $v$ satisfies $2^e v\equiv1\pmod A$.
The full fixed-modulus residues both have 7691 bits and exceed $V$.
The negative capacity bound $A>BV$ is false at this index, so the
extra congruence is genuinely needed for this particular shortcut.
The exact residues and inverse are retained, not merely their bit sizes.

Separately, direct unitary enumeration and full one-way CRT agree on
7,878 signed pairwise-coprime abstract cases with
$1\le A\le20$, even $2\le B\le40$, odd $1\le V\le81$,
$H>V(V+1)$. Among their 439 congruence survivors,
75 have exact gap and 364 do not; all obey (53.1).
The strict-boundary example and factorial base at 256 were checked.
These are finite controls for the algebraic proof, not a substitute for
the analytic argument.

Reproduction: from the root (standard Node.js 22+; no external npm packages):
~~~sh
node scripts/side/n4_free_mass_audit.mjs 8000 4 docs/computations/character-core-crt.csv > /tmp/n4-free-mass-audit.json
echo '237d0aa0c46d849fb6ad4fd612ac519cc195031ac8901c9a71d2eb584fd74418  /tmp/n4-free-mass-audit.json' | sha256sum -c -
~~~
The execution here used a V8 JavaScript tool to execute the identical
audit function and CSV comparator in three complete executions, not the Node CLI itself.
The second run added the algebraic and 1440 controls. A third complete run added the independent canonical-negative method and the mean free-count ratios, and reproduced all earlier finite decisions and summaries exactly. The numeric
decisions use exact integer arithmetic: small prime residues and
valuations are bounded safely within exact JS Number integer range
for the stated script bound of 30000, and all products, inverses,
CRT and size comparisons use BigInt. The script throws on failed
checks even outside debug mode. The report is self-describing by
its schema in the script: each row is $[n,e,\mathrm{bits}(H),\ldots]$,
each depth tuple is
$[\mathrm{freeCount},\mathrm{bits}(V),P_2,P_1, \mathbf1_{V^3\le H},\mathbf1_{V^2<H},\mathbf1_{BV(BV+1)<H}]$.
Zero prefix denotes absence; none is absent in this scan.
A separate registry entry records the exact finite scope. No convergence
rate or new unconditional exclusion range for Brocard is inferred.

### N4.57 A large opposite factor forces a small one

Plain statement: If natural numbers satisfy $xy=mV$, $m>0$ and $y\ge m$,
then $x\le V$. This is just the small-factor implication used in (53.1),
not the full CRT theorem or its analytic corollaries.

Proof idea: If $V<x$, multiplication by the positive $m$ gives
$mV<mx\le xy=mV$, a contradiction.

Lean: Brocard.FreeMass.small_factor_of_large_other, in
[FreeMassGap.lean](../lean/Brocard/Side/FreeMassGap.lean).
The integration build and axiom audit verified N4.57.

## Limitations and next concrete problem

The progression and valuation inputs are fixed-parameter, with $k$ fixed
before $n$ grows. The two-prime correlation estimate controls the log
mass, not a typical cardinality or rank. Neither density zero for the
exceptional indices nor the mass of a core implies its absence at every
index. N4.51 still needs independent mathematical review, including the
mixed Weil hypotheses, the shifts across multiples, the normalized
Fourier completion, the B8.23 application and the passage to density.

The next uniform obstruction would need to control the nonempty signed
cores whose fixed products are both near the balanced interval of N4.54,
especially the odd $e$ negative affine core. A uniform estimate of the
fixed-side mass distribution across those cores would address the gap
that a rank estimate alone cannot. A second target is effective control
of the full free mass at exceptional indices, where (51.1) gives no
pointwise information. The finite positive and negative canonical-core
scan is not a new complete Brocard search, and the two-way minimal prefix
is not replaced by the full modulus in statements about the old scan.

Source and evidence are retained in claims.sql, this chapter, the finite
script/report, and the continuation handoff. No new claim is marked
formalized; no independent hostile-referee interface was available.

## Continuation

See [N4.58–N4.66](N4-dyadic-root-and-core-syndromes.md) for a uniform growing-depth dyadic root reconstruction, signed-core syndrome decomposition and the full signed-core audit through 8000. The earlier finite N4.56 audit covers only the canonical cores at its expanded range; N4.64 now audits all signed cores there.
