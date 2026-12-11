# Independent AI review of C5.48 and C5.49

## Scope, identity, and verdicts

This is an independent mathematical review by an AI reviewer, not a human referee report or a formal proof-assistant verification. I first read the target manuscript and both specified input manuscripts. I did not read author reports, previous review verdicts, or files under docs/research.

The supplied GitHub baseline is 1b9187c444631a7887f18b80a284ffe490832830. The reviewed target is /workspace/scratch/ab24ff1f659c/brown-packing/branches/C-brown-packing-refinements.md.

The exact SHA256 of the reviewed final manuscript is:

    b92562750e0bc99490c46aa2e91c29004dc57e776534d116797e00143e44abb2

The two input manuscripts have these SHA256 hashes:

| Input | SHA256 |
|---|---|
| branches/C-brown-index-count-r3.md | 7e2c42be06efdf14c0670b98e972a281ab65eb856b169b22df7a43761c3b0053 |
| branches/C-polynomial-factorial-count-r3.md | 3b1af22a5abdea2e1787202e153dbd0a3ca023b1f8e2466eaaf0906b56d671c8 |

| Claim | Verdict | Necessary corrections |
|---|---|---|
| C5.48 | **PASS** | None |
| C5.49 | **PASS** | None |

The verdicts concern the written mathematical deductions in these two claims. They make no claim about priority, exhaustiveness of a literature search, formal verification, or the exact list of Brown indices.

## C5.48: local arithmetic and the conditioning cost

The relied-on part of C5.42 is sound. With the common modulus \(T=N!/4\), each full prime-power block divides exactly one of two consecutive factors \(x_i,x_i+1\). The dyadic orientation chooses a signed representative divisible by the full 2-part. All rows therefore have the same dyadic sign. Distinct indices at the sufficiently large starting threshold give distinct signed integers, since equal signed integers would give equal factorials.

For any pair, the product of the blocks on which its two sign rows agree divides the nonzero difference \(x_i-x_j\). The signed height bound
\[
 |x_i-x_j|\le4\sqrt T\,e^{D/2},
 \qquad D=H\log(2N),
\]
holds for either sign of every representative and all \(0\le H\le N\). It yields the asserted pairwise inner-product bound
\[
 \langle s_i,s_j\rangle_w\le E=D+4\log2.
\]
Restricting to a sign class at 3 does not change this bound or require an arithmetic sign reversal.

Write \(W=w_2+w_3\). In either ternary sign class of size \(k\), the two aligned coordinates contribute \(k^2W\) to the squared norm, irrespective of whether that class has plus or minus signs at 3. Thus
\[
 k^2W\le kM+k(k-1)E.
\]
For \(k>0\) and \(W>E\), division gives
\[
 k\le\frac{M-E}{W-E}.
\]
This is the same norm argument as C5.41, with the total weight of the aligned coordinates replacing the weight of one aligned coordinate.

There are at most two classes, so
\[
 K\le2\frac{M-E}{W-E}.
\]
The factor of two is the entire conditioning cost. There is no additional factor for the already oriented dyadic coordinate. Omitting the factor of two would be unjustified; the manuscript retains it. Empty classes contribute zero, and singleton classes satisfy the norm inequality without any off-diagonal assumption. Since \(W\le M\), the displayed ratio is at least one whenever its denominator is positive.

## C5.48: constants and uniform local asymptotics

For \(L=\log N\), Legendre's formula gives
\[
 w_2=(N-s_2(N)-2)\log2,\qquad
 w_3=\frac{N-s_3(N)}2\log3.
\]
The digit sums are \(O(L)\), so
\[
 W=cN+O(L),\qquad c=\log2+\tfrac12\log3.
\]
The division by 4 affects only the 2-part. In particular, there is no missing correction in \(w_3\). Stirling's estimate gives
\[
 M=\log(N!/4)=NL-N+O(L).
\]

