# Independent hostile review of Claims C5.20–C5.23

## Verdict and reviewed object

**Mathematical verdict: PASS for C5.20, C5.21, C5.22, and C5.23 as written in the reviewed final manuscript. No mathematical repair is required.**

The manuscript gives an unconditional deduction of
\[
\#\{n\in[N,N+H]:n!+1\text{ is a square}\}\le4\log N
\]
for integer \(N\ge64\), integer \(H\ge0\), and
\(H\le N/(10\log(2N))\), followed by \(B(X)=O((1+\log X)^3)\).
The proof does not give finiteness, a last solution index, or a Lean verification of this theorem.

Repository baseline: 1b9187c444631a7887f18b80a284ffe490832830.

Manuscript: brown-packing/branches/C-brown-index-count-reviewed.md.

Final manuscript SHA-256 at review:
4395cd27d081b48ba54560c6c6f31804939ebc0a76066fbf9f9d8b8babf396f8.

Scope-only Lean helper: brown-packing/lean/Brocard/Analytic/WeightedSignPackingEnergy.lean.
Its SHA-256:
349f4efa95012084432efcacf211be85c0ef2553d96db6e8cb1a8a629d19cf2c.

I formed the mathematical verdict from the manuscript and reconstructed its proof independently. I did not read another agent's report or authored verdict. I read the repository AGENTS.md; the two owner-workspace files it references are absent. No abc hypothesis, announcement, GRH, or other conjectural statement was used. The proof below does not need an external analytic counting theorem. The cited Bui–Pratt–Zaharescu and Gallagher primary sources were consulted only for the manuscript's comparison and larger-sieve interpretation.

| Claim | Verdict | Main issue tested | Required mathematical repair |
|---|---|---|---|
| C5.20 | PASS | Full prime powers, all root signs, exact gcd identities, distinctness, squared-gcd nonvanishing | None |
| C5.21 | PASS | Ordered pair factor, positive denominator, empty family, odd refinement, sharpness statement | None |
| C5.22 | PASS | Full dyadic alignment, absolute root size, constants, small-cardinality cases, code collisions | None |
| C5.23 | PASS | Integer block coverage, floors and ceilings, last block, real \(X\), dyadic summation, lack of finiteness | None |

## 1. C5.20: signed arithmetic and exact agreement products

Let \(N\ge4\), \(T=N!/4\), and \(i\ge N\) be Brown. If
\(m_i>0\) satisfies \(m_i^2=i!+1\), then \(m_i\) is odd and
\[
a_i=\frac{m_i-1}{2}\in\mathbb Z_{>0},
\qquad a_i(a_i+1)=i!/4.
\]
The two integer roots of \(x(x+1)=i!/4\) are exactly
\(a_i\) and \(-a_i-1\).

For \(q=p^{v_p(T)}\), divisibility \(T\mid i!/4\) and
\(\gcd(x,x+1)=1\) imply that exactly one of \(q\mid x\) and
\(q\mid x+1\) holds. The whole power \(q\), not merely \(p\), goes to one side. This remains true for \(p=2\) and negative \(x\).

The complete residue table is:

| \(x\bmod q\) | \(y\bmod q\) | \(x-y\bmod q\) | \(x+y+1\bmod q\) |
|---|---|---|---|
| \(0\) | \(0\) | \(0\) | \(1\) |
| \(-1\) | \(-1\) | \(0\) | \(-1\) |
| \(0\) | \(-1\) | \(1\) | \(0\) |
| \(-1\) | \(0\) | \(-1\) | \(0\) |

The entries \(1\) and \(-1\) are units even when \(q=2\). Thus a disagreeing prime contributes no partial power to \(\gcd(T,x-y)\); an agreeing prime contributes the entire prescribed power. This proves
\[
U=\gcd(T,x-y),\qquad V=\gcd(T,x+y+1),\qquad UV=T.
\]
There is no omitted intermediate-valuation case.

For distinct \(i,j\ge N\), either \(x=y\) or \(x=-y-1\) would imply
\(i!/4=x(x+1)=y(y+1)=j!/4\), contradicting factorial monotonicity on these indices. Therefore both gcd arguments are nonzero. Only after this step is it legitimate to infer
\[
U\le |x-y|,\qquad V\le |x+y+1|.
\]
The proof uses injectivity of the index-to-selected-root map. It does not assume injectivity of the sign word.

