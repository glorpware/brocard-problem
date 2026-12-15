# Factorial gaps: exact small-prime mass and radical projections

Continuation of J8.1–J8.7 (2026-12-09), registered after the concurrent
counting continuation J8.8–J8.14 (commit dd6c6b2). The latter studies counts,
probability laws and moments; this work studies explicit smooth-part
constructions and sharp radical projections. Its existing claims and
files are preserved. The results here fix an integer
$k\ge2$. No effective abc constant is assumed. The written proofs are
complete arguments proposed for independent hostile review; they are not
yet independently reviewed or Lean-verified. The registry uses heuristic
for these statements until the required evidence is available. Finite
computations are separately recorded as computed.

Let $F=n!$, $L=\log F$, $X=m^k$, $D=|X-F|>0$, $g=\gcd(F,X)=\gcd(F,D)$,
$R=\prod_{p\le n}p$. Write $S_n(z)=\prod_{p\le n}p^{v_p(z)}$,
$z_{>n}=z/S_n(z)$, $r_n(z)=\operatorname{rad}(z_{>n})$.
Use $R\le4^n$ and $\log F/n\to\infty$, so $\log R=o(L)$.
All limits are for $n\to\infty$ along the indicated indices. The two
signs are treated separately throughout. Full radicals and $r_n$ differ
by a factor at most $R$, hence have identical logarithmic limits.

### J8.15 Bounded-gap local kth-power indices

**Plain statement:** Fix an odd prime $p\nmid k$. Define

$$
E_p(n)=v_p(F),\quad U_p(n)=F/p^{E_p(n)},\qquad
\mathcal G_{p,k}=\lbrace n:k\mid E_p(n),\ U_p(n)\bmod p\in(\mathbb F_p^\times)^k\rbrace.
$$

Then $\mathcal G_{p,k}$ is precisely the set on which $F$ has a kth root
in $\mathbb Q_p$. It has natural density

$$
d_{p,k}=\frac1{k\gcd(k,p-1)},
$$

and bounded gaps. These claims are unconditional. The proof below also
gives a (very large) explicit block length that suffices for every index
prefix.

**Proof idea:** The base-p digits determine both the valuation modulo
$2k$ and an unsigned product of digit factorials. A bounded suffix can
set these two group coordinates to any targets independently. Independent
uniform digit blocks then mix toward the uniform distribution.

Write $n=\sum_{j\ge0}d_jp^j$, $0\le d_j<p$, and
$w_j=(p^j-1)/(p-1)$. Legendre's formula and Wilson's theorem give

$$
E_p(n)=\sum_j d_jw_j,\qquad
U_p(n)\equiv(-1)^{E_p(n)}\prod_jd_j!\pmod p.
$$

Indeed the factors not divisible by $p$ in $n!$ contribute
$(-1)^{\lfloor n/p\rfloor}(n\bmod p)!$ modulo $p$, while the multiples of
$p$, after removing powers of $p$, contribute $U_p(\lfloor n/p\rfloor)$.
Iteration gives the displayed unit identity. Interchanging the sums in
Legendre's formula gives the valuation identity.

Put $K=2k$ and let $T_0$ be the period of the sequence $w_j\bmod K$.
The recurrence $w_{j+1}=pw_j+1$ is a permutation of $\mathbb Z/K\mathbb Z$
because $p\nmid K$. Starting at zero gives a pure cycle with
$T_0\le K$, and $w_j\equiv1$ whenever $j\equiv1\bmod T_0$.

Set $b=T_0(p+K)$. Prescribe all digits at positions $j\ge b$, i.e.
fix an arbitrary high prefix. Initially put zero in the low $b$ digits.
Let $z$ be the current product of digit factorials modulo $p$ and let
$z_\ast$ be its desired target. Take the integer $a$ in $1,\ldots,p-1$
representing $z_\ast/z$. At positions $0,\ldots,p-2$ put the digit $a$ once
and the digit $a-1$ another $p-2$ times. Their factorial product is

