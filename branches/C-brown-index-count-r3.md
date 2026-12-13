# Counting Brown indices by signed factorial blocks

All logarithms are natural. This manuscript is reconstructed from the research
brief supplied on 2026-12-10; the two proposed counting notes and their four
named Lean modules were absent at the selected GitHub base
`1b9187c444631a7887f18b80a284ffe490832830`.
The current evidence and review record is in
`docs/research/brown-packing-2026-12-10/verification.md`.
No assertion below uses abc, GRH, or the project's announcement hypotheses.

Write
\[
B(X)=\#\{1\le n\le X:n!+1\text{ is an integer square}\}.
\]
The main conclusion is the unconditional written deduction
\[
 B(X)=O((1+\log X)^3).
\]
This is a counting result: unconditional finiteness and the exact list remain
open. The proof is given in full below, independently of any finite search.
The stronger fixed-polynomial statement is treated separately in
`C-polynomial-factorial-count-r3.md`.

### C5.40 Signed arithmetic and the four intersections

Plain statement: Suppose integers \(u,v,R\) satisfy
\(v(v+1)=Ru(u+1)\). Every integer \(g\) dividing both \(u\) and \(v\)
satisfies \(g^2\mid Ru-v\). If \(R>1\) and \(u\ne0\), then
\(Ru-v\ne0\). For Brown indices \(4\le i<j\), this applies to either
signed representative of each split of \(i!/4\) and \(j!/4\).

Proof idea: Expanding the quadratic relation gives the exact identity
\[
 Ru-v=v^2-Ru^2.                                      \tag{1}
\]
Both terms on the right are divisible by \(g^2\). If \(Ru=v\), substitution
into the original relation gives \(R(R-1)u^2=0\), a contradiction.

At a Brown index \(i\ge4\), take the positive square root \(m_i\), put
\(a_i=(m_i-1)/2\), and observe that
\[
 a_i(a_i+1)=i!/4,
 \qquad x_i\in\{a_i,-a_i-1\}
 \quad\Longrightarrow\quad x_i(x_i+1)=i!/4.           \tag{2}
\]
The integer representatives at different indices are distinct: equality would
force equality of their factorials, which are strictly increasing for indices
at least two. This assertion concerns the integers, not their binary encodings.

For \(i<j\), write \(R=j!/i!\), \(a=a_i,b=a+1,c=a_j,d=c+1\).
The four positive gcds square-divide the following positive integers:

| Common side | Divisible integer |
|---|---|
| \(\gcd(a,c)^2\) | \(Ra-c\) |
| \(\gcd(a,d)^2\) | \(Ra+d\) |
| \(\gcd(b,c)^2\) | \(Rb+c\) |
| \(\gcd(b,d)^2\) | \(Rb-d\) |

For example, \(Ra>c\): the increasing function \(t(t+1)\) at \(Ra\)
exceeds its value at \(c\) by \(R(R-1)a^2>0\). Also \(Rb>Ra>c\)
and these are integers, so \(Rb\ge c+2>d\). The largest displayed integer
is \(Rb+c\). Every common product of complete prime-power blocks of a base
factorial is a divisor of the corresponding gcd, and therefore its square is
at most \(Rb+c\). In particular, with \(F=i!/4\), each of the four
intersections has logarithm at most
\(\frac14\log F+\frac12\log R+O(1)\).

For a sharper check, put \(g_{00}=\gcd(a,c)\), \(g_{01}=\gcd(a,d)\),
\(g_{10}=\gcd(b,c)\), \(g_{11}=\gcd(b,d)\). Their prime supports are
disjoint and their product is \(i!/4\). Allocating the extra factorial powers
in \(R\) to the later factors gives coprime \(r,s>0\), \(rs=R\), with
\(c=r g_{00}g_{10}\), \(d=s g_{01}g_{11}\). Then respectively
\(g_{00}^2r,g_{01}^2s,g_{10}^2r,g_{11}^2s\) divide the four displayed
integers. These refinements are auxiliary checks, not inputs to C5.42.

**Lean:** [`Brocard.Analytic.signed_divisor_square`](../lean/Brocard/Analytic/FactorialPairGcdR3.lean) keeps the two extra hypotheses on the nonvanishing conclusion alone. [C9.1](C-brown-index-count-r4.md) applies the result to all four orientations.

### C5.41 Weighted sign packing with an aligned coordinate