### Squared-gcd subclaim

For \(i<j\), the integer \(R=j!/i!\) is greater than one. For independent choices of signed roots \(u,v\),
\[
v(v+1)=Ru(u+1)
\quad\Longrightarrow\quad
Ru-v=v^2-Ru^2.
\]
If \(d=\gcd(u,v)\), then \(d^2\mid v^2-Ru^2\), hence
\(d^2\mid Ru-v\). If \(Ru-v=0\), substitution gives
\[
R(R-1)u^2=0.
\]
This is impossible because \(R>1\) and \(u(u+1)=i!/4>0\). Negative roots cause no exception.

For any one of the four intersections of the two prime-power partitions, choose \(u=x\) or \(-x-1\), and \(v=y\) or \(-y-1\), to put that intersection on both root sides. Its product \(c\) divides \(u\) and \(v\), so
\[
c^2\mid Ru-v,\qquad
c^2\le |Ru-v|\le R|u|+|v|.
\]
This checks all four intersections, including an empty intersection with \(c=1\). The squared-gcd step is valid but is not needed in the counting deduction.

**Verdict: PASS.**

## 2. C5.21: the packing inequality

Write \(z_i(p)=\sqrt{w_p}\,s_i(p)\), where \(w_p\ge0\) and
\(\sum_p w_p=M\). If one coordinate of weight \(w\) has the same sign in all \(K\) rows, its contribution to the squared norm of the row sum is \(K^2w\). The diagonal terms contribute \(KM\). There are exactly \(K(K-1)\) ordered off-diagonal terms, each at most \(E\). Therefore
\[
K^2w\le KM+K(K-1)E.
\]
For \(K>0\), cancellation gives
\[
K(w-E)\le M-E.
\]
Division by \(w-E>0\) proves the stated bound.

The empty family is handled separately, without division by zero. In the sign-family setting \(M\ge w\), so even the stronger presentation
\(K\le(M-E)/(w-E)\) would be valid for \(K=0\). The manuscript's explicit alternative is sufficient.

For \(K=1\), the energy inequality reduces to \(w\le M\). For \(K=2\), the ordered-pair count is two, as used in the proof. There is no missing factor of two.

### Parity refinement and sharpness

If \(K\ge3\) is odd, every unaligned coordinate sum is an odd integer, so its square is at least one. Thus
\[
K^2w+(M-w)\le KM+K(K-1)E.
\]
Canceling \(K-1>0\) and rearranging gives
\[
K(w-E)\le M-w,
\]
exactly the manuscript's refinement.

For even \(K\), distribute total weight \(M-w\) equally over all balanced sign columns, with \(K/2\) positive and \(K/2\) negative entries. Each such column sums to zero. For two distinct rows, the average sign product is \(-1/(K-1)\). Adding the aligned coordinate gives the common off-diagonal value
\[
E_*=w-\frac{M-w}{K-1}.
\]
When \(M>w\), \(E_*<w\), and the bound holds with equality. The scalar sharpness statement is justified; it does not assert that every parameter choice or a Brown family attains equality.

**Verdict: PASS.**

## 3. C5.22: dyadic alignment, signs, and constants

Fix the lower endpoint for the whole window and put
\[
T=N!/4,\quad M=\log T,\quad D=H\log(2N),\quad E=D+4\log2.
\]
All indices are at least \(N\), so \(T\mid i!/4\).

### Full dyadic coordinate

Exactly one of \(a_i,a_i+1\) is divisible by
\(q_2=2^{v_2(T)}\). If the divisible factor is \(a_i\), choose
\(x_i=a_i\); otherwise choose \(x_i=-a_i-1\). This is a unique selection from the two roots, and
\[
q_2\mid x_i
\]
for every row. It aligns a coordinate of weight \(v_2(T)\log2\), not merely \(\log2\).

Changing the root preserves the quadratic product and all valid prime-power assignments. The selected roots remain distinct because the indices are distinct.

### Signed magnitude and pair ceiling

For \(S=i!/4\), \(a_i<\sqrt S\), while the magnitude of the negative root is
\(a_i+1\le\sqrt S+1\). Since \(i\ge64\), \(\sqrt S\ge1\), so
\[
|x_i|\le\sqrt S+1\le2\sqrt S.
\]
The window hypothesis implies \(H\le N\). For integer \(i\in[N,N+H]\), the factorial quotient contains at most \(H\) factors, each at most \(2N\). Hence
\[
\frac{i!}{N!}\le(2N)^H=e^D,\qquad
0<|x_i-x_j|\le4\sqrt{Te^D}
\]
for distinct indices. Nonvanishing follows from C5.20, not from a presumed distinctness of codewords.

