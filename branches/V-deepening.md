# V deepening — sparse conductors, shifts, entropy and cubic kernels

Date: 2026-12-10. Continuation of V1–V4 in [V-connections](V-connections.md).
The written deductions below are candidates for hostile-referee review, not
promotions to derived or formalized status. Ordinary abc is an explicit
conditional hypothesis where stated. No stronger announced conjecture is used.
The original pinned checkout, workspace rules, Lean toolchain and subagent
launcher were unavailable in this continuation. The two new Python scripts
were run in an available Python 3.13 environment; the standalone Lean draft
has not been compiled. No mathematical priority claim is made.

## V1.11 — prime conductor of subpolynomial size

Write \(F=n!=Ds^2\), \(h=\lfloor n/2\rfloor\), and
\(B=F/(h!)^2=Df^2\), with \(D\) squarefree. For a hypothetical Brown
solution \(m^2=F+1\), put \(u=m+s\sqrt D\). For each fixed \(\delta>0\),
at every sufficiently large Brown index, there is a prime \(p\mid f\),
\(p\le n^\delta\), for which \(u\) is the fundamental positive norm-one unit
of \(\mathbb Z[p\sqrt D]\). Here fundamental means the least such unit
greater than one, not a generator allowing negative norm.

Proof: use the carry distribution V1.4 and the odd-index exclusion argument
of V1.5/V1.8: \(W_D=\prod_{e_q\ {\rm odd}}q^{e_q}\), \(e_q=v_q(F)\),
has \(\log W_D/\log F\to1/2\), whereas an odd prime dividing the index
of \(u\) would give \(W_D\le F^{1/3}3^{n/2}\).
Thus eventually the index in \(\mathbb Z[\sqrt D]\) is a power of two.
If it exceeds one, the positive square root is \(x+y\sqrt D\) in that
order, and \(F=4x^2Dy^2\). All odd complete blocks, with the possible
factor-4 loss at 2, divide \(Dy^2\). Since \(Dy^2=x^2-1<\sqrt F\),
the total log mass of even blocks in \(y^2\) is \(o(\log F)\).

Choose a fixed integer \(j\ge2\) and fixed \(1/(j+1)<a<b<1/j\)
with \(b<\delta\). By V1.4 the primes in \((n^a,n^b]\) with
\(v_q(B)=2\) contribute asymptotic normalized factorial mass
\((b-a)\binom j2/2^j>0\). They have \(q\nmid D\) and \(q\parallel f\).
For an odd such prime dividing \(y\), its entire factorial block is
in \(y^2\), by coprimality with \(x\), hence the preceding negligible mass
bound applies. There must be a prime \(p\mid x\), \(p\nmid y\) among them.
The suborder \(\mathbb Z[p\sqrt D]\) contains \(u\) since \(p\mid s\),
but not its positive square root. In a cyclic norm-one unit group the
index in this suborder must be one: its subgroup exponent divides the
original power of two but does not divide half of that power. If the
original index was one, any such prime \(p\mid f\) works.

In fact the number of eligible primes in the fixed band is
\(\gg n^a\), since each contributes \(O(n^{1-a}\log n)\) and the total
eligible mass is \(\gg n\log n\). The choice of \(\delta\) is arbitrary
but the onset depends on it. A diagonal choice gives a non-effective
\(n^{o(1)}\) conductor along any unbounded sequence of Brown indices.
This is a primitivity restriction, not a regulator lower bound. If a
regulator estimate for at least one such prime order exceeds the
Brown height \(\log(m+\sqrt F)\), exclusion follows; no such uniform
estimate is proved here.

## V1.12 — finite set of signed sums sufficient for the binomial criterion

For \(\mu_n(p)=v_p(F)\log p/\log F\), define three bands
\(I_1=(n^{1/2},n]\), \(I_2=(n^{1/3},n^{1/2}]\),
\(I_3=(n^{1/6},n^{1/3}]\), with log lengths
\(L_1=1/2,L_2=L_3=1/6\). Set
\(\sigma_i(p)=(-1)^{\lfloor n/p^i\rfloor}\).
On band \(I_r\), a negative sign among the first \(r\) digits implies
\(v_p(B)>0\), regardless of the higher digits. Thus the normalized
weight of the primes dividing \(B\) is at least the sum of the
weighted indicators
\(1-2^{-r}\prod_{i=1}^r(1+\sigma_i)\) on these disjoint bands.