Plain statement: Let \(K\ge0\) sign vectors have finitely many nonnegative
coordinate weights \(w_p\), total weight \(M\), and one coordinate of weight
\(w\) aligned across all rows. If every pair of distinct row indices has weighted inner product
at most \(E<w\), then for \(K\ge1\)
\[
 K\le\frac{M-E}{w-E}.                               \tag{3}
\]
More precisely, setting \(T_0=M-w\), \(\delta=w-E>0\), one has
\[
 K(K-1)(M-E)\le4\lfloor K^2/4\rfloor T_0,             \tag{4}
\]
including \(K=0,1\). Thus even \(K\ge2\) obey
\((K-1)\delta\le T_0\), and odd \(K\ge3\) obey \(K\delta\le T_0\).

Proof idea: Write \(s_i(p)\in\{-1,1\}\). Expanding a squared norm gives
\[
 K^2w\le\sum_p w_p\left(\sum_i s_i(p)\right)^2
 =KM+2\sum_{i<j}\sum_p w_p s_i(p)s_j(p)
 \le KM+K(K-1)E.                                    \tag{5}
\]
For \(K>0\), division and rearrangement prove (3). When \(K=0\), no
division is performed. If \(K\) is odd, every coordinate sum is an odd
integer, so the lower bound in (5) improves to \(K^2w+T_0\). This proves
the parity statements; for the odd statement dividing by \(K-1\) requires
\(K\ge3\). Equivalently, at any coordinate at most \(\lfloor K^2/4\rfloor\)
unordered pairs disagree, while each pair has disagreement weight at least
\((M-E)/2\). Double counting proves (4) directly.

The sharp universal integer cap from only \(M,w,E\) is
\[
 K\le\max\left\{1,
 2\left\lfloor\frac{M-E}{2(w-E)}\right\rfloor\right\}. \tag{6}
\]
To see sharpness when the residual weights and dimension can vary, use one
coordinate for every subset of \(\{1,\ldots,K\}\) of size \(\lfloor K/2\rfloor\),
give them equal total weight \(T_0\), and put plus signs precisely on the
subset. Add the aligned coordinate. Each off-diagonal product is
\(w-T_0/(K-1)\) for even \(K\), and \(w-T_0/K\) for odd \(K\).
This realizes the cap (or a singleton when the cap is one). Fixed individual
weights or fixed dimension can impose additional restrictions.

**Lean:** [`Brocard.Analytic.SignPacking.sharp_bound`](../lean/Brocard/Analytic/SharpPacking.lean) proves (3), (4) and the integer cap. The same file proves `packing_cap_attained` by giving equal weight to all permutations of a balanced column, with a separate construction for one row.

### C5.42 An explicit uniform Brown-window theorem

Plain statement: For integers
\[
 N\ge64,\qquad 0\le H\le\frac{N}{10\log(2N)},
\]
the number \(K\) of Brown indices in the closed interval \([N,N+H]\)
satisfies \(K\le4\log N-1<4\log N\). A stronger parameterized statement
holds for every \(0\le H\le N\): with
\[
 T=N!/4,\quad M=\log T,\quad D=H\log(2N),\quad
 E=D+4\log2,\quad w_2=(N-s_2(N)-2)\log2,
\]
one has \(K\le(M-E)/(w_2-E)\) whenever \(E<w_2\) and \(K>0\).
Here \(s_2(N)\) is the binary digit sum. An empty family satisfies the
explicit bound without any division.

Proof idea: **One common modulus.** Freeze \(T=N!/4\) for the entire window.
For each prime \(p\mid T\), put \(q_p=p^{v_p(T)}\), \(w_p=\log q_p\).
Then \(\sum_p w_p=M\). Every Brown index \(i\) in the window satisfies
\(T\mid i!/4=x_i(x_i+1)\). Consecutive integers are coprime, so each full
\(q_p\) divides exactly one of \(x_i,x_i+1\).

**Dyadic orientation.** Since \(q_2\ge2\), exactly one choice in (2) is
divisible by \(q_2\); choose that signed integer. Give a row sign \(+1\)
when \(q_p\mid x_i\), and \(-1\) when \(q_p\mid x_i+1\).
The dyadic signs are all \(+1\). Both root signs are included in the height
bound below, so orientation does not assume preservation of an earlier bound.

**Difference divisibility and nonvanishing.** For distinct indices \(i,j\),
\(x_i\ne x_j\) by (2). If their signs agree at \(p\), then both integers
are congruent to the same one of \(0,-1\pmod{q_p}\). The relatively coprime
product
\[
 Q_{ij}=\prod_{s_i(p)=s_j(p)}q_p
\]
therefore divides the nonzero integer \(x_i-x_j\), so
\[
 \sum_p w_p s_i(p)s_j(p)
 =2\log Q_{ij}-M\le2\log|x_i-x_j|-M.                 \tag{7}
\]
No assertion of injectivity of the sign rows is needed. In fact at base
\(N=5\), the actual Brown indices 5 and 7 have the same positive row
against \(5!/4=30\): representatives 5 and 35 both select the block 5.

