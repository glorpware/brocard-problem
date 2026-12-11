# Independent hostile mathematical review of C8

## Verdict and precise scope

**Verdict: PASS for the written mathematical implications C8.1–C8.4, including the unconditional conclusion \(B(X)=O((1+\log X)^3)\). No first invalid implication was found.** This verdict results from independently reconstructing the proof, not from accepting the proposed theorem, any other worker's report, or any Lean source or build result.

The manuscript reviewed was `branches/C-brown-index-count-r2.md` in `/workspace/scratch/321bf81ae778/brown-packing`, at the worktree whose HEAD is `1b9187c444631a7887f18b80a284ffe490832830`. The manuscript's SHA-256 was, both before and after this audit:

`6f4c2de4a54ce1b8749b4f4f867b55f4c759083d41cd4d66e8fd0457a083c40b`.

I read the entire manuscript and did not inspect other workers' reports, the claims register, or the handoff. I did not edit the manuscript or register. The permitted input was the Brown equation, its two integer signed roots, elementary prime-power/factorial facts, and elementary real inequalities. Neither abc nor GRH nor an announced unproved result enters the audited argument.

This is a written-proof review. It does **not** certify a Lean formalization, external peer review, publication priority, the strongest result anywhere in the literature, Brown finiteness, or the exact list \(4,5,7\).

| Claim | Verdict | Scope |
|---|---|---|
| C8.1: complete prime-power assignments, exact intersections, nonvanishing | PASS | For primes dividing the common integer \(T=N!/4\), and distinct indices at least four. |
| C8.1: square-gcd divisibility and all four cell bounds | PASS | Every signed-root choice; no missing dyadic exception. |
| C8.2: weighted packing inequality | PASS | Nonnegative finite weights, one aligned coordinate, and the stated strict inequality \(E<w\). |
| C8.2: odd-cardinality refinement and generic-weight sharpness | PASS | The refinement needs \(K\ge3\), as stated. Sharpness means existence of suitable weight systems, not factorial-weight attainability. |
| C8.3: local count \(K\le4\log N\) | PASS | Every closed integer window in (6), including \(H=0\), with \(N\ge64\). |
| C8.3: disjoint cover, exact polynomial (17), global exponent | PASS | All real \(X\ge64\), and then all \(X\ge1\) by the elementary small-range bound. |
| C8.4: scalar-information obstruction | PASS | Only the numerical local bounds are modeled; no claim is made that the constructed set satisfies the factorial identities. |
| Literature comparison to the two named primary papers | PASS | The quoted theorem scopes and exponent are accurate; historical completeness and priority are not assessed. |
| Complete machine verification | NOT ASSESSED | No Lean/build evidence was used or checked. |

## 1. C8.1: arithmetic reconstruction

### Roots, signs, and nonvanishing

For \(i\ge4\), \(4\mid i!\), and an integer square root \(m_i\) of \(i!+1\) is odd. Taking it nonnegative gives the positive integer

\[
a_i=(m_i-1)/2,\qquad a_i(a_i+1)=i!/4=T_i.
\]

The roots are exactly \(a_i\) and \(-a_i-1\). Their absolute values are at most \(a_i+1<\sqrt{T_i}+1\le2\sqrt{T_i}\), because \(T_i\ge6\). Thus equation (1) covers the negative representative without changing its constant.

If roots \(u,v\) from indices \(i<j\), both at least four, satisfied either \(u=v\) or \(u+v+1=0\), then \(u(u+1)=v(v+1)\), hence \(i!=j!\), which is impossible. Both absolute values used in the intersection identities are therefore strictly positive. No logarithm of zero is taken later.

### Complete powers and exact gcd identities

Let \(p\mid T\) and \(q_p=p^{v_p(T)}\). Because consecutive integers are coprime and \(T\mid u(u+1)\), the full power \(q_p\) divides exactly one of \(u,u+1\). No split of this power is possible.

The residues of each signed root modulo \(q_p\) are therefore exactly the two alternatives \(0,-1\). If two assignments agree, their difference is zero modulo \(q_p\). If they disagree, the difference is \(1\) or \(-1\) modulo \(q_p\), so even the underlying prime does not divide the difference. Consequently the contribution to \(\gcd(T,|u-v|)\) is respectively the whole \(q_p\) or one. This proves (2), including its assertion of equality rather than divisibility alone.

