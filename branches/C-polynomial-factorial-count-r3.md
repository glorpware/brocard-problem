# Fixed polynomial–factorial counting by root multiplicities

This is a separate extension of `C-brown-index-count-r3.md`, at the same base
`1b9187c444631a7887f18b80a284ffe490832830`. All constants below may depend
on the fixed polynomial and the fixed nonzero multiplier. No abc, GRH, or
announcement hypothesis is used. The verification note records review status.

### C5.44 Local root clusters with bounded total depth loss

Plain statement: Let \(P\in\mathbb Z[X]\) be nonzero of degree \(d\).
For every prime \(p\) there is an integer \(C_p\ge0\), zero outside a
finite set depending only on \(P\), such that whenever \(z\in\mathbb Z_p\)
and \(v_p(P(z))>C_p\), there is a root \(\alpha\in\mathbb Z_p\) of
multiplicity \(m\) with
\[
 v_p(z-\alpha)\ge\frac{v_p(P(z))-C_p}{m}.              \tag{1}
\]
If \(P(z)=0\), the statement has its usual infinite-valuation interpretation.
In the factorial application \(P(z)\ne0\).

Proof idea: For a nonzero constant polynomial, set \(C_p=v_p(P)\); the
high-valuation premise is then always false and only finitely many constants
are nonzero. Now assume \(\deg P\ge1\). Fix \(p\). List the finitely many roots of \(P\) in
\(\mathbb Z_p\). Around each root \(\alpha\) of multiplicity \(m\), choose
a sufficiently small closed and open ball, with all these balls disjoint.
On that ball factor
\(P(X)=(X-\alpha)^m U_\alpha(X)\); \(U_\alpha(\alpha)\ne0\).
Shrink the ball until \(v_p(U_\alpha(z))\) is the constant
\(v_p(U_\alpha(\alpha))\). On the compact complement, \(P\) has no zero,
so \(v_p(P(z))\) has a finite upper bound. Choose \(C_p\) at least that
bound, all the displayed constants, and zero. Values above \(C_p\) must
lie in one of the root balls, where (1) follows from the factorization.
If there is no integral \(p\)-adic root, compactness bounds the valuation
everywhere and the assertion is vacuous.

To obtain a finite exceptional set, write
\(P=c\prod_\nu F_\nu^{e_\nu}\), with distinct primitive irreducible
\(F_\nu\in\mathbb Z[X]\), \(c\in\mathbb Z\setminus\{0\}\), and let
\(F=\prod_\nu F_\nu\). Exclude primes dividing
\(c\operatorname{lc}(F)\operatorname{disc}(F)\).
At every other prime the radical has squarefree reduction. A residue class
where \(P(z)\) is divisible by \(p\) lifts by the simple-root Hensel lemma
to a unique \(\alpha\in\mathbb Z_p\); all other factors are units there.
Thus \(v_p(P(z))=m v_p(z-\alpha)\) exactly, and \(C_p=0\) works.
Resultants between different factors are included in \(\operatorname{disc}(F)\).
Consequently
\[
 C_P=\sum_p C_p\log p<\infty                         \tag{2}
\]
is independent of the factorial index. This compactness proof asserts
existence of the constants; it supplies no numerical cutoff in this note.

### C5.45 The one-distinct-root and perfect-power cases

Plain statement: If \(P=cQ^r\), where \(c\ne0\) is an integer,
\(Q\in\mathbb Z[X]\), and \(r\ge2\), then for fixed nonzero integral
\(s\), the equation \(P(x)=s n!\) has only finitely many solution indices.
In particular this handles every integral degree-\(d\ge2\) polynomial with only
one distinct complex root.

Proof idea: For all sufficiently large \(n\), Bertrand's postulate gives
a prime \(p\in(n/2,n]\) not dividing \(cs\). Its factorial valuation is
one, whereas the valuation of \(cQ(x)^r\) is divisible by \(r\), a
contradiction. For example, taking \(n\) above a fixed number exceeding
\(2|cs|+4\) suffices. A degree-at-least-two polynomial with one distinct root has rational
root and is \(c(aX+b)^d\), with \(a,b,c\in\mathbb Z\), \(a,c\ne0\),
\(\gcd(a,b)=1\): rationality follows from the coefficients, and the
integrality of \(c\) follows from Gauss's lemma. Thus it falls in the
perfect-power case. This finite-index statement does not require positivity
of \(c\) or \(s\).

**Lean:** [`Brocard.PolynomialCount.perfect_power_exclusion`](../lean/Brocard/Analytic/PerfectPowerExclusion.lean) handles the perfect-power case uniformly in \(Q,r\), with \(n<2\max(|c|,|s|)\). For the one-root case it divides off a linear factor and applies C5.49.

### C5.46 Polylogarithmic count for every fixed integral polynomial

Plain statement: For fixed \(P\in\mathbb Z[X]\) of degree \(d\ge2\)
and fixed \(s\in\mathbb Z\setminus\{0\}\),
\[
 \#\{1\le n\le X:P(x)=s n!\text{ for some }x\in\mathbb Z\}
 =O_{P,s}((1+\log X)^3).                             \tag{3}
\]
Neither squarefreeness, monicity nor irreducibility is required. The count
is of indices, with one arbitrary integral witness chosen at each index.