For an independent valuation check, when \(i<j\), \(R=j!/i!\), one has
\[
 (x_i-x_j)(x_i+x_j+1)=(i!/4)(1-R).
\]
For \(p\mid T\), the two left factors cannot both be divisible by \(p\):
their sum is \(2x_i+1\), whose square is \(i!+1\), a unit at \(p\).
Thus equal assignments put the whole valuation
\(v_p(i!/4)+v_p(R-1)\) in the difference; unequal assignments put it in
the other factor. This includes \(p=2\). Equation (1) separately checks
all four common-side intersections.

**Signed heights.** Put \(F_i=i!/4\). Since \(a_i\le\sqrt{F_i}\),
both choices in (2) have absolute value at most \(\sqrt{F_i}+1\).
For \(H\le N\),
\[
 F_i\le T(2N)^H=T e^D,
 \qquad |x_i|\le2\sqrt T e^{D/2},
\]
where \(T\ge1\) was used in the last inequality. Therefore
\[
 |x_i-x_j|\le4\sqrt T e^{D/2},\qquad
 2\log|x_i-x_j|-M\le D+4\log2=E.                    \tag{8}
\]
This establishes the error term with a bound valid for negative representatives.
C5.41 now gives the parameterized statement.

**Uniform constants.** Legendre's formula gives
\(v_2(N!)=N-s_2(N)\). Since \(s_2(N)\le\log_2N+1\),
\[
 w_2\ge N\log2-\log N-3\log2\ge N/2 \quad(N\ge64).
\]
For the last inequality the difference is increasing on \([64,\infty)\)
and at 64 equals \(55\log2-32>0\); \(\log2>2/3\) proves both facts.
Also \(M\le N\log N\), and on the narrower explicit window
\[
 E\le N/10+4\log2\le N/4.
\]
For a nonempty family, the function
\((N\log N-E)/(N/2-E)\) increases with \(E<N/2\), so
\[
 K\le\frac{M-E}{w_2-E}
 \le\frac{N\log N-E}{N/2-E}
 \le4\log N-1.
\]
This proof does not assume the existence of two solutions in the window.

**Lean:** [`Brocard.Analytic.uniform_brown_window`](../lean/Brocard/Analytic/UniformBrownWindow.lean) checks the general formula and a stronger short-window bound \(K\le2\log N\). For \(N\ge256\) the first five terms in Legendre's sum already give \(v_2(T)\ge9N/10\). Hence \(w_2\ge0.621N\) and \(w_2-E\ge N/2\). The parameterized inequality gives \(K\le2\log N\). Below 256, use \(K\le H+1\), \(\log(2N)\ge\log N\ge4\) and the upper bound on \(H\). The [packing review, §2.2](../docs/reviews/brown-count-packing.md) already derives \(2\log N\) by a different argument using the binary digit sum. The five-term proof above is the one checked in Lean.

### C5.43 Global polylogarithmic counting and its limit

Plain statement: Unconditionally, \(B(X)=O((1+\log X)^3)\) for real \(X\ge1\).
More explicitly, for \(X\ge64\),
\[
 B(X)\le B(63)+\frac{40}{3}
 \bigl(\log^3(2X)-\log^3(128)\bigr)+4\log X-1.        \tag{9}
\]
Replacing \(B(63)\) by 63 makes this independent of any finite enumeration.
The broader window theorem also gives
\[
 B(X)\le\frac{4}{3(\log2)^2}(\log X)^3+O((\log X)^2). \tag{10}
\]
The coefficient in (10) is a valid consequence of using the dyadic coordinate;
it is not asserted to be optimal among all counting arguments.

Proof idea: **Actual dyadic blocks.** Let \(x=\lfloor X\rfloor\),
\(J=\lfloor\log_2x\rfloor\). For each \(6\le j\le J\), set
\[
 Y_j=2^j,\quad h_j=\left\lfloor\frac{Y_j}{10\log(2Y_j)}\right\rfloor,
 \quad\ell_j=h_j+1,
 \quad I_j=[Y_j,\min(2Y_j-1,x)]\cap\mathbb Z.
\]
Write \(r_j=\lceil|I_j|/\ell_j\rceil\). For \(0\le k<r_j\), the
actual block is
\[
 [Y_j+k\ell_j,\min(Y_j+(k+1)\ell_j-1,2Y_j-1,x)]\cap\mathbb Z. \tag{11}
\]
These blocks cover all integers from 64 to \(x\) with no gaps or overlaps.
For a block starting at \(N\), its actual \(H\) is at most \(h_j\), and
\(t/\log(2t)\) increases for \(t\ge64\). Thus C5.42 applies, including
to a truncated final block consisting of just one integer. Since
\[
 r_j<10\log(2Y_j)+1,
 \qquad K_{j,k}\le4\log(2Y_j)-1,
\]
the count in shell \(j\) is \(O((j+1)^2)\), and summing through \(J\)
proves the claimed order. Both the last shell and its last block are handled
by the minima in (11).

