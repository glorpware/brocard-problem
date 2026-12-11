# R4: independent packing and integer covering calculation

**Baseline:** `1b9187c444631a7887f18b80a284ffe490832830`.

**Author scope and status.** This note proves the abstract weighted-sign packing
lemma and its integer covering consequence. It assumes the proposed arithmetic
window representation and pair bound when applying that lemma to an index set.
It does not verify those arithmetic hypotheses, produce new Brown solutions,
prove finiteness, invoke abc, or use an announcement as a theorem. The author's
verdict is recorded separately below; no independent hostile-review verdict is
represented here. No Lean formalization or build is claimed. The repository's
`AGENTS.md` was read; its referenced `/home/agent/workspace/AGENTS.md` and
`/home/agent/workspace/rules/mathematics.md` are absent in this environment.

All logarithms in this note are natural. The proofs below are self-contained.

## 1. Exact statement from the available sign information

Let positive coordinate weights be \(w_0,\ldots,w_{d-1}\), with total
\(M=\sum_a w_a\), and let \(w=w_0\). Let
\(s_1,\ldots,s_K\in\{-1,1\}^d\), with the same sign in coordinate zero for
every row. Define

\[
 \langle s_i,s_j\rangle_w=\sum_a w_a s_{i,a}s_{j,a}.
\]

Assume every distinct pair satisfies
\(\langle s_i,s_j\rangle_w\le E<w\). For \(K\ge1\),

\[
 \boxed{K\le \frac{M-E}{w-E}.} \tag{1}
\]

There is a parity refinement. For odd \(K>1\),

\[
 \boxed{K\le \frac{M-w}{w-E}.} \tag{2}
\]

A single inequality containing both cases is

\[
 \boxed{K(K-1)(M-E)
 \le 4\left\lfloor\frac{K^2}{4}\right\rfloor(M-w).} \tag{3}
\]

Consequently the strongest universal integer upper bound using only the
summaries \((M,w,E)\) and the sign assumption is

\[
 \boxed{
 K\le \max\left\{1,
 2\left\lfloor\frac{M-E}{2(w-E)}\right\rfloor\right\}.
 } \tag{4}
\]

The zero-row case is harmless and can be included separately. A singleton is
always permitted because there are no distinct pairs. If \(M=w\), two rows
cannot occur: their inner product would be \(w>E\).

### Proof by the squared norm of the sum

Use vectors \(v_i=(\sqrt{w_a}s_{i,a})_a\). Each has squared norm \(M\), and
the common coordinate of their sum has squared magnitude \(K^2w\). Therefore

\[
 K^2w\le\left\|\sum_{i=1}^K v_i\right\|^2
 =KM+2\sum_{i<j}\langle s_i,s_j\rangle_w
 \le KM+K(K-1)E.
\]

For \(K>0\), division by \(K\) and rearrangement give (1). For odd \(K\),
every residual coordinate has an odd integer sign sum, whose square is at
least one. Thus

\[
 K^2w+(M-w)\le KM+K(K-1)E.
\]

For \(K>1\), cancelling \(K-1\) yields
\(K(w-E)\le M-w\), which is (2). For even \(K\), (1) is equivalent to
(3); for odd \(K>1\), (2) is equivalent to (3). Equation (3) is also true
for \(K=0,1\).

For (4), write \(B=(M-E)/(w-E)\). An admissible even \(K\) obeys
\(K\le B\); an admissible odd \(K>1\) obeys \(K+1\le B\). Both imply
the largest permissible even integer bound, with the singleton exception.

### Independent distance interpretation

Let \(D(i,j)\) be the total weight of coordinates where rows \(i,j\)
differ. Then \(2D(i,j)=M-\langle s_i,s_j\rangle_w\ge M-E\).
In a residual column with \(r\) plus signs, exactly \(r(K-r)\) unordered
row pairs differ. This is at most \(\lfloor K^2/4\rfloor\). The aligned
column contributes zero. Summing over columns and pairs gives