If each band mass differs from \(L_r\) by at most \(1/408\), and every
nonempty subset \(J\subseteq\{1,\ldots,r\}\) has
\(\left|\sum_{p\in I_r}\mu_n(p)\prod_{i\in J}\sigma_i(p)\right|\le1/408\),
then the lower bound is
\[
\sum_{r=1}^3(1-2^{-r})L_r-
\frac{2}{408}\sum_{r=1}^3(1-2^{-r})
=\frac{25}{48}-\frac1{96}=\frac{49}{96}.
\]
It follows that \(W_B^2/F\ge F^{1/48}>4\) for \(n\ge100\).
Only eleven signed sums and three ordinary band weights are needed.
V1.4 gives asymptotic cancellation for these fixed bands (subdivide
the third band at the finitely many natural digit boundaries).
For an explicit onset, adapt the signed-floor exponential-sum estimates
of A6.34; their existing numerical cutoff is not automatically a cutoff
for these eleven different sums. No explicit cutoff is asserted.

## V2.11 — square-shift lower bounds (ordinary abc)

Suppose \(m^2=F+a^2\), \(a\ge1\). Let \(g=\gcd(m,a)\), \(M=m/g\),
\(A=a/g\) and \(d=\gcd(M-A,M+A)\mid2\). The primitive triple
\[
 (M-A)/d+(2A)/d=(M+A)/d
\]
has product of endpoints \(F/(gd)^2\); the latter is an integer.
Its radical is at most \(2P_n\operatorname{rad}(A)\), where
\(P_n=\prod_{p\le n}p\). Ordinary abc with constant \(K_\epsilon\) yields
\[
 \sqrt F<m+a\le 2gK_\epsilon(2P_n\operatorname{rad}(A))^{1+\epsilon}
 \le 2K_\epsilon(2P_n)^{1+\epsilon}a^{1+\epsilon}.
\]
Since \(\log P_n\sim n\) and \(\log F\sim n\log n\), for every
\(\eta>0\) the inequality excludes *uniformly* all
\(1\le a\le F^{1/2-\eta}\) at sufficiently large \(n\):
choose a fixed \(\epsilon>0\) with
\((1/2-\eta)(1+\epsilon)<1/2\).
This is stronger than treating \(a^2\) as an arbitrary offset in V3.10.
It applies to the residual shifts \(+4,+144\) from V2.6 as well as \(+1\).

If \(a\) is \(n\)-smooth, the entire primitive triple has radical
at most \(P_n\) (for \(n\ge2\)), and
\[
 g>\sqrt F/(2K_\epsilon P_n^{1+\epsilon}).
\]
In particular along any unbounded sequence of such solutions,
\(\liminf(\log g-\tfrac12\log F)/n\ge-1\).
This restriction concerns the gcd, not just the shift size.
No explicit abc constant or finite classification is obtained.

## V2.12 — logarithmic scale of the least square shift (ordinary abc)

Let \(A_{\min}(n)=\min\{a\in\mathbb Z_{>0}:F+a^2=m^2
\text{ for some }m\in\mathbb Z_{>0}\}\). For \(n\ge4\), \(s\) is even
and \(D>1\) by Bertrand's postulate. Consequently
\[
 F+[s(D-1)/2]^2=[s(D+1)/2]^2 .
\]
This gives an unconditional upper bound for the minimum with
\(\log A_{\min}\le\tfrac12\log F+O(n)\), since \(D\mid P_n\).
Together with V2.11 it establishes, under ordinary abc,
\[
 \lim_{n\to\infty}\frac{\log A_{\min}(n)}{\log(n!)}=\frac12.
\]
There is no assertion of a sharp multiplicative asymptotic or a finite
list of minimizers. The factorization viewpoint is useful because
\(2A_{\min}\) is the least positive difference of admissible divisor
pairs of \(F\), not the distance from \(F\) to the nearest square.

## V3.11 — entropy and radical functional for arbitrary fixed proportions

Consider a fixed number of parts \(t_1+\cdots+t_s=N\) with
\(t_i/N\to u_i\ge0\), \(\sum u_i=1\), and \(H(u)>0\). Put
\(C=N!/\prod_i t_i!\), \(H(u)=-\sum_i u_i\log u_i\) (zero terms
contribute zero). Stirling gives \(\log C/N\to H(u)\).
Define
\[
 \lambda(u)=\int_0^1
 {\bf1}\left\{\lfloor1/x\rfloor>\sum_i\lfloor u_i/x\rfloor\right\}\,dx .
\]
Then \(\log\operatorname{rad}(C)/N\to\lambda(u)\).
Indeed for \(p>\sqrt N\) the valuation is precisely the difference of
the first floors. Restrict \(p/N\) to \([\tau,1]\) for fixed \(\tau>0\):
the indicator is piecewise constant with finitely many breakpoints.
As the proportions converge, outside arbitrarily short neighborhoods
of those breakpoints the indicators agree. The prime number theorem
for theta on these finitely many intervals gives their lengths.
The discarded contribution is at most \(\theta(\tau N)/N\to\tau\);
let \(\tau\downarrow0\). This handles zero limiting proportions as well.