$$
a!((a-1)!)^{p-2}\equiv a\pmod p
$$

by Fermat's theorem. Thus the product has its desired target. There
remain at least $K-1$ positions $j$ with $p-1\le j<b$ and
$j\equiv1\bmod T_0$. Set a suitable number between zero and $K-1$ of these
digits to one. This changes the valuation by the desired residue modulo
$K$, without changing the digit product. No carrying occurs.

This realizes every state of
$\mathbb Z/K\mathbb Z\times\mathbb F_p^\times$ in every aligned interval
$[a_0p^b,(a_0+1)p^b)$ of indices. In particular every interval of length
$2p^b$ contains a member of $\mathcal G_{p,k}$.

For the density, a uniform block of $b$ low digits contributes an
increment with law $\mu$ on that finite abelian group. Every atom has
probability at least $p^{-b}$ by the preceding completion. As $b$ is a
multiple of the period, successive independent blocks have identical
increment laws. With $c_0=K(p-1)/p^b$ and uniform law $\lambda$,
$\mu=c_0\lambda+(1-c_0)\nu$ for a probability law $\nu$ (if $c_0=1$,
the law is already uniform). Convolution with the uniform law gives
the uniform law. After $j$ blocks the deviation in the probability of
any event is at most $(1-c_0)^j$, uniformly in the fixed high prefix.
Partition $[0,N)$ into full aligned blocks of length $p^{bj}$ plus the
remainder; the latter contributes error at most $p^{bj}/N$.
Taking first $N\to\infty$ and then $j\to\infty$ proves the uniform joint
limit of $(E_p\bmod 2k,\prod d_j!\bmod p)$. Replacing the second coordinate
by $U_p$ is a bijection of states. There are two residues of $E_p\bmod2k$
divisible by $k$, and exactly $(p-1)/\gcd(k,p-1)$ kth powers among the
units, giving the stated density.

A nonzero $p$-adic kth power has valuation divisible by $k$ and unit
residue a kth power. Conversely choose a unit root modulo $p$. Given a
root $a_j$ of a unit $W$ modulo $p^j$, lift to $a_j+tp^j$; binomial
expansion modulo $p^{j+1}$ gives the unique $t\bmod p$ because
$ka_j^{k-1}$ is a unit. The compatible lifts define a root in
$\mathbb Z_p^\times$. Multiplication by $p^{E_p/k}$ establishes the
criterion. The same argument gives a finite lift to any prescribed
power of $p$; no analytic properties of $p$-adic functions are needed.

**Literature:** Howe, Huffman, Kohlmeyer and Kruer, *Joint distribution
of factorial units and valuations in translated intervals*, hexagon:2611.00310v1,
dated November 7, 2026, Theorem 1.1 and Corollary 1.3,
https://hexagonmath.org/pdf/2611.00310v1 (statement and pages 1–2 inspected
on 2026-12-09), state a much stronger joint distribution for several
fixed primes, all fixed unit precisions and translated intervals.
The elementary one-prime proof here is independent of that manuscript.
No novelty or priority claim is made. J8.19 records a separate consequence
of its stated theorem; this source has not received an independent proof
audit in this research run.

### J8.16 Exact smooth-part mass polytope

**Plain statement:** For fixed $k\ge2$, suppose $X/F\to1$ and the following
four logarithmic limits exist:

$$
\gamma=\lim\frac{\log g}{L},\quad
\delta=\lim\frac{\log D}{L},\quad
A=\lim\frac{\log S_n(m)-(\log g)/k}{L},\quad
B=\lim\frac{\log S_n(D)-\log g}{L}.
$$

Set $c=(1-\gamma)/k$, $\sigma=\delta-(1-c)$. Under ordinary integer abc
the exact set of limiting quadruples, for either sign, is

$$
0\le\gamma\le1,\quad 1-c\le\delta\le1,\quad
A,B\ge0,\quad A+B\le\sigma.
$$

