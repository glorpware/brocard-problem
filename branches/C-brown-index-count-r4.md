# C9 — Counting Brown indices by prime-power packing

All logarithms in this note are natural. The input is the user's *Counting
Brown indices* brief, reconstructed at base
`1b9187c444631a7887f18b80a284ffe490832830`. Its proposed proof is audited here;
the missing checkpoint is not treated as an ancestor or as verified evidence.
See [provenance and verification](../docs/research/brown-packing-r4-handoff.md).

## Statement and scope

Let

\[
B(X)=\#\{n\in\mathbb Z_{>0}:n\le X,\ n!+1\text{ is a square}\}.
\]

The written result is the unconditional bound

\[
B(X)=O((1+\log X)^3),\qquad X\ge1.
\]

More explicitly, for every integer \(N\ge64\) and integer
\(0\le H\le N/(10\log(2N))\), the **closed** interval \([N,N+H]\)
contains at most \(4\log N\) Brown indices. The proof uses neither abc nor
GRH, a finite Brocard search, a prime-distribution theorem, or any claim
missing from the selected base. The evidence status and independent reviews
are recorded in the handoff and claim register. Lean references accompany each result.

### C9.1 Signed roots, agreements, and squared common divisors

**Plain statement:** Fix integers \(4\le N\le i<j\). For each Brown index
\(k\), let \(m_k>0\) satisfy \(m_k^2=k!+1\), and put
\(a_k=(m_k-1)/2\). The two integers \(a_k,-a_k-1\) solve
\(x(x+1)=k!/4\). Relative to \(T=N!/4\), each full prime-power divisor
\(q_p=p^{v_p(T)}\) divides exactly one of \(x,x+1\). Either root may be
used, and their assignments are complementary. The product of the blocks
on which two chosen roots agree divides their nonzero difference.

**Proof idea:** Adjacent integers are coprime, so a whole prime-power block
must go to one side. Agreement gives the same residue, either 0 or -1,
modulo that block. Distinct factorial values give distinct integer roots.

For \(k\ge4\), \(m_k\) is odd and \(a_k\ge2\), so these are indeed
integer roots. Their product identity follows from
\((m_k-1)(m_k+1)=k!\). The divisibility \(T\mid k!/4\) follows because
\(N!\mid k!\). For a chosen root \(x_k\), define

\[
s_k(p)=\begin{cases}+1&q_p\mid x_k,\\-1&q_p\mid x_k+1.\end{cases}
\]

Both alternatives cannot hold, since \(q_p>1\). If \(x_i=x_j\), their
polynomial values coincide and hence \(i!=j!\), impossible for
\(4\le i<j\). Thus, with

\[
G_{ij}=\prod_{s_i(p)=s_j(p)}q_p,
\]

pairwise coprimality of the blocks gives
\(G_{ij}\mid x_i-x_j\), and \(G_{ij}\le|x_i-x_j|\). The integer roots
must be distinct; encoded rows do not need to be assumed distinct.

**Independent squared-divisor derivation.** If signed integers \(u,v\)
satisfy \(u(u+1)=i!/4\), \(v(v+1)=j!/4\), and \(R=j!/i!>1\), then

\[
Ru-v=v^2-Ru^2.
\]

Consequently \(\gcd(u,v)^2\mid Ru-v\). If \(Ru-v=0\), substitution
in the product identity gives \(R(R-1)u^2=0\), impossible since \(u\ne0\).
For the positive roots \(a=a_i,b=a_j\), define
\(F=Ra-b>0\), \(J=Ra+b+1>0\). Positivity of \(F\) follows from the
strict increase of \(t(t+1)\) for \(t\ge0\) and
\((Ra)(Ra+1)>Ra(a+1)=b(b+1)\). The four choices give

| Roots \((u,v)\) | Nonzero multiple whose absolute value bounds \(\gcd(u,v)^2\) |
| --- | --- |
| \((a,b)\) | \(F\) |
| \((-a-1,-b-1)\) | \(F+R-1\) |
| \((a,-b-1)\) | \(J\) |
| \((-a-1,b)\) | \(J+R-1\) |

Each intersection of the corresponding two full-block partitions divides
the relevant gcd. All four gcd squares are therefore at most
\(R(a+1)+b\). These identities are an independent arithmetic check; the
counting proof only needs the simpler agreement divisibility.