For \(H>0\), the limiting radical exponent is \(\lambda/H\).
For a fixed \(k\ge2\), a strict inequality
\(\lambda/H<1-1/k\) gives the conditional power-gap criterion of V3.10
whenever \(C\ne m^k\). For example if the maximal part is bounded
strictly below \(N/2\), primes in \((N/2,N]\) occur exactly once for
large \(N\), so equality cannot hold. Equal proportions recover V3.3.
This is a functional on the simplex, not an entropy-only criterion.

## V3.12 — uniform cap 1427/10000 for all compositions (ordinary abc)

Set \(c=1427/10000<1/7\). Uniformly over *all* compositions of \(N\)
with maximal part at most \(cN\), even with unbounded part count,
\[
 \tfrac12\log C-\log\operatorname{rad}(C)\ge N/60000
\]
for sufficiently large \(N\). Under ordinary abc this implies a
uniform power gap \(|C-m^k|\ge C^\delta\) for some \(\delta>0\),
all \(k\ge2,m\ge1\), at sufficiently large \(N\).

Proof: sort the parts and let \(b=t_7/N\), which exists because \(c<1/7\).
For \(b\in[1/8,c]\) consider the eight-part vector
\(v=(c,c,c,c,c,c,b,1-6c-b)\) and put \(H_c(b)=H(v)\).
The last coordinate is positive and at most \(b\).
The corresponding integer vector with six entries \(\lfloor cN\rfloor\),
seventh \(t_7\) and the remaining entry majorizes the original integer
parts (pad with zeros). For sufficiently large \(N\), its remainder
is positive and at most \(t_7\), uniformly on this interval.
For \(b\le1/8\) use the same vector with seventh \(\lceil N/8\rceil\).
The convexity on integers of \(\log(t!)\) proves
\(\log C/N\ge H_c(\max(b,1/8))-O(\log N/N)\).
This avoids summing a Stirling error over an unbounded number of parts.

For \(j=1,2,3\) and \(p/N\in(1/(7j+1),b/j]\), if nonempty, we have
\(p>\sqrt N\) for large \(N\),
\(\lfloor N/p\rfloor=7j\), and all top seven denominator floors at
least \(j\). Hence the valuation is zero. These three intervals are
disjoint. With
\(S(b)=\sum_{j=1}^3\max(0,b/j-1/(7j+1))\),
the prime number theorem gives the uniform bound
\(\log\operatorname{rad}(C)/N\le1-S(b)+o(1)\).
Uniformity follows from \(\sup_{x\le N}|\theta(x)-x|/N\to0\).
For \(b\le1/8\), \(S=0\). For \(b\ge1/8\), the function
\(H_c(b)/2+S(b)-1\) is concave on each interval between
\(1/8,2/15,3/22,c\), so its minimum occurs at one of these four endpoints.
Exact rational logarithm bounds in [v_entropy_radical.py](../scripts/v_entropy_radical.py)
certify that all four endpoint values exceed \(1/30000\).
Absorbing the uniform error proves the displayed margin.

If \(\log C\le3N\) this gives a uniform radical exponent at most
\(1/2-1/180000\); if \(\log C>3N\) the bound \(\theta(N)\sim N\)
gives at most \(1/3+o(1)\). Primes in \((N/2,N]\) supply exponent one.
Apply the general conditional gap theorem V3.10 with a fixed strict
radical margin, choosing epsilon small enough uniformly for \(k\ge2\).
The minimum gap exponent may be small; no numerical onset is claimed.

## V3.13 — failure of the natural cap 1/7 for the scalar radical criterion