Every such point is unconditionally realized on all sufficiently large
indices of any one fixed $\mathcal G_{p,k}$ with $p$ odd and $p\nmid k$.
The endpoint $\gamma=1$ can instead be attained on every sufficiently
large index using J8.4. In particular, existence along a positive-density
set with bounded gaps requires no abc.

**Proof idea:** The normalized abc triple bounds the sum of the rough
radical exponents from below; the available rough-part masses bound it
from above. For the converse, two distinct small primes absorb the
desired base and gap mass independently. A CRT lattice then controls
the displacement from the real kth root.

**Necessity.** By J8.1/J7.1, or directly by abc applied after division by
$g$, for every $\varepsilon>0$ some $C\ge1$ satisfies

$$
r_n(m)r_n(D)\ge\frac{(H/g)^{1/(1+\varepsilon)}}{C^{1/(1+\varepsilon)}R},
\qquad H=\max(F,X).
$$

All primes of the normalized triple at most $n$ cost at most one factor
of $R$; primes greater than $n$ come only from $m$ or $D$.
As $H/F\to1$, taking logarithms and then letting
$\varepsilon\downarrow0$ gives

$$
\liminf\frac{\log r_n(m)+\log r_n(D)}L\ge1-\gamma=kc.
$$

The upper capacities from $r_n(z)\le z/S_n(z)$ are respectively
$c-A$ and $\delta-\gamma-B$. Thus

$$
kc\le c-A+\delta-\gamma-B=kc+\sigma-A-B.
$$

Since $g\mid S_n(m)^k$ and $g\mid S_n(D)$, the extra masses are nonnegative.
The gcd bound $1\le g\le F$ gives the gamma range; $D\ge1$ and $D=o(F)$
give $\delta\le1$. In particular $\sigma\ge0$.

**Construction.** First take $\gamma<1$, so $c>0$, and fix an odd prime
$p\nmid k$. Restrict $n$ to $\mathcal G_{p,k}$ and take $n\ge p$.
Let $q=2$ and $e_\ell=v_\ell(F)$. Define

$$
h=\prod_{\ell\le n}\ell^{f_\ell},\qquad
 f_\ell=\begin{cases}\lfloor e_\ell/k\rfloor&\ell=p,q,\\
 \lfloor\gamma e_\ell/k\rfloor&\ell\ne p,q.\end{cases}
$$

Here $h^k\mid F$, and the two changed valuations cost at most $O(n)$
in the logarithm because $e_\ell\le n/(\ell-1)$.
Rounding the other valuations costs at most $\log R=o(L)$.
Hence $\log h/L\to\gamma/k$. Put $Y=F/h^k$, $y=Y^{1/k}$,
$t_0=\lfloor y\rfloor$; then $\log y/L\to c$. We have $p\nmid Y$
and $Y$ has a kth root modulo $p$: removal of the full $p$-valuation
and division by the unit part of $h^k$ preserves that property.
For $n\ge2$, $F$ is not a perfect kth power (J1.2), so neither is $Y$.

Set the fractions

$$
u=A/c,\quad v=B/c,\quad w=(\sigma-A-B)/c.
$$

They are nonnegative with $u+v+w=\sigma/c\le1$. Define the integer scale

$$
T=\left\lfloor\frac{t_0}{4pq nR}\right\rfloor.
$$

Eventually $T\ge1$ and $\log T/L\to c$. Choose

$$
Q=q^{1+\lfloor\log_q T^u\rfloor},\qquad
P=p^{1+\lfloor\log_p T^v\rfloor},\qquad
J=\lfloor T^w\rfloor.
$$

Thus $T^u<Q\le qT^u$, $T^v<P\le pT^v$,
$J\ge1$, $\log Q/L\to A$, $\log P/L\to B$ and
$\log J/L\to\sigma-A-B$. The rational-parameter implementation uses
integer roots and integer comparisons, not floating-point logarithms.

Because $P$ is a multiple of $p$, $Y+P$ has the same unit kth-power
residue as $Y$ modulo $p$. The finite lifting argument in J8.15
supplies a unit $a$ with $a^k\equiv Y+P\pmod{pP}$.
Impose the pairwise coprime congruences