The weighted pair product is exactly
\[
\sum_{p\mid T}v_p(T)\log p\,s_i(p)s_j(p)=2\log U-M.
\]
Using \(U\le|x_i-x_j|\),
\[
2\log U-M
\le2\log\!\left(4\sqrt{Te^D}\right)-M
=D+4\log2=E.
\]
The factor \(4\) in the magnitude bound correctly yields \(4\log2\) after doubling the logarithm.

### Uniform positive margin

Legendre's formula gives
\[
w_2=(v_2(N!)-2)\log2=(N-s_2(N)-2)\log2.
\]
Keeping only three terms of the valuation sum independently gives
\[
v_2(N!)-2\ge
\left\lfloor N/2\right\rfloor+
\left\lfloor N/4\right\rfloor+
\left\lfloor N/8\right\rfloor-2
\ge7N/8-5.
\]
This coefficient is positive for \(N\ge64\). Thus \(\log2>2/3\) implies
\[
w_2\ge7N/12-10/3\ge N/2.
\]
The last inequality already holds for \(N\ge40\). Also,
\[
E\le N/10+4\log2<N/10+4\le N/4
\]
for \(N\ge64\). Therefore \(w_2-E\ge N/4>0\).

Since \(M\ge w_2>E\), the numerator and denominator have the required signs. Since \(E>0\) and \(M=\log(N!/4)\le N\log N\),
\[
K\le\frac{M-E}{w_2-E}\le\frac{4M}{N}\le4\log N
\]
for \(K>0\), and \(K=0\) is immediate. Existence of any large Brown index is neither asserted nor needed.

Identical words for two distinct indices in such a window would have pairwise product \(M\), contradicting \(E<w_2\le M\). Injectivity follows in this range; it is not an extra premise.

**Verdict: PASS.**

## 4. C5.23: integer blocks and the global sum

For \(A=2^r\), \(r\ge6\), set
\[
h=\left\lfloor\frac{A}{10\log(2A)}\right\rfloor,\quad
d=h+1,\quad J=\lceil A/d\rceil.
\]
For \(0\le j<J\), the ceiling gives \(jd<A\), so
\(N_j=A+jd\le2A-1\). Consequently
\[
H_j=\min(h,2A-1-N_j)\ge0.
\]
Except possibly in the final block, the endpoint is \(A+(j+1)d-1\), and the next block begins one integer later. The final endpoint is \(2A-1\). These nonempty blocks are disjoint and cover exactly the integers in \([A,2A)\).

The derivative of \(t/\log(2t)\) is
\[
\frac{\log(2t)-1}{(\log(2t))^2}>0
\]
for \(t\ge64\). Thus
\[
H_j\le h\le\frac{A}{10\log(2A)}
\le\frac{N_j}{10\log(2N_j)}.
\]
Each block satisfies C5.22 with its own lower endpoint and contributes at most \(4\log N_j\le4\log(2A)\).

Since \(d>A/(10\log(2A))\),
\[
J\le A/d+1<10\log(2A)+1.
\]
The dyadic count is therefore at most
\[
40\log^2(2A)+4\log(2A).
\]

For real \(X\ge64\), \(R=\lfloor\log_2X\rfloor\) is the correct last exponent. Including all of \([2^R,2^{R+1})\) can only enlarge the count. This also handles exact powers of two, since their initial integer belongs in the final dyadic interval. The integers \(1,\ldots,63\) contribute at most 63.

The manuscript's explicit sum follows. Its right-hand side can be written exactly as
\[
63+40(\log2)^2
\left(\frac{(R+1)(R+2)(2R+3)}6-91\right)
+4\log2
\left(\frac{(R+1)(R+2)}2-21\right).
\]
This is \(O((1+\log X)^3)\) with an absolute constant. The range
\(1\le X<64\) is absorbed by a constant.

### Finiteness limitation

At \(K=1\), the energy inequality reduces to \(w_2\le M\).
An isolated large solution therefore does not contradict the argument.