Fix \(\theta\) with \(0<\theta<c\), independent of \(N\) and \(X\). For
\[
 H=\left\lfloor\frac{\theta N}{L}\right\rfloor
\]
we have \(H=\theta N/L+O(1)\), and hence
\[
 E=\theta N+\theta(\log2)\frac NL+O(L)
   =\theta N+O_\theta(N/L).
\]
The last equality uses \(L=O(N/L)\), valid beyond a fixed threshold. Therefore
\[
 W-E=(c-\theta)N+O_\theta(N/L)>0
\]
for all sufficiently large \(N\), and
\[
 \frac{M-E}{W-E}=\frac L{c-\theta}+O_\theta(1).
\]
The denominator error is small enough: its relative size is \(O_\theta(1/L)\), whose effect on a quotient of size \(L\) is only \(O_\theta(1)\).

Consequently the stated local count
\[
 K\le\frac{2L}{c-\theta}+O_\theta(1)
\]
is correct. The threshold may depend on the fixed \(\theta\), which is permissible. The stronger C5.42 range \(H\le N\) is required and is satisfied for these blocks once \(N\) is large; the narrower explicit window in the first part of C5.42 is not being used.

## C5.48: integer blocks and accumulated error

Take an integer starting point \(N_0\) beyond every threshold just specified, and define
\[
 N_{j+1}=N_j+
 \left\lfloor\frac{\theta N_j}{\log N_j}\right\rfloor+1.
\]
The integer intervals \([N_j,N_{j+1}-1]\) cover all subsequent integers without gaps or overlaps. The extra \(+1\) is essential for this statement and is present in the manuscript.

Writing \(L=\log N_j\), the relative increment is
\[
 \frac{N_{j+1}-N_j}{N_j}=\frac\theta L+O(1/N_j),
\]
so
\[
 \log N_{j+1}-L=\frac\theta L+O_\theta(1/L^2).
\]
Expansion then gives exactly the required orders:
\[
 (\log N_{j+1})^3-L^3=3\theta L+O_\theta(1),
\]
\[
 (\log N_{j+1})^2-L^2=2\theta+O_\theta(1/L).
\]
The floor error contributes \(O(L^2/N_j)\) to the cubic increment and \(O(L/N_j)\) to the quadratic increment, both within the displayed errors.

After enlarging the fixed starting threshold, each quadratic increment is at least \(\theta>0\). Thus the number of preceding full blocks up to the final block start is \(O_\theta((\log X)^2)\). The local count can be rewritten as
\[
 K_j\le
 \frac{2}{3\theta(c-\theta)}
 \bigl((\log N_{j+1})^3-(\log N_j)^3\bigr)
 +O_\theta(1).
\]
The cubic terms telescope. The \(O_\theta(1)\) error per block therefore accumulates to \(O_\theta((\log X)^2)\), not to a term of cubic order.

For a completely precise terminal convention, set \(x=\lfloor X\rfloor\), let \(N_r\) be the largest block start not exceeding \(x\), sum the blocks preceding \(N_r\), and handle \([N_r,x]\) separately. The latter interval is bounded by its full parent window and costs \(O_\theta(\log X)\). This also handles the case in which \(x\) is exactly a block endpoint. The finitely many indices below \(N_0\) give a fixed additive constant. Thus
\[
 B(X)\le
 \frac{2}{3\theta(c-\theta)}(\log X)^3
 +O_\theta((\log X)^2)
\]
as \(X\to\infty\), for real as well as integer \(X\).

The denominator \(\theta(c-\theta)\) is maximized at \(\theta=c/2\). This gives precisely
\[
 \frac{2}{3(c/2)(c/2)}=\frac{8}{3c^2}.
\]
Numerically, \(c=1.242453324894000\), and the coefficient is approximately \(1.727462255817899\), versus approximately \(2.775158641340811\) for \(4/[3(\log2)^2]\). It is therefore an actual improvement over the dyadic coefficient. Neither the proof nor the claim asserts optimality.

