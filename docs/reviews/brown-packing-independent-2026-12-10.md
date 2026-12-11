# Independent weighted sign-packing review

**Worker:** packing. **Baseline:** glorpware/brocard-problem, commit 1b9187c444631a7887f18b80a284ffe490832830, tree 28983856e8e79864e2f0d87906ee303d082375ba. **Date:** 2026-12-10. **Claim reservation:** C5.21 for the elementary packing implication.

The repository AGENTS.md was read at the specified commit. Its referenced owner-workspace AGENTS.md and rules/mathematics.md are unavailable in this host; the lead confirmed this blocker. This review is independent of the other workers' reports. No claim register, import register, or commit was modified by this worker.

## 1. Scope and conclusions

The following statements are unconditional mathematical implications of the sign-vector hypotheses stated below. They use no abc, announced theorem, random-sign model, or assumption that Brown numbers exist. Applying them to Brown indices additionally requires the arithmetic construction of the vectors and its pairwise correlation estimate; that construction is outside this worker's assigned scope.

1. For nonempty families, the elementary energy argument gives
   \[
   K\le \frac{M-E}{a-E},\qquad a=w_2,\quad E<a.
   \]
2. Signs give a genuine parity improvement. If \(K\ge3\) is odd, then
   \[
   K\le \frac{M-a}{a-E}.
   \]
   The exact universal maximum determined by only \(M,a,E\), with arbitrary nonnegative residual coordinate weights, is
   \[
   P(M,a,E)=\max\left\{1,\,
      2\left\lfloor\frac{M-E}{2(a-E)}\right\rfloor
      \right\}.
   \]
   Both parity inequalities are sharp. A construction is given below.
3. For the proposed parameters and every integer \(N\ge64\), the stronger estimate \(K<2\log N\) follows. In particular, the candidate \(K\le4\log N\) is valid with ample margin.
4. Exact disjoint integer blocks give \(O((\log X)^3)\) globally. Keeping the full packing ratio and using blocks that move with their starting point gives
   \[
   \#(S\cap[64,X])
   \le
   \frac{10}{3(\log2-1/10)}(\log X)^3
      +O((\log X)^2).
   \]
   The leading coefficient is approximately \(5.6197406691\).
5. No improvement of the cubic logarithmic order follows from these scalar window inequalities alone. Abstract sets with counting function asymptotic to \(\alpha(\log X)^3\) satisfy all the inequalities for every fixed
   \[
   0<\alpha<\frac{10}{3(\log2-1/10)}.
   \]
   This is a limitation of the available counting information, not a construction of Brown indices or of compatible prime-coordinate vectors across different windows.

All logarithms below are natural.

## 2. The exact energy argument, including zero rows

Let the finite coordinate set be \(J\), with weights \(w_j\ge0\), total mass \(M=\sum_jw_j\), and one distinguished coordinate of weight \(a\). Let the \(K\) rows have signs \(\sigma_{ij}\in\{-1,1\}\). Suppose the distinguished signs are all equal. Replacing that entire column by its negative if necessary makes them all \(+1\), without changing any inner product.

Write
\[
I_{i\ell}=\sum_jw_j\sigma_{ij}\sigma_{\ell j},
\qquad L=M-a\ge0,\qquad \delta=a-E>0.
\]
The assumptions on distinct rows are \(I_{i\ell}\le E\). Each diagonal inner product is \(M\). Consequently
\[
\begin{aligned}
\sum_{i,\ell}I_{i\ell}
 &=\sum_jw_j\left(\sum_i\sigma_{ij}\right)^2\\
 &\ge aK^2,\\
\sum_{i,\ell}I_{i\ell}
 &\le KM+K(K-1)E.
\end{aligned}
\]
Thus
\[
K^2(a-E)\le K(M-E).
\]
For \(K>0\), division by \(K(a-E)>0\) proves the ordinary ratio bound. If \(K=0\), the desired cardinality bound is immediate because \(M\ge a>E\) makes the ratio positive. One must not cancel \(K\) before separating the zero case.

For \(K=1\), the pair assumptions are vacuous and the ordinary ratio is at least one. If \(M=a\), every residual coordinate has zero weight, so two rows would have inner product \(a>E\); the correct maximum is exactly one. Negative \(E\) is allowed in the general theorem. The application below has positive \(E\), but that is not needed for the packing lemma.

The strict inequality \(E<a\) is essential. For instance, give the common coordinate weight \(a=3\), and give the columns of a Hadamard matrix of order \(K\) equal weights \(7/K\). The residual rows are orthogonal, so every off-diagonal full inner product is \(3\), while \(M=10\) is fixed. Orders \(K=2^r\) are unbounded. Hence no finite bound in terms of \(M,a,E\) alone is available at \(E=a\).