The infinite set \(\{2^k:k\ge1\}\) accurately illustrates the limitation. Because \(H<N\), a relevant window cannot contain two members: after a member \(a\ge N\), the next member is \(2a\), at distance \(a\ge N>H\). This infinite set satisfies even a one-member local bound and has \(O(\log X)\) members up to \(X\).

The counting theorem does not prove finiteness. The manuscript explicitly preserves that distinction.

**Verdict: PASS.**

## 5. Counterexamples to weakened versions

These are genuine failures of tempting stronger assertions, not failures of the manuscript.

1. **Distinct indices need not have distinct words at a general anchor.**
   At \(N=5\), \(T=30\), the roots 5 and 35 for indices 5 and 7 both have word \((-1,-1,+1)\) at primes \(2,3,5\). Their oriented roots \(-6,-36\) likewise share a word. The agreement product is 30, equal to the magnitude of their difference. C5.22's positive-margin hypotheses do not apply.

2. **The gcd magnitude bound fails for two roots of one index.**
   At index 4, roots 2 and \(-3\) have \(x+y+1=0\).
   At anchor 4, \(T=6\), \(V=\gcd(6,0)=6\), but
   \(V\le|x+y+1|\) is false. Distinct indices and one root per index exclude this.

3. **An anchor above an index breaks the encoding.**
   At \(N=6\), \(T=180\), the full base power of two is 4.
   The index-5 product is \(5\cdot6=30\), and neither factor is divisible by 4. The manuscript only encodes indices at least the anchor.

4. **The negative root has magnitude greater than \(\sqrt S\).**
   If \(a(a+1)=S>0\), then \(a+1>\sqrt S\). The manuscript correctly uses an additive 1 and then a factor 2.

5. **Squared-gcd nonvanishing needs the hypotheses.**
   Artificial choices \(u=0\), or equal roots with \(R=1\), can make \(Ru-v=0\). Positive Brown quadratic products and \(i<j\) exclude those cases.

## 6. Independent arithmetic replay

A separate Python check, written for this review, gave the following supplementary evidence:

- Exact factorial and integer-square-root calculations through index 1000 returned precisely \(4,5,7\).
- All 16 eligible distinct-index signed-root pair cases at anchors \(N=4,\ldots,7\) satisfied both exact gcd identities, both nonvanishing conditions, both magnitude bounds, and squared-gcd divisibility.
- The integer partitions for dyadic exponents \(r=6,\ldots,20\) had 1,409 blocks in total. Every partition was contiguous, disjoint, ended at \(2A-1\), and had total length \(A\).
- A numerical consistency check for \(64\le N\le10000\), using the largest admissible integer \(H\), satisfied all stated inequalities for \(w_2\), \(E\), and \(w_2-E\).

The symbolic arguments above, not these finite checks, establish the claims. No computation asserts nonexistence beyond its range.

## 7. Sources, Lean scope, and exact repairs

The primary-source statements agree with the comparison in the manuscript:

- Bui, Pratt and Zaharescu, [arXiv:2204.08423v1](https://arxiv.org/html/2204.08423v1), Theorem 1.1 and Remark 1.4, state the general polynomial-factorial bound and the optimized exponent \(12\sqrt2-16+\varepsilon\). This corroborates the quoted exponent; I make no priority or completeness-of-literature conclusion.
- Gallagher, [A larger sieve, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1), assigns \(\Lambda(p^j)=\log p\) to each selected prime-power modulus. Using all levels through \(v_p(T)\) recovers \(v_p(T)\log p\). A single selected highest power does not automatically receive that larger Gallagher weight.

The direct divisibility-and-energy proof is sufficient without either cited result.

The helper declares Brocard.Analytic.weighted_sign_packing_of_energy and Brocard.Analytic.weighted_sign_packing_card_bound. The final reviewed manuscript names the first correctly. The helper assumes the scalar energy inequality. It does not establish the encoding, vector expansion, parity refinement, local Brown count, or global count. Its header records draft status and the absence of a successful pinned-toolchain build. I did not build or axiom-audit it, and this review makes no formalization claim.

**Required repairs: none for the final reviewed version.**

One optional editorial improvement is to put spaces around the factorial equality \(i! = j!\), and use \(i\ne j\) for the inequality of indices. The current ASCII strings can be read ambiguously as programming inequality notation, although the intended mathematical meaning is clear in context.

**Final disposition:** accept C5.20–C5.23 as valid written unconditional deductions, retaining the explicit limitations on finiteness, novelty, and Lean verification.