No issue arises from low indices, absent solution rows, coincident sign rows, parity restrictions, or real endpoints. The proof requires distinct integer representatives, which it has, and does not assume that the sign rows are distinct. This is a counting bound and supplies no finiteness conclusion for Brown indices.

## C5.49: algebra and the uniform good-prime obstruction

Collect the distinct primitive irreducible factors over \(\mathbb Z\):
\[
 P=c\prod_\nu F_\nu^{e_\nu},\qquad c\in\mathbb Z\setminus\{0\}.
\]
Irreducible polynomials over \(\mathbb Q\) are separable in characteristic zero. Thus every root of \(F_\nu\) has multiplicity exactly \(e_\nu\) in \(P\), and the hypothesis is equivalent to \(e_\nu\ge2\) for every factor.

The radical \(F=\prod_\nu F_\nu\) has nonzero discriminant. Consequently
\[
 A=cs\,\operatorname{lc}(F)\operatorname{disc}(F)
\]
is a fixed nonzero integer. Let \(b\) be its largest prime divisor, or set \(b=1\) if it has no prime divisor. For every integer
\[
 n\ge\max\{4,\,2b+1\},
\]
Bertrand's postulate, applied to \(\lfloor n/2\rfloor\), supplies a prime \(p\) with \(n/2<p\le n\). This works for both even and odd \(n\). Such a prime exceeds \(b\), so it avoids the entire fixed exceptional set.

Because \(p\le n<2p\) and \(p^2\ge2p>n\), Legendre's formula gives \(v_p(n!)=1\). Also \(p\nmid s\), and therefore \(v_p(sn!)=1\).

At the selected good prime, the reduction of \(F\) preserves degree and is squarefree. Each factor consequently has squarefree reduction, and distinct factors have coprime reductions. At most one \(F_\nu(x)\) is divisible by \(p\). If none is, \(v_p(P(x))=0\). If one is, and \(P(x)\ne0\), then
\[
 v_p(P(x))=e_\nu v_p(F_\nu(x))\ge2.
\]
Neither valuation is one. If \(P(x)=0\), the original equation already fails because \(s n!\ne0\). Thus all indices above the fixed threshold are excluded, uniformly in the integer witness \(x\).

The argument allows negative coefficients, negative multipliers, nonmonic factors, nonreal roots, and different multiplicities with greatest common divisor one. If the radical has degree one, its discriminant is one under the usual convention, and the same proof applies. Whether index zero is included by convention has no effect on an eventual exclusion.

The example \(X^2(X-1)^3\) is valid: its root multiplicities are 2 and 3, so it cannot be a nontrivial scalar polynomial power, while the valuation obstruction still applies. The statement about the converse is also correct. For example, \(P=X^2+1\), \(s=1\), has only simple complex roots but has no solution for \(n\ge3\), since it has no root modulo 3.

## Optional simplification of C5.49

The discriminant and pairwise-coprimality restrictions are sufficient but unnecessary here. For a prime avoiding \(cs\), and for a putative solution, one already has
\[
 v_p(P(x))=\sum_\nu e_\nu v_p(F_\nu(x)).
\]
Each summand is nonnegative and is either zero or at least two. Their sum therefore cannot equal one, even if several factors are simultaneously divisible by \(p\).

Accordingly, the proof could avoid only the primes dividing \(cs\), and the same Bertrand argument would give a threshold using the largest prime divisor of \(|cs|\). This is an optional shortening and strengthening of the proof, not a necessary correction. Writing “distinct” before “primitive irreducible integral polynomials” would also make the collected-factor convention explicit, but the intended convention is standard and is explicit in the input note.

## Final assessment

Both claimed deductions pass. All displayed leading constants, conditioning costs, positivity requirements, fixed-parameter quantifiers, integer-block errors, and valuation exclusions needed for C5.48 and C5.49 are valid. No mandatory manuscript change was identified.