**Explicit adaptive bound.** Starting at \(N_0=64\), let
\[
 h_i=\left\lfloor\frac{N_i}{10\log(2N_i)}\right\rfloor,
 \qquad N_{i+1}=N_i+h_i+1.
\]
Let \(t\) be the greatest index with \(N_t\le x\). Use the full blocks
\([N_i,N_{i+1}-1]\) for \(i<t\), and handle \([N_t,x]\) separately,
even when that final block happens to have its full length.
If \(L=\log(2N_i)\), the inequality \(\log(1+u)\ge u-u^2/2\) implies
\[
 \log^3(2N_{i+1})-\log^3(2N_i)
 \ge\frac3{10}L-\frac3{200}.
\]
Multiplication by \(40/3\) gives at least \(4L-1/5\), exceeding the
local cap \(4\log N_i-1\). Sum over full blocks. Their upper boundary is
at most \(x\), and the final block contributes at most \(4\log x-1\).
This proves (9) first for integer \(x\), then for real \(X\) by monotonicity.

**Asymptotic refinement.** Put \(a=\log2\), fix \(0<\theta<a\), and use
\(h(N)=\lfloor\theta N/\log N\rfloor\) after a fixed sufficiently large
initial index. For \(L=\log N\),
\[
 M=NL-N+O(L),\quad w_2=aN+O(L),\quad
 E=\theta N+O_\theta(N/L).
\]
The broader version of C5.42 consequently gives
\(K(N)\le L/(a-\theta)+O_\theta(1)\). With \(N'=N+h(N)+1\),
\[
 (\log N')^3-(\log N)^3=3\theta L+O_\theta(1),\qquad
 (\log N')^2-(\log N)^2=2\theta+O_\theta(1/L).
\]
The second identity bounds the number of blocks by \(O_\theta((\log X)^2)\);
the first telescopes the leading count. The last block costs \(O_\theta(\log X)\).
Hence the coefficient is \(1/(3\theta(a-\theta))\). Choosing \(\theta=a/2\)
proves (10), with the accumulated error \(O((\log X)^2)\).

## Relation to the published counting benchmark

C5.1 records Bui, Pratt and Zaharescu, *Power savings for counting solutions
to polynomial-factorial equations*, Advances in Mathematics 422 (2023),
109021, DOI [10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021).
Theorem 1.1 counts indices in \([N,2N)\) for every fixed integral polynomial
of degree at least two and fixed nonzero integral multiplier; Remark 1.4 gives
\(12\sqrt2-16+\varepsilon\). The primary theorem statement was checked in
the [arXiv text](https://arxiv.org/html/2204.08423v1) and the indexed journal
pages hosted by Oxford. No monicity or squarefreeness hypothesis is present.

The Brown packing estimate is also exactly a specialization of Gallagher,
[*A larger sieve*](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf),
Acta Arithmetica 18 (1971), 77–81, Theorem 1. Include every level \(p^j\mid T\),
each with von Mangoldt weight \(\log p\). There is one occupied residue class
at dyadic levels and at most two at the other levels. The two sieve sums are
\(M\) and \((M+w_2)/2\), while the signed interval diameter has logarithm
at most \((M+E)/2\). Gallagher's ratio is exactly (3). The proof here exposes
the divisibility and the sign choices without invoking the sieve theorem.
The literature search is not exhaustive and supports no priority claim.

## Strongest objections tested and what is still missing

The signed height, fixed base modulus, dyadic exponent, empty/singleton case,
and final integer block are explicit above. The actual pair 5,7 shows why
distinct sign rows cannot be assumed at arbitrary scales. If \(E\ge w_2\),
the packing data alone give no dimension-independent upper bound; this is why
the window length matters. Synthetic balanced sign matrices attain the sharp
abstract cap, so that cap cannot itself exclude an isolated row.

An infinite set can have this count: for example \(\{2^{k^2}:k\ge1\}\)
has only \(O(\sqrt{\log X})\) members through \(X\). It is an illustration
about counting, not a proposed set of Brown indices. To deduce finiteness one
still needs a pointwise eventual obstruction, a bound for the largest index,
or a theorem forcing an unbounded family to have more than polylogarithmic
growth. In the factorial Pell formulation, the prescribed coefficient is
still an equality requirement; divisibility or a return in a larger order
does not establish or exclude that equality. This investigation does not
close the missing finite interval below the separately claimed adjacent-pair
cutoff, and it does not import the checkpoint's missing claims as verified facts.