## 3. Parity refinement and sharpness

The sum of \(K\) signs is an integer congruent to \(K\) modulo two. Put \(\varepsilon_K=0\) for even \(K\) and \(1\) for odd \(K\). Every residual column therefore has squared sign sum at least \(\varepsilon_K\). Keeping this information gives the sharper energy inequality
\[
aK^2+\varepsilon_K L
\le KM+K(K-1)E,
\]
or equivalently
\[
(K-\varepsilon_K)L\ge K(K-1)\delta. \tag{1}
\]

- If \(K>0\) is even, (1) gives \((K-1)\delta\le L\), or \(K\le1+L/\delta\).
- If \(K\ge3\) is odd, (1) gives \(K\delta\le L\).
- For \(K=0\) or \(1\), (1) reduces to a tautology, as it should.

Let \(R=1+L/\delta=(M-E)/(a-E)\ge1\). Even feasible sizes are at most \(R\). An odd feasible size \(K\ge3\) must satisfy \(K+1\le R\), so an even size at least as large is within the scalar allowance. This proves the formula for \(P(M,a,E)\) in Section 1.

The formula is optimal when the only data retained are \(M,a,E\), with no specified residual dimension or individual residual weights. To see this, for any \(K\ge2\), take one residual column for every subset \(A\subseteq\{1,\ldots,K\}\) of size \(\lfloor K/2\rfloor\), put sign \(+1\) on \(A\) and \(-1\) on its complement, and divide the mass \(L\) equally among these columns. Permutation symmetry makes every residual off-diagonal inner product equal. Each column has sum zero for even \(K\), or sum \(-1\) for odd \(K\). Its common off-diagonal contribution is therefore
\[
-\frac{L}{K-1}\quad(K\text{ even}),\qquad
-\frac{L}{K}\quad(K\text{ odd}).
\]
After adding the aligned column, the full inner products are \(a-L/(K-1)\) or \(a-L/K\), respectively. These are exactly the thresholds in (1).

In particular, the largest even integer not exceeding \(R\) is attained whenever it is at least two; otherwise one row is attained. This proves the claimed exact universal maximum, not just a lower-order improvement.

For example, \(M=3,a=1,E=0\) gives the ordinary ratio \(R=3\). Three sign rows are nevertheless impossible by parity, and two rows with opposite residual signs attain the true maximum two.

If the individual residual weights or the number of coordinates are fixed in advance, additional restrictions can improve the bound. The sharpness assertion does not discard that distinction.

## 4. A uniform bound for the proposed windows

Assume
\[
\begin{gathered}
N\ge64,\qquad 0\le H\le \frac{N}{10\log(2N)},\\
M=\log(N!)-2\log2,\quad
a=(N-s_2(N)-2)\log2,\quad
E=H\log(2N)+4\log2.
\end{gathered}
\]
The proof below works even for real \(H\) in this range; integrality is needed only for the counting blocks.

First, \(s_2(N)\le N/8\). Indeed, if \(2^q\le N<2^{q+1}\), then \(q\ge6\) and
\[
s_2(N)\le q+1\le2^{q-3}\le N/8.
\]
The middle inequality holds at \(q=6\) and propagates by induction.

The elementary integral bounds
\[
\frac{24}{35}<\log2<\frac34
\]
follow from the two midpoint rectangles on \([1,3/2]\) and \([3/2,2]\), and the endpoint trapezoid on \([1,2]\), respectively, for the strictly convex function \(1/x\). Hence
\[
\begin{aligned}
\delta=a-E
 &=(N-s_2(N)-6)\log2-H\log(2N)\\
 &\ge(7N/8-6)\log2-N/10\\
 &>N/2-6>0.
\end{aligned}
\]
This establishes the necessary strict inequality \(E<a\) uniformly, rather than assuming it.

Since \(\log x\) is increasing,
\[
\log(N!)\le \int_1^N\log x\,dx+\log N
=N\log N-N+1+\log N.
\]
Because \(E>0\), the packing ratio is strictly below
\[
\frac{N\log N-N+1+\log N}{N/2-6}.
\]
For \(x\ge64\), the function \(x-13\log x-1\) is increasing. At \(64\),
\[
64-13\log64-1=63-78\log2>63-78(3/4)>0.
\]
Thus \(N>13\log N+1\), and
\[
N\log N-N+1+\log N
<2\log N\,(N/2-6).
\]
Combining these inequalities gives
\[
K<2\log N,
\]
also trivially when \(K=0\).