$$
t\equiv Q\pmod{qQ},\quad
t\equiv a\pmod{pP},\quad
t\equiv1\pmod{\ell}\quad(\ell\le n,\ \ell\ne p,q).
$$

They define one class $r\bmod M$ with modulus $M=QPR$. In particular
$v_q(t)=v_q(Q)$ exactly, $t$ is a unit at every other prime at most $n$,
and $v_p(t^k-Y)=v_p(P)$ exactly (the residue modulo $pP$ is $P$).
Since $u+v+w\le1$,

$$
MJ\le pqR T\le t_0/(4n)\le y/(4n).
$$

Take the first representative of the class at least $t_0+MJ+1$
and the last representative at most $t_0-MJ$. Denote them by $t_+,t_-$.
Both are positive for large $n$, and

$$
MJ<|t_\pm-y|\le M(J+1)\le2MJ,\qquad t_\pm/y\to1.
$$

The bounds follow from $t_0<y<t_0+1$ and the spacing $M$.
Take $m_\pm=ht_\pm$. Their powers lie on the required strict sides
of $F$, and $m_\pm^k/F\to1$, including at $\delta=1$.

The exact identities for both signs are

$$
g=h^k q^{e_q\bmod k},\qquad
S_n(m)=hQ,\qquad S_n(D)=gP.
$$

To check them, consider each prime at most $n$. At $q$, the valuation
of $m^k$ exceeds $e_q$, so the valuations of $g,D$ equal $e_q$.
At $p$, the valuation of $m^k$ equals $e_p=kf_p$ and that of $D$ equals
$e_p+v_p(P)$ by the lifted congruence. At every other prime,
$kf_\ell<e_\ell$ since $\gamma<1$, and $t$ is a unit; consequently
$v_\ell(m^k)=v_\ell(D)=v_\ell(g)=kf_\ell$. There are no other
primes in $g$. This proves all three identities.

For large $n$ both $t_\pm$ and $y$ lie in $[y/2,3y/2]$. The mean value
theorem, or the factorization of the difference of kth powers, gives

$$
k2^{-(k-1)}hMJ F^{1-1/k}
 \le D\le 2k(3/2)^{k-1}hMJ F^{1-1/k}.
$$

Here $h^k y^{k-1}=h F^{1-1/k}$. Since $\log M/L\to A+B$,
$\log D/L\to1-1/k+\gamma/k+\sigma=\delta$.
The exact identities give $\log g/L\to\gamma$ and the required extra
masses, because $e_q\bmod k<k$.

At $\gamma=1$ the constraints force $\delta=1$ and $A=B=0$.
Use J8.4 with its endpoint construction, which supplies $X/F\to1$,
$\log g/L\to1$ and $\log D/L\to1$ for both signs.
The inequalities
$0\le\log S_n(m)-\log g/k\le\log m-\log g/k$ and
$0\le\log S_n(D)-\log g\le\log D-\log g$
then give the two zero limits. This finishes the unconditional
construction and the abc-conditional converse.

### J8.17 Exact radical projections and saturation

**Plain statement:** Under abc the limiting triples $(\gamma,\delta,r_D)$,
where $r_D=\lim\log\operatorname{rad}(D)/L$, are precisely

$$
0\le\gamma\le1,\quad 1-c\le\delta\le1,\quad
(k-1)c\le r_D\le\delta-\gamma,\qquad c=(1-\gamma)/k.
$$

The analogous triples $(\gamma,\delta,r_m)$ for the base radical are
precisely those with $1-\delta\le r_m\le c$.
Each is attained on either side along any fixed $\mathcal G_{p,k}$
eventually (or all sufficiently large indices at $\gamma=1$).
The radical limits of these constructions use abc; the integers
themselves and their exact smooth-part identities are unconditional.
In addition, the entire minimal-sum face
$r_m+r_D=1-\gamma$ of the joint radical region is attained.

