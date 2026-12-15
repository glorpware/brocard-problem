# Prime support, reconstruction and spacing

The [source manuscript](../docs/research/web-joint-valuation-residue-support.md) and
this guide are AI-written. The original labels below point to the full proofs and
references. Independent review concerns the informal derivations with the stated
inputs. There is no Lean verification of these claims.

Put $N=n!/4$, $L=\log N$ and $e_p=v_p(N)$ for $n\ge4$. Each coprime split assigns
the whole block $p^{e_p}$ to one factor. For fixed $h,d\ge1$ a cell specifies $p$ in
a reduced class modulo $d$ and $e_p$ modulo $h$. There are $K=h\varphi(d)$ cells.
Write $k_j(D)$ for the number of primes in cell $j$ assigned to $D$, and call
$\log(1+k_j(D))/\log n$ the support exponent. A selector $S$ takes a fraction $\rho$
of the cells. Selector (S) takes $p\equiv3,5,7\bmod8$ with $4\nmid e_p$. All onsets
are asymptotic with fixed parameters.

For $\rho>1/2$ use $b=1-1/(2\rho)$, $c=\exp((\kappa+1/2)/\rho)$ with $\kappa$ from
(6.1), and $X=c n^b$. In the reference split $V$ consists of selected blocks above
$X$ and $U=N/V$. The actual factors are $D=Uz/a,E=Va/z$, with $a=\gcd(U,E)$ and
$z=\gcd(V,D)$. Write $\Delta_n=k_S(D)/(\rho X/\log X)-1$. For a Brown index the
factors are consecutive. The constructions without adjacency only require balance to
the stated precision.

See [higher modular precision](B-support-reconstruction.md) and
[the opposite common blocks](B-support-spacing.md) for improvements to §§21 and 25.

### B8.76 A uniform weight budget (JVR.1)

**Plain statement:** For each unitary divisor $D$ of $N$, its weight $\log D/L$ is
at most the average of its $K$ support exponents plus $o(1)$ uniformly in $D$.

**Proof idea:** Round each exponent up on a fixed mesh. Above the resulting cutoff,
Legendre’s formula bounds the total weight by a vanishing fraction. Apply the fixed
joint mass law below the cutoff and then refine the mesh.

### B8.77 Support products for either neighbor (JVR.2)

**Plain statement:** For either Brown neighbor $D$ and any set $S$ of cells, the
product of $1+k_j(D)$ over $j\in S$ is at least $n^{|S|-K/2-o(1)}$ simultaneously.

**Proof idea:** The two neighbors each have limiting weight one half. Each excluded
cell contributes at most one to the exponent sum. Subtract their budget from JVR.1
and exponentiate.

### B8.78 Raw counts in a cell (JVR.3)

**Plain statement:** For one cell $(s,r)$ the count is asymptotic to
$b_{h,r} n/(\varphi(d)\log n)$, where
$b_{h,r}=\sum_{k\ge1,\ k\equiv r\bmod h}1/(k(k+1))$.

**Proof idea:** Fix a finite list of floor values. On the corresponding terminal
intervals the first Legendre floor is exact and the fixed-progression prime number
theorem applies. Bound the remaining count by a shorter initial segment, then let
the list grow. Sum only nonempty selections for a positive asymptotic equivalent.

### B8.79 All feasible limiting profiles without adjacency (JVR.4)

**Plain statement:** For $0<\theta<1$, two vectors $\alpha,\beta\in[0,1]^K$ occur as
support exponents of coprime splits of limiting weights $\theta,1-\theta$ exactly
when the coordinatewise maximum is one and their averages are at least the
respective weights.

**Proof idea:** JVR.1 gives the averages and JVR.3 gives the maxima. Allocate the
needed mass inside each cell using initial and terminal bands. Add thin selections
to attain the specified counts without changing the limiting weights.

### B8.80 Matching the gap modulo a subpolynomial integer (JVR.5)

**Plain statement:** Every feasible profile can also satisfy $M_n\mid A$ and
$B\equiv1\bmod M_n$ for any positive $M_n=n^{o(1)}$.

**Proof idea:** Assign the small primes to $A$ first. Delete identity-product
subsequences from the units on the other side and move the short remainder to $A$.
The modified prime counts and weights give the same limits by choosing the auxiliary
cutoffs slowly, also for bounded moduli.

### B8.81 A secondary constant for the selected tail (JVR.6)

**Plain statement:** For every fixed $0<\eta<1$ there is $D_0>0$ such that the
selected weight above $y$, divided by $n$, equals $\rho\log(n/y)+\kappa+o(1)$
uniformly for $n^\eta\le y\le n/(\lfloor(\log n)^{D_0}\rfloor+1)$.

**Proof idea:** Expand the Legendre floors at fixed frequencies and apply derivative
estimates to the resulting reciprocal phases over primes. Smooth the jumps and bound
the neighborhoods of digit boundaries. On the terminal range count fixed
progressions directly, retaining the centered harmonic sum (6.1).