\[
 \frac{K(K-1)}4(M-E)
 \le \sum_{i<j}D(i,j)
 \le \left\lfloor\frac{K^2}{4}\right\rfloor(M-w),
\]

which proves (3) directly.

### Sharpness and the meaning of “sharp”

Let \(R=M-w>0\). For a prescribed \(K\ge2\), take one residual
coordinate for every subset of \(\{1,\ldots,K\}\) of size
\(\lfloor K/2\rfloor\). Give all these coordinates equal weight, with
total \(R\), and give row \(i\) a plus sign in the coordinate indexed by
\(A\) exactly when \(i\in A\). Append the common coordinate of weight
\(w\). Symmetry makes all distinct pair inner products equal. Their value is

\[
 E_K=\begin{cases}
 w-R/(K-1),&K\text{ even},\\
 w-R/K,&K\text{ odd}.
 \end{cases} \tag{5}
\]

Indeed residual column sums are zero for even \(K\), and minus one for odd
\(K\); the norm identity determines the common pair value. The construction
attains equality in (3). For arbitrary fixed \((M,w,E)\) with \(E<w\),
it is admissible exactly when the applicable inequality (1) or (2) permits
that \(K\). Thus (4) is attained, with arbitrary residual dimension and
weights allowed. If its right side is one, the singleton attains it.

This does not assert sharpness for one prescribed list of prime weights,
one prescribed coordinate count, or sign matrices coming from arithmetic.
Those supply additional information. Also, the pair ceiling must hold **after**
the common-coordinate alignment. Multiplying individual rows by signs can
reverse some pair inner products; alignment cannot be inserted for free.

## 2. Application to the proposed window parameters

Suppose that for every integer \(N\ge64\) and integer

\[
 0\le H\le\frac{N}{10\log(2N)},
\]

the selected indices in the closed integer window \([N,N+H]\) give rows
satisfying Section 1, with

\[
 M=\log(N!/4),\qquad
 w=w_2=(N-s_2(N)-2)\log2,\qquad
 E=H\log(2N)+4\log2. \tag{6}
\]

Here \(s_2(N)\) is the number of ones in the binary expansion of \(N\).
The following estimates depend only on (6), not on any proposed derivation of
the pair ceiling.

### Lower bound for the aligned weight

Choose \(j\ge6\) with \(2^j\le N<2^{j+1}\). Then
\(s_2(N)\le j+1\). The elementary inequality
\(j+3\le2^{j-2}\) holds at \(j=6\), and induction preserves it. Hence

\[
 s_2(N)+2\le j+3\le2^{j-2}\le N/4.
\]

Also \(\log2\ge2/3\): for \(x\ge1\),
\(\log x\ge2(x-1)/(x+1)\), as follows by differentiating their
difference. Therefore

\[
 \boxed{w_2\ge\frac{3N}{4}\log2\ge\frac N2.} \tag{7}
\]

### Upper bound for the pair ceiling

Since \(\log2<1\),

\[
 E\le N/10+4\log2<N/10+4\le N/4 \qquad(N\ge64).
\]

Thus

\[
 \boxed{E\le N/4<w_2,\qquad w_2-E\ge N/4.} \tag{8}
\]

Finally \(0<M\le N\log N\) and \(E\ge0\). Substitution in (1) gives

\[
 \boxed{K\le\frac{M-E}{w_2-E}\le4\log N.} \tag{9}
\]

The intermediate numerator \(M-E\) is positive because \(M\ge w_2>E\).
The case \(H=0\) is allowed and has at most one index for the independent
reason that the window is a singleton. No division by \(H\) occurs.

## 3. A disjoint integer partition with all endpoints specified

The index set in this section is an arbitrary \(S\subseteq\mathbb Z_{\ge1}\)
obeying the window hypothesis of Section 2. Its Brown interpretation requires
the separate arithmetic proof of that hypothesis.

For each \(j\ge6\), set

\[
 A_j=2^j,\qquad
 h_j=\left\lfloor\frac{A_j}{7(j+1)}\right\rfloor,\qquad
 L_j=h_j+1. \tag{10}
\]

These definitions require integer division only. The inequality
\(10\log2<7\) follows, for example, from