**Proof idea:** Allocate all the available excess to the two small-prime
masses. Their rough-part capacity sum then equals the abc lower bound,
forcing both radicals to use their available capacity.

For necessity, $\log r_n(m)/L$ has limsup at most $c$ because
$g\mid S_n(m)^k$; likewise $\log r_n(D)/L$ has limsup at most
$\delta-\gamma$. The abc lower bound on their sum from J8.16 gives
$r_D\ge kc-c=(k-1)c$ when its limit exists (no limit of the other
coordinate is needed) and $r_m\ge kc-(\delta-\gamma)=1-\delta$.
The inequalities also hold for subsequential limits.

For sufficiency, fix an allowed $r_D=b$. Choose

$$
A=b-(k-1)c,\qquad B=\delta-\gamma-b.
$$

These are nonnegative and sum to $\sigma$. J8.16 constructs the
integers with those smooth masses. Their rough-part logarithmic
capacities are $c-A=kc-b$ and $\delta-\gamma-B=b$.
The upper bounds for each rough radical and abc's lower bound for their
sum imply that both limits exist and equal the respective capacities.
This realizes every point on the minimal-sum face. For a prescribed
$r_m=a$, choose $b=kc-a$; its range is exactly the permitted gap range.
Replacing rough radicals by full radicals changes log values by $o(L)$.

There is also a multiplicity consequence for every sequence with
$A+B=\sigma$, not only the construction. For the rough part $z_{>n}$ of
either $m$ or $D$, the nonnegative radical loss
$\log z_{>n}-\log r_n(z)$ is $o(L)$.
The total logarithmic mass of primes greater than $n$ occurring with
exponent at least two is bounded by twice this loss, using
$e\le2(e-1)$ for $e\ge2$. Thus all additional multiplicity mass, at
this scale, is concentrated on the small primes. The rough prime
products with multiplicity exactly one have the same limits as the
rough radicals.

In particular, for $\gamma=0,k=2$ and $\delta=3/4$, the gap radical
can have any exponent in $[1/2,3/4]$; its radical quality
$\log\operatorname{rad}(D)/\log D$ then ranges from $2/3$ to $1$.
The simultaneous base radical on the attained face is $1-r_D$.

The whole four-coordinate region for $(\gamma,\delta,r_m,r_D)$ away
from the face is NOT classified. The necessary constraints are
$0\le r_m\le c$, $0\le r_D\le\delta-\gamma$, $r_m+r_D\ge1-\gamma$.
The current construction pins both radicals only on the equality face,
or establishes one projection by choosing a point on that face.

### J8.18 Exact finite computations

**Plain statement:** Independent arithmetic paths agree on all
140007 local state checks for $0\le n\le20000$ and seven $(p,k)$
configurations; 1792 prescribed suffix completions; and all 6384
construction parameter combinations. Of the last set, 392 are eligible
and each produces two certified signed gaps (784 total), 4984 fail the
local criterion and 1008 do not yet have $T\ge1$. All returned integers
agree, including the Hensel lift, CRT representative, exact gcd and
both bases. The exact smooth-part identities and two-sided gap bounds
are checked by integer arithmetic. This is finite evidence only.

**Proof idea:** Compare digit formulas with quotient iteration and
direct factor stripping. For the construction, compare sieve/Legendre
with trial factorization, Newton integer roots with binary search,
doubling Newton Hensel lifting with exhaustive one-digit lifts,
and incremental CRT with its direct product formula. Raise the
real gap bounds to kth powers to obtain exact integer inequalities.

See ../scripts/generalized/gcd_gap_smooth.py and
../docs/computations/gcd-gap-smooth/summary.json. Run the script with
Python 3.12 or later; the recorded run used Python 3.13.5.
The script is assertion-based: do not use Python's -O flag.
The exact successful-record stream has SHA-256
ea00f18da794128fde72174cc662586c73f576751f27a8386b36707832de9f3a.
Each line consists of lowercase hexadecimal representations of n,k,p
and the fourteen exact construction fields, separated by pipes,
with a newline, in loop order. No random sampling, floating-point
acceptance test, abc verification or asymptotic certification is claimed.