### B8.82 Support above the critical prime scale (JVR.7)

**Plain statement:** For $\rho>1/2$ and $0\le\lambda<c$ fixed, either Brown neighbor
has at least $(\rho(c-\lambda)/b-o(1))n^b/\log n$ selected primes above
$\lambda n^b$.

**Proof idea:** Compare the available selected weight with the capacity of the
opposite side. Give the chosen side the heaviest possible blocks for its count. The
secondary term from JVR.6 and Stirling’s formula fix the cutoff $c n^b$.

### B8.83 Sharpness for approximate logarithmic balance (JVR.8)

**Plain statement:** The leading constant in JVR.7 is attained in the relaxation
$\log A=\log B=L/2+o(n)$, even with an unbounded quotient of the larger by the
smaller factor.

**Proof idea:** Take the selected blocks above a slightly raised cutoff for one
factor. The shift tends to zero slowly enough to dominate the tail error. The prime
count at this sublinear scale has density $\rho$, giving the other factor the
limiting minimum.

### B8.84 Nine residue cells out of sixteen (JVR.9)

**Plain statement:** For selector (S), $b=1/9$ and
$c=C_\ast=\exp(\gamma-\pi/6-(\log2)/3+8/9)$, with Euler’s constant $\gamma$. The
coefficient above $\lambda n^{1/9}$ in JVR.7 is $81(C_\ast-\lambda)/16$ for
$0\le\lambda<C_\ast$.

**Proof idea:** There are three prime classes and three valuation residues. Evaluate
the omitted multiples of four in the harmonic sum using the digamma identities of
§9. Insert the resulting $\kappa$ into the tail bound.

### B8.85 Stability at a bounded support excess (JVR.10)

**Plain statement:** For $\log D=\log E=L/2+o(n)$ and $\limsup\Delta_n\le\epsilon$
with fixed $\epsilon\ge0$, one has
$\limsup\log(az)/n\le2\rho\operatorname{arcosh}(1+\epsilon/2)$.

**Proof idea:** The two exchanged weights agree up to $o(n)$. To minimize the count
cost for a fixed weight exchange, fill the two adjacent bands at the cutoff. Their
limiting counts give the hyperbolic cosine inequality.

### B8.86 Realizing the exchange bound (JVR.11)

**Plain statement:** For each fixed $x\ge0$ some coprime splits with the balance in
JVR.10 satisfy $\log(az)/n\to2x$ and $\Delta_n\to2\cosh(x/\rho)-2$.

**Proof idea:** Exchange the selected blocks immediately below and above $X$. Choose
the outer endpoints $Xe^{-x/\rho}$ and $Xe^{x/\rho}$. The normalized weights agree
while the difference of counts attains the stated cost.

### B8.87 Reconstruction from the dyadic block (JVR.12)

**Plain statement:** For Brown neighbors satisfying JVR.10, if
$\rho\operatorname{arcosh}(1+\epsilon/2)<(\log2)/2$ and $1+\epsilon<2^{1/\rho}$,
eventually $D$ is even and the signed correction is unique modulo $2^{v_2(N)}$
within the bounds of §15.

**Proof idea:** Putting two on the opposite side would cost too many selected primes
by JVR.7. Thus the exchanged factors are odd and give a rational congruence with odd
denominator. JVR.10 makes the determinant of two candidates smaller than the dyadic
modulus.

### B8.88 A terminal squareclass at minimum support (JVR.13)

**Plain statement:** For (S) under JVR.10 with $\epsilon=0$, the logarithms of the
squarefree parts of $D,E$ divided by $n$ tend to $(\log2)/4,3(\log2)/4$
respectively. For fixed excess, each deviation in the limit superior is bounded by
$\rho\operatorname{arcosh}(1+\epsilon/2)$.

**Proof idea:** Count terminal odd valuations by progression and convert counts to
logarithms. The reference split puts the class one modulo eight on the first side
apart from an initial segment. The log change from moving blocks is bounded by the
larger exchanged weight.

### B8.89 Sparse squarefree parts force more support (JVR.14)

**Plain statement:** For (S), logarithmically balanced splits with
$\log\operatorname{sf}(D)\le n^{\alpha+o(1)}$, $0\le\alpha\le1$, have selected
support exponent at least $\max(1-8\alpha/3,(3-2\alpha)/9)$ in the limit. This bound
is sharp for the relaxation.

**Proof idea:** Odd-valuation cells have an extra count ceiling from the squarefree
part. Apply the capacity inequality separately to the selected and unselected cells.
Use JVR.4 to attain the two linear boundary pieces.

### B8.90 A larger simultaneous congruence range (JVR.15)

**Plain statement:** For $M(y)=\mathrm{lcm}(1,\ldots,y)$ and fixed $b>0$, the
Davenport constant of its unit group is $O(n^{b/2})$ for $y\to\infty$ up to
$c_b\log n\log\log n/\log\log\log n$ with a sufficiently small fixed $c_b>0$.