Proof idea: The one-distinct-root case is C5.45, so assume that \(P\) has
at least two distinct roots. Work in a closed integer window \([N,N+H]\)
with \(H\le N\) and \(N\) sufficiently large depending only on \(P,s\).
Choose one witness \(x_i\) for each of the \(K\) solution indices. They
are distinct, since \(s\ne0\) and factorials are strictly increasing here.
Set
\[
 M=\log(|s|N!),\quad D=H\log(2N),\quad
 e_p=v_p(|s|N!),\quad E_p=\max(e_p-C_p,0).
\]
Take \(N\) beyond all prime divisors of \(s\), so
\(\sum_{p\le N}e_p\log p=M\). From C5.44,
\[
 S=\sum_{p\le N}E_p\log p\ge M-C_P.                  \tag{4}
\]

**Vandermonde lower bound.** For any \(k\) selected witnesses, let
\(V=\prod_{i<j}(x_j-x_i)\ne0\). At each prime with \(E_p>0\), group
the witnesses by their local root from C5.44. If a root of multiplicity
\(m_\alpha\) receives \(k_\alpha\) witnesses, each difference within
the group has valuation at least \(E_p/m_\alpha\). No rounding loss is
necessary: an integer valuation at least this real number gives precisely
the same real lower bound. Thus
\[
 v_p(V)\ge\frac{E_p}{2}
 \sum_\alpha\frac{k_\alpha^2-k_\alpha}{m_\alpha}
 \ge\frac{E_p}{2}\left(\frac{k^2}{d}-k\right).         \tag{5}
\]
The last step uses Cauchy--Schwarz,
\(\sum k_\alpha^2/m_\alpha\ge k^2/\sum m_\alpha\ge k^2/d\), and
\(\sum k_\alpha/m_\alpha\le k\). For \(k\ge d\), (4) and (5) yield
\[
 \log|V|\ge\tfrac12(k^2/d-k)(M-C_P).                 \tag{6}
\]
The nonnegative coefficient condition \(k\ge d\) is retained explicitly.

**Gain at one good prime.** Fix a prime \(p_0\) outside the exceptional
set of C5.44 and not dividing \(s\). If \(P\) has no root modulo \(p_0\),
there are no solutions with \(n\ge p_0\), and we are done. Otherwise
partition the witnesses among its at most \(d\) root classes and retain
a largest class, of size \(k\ge K/d\). Its root multiplicity \(m\) is
at most \(d-1\), since the polynomial has at least two distinct roots.
Put
\[
 \delta=1/m-1/d\ge\frac1{d(d-1)},\qquad
 W=v_{p_0}(N!)\log p_0.
\]
At this prime the actual lower bound is \(W(k^2-k)/(2m)\).
Its improvement over the baseline contribution in (5) is
\[
 \frac W2\left(\delta k^2+(1-1/m)k\right)
 \ge\frac{\delta W k^2}{2}.                           \tag{7}
\]
Consequently (6) improves to
\[
 2\log|V|\ge(k^2/d-k)(M-C_P)+\delta W k^2.            \tag{8}
\]
If the retained class has \(k<d\), then \(K<d^2\), already a uniform
constant bound, and the rest of the argument is unnecessary.

**Archimedean upper bound.** The leading term of a fixed degree-\(d\)
polynomial gives a constant \(C\ge1\) such that every relevant witness
has \(|x_i|\le C(|s|i!)^{1/d}\), after increasing the initial threshold.
This bound covers both signs of \(x_i\) and any nonzero leading coefficient.
Hence there is a fixed \(A\ge0\) such that
\[
 \log|x_i-x_j|\le(M+D+A)/d,
 \qquad 2\log|V|\le\frac{k^2-k}{d}(M+D+A).           \tag{9}
\]
Comparing (8) and (9), dividing by \(k>0\), and retaining a weaker
nonnegative upper bound gives
\[
 k\left(\delta W-\frac{D+C_P+A}{d}\right)
 \le(1-1/d)M-C_P-(D+A)/d
 \le(1-1/d)M.                                       \tag{10}
\]
This is the precise balance between the one-prime gain and the signed
archimedean Vandermonde bound.

Write \(c_0=\log p_0/(p_0-1)>0\). Legendre's formula gives
\(W=c_0N+O_{p_0}(\log N)\). Choose
\(\eta=c_0/[4(d-1)]\). If
\[
 H\le\eta N/\log(2N),
\]
then the bracket in (10) is at least
\(c_0N/[2d(d-1)]\) for all sufficiently large \(N\). Since
\(M=O_s(N\log N)\), it follows that \(k=O_{P,s}(\log N)\), and
\(K\le dk=O_{P,s}(\log N)\). If \(\eta\) is large, one can reduce it
to at most one so that \(H\le N\) is automatic past the fixed threshold.