### J8.19 Density-one construction, using a stated external theorem

**Plain statement:** If the joint distribution theorem of Howe et al.
(hexagon:2611.00310v1, Theorem 1.1) holds as stated, the unconditional
smooth-mass construction of J8.16 can be performed on a single set of
factorial indices of natural density one, for each fixed $k$ and each
fixed admissible quadruple, on both sides. The conditional radical
projections of J8.17 inherit this density-one index set.

**Proof idea:** For any finite set of odd primes not dividing $k$,
the stated joint equidistribution implies independence in the limit of
the local good-index events. The union has density

$$
1-\prod_{p}(1-d_{p,k}).
$$

As $d_{p,k}\ge1/k^2$ and there are infinitely many such primes, these
finite-union densities tend to one. The set of indices $n$ with at
least one eligible $p\le n$ consequently has natural density one:
its lower density exceeds each finite-union density and its upper
density is at most one. For each such $n$ choose the least eligible $p$.
The construction estimates are uniform in this choice. Indeed
$e_p\log p\le n\log p/(p-1)\le n\log2$, $\log p\le\log n$, and
$R\le4^n$. Thus the changed valuations still cost $O(n)$, rounding
and the factor $pq nR$ still cost $o(L)$, and the multiplicative
rounding errors in $Q,P$ cost $O(\log n)$. All CRT and lifting arguments
are finite and apply to the chosen $p$; no uniform p-adic equidistribution
as $p$ grows is used. The endpoint uses J8.4 as before.

The only external analytic input in this extension is the manuscript's
fixed-prime joint distribution theorem. Its statement was inspected,
not independently refereed or checked in Lean here. The self-contained
positive-density and bounded-gap results in J8.15–J8.17 do not require it.

## Scope, adversarial checks and remaining work

- At $\delta=1$ a logarithmic exponent of one is compatible with $D=o(F)$;
  the factor $4n$ in the scale gives the strict relative approximation.
- At $\gamma=0$ the two specially saturated primes may contribute a
  growing gcd of size $\exp(O(n))$; its normalized log still tends to zero.
  The construction does not require $g=1$.
- At $\gamma=1$ the separate endpoint argument avoids dividing by $c=0$.
- At zero requested extra mass the forced prime powers are still at least
  their base primes; the error is subfactorial. The exact valuation
  condition at $p$ uses a root of $Y+P$, not simply a root of $Y$.
- The current method does not show the full radical quadruple region,
  a growing-degree version, an effective abc cutoff, or a Brown pair.
- The original branch and its existing Lean proofs are preserved.
  This environment has no subagent execution interface, no Lean/Lake,
  and no reachable direct git host. No independent review, new Lean
  build, full project checker or pinned lint/typecheck is claimed.
  Repository changes are made through the authorized GitHub connector.
  A standalone uncompiled Lean draft records only the elementary real
  algebra step; it is not imported into the verified project.
- The recorded N4 work inspected at 902cf67f5908297d63c260d3cebc41a2acdb9f34
  concerns square shifts and their distribution, not the arbitrary
  factorial-gap CRT construction. Previously recorded J8.4 and J8.5
  are explicit dependencies rather than claimed new findings.
- Next mathematical target: control the repeated rough prime factors
  for points strictly inside $A+B<\sigma$, possibly via counting
  short-interval polynomial values. A simultaneous radical spectrum
  beyond the minimal-sum face is not established here.

## Subsequent continuation

[J8.20–J8.26](J-gcd-gap-rough-squarefree.md) address the above open
interior. Ordinary abc controls all rough repeats except a critical
isolated gap square in positive-width shells. A quadratic norm sieve
settles a nonempty interior subregion unconditionally; the full joint
region is obtained under an additional bounded-degree Vojta counting
hypothesis. Neither the general critical-square density under ordinary
abc alone nor an effective Brown-pair cutoff is established.