For \(u+v+1\), opposite assignments produce residue zero, and equal assignments produce residue \(1\) or \(-1\). This proves (3), and the partition of the primes gives \(AC=T\). At \(p=2\), \(0\) and \(-1\) are still distinct because \(q_2\ge2\). There is no dyadic loss.

### The squared gcd and all four signs

Writing \(R=j!/i!>1\), subtraction of the root equations gives the exact signed identity

\[
Ru-v=v^2-Ru^2.
\]

Therefore \(\gcd(|u|,|v|)^2\mid Ru-v\). If the right side vanished, substituting \(v=Ru\) would give \(R(R-1)u^2=0\). Here \(R>1\) and \(u\ne0\), so the residual cannot vanish.

For positive representatives \(a,b\), monotonicity of \(t(t+1)\) gives \(b<Ra\). The four cells can be checked separately:

| Cell's common divisibilities | Squared gcd divides the following positive integer |
|---|---|
| \(q_p\mid a\) and \(q_p\mid b\) | \(Ra-b\) |
| \(q_p\mid a\) and \(q_p\mid b+1\) | \(Ra+b+1\) |
| \(q_p\mid a+1\) and \(q_p\mid b\) | \(R(a+1)+b\) |
| \(q_p\mid a+1\) and \(q_p\mid b+1\) | \(R(a+1)-(b+1)\) |

Every listed value is positive and at most \(R(a+1)+b\). The product of the complete powers in a cell divides the corresponding gcd, so its square divides that nonzero residual. Equation (5) follows. The proof does not incorrectly combine these separate square divisibilities into a stronger bound on a union of cells.

**C8.1 verdict: PASS.**

## 2. The short window and equation (9)

All common moduli are frozen at the left endpoint \(N\); none is changed while comparing a pair. Since \(i\le N+H\le2N\),

\[
T_i/T=\prod_{r=N+1}^{i}r\le(2N)^H=e^D.
\]

For each index, exactly one of its two signed roots is divisible by \(q_2\). Choosing that root gives a common positive sign in the dyadic coordinate. The other root is congruent to \(-1\), so uniqueness also holds. This selection occurs before the pairwise estimate, and both selected signs already satisfy (1).

For distinct selected roots,

\[
0<|x_i-x_j|\le|x_i|+|x_j|\le4\sqrt T\,e^{D/2}.
\]

Unique factorization gives \(\sum_{p\mid T}w_p=M\), and the signed inner product is exactly

\[
\sum_{p\mid T}w_ps_i(p)s_j(p)
=\log A-\log C=2\log A-M.
\]

Since the positive integer \(A\) divides the nonzero difference, \(A\le|x_i-x_j|\). Taking logarithms in the displayed size bound gives

\[
2\log A-M\le D+2\log4=D+4\log2=E.
\]

Thus no factor of two, additive \(\log2\), or sign is missing in (9).

**Window arithmetic verdict: PASS.**

## 3. C8.2: packing, parity, and equality cases

Every row has squared norm \(M\). The aligned coordinate of the sum has squared magnitude \(K^2w\), while expansion of the whole squared norm gives \(KM\) on the diagonal and at most \(K(K-1)E\) from ordered off-diagonal pairs. Hence

\[
K^2w\le KM+K(K-1)E.
\]

For \(K>0\), division by \(K\) yields \(K(w-E)\le M-E\); division by \(w-E\) is legitimate precisely because the hypothesis says \(E<w\). No assumption about a nonempty Brown window is hidden here: the empty case is excluded from this division and treated separately.

For odd \(K\), each unaligned sign sum is an odd integer, hence has square at least one. Adding \(M-w\) to the lower norm bound gives

\[
(K^2-1)w\le(K-1)M+K(K-1)E.
\]

For \(K\ge3\), division by \(K-1\) and rearrangement give exactly \((K+1)(w-E)\le M-E\). The exclusion of \(K=1\) is necessary and is correctly stated.

The sharpness assertion also survives an explicit construction. Fix total unaligned weight \(t>0\), so \(M=w+t\). For even \(K\), include every sign column having exactly \(K/2\) positive entries, with equal weights totaling \(t\). Each column sums to zero, and every pair of rows has unaligned average sign product \(-1/(K-1)\). Thus

\[
E=w-\frac{t}{K-1}<w,
\qquad K(w-E)=M-E.
\]

For odd \(K\), using all columns with \((K-1)/2\) positive entries similarly gives average pair product \(-1/K\), so \(E=w-t/K\) and equality in the parity refinement. This confirms existence of equality systems for unrestricted weights. It says nothing about the realizability of these systems by factorial prime powers.