**Lean:** [`Brocard.Analytic.four_root_choices`](../lean/Brocard/Analytic/FourRootChoices.lean) recovers the two signed roots from each solution and proves the common upper bound for all four pairs.

### C9.2 Weighted sign packing with one aligned coordinate

**Plain statement:** Let \(K\) sign vectors have positive coordinate weights
\(w_p\) of total \(M\), one coordinate of weight \(w\) equal in every
row, and pairwise weighted inner products at most \(E<w\). Then

\[
K\le\frac{M-E}{w-E}.
\tag{1}
\]

This includes \(K=0\). For odd \(K>1\), the sharper necessary bound is
\(K\le(M-w)/(w-E)\).

**Proof idea:** Expand the squared norm of the sum of the weighted rows.
The aligned coordinate contributes \(K^2w\); pairwise upper bounds control
the same norm from above.

For \(v_i=(\sqrt{w_p}s_i(p))_p\),

\[
K^2w\le\left\|\sum_i v_i\right\|^2
=KM+\sum_{i\ne j}\langle v_i,v_j\rangle
\le KM+K(K-1)E.
\tag{2}
\]

For \(K>0\), division and rearrangement give (1). For \(K=0\), (1)
holds since \(M\ge w>E\). When \(K\) is odd, each other coordinate has
an odd integer sum and hence contributes at least its weight. Replacing
the lower bound in (2) by \(K^2w+M-w\), and factoring out \(K-1>0\),
gives the sharper assertion. Equivalently, for every \(K\),

\[
K(K-1)(M-E)\le4\lfloor K^2/4\rfloor(M-w).
\]

This is a statement about arbitrary weighted sign arrays; its proof does
not assume that a Brown index exists in the interval.

**Lean:** [`Brocard.Analytic.SignPacking.cut_bound`](../lean/Brocard/Analytic/SignCutBound.lean) also gives the floor bound for the number of cuts.

### C9.3 The Brown window bound and global cubic logarithm

**Plain statement:** For integers \(N\ge64\) and
\(0\le H\le N/(10\log(2N))\), at most \(4\log N\) Brown indices lie
in \([N,N+H]\). For real \(X\ge64\), putting
\(J=\lfloor\log_2 X\rfloor\) gives the explicit bound

\[
B(X)\le63+28\log2\sum_{j=6}^{J}(j+1)^2.
\tag{3}
\]

In particular \(B(X)=O((1+\log X)^3)\) for \(X\ge1\).

**Proof idea:** Normalize the sign of each root so that the base power of
two divides it. Agreement divisibility bounds each pairwise inner product.
The aligned dyadic coordinate then bounds the number of rows. Cover each
dyadic shell by explicitly specified integer blocks and sum.

Fix the **same** values

\[
T=N!/4,\quad M=\log T,\quad q_p=p^{v_p(T)},\quad
w_p=\log q_p,\quad D=H\log(2N)
\]

throughout the window. Since exactly one of \(a_i,a_i+1\) is even,
choose \(x_i=a_i\) if \(q_2\mid a_i\), and \(x_i=-a_i-1\)
otherwise. Then \(q_2\mid x_i\) in both cases, so the dyadic signs agree.

The height bound must cover the negative representative. For
\(F_i=i!/4\ge6\),

\[
|x_i|\le a_i+1\le\sqrt{F_i}+1\le2\sqrt{F_i}.
\]

Our hypothesis implies \(N+H\le2N\), and hence
\(F_i/T=i!/N!\le(2N)^H=e^D\). For two distinct indices, C9.1 gives

\[
\begin{aligned}
\sum_{p\mid T}w_p s_i(p)s_j(p)
 &=2\log G_{ij}-M\\
 &\le2\log|x_i-x_j|-M\\
 &\le2\log(4\sqrt T\,e^{D/2})-M\\
 &=D+4\log2=:E.
\end{aligned}
\tag{4}
\]

The factor 4 in the difference estimate accounts for **both** signed
representatives. No positive-root-only height estimate is used.