Take \(N=700r\), with parts \(100r\) repeated six times, \(93r,7r\).
The maximal part is \(N/7\). In the notation of V3.11,
\[
 u=(1/7,1/7,1/7,1/7,1/7,1/7,93/700,1/100).
\]
Here \(H(u)\approx1.98214428432984\). Two exact rational integrations
of the omitted intervals above \(1/4096\) agree on the omitted length
\(\approx0.007982686807523\). The first uses the breakpoints
\(1/j,u_i/j\) in the \(x\) variable; the second subdivides the quotient
bands in \(y=1/x\) and uses the Jacobian \(dy/y^2\).
The remaining omitted length is at most \(1/4096\).
Together with the rational atanh-series bounds on the logarithms this gives
\[
 \lambda(u)-H(u)/2>7/10000.
\]
In particular the radical exponent is strictly larger than \(1/2\).
The near-optimal sufficient cap above and this counterexample leave
a short interval between 0.1427 and 1/7 in which the sharp uniform
scalar threshold may lie. No optimality claim for the cap is made.
This is a counterexample to the *radical-margin criterion*, not an
example of a square adjacent to such a coefficient.

## V4.11 — cubic primitive norm needs positive exceptional prime mass (ordinary abc)

For \(F=x^3+y^3\) with nonzero signed \(y\), \(x>0\),
\(a=x+y>0\), write \(g=\gcd(x,|y|)\), \(u=x/g,v=y/g\),
\(A=u+v\), \(B=u^2-uv+v^2\), \(F'=F/g^3=AB\).
The primitive norm satisfies \(\gcd(A,B)\mid3\);
primes \(p\equiv2\bmod3\) never divide \(B\), and \(v_3(B)=1\) if
\(3\mid A\), zero otherwise. For \(k\ge3\) set
\[
 W_k=\prod_{p\ne3,\ p\mid B,\ k\nmid v_p(B)}p .
\]
Under ordinary abc, along any unbounded sequence of representations
and any choices of \(k\ge3\),
\(\liminf n^{-1}\log W_k\ge0.02\).
For \(k=4\) the stronger bound is \(\liminf n^{-1}\log W_4>0.032\).

First let \(H=\max(|u|^3,|v|^3)\). Applying abc to the primitive cubes
and \(F'\) (reorder terms for a difference), and bounding the radical
of the bases by \(|uv|\le H^{2/3}\), gives, for fixed \(0<\epsilon<1/2\),
\[
 \log H/3\le\frac{1+\epsilon}{1-2\epsilon}
                    \log\operatorname{rad}(F')+O_\epsilon(1).
\]
Indeed the largest term is at least \(H\).
Since \(A\le2H^{1/3}\) and \(\log\operatorname{rad}(F')\le\theta(n)\sim n\),
this yields \(\limsup(\log A-\log\operatorname{rad}(F'))/n\le0\)
by letting epsilon decrease to zero after the limsup.

Put \(e_p=v_p(F),t_p=v_p(g),r_p=e_p-3t_p\).
For inert primes with \(e_p\equiv2\bmod3\), \(r_p\ge2\) and the entire
residual exponent lies in \(A\), contributing at least \(\log p\)
to \(\log(A/\operatorname{rad}(F'))\).
Other A-allocated primes contribute nonnegatively, including 3
(where a nonzero residual divisible by 3 in the norm allocation
must have \(r_3\ge2\)). A split prime allocated to \(B\) contributes
\(-\log p\). Such a prime is counted either by \(W_k\) or has
\(e_p\in E_k=\{e\ge1:\exists r\in k\mathbb Z_{>0},r\le e,\ r\equiv e\bmod3\}\).
Therefore
\[
 \log(A/\operatorname{rad}(F'))\ge
 \sum_{p\equiv2(3),\,e_p\equiv2(3)}\log p
 -\sum_{p\equiv1(3),\,e_p\in E_k}\log p-\log W_k .
\]
For each fixed \(j\ge1\), the primes of either reduced residue class
with \(e_p=j\) contribute \(n/(2j(j+1))+o(n)\) by PNT in progressions:
above \(\sqrt n\) this is the band \((n/(j+1),n/j]\).
The tail for \(j>J\) lies below \(n/(J+1)\) once \(n>(J+1)^2\).
Consequently write \(a_2=\sum_{j\equiv2(3)}1/[j(j+1)]>0.24\)
and \(b_k=\sum_{j\in E_k}1/[j(j+1)]\).
For \(k=3\), \(b_3<1/6\) (as in V4.2).
For \(k=4\) the thresholds in residues 0,1,2 mod 3 are respectively
12,4,8; in particular \(b_4\le1/4-1/30-1/42<0.2\).
For every \(k\ge5\), the contributing primes have \(e_p\ge5\),
so their weight is at most \(n/10+o(n)\), uniformly in \(k\).
This proves the first margin using the limsup inequality above.
For \(k=4\), summing the rational series through 1000 and bounding
the unsummed tail of \(b_4\) by \(1/1001\) certifies
\((a_2-b_4)/2>0.032\) (see the entropy/radical script).
All prime distributions used here are ordinary fixed-modulus PNT,
not assumptions of random or full-rank character matrices.

Corollaries: for sufficiently large \(n\) the primitive norm cannot be
a pure kth power up to a power of 3, for any \(k\ge3\).
If the first character class \(d=1\), then \(B=3z^2\) and
\(W_4=\operatorname{sf}(z)\), since \(3\nmid z\).
The second character kernel must have a support whose prime product
has logarithm at least \(0.032n\) eventually. This is a weighted kernel
obstruction even if the second matrix is not full rank; a uniform
upper bound on all admissible supports below that threshold would
exclude \(d=1\) conditionally. Nontrivial first classes and a uniform
bound on the second kernel remain open.

## V4.12 — extended finite cubic sieve through 5000

The script [v_cubic_kernel.py](../scripts/v_cubic_kernel.py) implements
the character systems V4.1 and V4.5 on \(2001\le n\le5000\).
Rather than require full rank, enumerate every kernel support of each
necessary system. For each nontrivial first class \(d=\operatorname{sf}(3B)\),
impose the extra local restriction \((d/p)=1\) whenever \(p>3\) divides
\(A\), since \(3B\equiv9v^2\bmod p\) and \(p\nmid v\).
Use the V4.1 allocation table to find the minimum possible \(v_p(a)\)
over all local valuations consistent with the class. For \(d=1\), use
the second character system and its allocation table for \(z\) in
\(B=3z^2\). If at any prime there is no feasible local choice, reject
the support. Otherwise multiply the minimum prime powers to give
\(a_{\min}\mid a\) in the sense \(v_p(a_{\min})\le v_p(a)\).
The identity \(4(x^2-xy+y^2)=a^2+3(x-y)^2\) gives
\(a^3\le4F\); reject if \(a_{\min}^3>4F\). This bound is necessary
only, so any survivor must be recorded unresolved.

Independent computational paths: Eratosthenes versus trial primes;
Legendre valuation versus incremental factoring; Euler criterion
versus explicit squares; row elimination versus column dependencies
to enumerate complete kernels; enumeration by gcd exponent versus
enumeration by linear-factor valuation for each local minimum.
All compared outputs agree. On this interval:

| Quantity | Result |
| --- | ---: |
| Indices examined | 3000 |
| Nonzero first-kernel supports (counted across indices) | 611 |
| Maximum first nullity | 3 |
| Nonzero first supports surviving local feasibility | 0 |
| Maximum second nullity | 0 |
| Locally feasible second supports | 3000 |
| Indices excluded | 2475 |
| Indices unresolved | 525 |
| First unresolved index | 4344 |
| Last unresolved index | 5000 |
| Minimum floor log2 of the size-bound ratio | -521 |

Combined with V4.6 this certifies a continuous exclusion through
4343 (only \(2!=1^3+1^3\); no positive difference).
The 525 unresolved indices are not solutions or exclusions.
A zero second kernel does not by itself imply an adequate unconditional
size lower bound; the observed loss of margin explains why repeating
the same sieve cannot yet be a uniform proof.
V4.11 supplies a different, asymptotic conditional route.

## Reproduction and follow-up

From the repository root, run the two new scripts and targeted tests
(see script entry points for their defaults):

    python scripts/v_entropy_radical.py
    python scripts/v_cubic_kernel.py
    python -m pytest -q tests/test_v_next.py

Three targeted tests passed in Python 3.13, including independent local
minimum enumerations, synthetic signed cubes, a short repeated sieve,
and exact rational radical certificates. The full 2001..5000 computation
and rational certificate computations were run. Full repository checks
under pinned Python 3.14 and the Lean build/audit remain outstanding.
The standalone [Lean draft](../lean/VDeepDraft.lean) contains simple
algebraic and rational-margin statements only; it is not included in the
registered formalization counts.

Highest-priority remaining mathematical work: effective estimates for
the eleven carry sums; actual small-conductor regulator estimates;
an explicit abc constant strong enough to turn the square-shift
asymptotic into a finite range; optimize the cap via the entropy/radical
functional; bound the weighted second cubic kernel and extend the
unconditional sieve with extra local congruences or a genuine square test
on surviving linear factors. None of these tasks is claimed complete.