**C8.2 verdict: PASS.**

## 4. C8.3: numerical margins and exact global cover

### Every margin holds at and beyond 64

Legendre's formula and division by four give

\[
w_2=(N-s_2(N)-2)\log2.
\]

For \(2^k\le N<2^{k+1}\), \(s_2(N)\le k+1\). At \(k=6\), \(k+3=9\le16=2^{k-2}\), and the inequality persists under increasing \(k\): if it holds at \(k\), then \(k+4\le2(k+3)\le2^{k-1}\). Hence \(s_2(N)+2\le N/4\) and

\[
w_2\ge\frac{3N}{4}\log2\ge\frac N2.
\]

Also \(D\le N/10\), and \(4\log2<4\le3N/20\) for \(N\ge64\). Therefore \(0\le E\le N/4\), so \(w_2-E\ge N/4>0\). Finally \(M\le N\log N\). These bounds imply

\[
K\le\frac{M-E}{w_2-E}\le\frac{N\log N}{N/4}=4\log N.
\]

At \(N=64\), the exact dyadic exponent is 61, giving \(w_2\approx42.282\); the upper bound \(N/10+4\log2\approx9.173\) is already below \(N/4=16\). The analytic inequalities, not those decimal values, establish the result for all \(N\).

### Closed blocks have neither overlap nor gaps

For each dyadic range, put \(t=U_j-A_j+1\), so \(1\le t\le A_j\), and \(L=h+1\). With \(B=\lceil t/L\rceil\),

\[
(B-1)L<t\le BL.
\]

Thus every indicated block start is at most \(U_j\), and the last remainder has between one and \(L\) integer points. Every earlier block contains exactly \(L\) points: its final integer is the next start minus one. The last block ends at \(U_j\). In particular, a remainder of one point means \(H=0\), exactly as permitted.

The derivative of \(x/\log(2x)\) is \((\log(2x)-1)/(\log(2x))^2>0\) on the stated range. Since each block starts at \(N\ge A_j\), its \(H\le h_j\) satisfies the local upper bound computed with that block's own \(N\).

Further,

\[
L_j>\frac{A_j}{10\log(2A_j)},\quad
B_j\le\left\lceil\frac{A_j}{L_j}\right\rceil
<10\log(2A_j)+1.
\]

Since every block start is below \(2A_j\), the total count in this dyadic range is at most \(40(\log(2A_j))^2+4\log(2A_j)\). The dyadic ranges themselves meet at successive integers and cover all integers from 64 through \(\lfloor X\rfloor\), including when \(X\) is exactly a power of two.

### Polynomial (17)

Writing \(a=\log2\), the required sums have indices \(j+1=7,\ldots,J+1\). Therefore

\[
\sum_{j=6}^J(j+1)^2
=\frac{(J+1)(J+2)(2J+3)}6-91,
\]

\[
\sum_{j=6}^J(j+1)
=\frac{(J+1)(J+2)}2-21.
\]

The constants 91 and 21 are respectively \(1^2+\cdots+6^2\) and \(1+\cdots+6\); both are correct. Adding the at most 63 positive indices below 64 yields exactly (17). For \(J=6\), the two expressions reduce to 49 and 7, as required for the single initial dyadic range.

Since \(J=\log X/a+O(1)\), the leading term is \(40a^2J^3/3\), which equals \((40/(3\log2))(\log X)^3+O((\log X)^2)\). Thus the stated leading coefficient and the big-O conclusion are correct. No finite Brown search is needed.

**C8.3 verdict: PASS, including constants and endpoints.**

## 5. C8.4: the countermodel to stronger scalar inferences

For \(f(x)=(\log x)^3\),

\[
f'(x)=\frac{3(\log x)^2}{x},\qquad
f''(x)=\frac{3\log x(2-\log x)}{x^2}<0\quad(x\ge64).
\]