Finally, in every dyadic shell \([Y,2Y)\), use consecutive integer blocks
of length \(\lfloor\eta Y/\log(2Y)\rfloor+1\), truncating the last block.
Monotonicity of \(t/\log(2t)\) makes every actual block admissible at its
own start. There are \(O_{P,s}(\log Y)\) blocks, each contributing
\(O_{P,s}(\log Y)\). Summing the shells gives (3). Finitely many smaller
indices are absorbed in the constant.

**Lean:** [`Brocard.PolynomialCount.integral_polynomial_count`](../lean/Brocard/Analytic/PolynomialFactorialCount.lean) checks the conclusion by the following alternative proof.

#### A single earlier value controls later residues

Let \(A\) be the leading coefficient. If all hits have
\(n<2|s|+2|A|+2\), there is nothing to count beyond that bound.
Otherwise fix one larger hit \(P(w)=s n_0!\). A Bertrand prime
\(n_0/2<p\le n_0\) avoids \(sA\) and divides \(P(w)\) exactly once.
Only this last property and \(p\nmid A\) are used for clustering.

For a later window starting at \(N\), write \(E=v_p(N!)\) and
\(e=\lfloor(E-2)/(d-1)\rfloor\), taking \(N\) large enough for \(E\ge2\).
Within any residue class modulo \(p\), the witnesses occupy at most
\(d-1\) classes modulo \(p^{e+1}\). Indeed, suppose \(d\) nodes \(x_i\)
in the first class are distinct modulo \(p^{e+1}\). Divide \(P\)
successively by the monic polynomials \(X-x_i\). At each step all
remaining values of the quotient lose at most \(e\) powers of \(p\),
since the differences \(x_i-x_j\) have valuation at most \(e\).
Thus every remainder vanishes modulo \(p^2\), giving
\[
 P(w)\equiv A\prod_i (w-x_i)\pmod {p^2}.
\]
Some factor must vanish modulo \(p\). All then do, contradicting
\(p\parallel P(w)\) since \(d\ge2\).

Take \(k\) witnesses from distinct indices in one deep class.
Set \(D=\binom{k}{2}\), \(c=\sum_{0\le j<k}\lfloor j/d\rfloor\),
\(R=N!/p^E\), and \(V=\prod_{i<j}|x_i-x_j|\). The factorials
strictly increase in the window, so \(V>0\). Evaluate the basis
\(X^{j\bmod d}P(X)^{\lfloor j/d\rfloor}\) on the witnesses.
The degrees are \(0,\ldots,k-1\), so the absolute determinant is
\(|A|^c V\). The columns give the divisor \(R^c\), and the differences
give \(p^{(e+1)D}\). Coprimality allows multiplication of these divisors.

For \(H\le N\), the height estimate in `difference_bound` gives
\(|x_i-x_j|^d\le B N!(2N)^H\) with \(B\) fixed. Combining the bounds,
using \(dc\le D\le dc+kd\) and \(\log R\le N\log N\), gives
\[
 D\big((d(e+1)-E)\log p-\log |A|-\log B-H\log(2N)\big)
 \le kdN\log N.
\]
Put \(L=16pd\). For \(N\ge2p(d+2)\), the first term in parentheses
is at least \(4N/L\) by \(E\ge\lfloor N/p\rfloor\). For sufficiently
large \(N\), the two fixed logarithms cost at most \(N/L\), and
\(H\le N/(L\log(2N))\) costs at most another \(N/L\).
Consequently \(k\le(1+2dL)\log N\). There are at most \(p(d-1)\)
deep classes. Dyadic summation as above finishes the proof.
The constants can depend on the chosen prime. This argument supplies
neither a uniform bound across polynomials nor a last possible index.

## Scope tests and invalid shortcuts

For repeated roots it is false that \(P\) occupies at most \(d\) root
classes modulo \(p^e\): \(X^2\equiv0\pmod{p^e}\) has
\(p^{\lfloor e/2\rfloor}\) solutions. Equations (1) and (5) use root
multiplicities and depths, rather than this false class bound.

Discarding all bad primes loses \(O_P(N)\) logarithmic factorial mass,
which can exceed the aligned-prime gain in (7). C5.44 instead loses only
the fixed \(C_P\). For \(P=X(X-2)\), the bad prime 2 is instructive:
near either root the valuation of the other factor is one, so a bounded
depth correction suffices although deleting the entire 2-part would lose
approximately \(N\log2\). When \(P\) has repeated roots,
\(\operatorname{disc}(P)=0\); the finite exceptional set must use the
squarefree radical and include cross-factor resultants.

Nonmonic leading coefficients affect only the fixed bad set and the constant
\(A\) in (9). A fixed denominator in the coefficients or in \(s\) can be
cleared once to obtain integral data. A fixed denominator lattice for \(x\)
can similarly be cleared by substitution and multiplying by its \(d\)-th
power. The theorem does not cover unbounded rational denominators, varying
polynomials, or multipliers depending on \(n\).

The theorem counts sparse indices, including isolated ones. It supplies
neither unconditional finiteness in the general case nor an effective
largest-index bound for Brown solutions. The published BPZ benchmark and
Gallagher comparison, along with the scope of the later-literature search,
are documented in the companion Brown note and the research verification file.