**Proof idea:** Use the upper-bound sieve on primes with a specified prime divisor
of their predecessor. This bounds the logarithm of the unit group exponent by
$O(y\log\log y/\log y)$. The finite abelian group bound (17.1) then gives the
claimed range, including $\lfloor\log n\sqrt{\log\log n}\rfloor$.

### B8.91 Sharp exchanges matching all small gap tests (JVR.16)

**Plain statement:** The splits of JVR.11 can have $E/D\to\infty$, $M(y)\mid D$ and
$E\equiv1\bmod M(y)$ throughout the range of JVR.15. Thus every gap congruence up to
$y$ can hold without adjacency.

**Proof idea:** Start with a slightly smaller cutoff to ensure a positive
logarithmic margin. On the other side keep identity-product subsequences and move
the short remainder. Its total weight and count cost vanish on the required scales.

### B8.92 Reconstruction from a fixed prime prefix (JVR.17)

**Plain statement:** For every fixed $C\ge1$, if $k_S(D)\le C\rho X/\log X$ at a
Brown index, sufficiently late signed corrections are uniquely recoverable using the
complete prime-power blocks up to some fixed prime bound depending on $C$ and the
selector.

**Proof idea:** Use their product $M$ and scale both coordinates by $g=\gcd(M,a)$ to
handle omitted blocks. The determinant test requires $M>2(GH)^2$ for bounds $g\le G$
and $a,z\le H$. Stability and the fixed forbidden-prime bound control both costs,
while the available prefix weight grows without bound.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.Correction.unique`](../lean/drafts/SupportPrefix.lean) — Scaled determinant test. The omitted factor is handled by prefix_congruence and the slope by Correction.recover.

### B8.93 Exchange cost for a polynomial support bound (JVR.18)

**Plain statement:** For $\log D,\log E=L/2+o(L)$ and $k_S(D)\le n^{s+o(1)}$,
$b\le s\le1$, each of $\log a/L,\log z/L$ has upper limit at most $\rho(s-b)$.
Uniformity requires common vanishing errors.

**Proof idea:** Above $n^{s+\delta}$ the moved weight is negligible. The selected
blocks from $X$ to that scale have known mass, and the denominator uses only those
and the negligible tail. Balance transfers the estimate to the numerator. For $s=1$
use the full reference side.

### B8.94 Two reconstruction scales for consecutive factors (JVR.19)

**Plain statement:** For Brown neighbors in JVR.18, full reference modular recovery
applies for $s<1-3/(8\rho)$ and real continued fractions for $s<1-1/(4\rho)$.

**Proof idea:** In the modular test take $M=U$ and allow the whole numerator as
omitted factor. For the real test the exact equation gives $0<|\sqrt{V/U}-z/a|<1/U$.
The two precision costs are respectively the fourth and second powers of the height
bound.

### B8.95 Moving joint residue law (JVR.20)

**Plain statement:** For $n<m$ with $m/n\to r<\infty$, the two valuations modulo
fixed $h$ on prime power-coordinate bands obey the independent digit laws of §22. At
irrational $r$ the pair is uniform. At reduced $r=A/B$ digit $j$ is uniform for
$jx<\chi$ and follows the line $(Bt,At)$ on the torus for $jx>\chi$, with
$x=\log p/\log n$ and $\chi=\lim\log(1+|Bm-An|)/\log n$ along a subsequence.

**Proof idea:** Separate the reciprocal-power phases of each fixed Fourier frequency
on closed subbands away from the listed breakpoints. A surviving growing phase has a
unique dominant derivative scale, also after differencing. Estimate the prime sums
as in §6, identify the surviving characters and discard bands of vanishing width.
The weight is $\log p/(p\log n)$ within a fixed reduced progression.

### B8.96 Spacing at minimum support (JVR.21)

**Plain statement:** If both Brown indices $n<m$ have a neighbor with (S) exponent
$1/9+o(1)$, then $\liminf m/n\ge7/5$. Convergence to $7/5$ requires
$\log(1+|5m-7n|)/\log n\to1$.

**Proof idea:** Use the joint law to bound common reference weight, allowing for
rational resonances. The exchange bound loses vanishing weight at the minimum.
Compare with the full-valuation difference bound, retaining the positive one-floor
gain at the boundary ratio.

### B8.97 A gap restriction for larger supports (JVR.22)

**Plain statement:** For (S) and $m/n\to1$ through Brown pairs with chosen support
exponents bounded above by $s,s'$ up to vanishing errors,
$(s+s')/2\ge2/9+(1-\max(\chi,1/9))/8$ whenever $\chi=\lim\log(1+m-n)/\log n$ exists.

**Proof idea:** Above the discrepancy exponent the residue pairs lie on the
diagonal. Integrate their extra common mass, allowing for the initial segment
counted already. Subtract the exchange costs in JVR.18 and compare with the
signed-root difference.