Legendre's identity gives
\(w_2=(N-s_2(N)-2)\log2\). To check constants for every \(N\ge64\),
let \(2^j\le N<2^{j+1}\), so \(j\ge6\) and
\(s_2(N)+2\le j+3\le2^{j-2}\le N/4\). The middle inequality holds
at \(j=6\) and persists by induction. Since \(\log2>2/3\),

\[
w_2\ge(3N/4)\log2\ge N/2.
\]

Also \(D\le N/10\), and \(\log2<1\) gives
\(E\le N/10+4\le N/4\) for \(N\ge64\). Finally
\(M\le N\log N\). C9.2 therefore gives

\[
K\le\frac{M-E}{w_2-E}\le\frac{M}{N/4}\le4\log N.
\]

For an empty window \(K=0\), no division by \(K\) is performed.

**Actual integer blocks.** For each \(j\ge6\), let

\[
A_j=2^j,\qquad h_j=\left\lfloor\frac{2^j}{7(j+1)}\right\rfloor,
\qquad L_j=h_j+1.
\]

Partition the integer shell \([A_j,2A_j-1]\) into the nonempty blocks

\[
[A_j+rL_j,\ \min(A_j+(r+1)L_j-1,2A_j-1)]
\]

for \(0\le r<\lceil A_j/L_j\rceil\). A block with first integer
\(N\) has span \(H\le h_j\), including a possibly shorter last block.
Since \(10\log2<7\) and \(t/\log(2t)\) is increasing for \(t\ge64\),

\[
h_j\le\frac{A_j}{7(j+1)}
\le\frac{A_j}{10\log(2A_j)}
\le\frac{N}{10\log(2N)}.
\]

Because \(L_j>A_j/[7(j+1)]\), the number of blocks is at most
\(7(j+1)\). Each contains at most
\(4\log N\le4(j+1)\log2\) solutions. The shell bound is thus
\(28\log2\,(j+1)^2\). Truncate the final shell at \(\lfloor X\rfloor\),
which cannot increase its count, and bound the positive indices below 64
by 63. This proves (3). For \(1\le X<64\), the trivial bound completes
the big-O statement.

The elementary logarithm constants can be checked without decimal
rounding: \(\log2=2\sum_{r\ge0}(1/3)^{2r+1}/(2r+1)>2/3\), while
the positive exponential series gives \(e^{7/10}>2\), so
\(10\log2<7\).

**Lean:** [`Brocard.Analytic.quadratic_slab_count`](../lean/Brocard/Analytic/QuadraticSlabCount.lean) proves the displayed bound and allows 16 in place of 28 by using the stronger local estimate.

## Main objection and what the theorem does not imply

The strongest objection tested is that the full prime-power mass might
have been counted twice, or that sign normalization might spoil the real
height. Equation (4) uses exactly one full block per prime, whose logarithms
sum to \(\log(N!/4)\); each product actually divides a nonzero integer.
The separate gcd-square identity and all four signed intersections check
the arithmetic independently. The height includes \(-a_i-1\).

This is a larger-sieve/Vandermonde phenomenon: alignment at one large
prime-power coordinate supplies a surplus beyond the balanced two-class
threshold. It does not require random or independent signs.

A cubic logarithmic count allows an infinite solution set. For example,
\(\{2^r:r\ge1\}\) is infinite and has only \(O(\log X)\) members up to
\(X\). Even the window bound is compatible with at most one exceptional
index in each sufficiently separated window. At \(K=1\), (2) reduces
to \(w_2\le M\) and imposes no exclusion. A finiteness proof needs a new
single-index obstruction, or a theorem forcing every sufficiently large
solution to generate more solutions in one admissible window than this
bound permits. The argument supplies neither. Exact Pell coefficients,
finite-search coverage above the published range, and unconditional
classification therefore remain separate problems.

### C9.6 Lean common-divisor identity

**Plain statement:** For integers \(g,u,v,R\), if \(g\mid u\), \(g\mid v\)
and \(v(v+1)=Ru(u+1)\), then \(g^2\mid Ru-v\).

**Proof idea:** Write \(u=ga,v=gb\) and rearrange the polynomial identity.

**Lean:** `Brocard.Analytic.common_factor_sq_dvd_scaled_difference` passed the pinned build and axiom audit.
It does not formalize the arithmetic-to-counting argument.