The full ratio and parity can be much smaller at small \(N\). As a diagnostic only, at \(N=64\), the largest allowed integer \(H\) is one and the ordinary ratio is approximately \(5.6599028788\); the sharp sign-only maximum is four. No claim about the actual number of Brown indices in this interval is being made.

## 5. Exact disjoint blocks and dyadic summation

This section assumes that the local bound applies to every closed integer interval \([n,n+h]\) with the stated admissible diameter \(h\). This endpoint convention is explicit: such an interval contains \(h+1\) integer positions. If the arithmetic statement uses a different convention, it must first be converted to this one.

Fix a dyadic \(N=2^j\ge64\), and let
\[
h_N=\left\lfloor\frac{N}{10\log(2N)}\right\rfloor,
\qquad \ell_N=h_N+1.
\]
Partition the integers \([N,2N-1]\) into consecutive blocks of \(\ell_N\) positions, with the last block truncated if needed. There are exactly
\[
B_N=\left\lceil\frac{N}{\ell_N}\right\rceil
<10\log(2N)+1
\]
blocks. The strict bound follows from \(\ell_N>N/(10\log(2N))\).

A block starting at \(b\in[N,2N-1]\) has diameter at most \(h_N\). The function \(x/\log(2x)\) is increasing here, so
\[
h_N\le \frac{N}{10\log(2N)}
\le \frac{b}{10\log(2b)}.
\]
The local theorem therefore applies at the actual block start \(b\). In particular, a final block containing only one integer has diameter zero and is admissible. Empty intersections contribute zero. There are no gaps, duplicated endpoints, or divisions by \(h_N\).

Using only the proposed \(4\log b\) estimate gives
\[
\#(S\cap[N,2N-1])
<40\log^2(2N)+4\log(2N).
\]
Using the proved \(2\log b\) estimate halves both coefficients.

For an integer \(X\ge64\), put \(J=\lfloor\log_2X\rfloor\). Cover the complete dyadic shells \(j=6,\ldots,J-1\), and the truncated shell \([2^J,X]\). Extending the latter to its full shell only increases an upper bound. Thus the proposed local estimate gives the completely explicit bound
\[
\begin{aligned}
\#(S\cap[64,X])
\le{}&
40(\log2)^2
\left(\frac{(J+1)(J+2)(2J+3)}6-91\right)\\
&+4\log2
\left(\frac{(J+1)(J+2)}2-21\right).
\end{aligned}
\]
Replace \(40,4\) by \(20,2\) when using Section 4. If a global count begins at zero or one, add the actual finite count below 64, or the safe bound 64. These formulae include \(X=64\). Real \(X\) is handled by replacing it with \(\lfloor X\rfloor\).

The dyadic formula has leading coefficient \(40/(3\log2)\) if only \(4\log N\) is used. It is valid but loses a constant compared with blocks whose lengths adapt to their own starting point.

## 6. Better organization and the full-ratio leading constant

Start at \(b_0=64\) and recursively define
\[
h_r=\left\lfloor\frac{b_r}{10\log(2b_r)}\right\rfloor,\qquad
b_{r+1}=b_r+h_r+1.
\]
Use the disjoint integer blocks \([b_r,b_{r+1}-1]\), truncating the final block at \(X\). This construction automatically respects every local diameter constraint.

Put \(t_r=\log b_r\). Since \(h_r+1=b_r/(10\log(2b_r))+O(1)\),
\[
t_{r+1}-t_r
=\frac1{10(t_r+\log2)}+O(t_r^{-2}).
\]
It follows by an elementary Riemann-sum estimate that
\[
\#\{r:b_r\le X\}=O((\log X)^2),\qquad
\sum_{b_r\le X}\log b_r
=\frac{10}{3}(\log X)^3+O((\log X)^2).
\]
For example, multiplying the increment formula by \(10t_r(t_r+\log2)\) gives \(t_r+O(1)\); summing and comparing with the integral of \(10t(t+\log2)\) proves the second estimate. The number of accumulated \(O(1)\) errors is only \(O((\log X)^2)\). The final overshoot has logarithmic size \(O(1/\log X)\), so it changes neither the leading coefficient nor the stated error order.

Accordingly, the candidate \(4\log N\) alone gives
\[
\#(S\cap[64,X])\le\frac{40}{3}(\log X)^3+O((\log X)^2).
\]
The uniform \(2\log N\) bound gives \(20/3\) instead.

For the strongest consequence, keep the full packing ratio. The integral estimates for \(\log(N!)\), together with \(s_2(N)=O(\log N)\), give, at the chosen maximal integer diameter,
\[
\begin{aligned}
M&=N\log N-N+O(\log N),\\
a&=N\log2+O(\log N),\\
E&=N/10+O(\log N).
\end{aligned}
\]
Therefore
\[
\frac{M-E}{a-E}
=\frac{\log N}{\log2-1/10}+O(1).
\]
The \(O(1)\) is uniform for these blocks. Summation proves the leading coefficient stated in Section 1:
\[
\frac{10}{3(\log2-1/10)}=5.619740669063934\ldots.
\]
Parity and the integer floors change each block's upper bound by at most a constant, hence change the global bound by at most \(O((\log X)^2)\).