\[
 e^{7/10}>1+\frac7{10}+\frac{49}{200}+\frac{343}{6000}
 =\frac{12013}{6000}>2.
\]

Consequently

\[
 h_j\le\frac{A_j}{7(j+1)}
 <\frac{A_j}{10\log(2A_j)}.
\]

The function \(x/\log(2x)\) is increasing for \(x\ge64\), because its
derivative has the sign of \(\log(2x)-1\). Thus any anchor \(N\ge A_j\)
and any integer width \(0\le H\le h_j\) satisfy the permitted width bound.

For a possibly partial dyadic shell ending at an integer \(U\), put
\(U'=\min\{U,2^{j+1}-1\}\). If \(U'<A_j\), use zero blocks. Otherwise
put

\[
 b_j(U)=\left\lfloor\frac{U'-A_j}{L_j}\right\rfloor+1
 =\left\lceil\frac{U'-A_j+1}{L_j}\right\rceil,
\]

and for \(0\le r<b_j(U)\) define

\[
 N_{j,r}=A_j+rL_j,\qquad
 H_{j,r}=\min\{h_j,U'-N_{j,r}\}. \tag{11}
\]

The blocks are the closed integer intervals
\([N_{j,r},N_{j,r}+H_{j,r}]\). Every block is nonempty, each width lies
between zero and \(h_j\), and the next block starts exactly one integer after
the preceding endpoint. They partition \([A_j,U']\cap\mathbb Z\), with
no omitted or duplicated boundary integer. The final block can be shorter or
a singleton. Distinct dyadic shells are also disjoint because the shell
\(j\) ends at \(2^{j+1}-1\) and shell \(j+1\) starts at \(2^{j+1}\).

Since \(L_j>A_j/[7(j+1)]\),

\[
 b_j(U)\le\left\lceil\frac{A_j}{L_j}\right\rceil
 \le7(j+1). \tag{12}
\]

The last inequality uses that \(7(j+1)\) is an integer: the quantity inside
the ceiling is strictly smaller than it. On every block,
\(N_{j,r}<2^{j+1}\), so (9) gives
\(\#(S\cap[N_{j,r},N_{j,r}+H_{j,r}])\le4(j+1)\log2\).
Therefore every full or partial shell obeys

\[
 \boxed{\#(S\cap[A_j,U'])\le28\log2\,(j+1)^2.} \tag{13}
\]

For real \(X\ge64\), set \(J=\lfloor\log_2X\rfloor\), and use
\(U=\lfloor X\rfloor\) for the last shell. The at most 63 positive
integers below 64 give the explicit total bound

\[
 \boxed{
 \begin{aligned}
 \#(S\cap[1,X])
 &\le63+28\log2\sum_{j=6}^{J}(j+1)^2\\
 &=63+28\log2\left(
 \frac{(J+1)(J+2)(2J+3)}6-91\right)\\
 &\le63+\frac{28}{3(\log2)^2}\bigl(\log(4X)\bigr)^3.
 \end{aligned}} \tag{14}
\]

For \(X<64\), use the trivial bound
\(\max\{0,\lfloor X\rfloor\}\). A verified count below 64 may replace
63, but is not needed here. In particular, (6) and its window representation
imply an \(O((\log X)^3)\) count. The dyadic sum of the quadratic shell
bound is cubic, not quadratic.

## 4. Can these estimates alone lower the logarithmic exponent?

The exact quotient in (1) improves constants. Elementary integral bounds for
\(\log(N!)\), together with \(s_2(N)=O(\log N)\), give

\[
 M=N\log N-N+O(\log N),\qquad
 w_2=N\log2+O(\log N).
\]

For a width \(H\sim\alpha N/\log N\), with fixed
\(0<\alpha\le1/10\), the proposed pair ceiling is
\(E=\alpha N+o(N)\), and (1) becomes

\[
 K\le\left(\frac1{\log2-\alpha}+o(1)\right)\log N. \tag{15}
\]

There are order \(\log N\) such windows per dyadic shell, and order
\(\log X\) shells through \(X\). Thus optimizing the fixed width fraction
or rounding the parity bound changes constants, not the exponent three.
The coefficient in the continuous window-cost model is proportional to
\(1/[\alpha(\log2-\alpha)]\); over the permitted interval
\(0<\alpha\le1/10\), it decreases as \(\alpha\) increases. Taking
substantially shorter windows does not help this argument.

There are two precise limitations to an exponent improvement from these
inputs alone:

1. **The local sign estimate has genuine order \(\log N\).** Formula (5)
   realizes the summary parameters whenever their sharp sign bound permits
   \(K\). Taking an even \(K\) below (1) therefore yields synthetic systems
   of order \(\log N\) for the numerical summaries in (6). This is a
   statement about arbitrary weighted signs, not factorial sign realizability.
2. **The local count envelope alone admits a cubic logarithmic population.**
   For example, at sufficiently large integers take the indices where
   \(\lfloor(\log n)^3\rfloor\) increases. Since
   \(3(\log n)^2/n\to0\), the increases are eventually at most one and
   the number of selected indices up to \(X\) is
   \((\log X)^3+O(1)\). In a permitted window their number is at most
   \[
    1+(\log(N+H))^3-(\log(N-1))^3
    \le(3/10+o(1))\log N+1.
   \]
   Meanwhile both parity-specific allowed row ceilings have leading size
   at least \((1/\log2+o(1))\log N\), uniformly over permitted widths.
   Removing a sufficiently long initial segment makes this sparse set obey
   the local numerical count ceilings. It is an abstract index-set example;
   no compatible global arithmetic sign system is asserted.

Consequently this argument does not justify an \(O((\log X)^2)\) total,
finiteness, or a tail with no solutions. A better exponent requires additional
information, such as stronger arithmetic constraints on realizable sign rows,
a substantially longer admissible window with comparable separation, or a
relation linking different windows. The present result does not establish
that no such stronger arithmetic argument exists.

## 5. Finite synthetic verification and author verdict

Run from the repository root:

```sh
python3 scripts/analysis/brown_packing_synthetic_r4.py
```

The executable uses only the Python standard library and exact integers or
fractions. It contains no factorial calculation and no solver for
\(n!+1=m^2\). It checks every nonempty subset of the sign cube with zero to
three residual coordinates and every weight profile in \(\{1,2,3\}\),
retaining all cases with the actual pair maximum below the aligned weight.
It separately checks the norm and distance formulations, balanced equality
examples for \(2\le K\le12\), the empty and singleton cases, and invalid
alignment/ceiling controls. Its integer-cover checks include empty shells,
singletons, final partial blocks, exact dyadic endpoints, and caps beyond a
shell endpoint. Default dyadic exponents run through 60; the elementary
digit-sum sufficient inequality is checked for every integer from 64 through
1,000,000. These finite computations supplement the symbolic proofs and do
not establish their universal quantifiers by enumeration.

The default run completed with **zero failures** and reported:

| Check | Count |
| --- | ---: |
| Positive integer weight profiles | 120 |
| Nonempty row subsets examined | 21,090 |
| Admissible synthetic systems checked | 2,514 |
| Singleton systems among those checks | 777 |
| Balanced equality examples | 11 |
| Balanced residual columns across those examples | 1,910 |
| Empty or singleton boundary controls | 3 |
| Deliberately invalid hypotheses rejected | 3 |
| Even-parity counterexample checked | 1 |
| Integer-cover endpoint cases | 440 |
| Blocks checked across those cases | 39,330 |
| Empty-shell endpoint cases | 110 |
| Singleton final blocks | 116 |
| Integer digit-sum parameter values, 64 through 1,000,000 | 999,937 |

**Author verdict:** the abstract packing inequalities (1)–(5), numerical
parameter implications (7)–(9), and conditional integer-cover implication
(14) are proved in this note. Their application to Brown indices is valid
only after the separate window sign and pair estimates in (6) have been
proved. No arithmetic step is silently certified by the synthetic tests.
Independent hostile review remains a separate stage.