Also \(f'(64)<1\). This need not rest on a decimal estimate: the elementary inequality \(\log2<3/4\) gives

\[
f'(64)=\frac{108(\log2)^2}{64}
<\frac{972}{1024}<1.
\]

Thus \(0<f(n+1)-f(n)<1\), and every floor increment \(\delta_n\) is zero or one. For \(X\ge64\), summing these increments telescopes exactly to

\[
\#\{n\in S:n\le X\}
=\lfloor f(\lfloor X\rfloor+1)\rfloor-\lfloor f(64)\rfloor
\sim(\log X)^3.
\]

For a closed window, the last increment is \(\delta_{N+H}\), so the upper endpoint of the telescoping expression is correctly \(N+H+1\), not \(N+H\). Decreasing \(f'\) and the window restriction give

\[
\begin{aligned}
\#(S\cap[N,N+H])
&\le(H+1)f'(N)+1\\
&\le\frac{0.3(\log N)^2}{\log(2N)}+f'(N)+1\\
&\le0.3\log N+2<4\log N.
\end{aligned}
\]

The set is infinite because its telescoping count is unbounded. It satisfies all the specified scalar window inequalities while having cubic logarithmic growth. It therefore excludes both a finiteness deduction and an \(O((\log X)^{3-\varepsilon})\) deduction based solely on those inequalities. It does not refute a stronger deduction from additional factorial arithmetic, and the manuscript explicitly preserves that distinction.

For one row, the packing inequality indeed reduces to \(w_2\le M\); there is no eventual one-index contradiction in that inequality alone.

**C8.4 verdict: PASS within its stated scalar-information scope.**

## 6. Literature comparison and limits

The published Bui–Pratt–Zaharescu article's Theorem 1.1 concerns every fixed integer polynomial of degree at least two and fixed nonzero integer \(s\), and bounds the number of indices in \([N,2N)\) by \(C(P,s)N^{33/34}\). Its Remark 1.4 gives \(12\sqrt2-16+\varepsilon\), for small fixed positive \(\varepsilon\) and sufficiently large \(N\). The substitution \(P=x^2-1,s=1\) is valid. These details were checked against the journal text on pages 2–3, and also against the authors' arXiv version. The manuscript accurately attributes this benchmark and does not attribute its own logarithmic bound to those authors. [Primary journal text, pp. 2–3](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=2); [authors' arXiv text](https://arxiv.org/pdf/2204.08423).

Gallagher's original Theorem 1 expressly allows a finite set of prime-power moduli and uses \(\Lambda(p^\alpha)=\log p\). Thus it is accurate to identify the mechanism with the larger sieve and to avoid claiming novelty for prime-power weighting. Accumulating its weights over \(p,p^2,\ldots,p^{v_p(T)}\) gives precisely \(v_p(T)\log p=w_p\). With one residue at two and at most two elsewhere, its denominator has the same gain isolated by the aligned coordinate in the manuscript. [Gallagher, original paper, p. 77](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1).

The caution about general polynomials is mathematically correct. For example, \(x^2\equiv0\pmod{p^k}\) has \(p^{\lfloor k/2\rfloor}\) roots, and even the squarefree polynomial \(x^2-1\) has four roots modulo eight. Also, for a fixed prime, \(v_p(N!)\log p=(\log p/(p-1))N+O(\log N)\); discarding finitely many primes can therefore remove linear weight. The Brown proof avoids this issue by using consecutive factors, whose roots modulo every retained prime power are exactly \(0,-1\).

**Literature verdict: PASS for the assertions actually made.** This is not a comprehensive priority search or a certification that no stronger result has appeared elsewhere.

## 7. Counterexample attempts and secondary execution checks

The proof was checked algebraically before using finite computations. I then attempted to expose sign, endpoint, and parity errors through the following supplementary checks:

- All 16 combinations of signed representatives and permissible common bases arising from pairs among the known indices \(4,5,7\): exact intersection gcds, complement products, nonzero residuals, and squared-gcd divisibility all passed.
- All closed-block covers for integer \(X\) from 64 through 3000: 620,226 individual blocks, including all remainder lengths encountered, formed exactly the intended disjoint covers.
- Numerical margins for every \(N=64,\ldots,100000\) passed; the general proof above establishes the universal claim.
- 538,396 admissible scalar windows with starts through 10000 passed a direct implementation of the floor-increment construction.
- Exact rational equality constructions for the generic-weight packing bounds passed for \(K=2,\ldots,9\), including odd \(K\).

The checks involving logarithms used ordinary floating-point arithmetic and are only implementation checks. They are not substitutes for the analytic proof and are not formal verification. No search for new Brown indices was performed or needed.

## 8. Nonblocking presentation clarifications

No mathematical repair is required by this audit. Two small wording clarifications would make literal scope even clearer:

1. State \(p\mid T\) when first introducing the assignment powers in C8.1. This restriction is explicit in the later weighted sum and is the standard meaning of the complete prime-power factors here. Without that convention, \(p\nmid T\) would give \(q_p=1\), which divides both consecutive integers.
2. In the sharpness sentence, specify an equal-weight family containing **all** balanced sign columns. Merely choosing an arbitrary collection of balanced columns need not make every pair attain the common upper bound. The existence assertion as written is valid, and the construction above establishes it.

Neither clarification changes the proof, constants, claimed scope, or verdict. There is no earliest substantive failure to report in the reviewed manuscript.

## 9. Final-version confirmation

I subsequently inspected the revised manuscript in full. Its SHA-256 at this final inspection is:

`9340e92421626d20dd687be8ad08dc892fe426420c814aab213aaa0c366617d8`.

Both nonblocking wording clarifications above have been applied: the initial assignment statement explicitly restricts to `p|T`, and the even sharpness construction specifies all balanced sign columns. The opening now identifies the result as an independently AI-reviewed written proof; the polynomial discussion links a separate investigation; and an auxiliary C8.5 section describes draft, unbuilt Lean source. No equation, hypothesis, constant, endpoint convention, or proof step in C8.1–C8.4 changed.

**The PASS verdict for C8.1–C8.4 and the written unconditional counting theorem therefore applies to this final hash.** The separate polynomial note and C8.5 formalization are outside this pass scope. I have not inspected the Lean source, executed it, or verified its toolchain/build status; no machine-verification claim is added by this confirmation. The finite checks and literature searches were not repeated.

## 10. Separate limited review: C7.3 rational-denominator reduction

**Verdict: PASS for the implication in C7.3 and its rational-`x` scope-table row, conditional on C7.2 as an explicitly assumed input theorem.** This limited review does not audit or endorse the proof of C7.2. No other worker's verdict is an input.

The inspected file was `branches/C-polynomial-factorial-count-r2.md`, with SHA-256:

`f16ebe43a7387b41f3c2b8a005062e3519b213272621392315c1ae5478d3cc78`.

Let the original equation be \(P_0(x)=s_0n!\), with fixed \(P_0\in\mathbb Q[x]\), fixed nonzero \(s_0\in\mathbb Q\), and \(d=\deg P_0\ge2\). Choose a single positive integer \(L\) clearing the denominators of **both** the polynomial coefficients and \(s_0\). Then \(P=LP_0\in\mathbb Z[x]\) and \(s=Ls_0\in\mathbb Z\setminus\{0\}\), and the equation is unchanged in its rational solutions or its indices. The manuscript explicitly includes the multiplier in this clearing step. The polynomial's degree and nonzero leading coefficient are preserved.

For a reduced rational solution \(x=u/v\), \(v>0\), multiplication by \(v^d\) and reduction modulo \(v\) leave only the leading term, giving \(v\mid a_du^d\). Since \(\gcd(u^d,v)=1\), cancellation proves \(v\mid a_d\), equivalently \(v\mid|a_d|\). Thus \(y=a_dx\) is an integer for every solution, with a denominator bound independent of \(n\). This also includes \(x=0\), whose reduced denominator is one.

The displayed transformation is exact:

\[
Q(y)=a_d^{d-1}P(y/a_d)
=y^d+\sum_{j=0}^{d-1}a_ja_d^{d-1-j}y^j.
\]

Each exponent \(d-1-j\) in the sum is nonnegative, so every coefficient is integral; the leading coefficient is exactly one, and the degree is exactly \(d\). The transformed multiplier \(s'=a_d^{d-1}s\) is a fixed nonzero integer. A negative \(a_d\) causes no defect: the same algebra remains valid, the polynomial is still monic, and any sign change is carried by the integer coefficients and the allowed nonzero multiplier \(s'\).

Every original rational solution produces an integer solution of \(Q(y)=s'n!\). Conversely, for **every** integer solution of this transformed equation, \(x=y/a_d\) is rational; division by the nonzero \(a_d^{d-1}\), and then by \(L\), recovers the original equation. No further congruence condition on \(y\) is necessary when the target variable is rational. Hence the solution-index sets are exactly equal, rather than one merely containing the other.

Consequently the assumed C7.2 theorem applies to a fixed integral polynomial of the same degree and a fixed nonzero integer multiplier, with constants depending only on the original fixed data after choosing \(L\) from those data. The rational-`x` scope-table row correctly describes this reduction. There is no invalid implication to report in this limited review, and no machine-verification conclusion is involved.