More generally, for blocks of diameter asymptotic to \(cN/\log(2N)\), with fixed \(0<c\le1/10\), the same calculation gives leading coefficient
\[
\frac{1}{3c(\log2-c)}.
\]
This decreases throughout the allowed range, so the longest admissible windows are asymptotically best for this partition argument. Extending the input pair estimate to larger windows is not assumed here.

## 7. Why the scalar data do not imply a smaller order

The limitation can be made precise. For \(c=H\log(2N)/N\in[0,1/10]\), the exact packing allowance satisfies the uniform asymptotic
\[
P(M,a,E)=\frac{\log N}{\log2-c}+O(1).
\]
Indeed, the denominator is uniformly separated from zero; the integral factorial estimates and \(s_2(N)=O(\log N)\) give this expansion uniformly, and the parity correction is bounded.

Fix
\[
0<\alpha<C_*:=\frac{10}{3(\log2-1/10)}.
\]
For sufficiently large positive integers \(k\), set
\[
n_k=\left\lceil\exp\big((k/\alpha)^{1/3}\big)\right\rceil.
\]
After discarding a finite initial segment these integers are strictly increasing, and the resulting set \(A\) has
\[
\#(A\cap[1,X])=\alpha(\log X)^3+O(1).
\]
Its count in any admissible window is bounded by
\[
\begin{aligned}
\#(A\cap[N,N+H])
&\le\alpha\big(\log^3(N+H)-\log^3(N-1)\big)+1\\
&\le 3\alpha c\log N+O(1),
\end{aligned}
\]
uniformly for all the allowed \(H\), including zero. The uniform error follows from \(H/N=O(1/\log N)\) and the first two derivatives of \(\log^3 x\).

For every \(0\le c\le1/10\),
\[
3\alpha c(\log2-c)
\le 3\alpha(1/10)(\log2-1/10)
=\alpha/C_*<1.
\]
Hence the window count stays below the exact allowance \(P(M,a,E)\), with a positive multiple of \(\log N\) to spare, for every sufficiently large \(N\). Removing a further finite initial segment handles the finitely many smaller starting points; their windows have bounded upper endpoints.

Thus these scalar window restrictions admit sets with any leading coefficient strictly below \(C_*\). No summation, overlap accounting, or other reorganization that uses only those restrictions can yield \(o((\log X)^3)\), or a universal smaller leading coefficient than \(C_*\). Additional arithmetic relations, fixed individual prime weights, or consistency constraints linking different windows could still give a stronger theorem; none is ruled out by this example.

## 8. Independent exact tests and proof-source status

The separate script packing_synthetic_check.py uses only rational arithmetic and synthetic sign data; it does not import factorial computations or any arithmetic worker's code.

Completed checks:

- All 256 subsets of the eight residual sign rows on three coordinates, for each of 81 choices of nonnegative residual/aligned weights. Among these, 1,947 subsets met the strict packing hypotheses; 3,165 exact ceiling tests passed.
- Exact balanced-column equality constructions for every \(K=2,\ldots,12\). Both parity cases attain their respective energy lower bounds and common pairwise ceilings.
- For each odd equality example, the adjacent even size \(K+1\) attains the same scalar maximum.
- The parity obstruction \(M=3,a=1,E=0\), the empty family, a single row with zero residual mass, a zero-weight aligned coordinate with negative ceiling, and fixed-total-mass examples at the excluded boundary \(E=a\).

The script exited successfully and reported “all exact checks passed”. These finite checks supplement the written proof and do not establish any factorial or Brown-number classification.

The requested Lean file, lean/Brocard/Analytic/WeightedSignPackingEnergy.lean, now contains Brocard.Analytic.weighted_sign_packing_of_energy and Brocard.Analytic.weighted_sign_packing_card_bound. The first proves the scalar consequence for positive real K; the second covers natural row counts and handles K=0 separately, using the automatic mass condition w≤M. It uses no sorry and introduces no axioms.

The file is limited to the scalar consequence of the expanded energy inequality. Its scope does not include construction of weighted sign vectors, the sign parity refinement, the factorial estimates, or the global count. The pinned toolchain is leanprover/lean4:v4.24.0. No lean executable is available on PATH in this host, so a local build has not been performed; proof-source status must remain draft until the required pinned build and axiom audit succeed.
