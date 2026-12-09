# K4: several bases, relation subtori, and effective joint discrepancy

**Evidence status:** derived written proofs, refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database).
None of the analytic statements below is claimed to have been checked
in Lean. All results are unconditional except the explicitly stated
Diophantine hypothesis in Theorem 6.1. The repository's standing abc hypothesis
is not used. No novelty is claimed.

Written on 2026-12-09. Claim mapping: K4.12 (the limiting law for finitely
many real bases), K4.13
(an effective discrepancy bound for two multiplicatively independent integer
bases), and K4.14 (a conditional polynomial discrepancy bound).

## 1. Scope, notation, and inspected inputs

Let \(\mathbb T=\mathbb R/\mathbb Z\), write
\(e(t)=\exp(2\pi i t)\), and let `log` denote the natural logarithm. For fixed
real bases \(b_1,\ldots,b_r>1\), put

\[
 a_i=\frac1{\log b_i},\qquad
 a=(a_1,\ldots,a_r),\qquad
 X_n=a\log(n!)\pmod{\mathbb Z^r}\quad(n\ge1).
 \tag{1.1}
\]

The distinction between two bases and a larger family is essential. For two
bases, irrationality of \(\log b_1/\log b_2\) rules out every nonzero integer
relation between their reciprocal logarithms. For three or more bases,
pairwise irrationality does not rule out a relation involving several
reciprocal logarithms. Section 3 describes the precise limiting measure in
both situations.

The statements used from the following sources were inspected on 2026-12-09.

| Source | Inspected location | Input |
| --- | --- | --- |
| [NIST DLMF](https://dlmf.nist.gov/5.15#E1) | Equation 5.15.1 | The trigamma series. |
| [J. Arias de Reyna, *Explicit van der Corput's d-th derivative estimate*, arXiv:2407.02094v1](https://arxiv.org/html/2407.02094v1) | Section 2, Lemma 5, including its proof | An explicit second derivative estimate, stated in Section 2 below. |
| [H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory II*, author-hosted manuscript](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf) | Theorem E.4, printed p. 363 (PDF page 373) | Degree-bounded upper and lower trigonometric approximations to an arc. |
| Same manuscript | Theorem F.5, printed p. 405 (PDF page 415) | The multidimensional Weyl criterion. |
| Same manuscript | Theorem F.10, printed pp. 410–411 (PDF pages 420–421) | The product minorant; its two-dimensional version is proved again below. |

The source inputs are classical analytic tools. The bounds with constants
\(40\), \(5\), and \(480\), the elementary separation argument for integer
powers, and the applications here are deductions written out in this note.
The explicit second derivative estimate strengthens the bookkeeping in the
existing [foundation note](K4-factorial-phase-laws.md); its qualitative
consequences agree with that note. No theorem about linear forms in logarithms
is imported.

## 2. A completely explicit factorial exponential-sum bound

### Lemma 2.1: a bound uniform in every nonzero real coefficient

For every real \(\beta\ne0\) and every integer \(N\ge1\),

\[
 \left|\sum_{n=1}^{N}e\bigl(\beta\log(n!)\bigr)\right|
 \le40\left(\sqrt{|\beta|N}+\sqrt{N/|\beta|}\right).
 \tag{2.1}
\]

Thus a fixed nonzero \(\beta\) gives a normalized average
\(O_\beta(N^{-1/2})\). The explicit dependence on \(\beta\) matters when a
Fourier cutoff grows with \(N\).

**Proof.** Set \(g(x)=\log\Gamma(x+1)\). DLMF 5.15.1 and comparison of a
decreasing positive series with its integral give, for \(x\ge1\),

\[
 \frac1{x+1}\le g''(x)=\sum_{k=0}^{\infty}\frac1{(x+1+k)^2}
 \le\frac1{x+1}+\frac1{(x+1)^2}\le\frac1x.
 \tag{2.2}
\]

Here \(g(n)=\log(n!)\), including \(g(1)=0\). Put \(t=|\beta|>0\).
Complex conjugation allows us to take a positive phase coefficient \(t\).

The inspected Lemma 5 of Arias de Reyna states that, if \(Y\ge1\) and a
twice continuously differentiable real phase satisfies
\(0<\lambda\le f''\le\Lambda\) on \((X,X+Y]\), then

\[
 \left|\sum_{X<n\le X+Y}e(f(n))\right|
 \le\frac{A}{\sqrt\lambda}(\Lambda Y+2),\qquad
 A=\frac2{\sqrt\pi}\left(1+\sqrt{1+3\pi/8}\right)<3.
 \tag{2.3}
\]

For each power of two \(M<N\), consider the nonempty block
\(M<n\le\min(2M,N)\). Its length
\(Y=\min(M,N-M)\) is an integer at least one. On its real interval, (2.2)
allows
\(\lambda=t/(3M)\) and \(\Lambda=t/M\). Therefore (2.3) bounds the block by

\[
 3\sqrt{3M/t}\,(t+2)
 \le6\sqrt3\left(\sqrt{tM}+\sqrt{M/t}\right).
 \tag{2.4}
\]

These blocks partition the integers from \(2\) to \(N\), with no duplicated
endpoints. Since

\[
 \sum_{\substack{M<N\\M\text{ a power of }2}}\sqrt M
 \le\frac{\sqrt N}{1-2^{-1/2}},
\]

their total is at most
\(6\sqrt3(1-2^{-1/2})^{-1}
(\sqrt{tN}+\sqrt{N/t})\). The \(n=1\) term contributes one, and
\(\sqrt{tN}+\sqrt{N/t}\ge2\). The resulting coefficient is less than
\(40\), proving (2.1). For \(N=1\), the same inequality is immediate.
\(\square\)

## 3. K4.12: the law for an arbitrary finite family of real bases

Define the integer relation lattice and its annihilator by

\[
 \Lambda_a=\{h\in\mathbb Z^r:h\cdot a=0\},
 \qquad
 H_a=\{x\in\mathbb T^r:h\cdot x=0\pmod1
                         \text{ for every }h\in\Lambda_a\}.
 \tag{3.1}
\]

The notation \(h\cdot x\pmod1\) is independent of the chosen real
representatives of \(x\), because \(h\) has integer coordinates.

### Theorem 3.1: Haar measure on the relation subtorus

For every finite \(r\ge1\) and every fixed choice \(b_1,\ldots,b_r>1\),
\(H_a\) is a connected subtorus of dimension

\[
 q=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\{a_1,\ldots,a_r\}.
 \tag{3.2}
\]

If \(m_{H_a}\) denotes its Haar probability measure, then

\[
 \frac1N\sum_{n=1}^N\delta_{X_n}\ \Longrightarrow\ m_{H_a}.
 \tag{3.3}
\]

Equivalently, every continuous function \(F:\mathbb T^r\to\mathbb C\)
satisfies

\[
 \frac1N\sum_{n=1}^NF(X_n)\longrightarrow\int_{H_a}F\,dm_{H_a}.
 \tag{3.4}
\]

In particular, full joint independence of the limiting uniform coordinates
holds if and only if \(a_1,\ldots,a_r\) are linearly independent over
\(\mathbb Q\). This criterion concerns reciprocal logarithms.

**Proof.** Choose a rational basis of the span in (3.2), and clear all
denominators in the representations of the \(a_i\). This gives a vector
\(\gamma=(\gamma_1,\ldots,\gamma_q)\) of rationally independent reals and an
integer matrix \(M\in\mathbb Z^{r\times q}\) of rank \(q\) such that

\[
 a=M\gamma.
 \tag{3.5}
\]

Indeed, one may divide the chosen basis elements by a common denominator and
use the resulting integer coefficients as the rows of \(M\). Those rows
span \(\mathbb Q^q\), since the \(a_i\) span the original space.

For every nonzero \(k\in\mathbb Z^q\), rational independence gives
\(k\cdot\gamma\ne0\). Lemma 2.1 therefore implies

\[
 \frac1N\sum_{n=1}^Ne\bigl(k\cdot\gamma\log(n!)\bigr)
 \longrightarrow0.
 \tag{3.6}
\]

The multidimensional Weyl criterion gives uniform distribution of
\(\gamma\log(n!)\pmod1\) on \(\mathbb T^q\). Applying the continuous
homomorphism \(y\mapsto My\pmod1\) proves convergence of \(X_n\) to the
pushforward of uniform measure on \(\mathbb T^q\).

For completeness, this image is precisely the group in (3.1). We have
\(\Lambda_a=\ker_{\mathbb Z}(M^{\mathsf T})\): an integer relation between
the \(a_i\) becomes a rational relation between the \(\gamma_j\), and thus
all its coefficients vanish. Integer row and column reduction (Smith normal
form) supplies invertible integer coordinate changes reducing \(M\) to an
\(r\times q\) diagonal matrix with nonzero diagonal entries in its first
\(q\) positions. Each nonzero integer multiplication is surjective on
\(\mathbb T\). In those coordinates the image is
\(\mathbb T^q\times\{0\}^{r-q}\), and its annihilating integer characters
are exactly the vectors whose first \(q\) coordinates vanish. Undoing the
coordinate changes proves that the image equals \(H_a\), and that it is
connected of dimension \(q\).

The pushforward probability is translation invariant on the image: any
translation in that image lifts to a translation on \(\mathbb T^q\), which
preserves uniform measure. It is consequently Haar probability on \(H_a\).
Finally, \(H_a=\mathbb T^r\) holds exactly when \(q=r\), equivalently when
\(\Lambda_a=\{0\}\). This proves all assertions. \(\square\)

There is also a direct Fourier description, useful for checking the exact
relations:

\[
 \frac1N\sum_{n=1}^Ne(h\cdot X_n)
 =\begin{cases}
 1,&h\in\Lambda_a,\\
 O_{h,a}(N^{-1/2}),&h\notin\Lambda_a.
 \end{cases}
 \tag{3.7}
\]

The first line is an identity for every \(N\), not merely a limiting
statement. The second follows from (2.1) with \(\beta=h\cdot a\).

### Corollary 3.2: boxes and relative-proximity events

For any fixed circular arcs \(I_1,\ldots,I_r\), including closed arcs,
singletons, empty arcs, and the whole circle,

\[
 \frac1N\#\{n\le N:X_n\in I_1\times\cdots\times I_r\}
 \longrightarrow m_{H_a}(I_1\times\cdots\times I_r).
 \tag{3.8}
\]

Each coordinate marginal of \(m_{H_a}\) is uniform: the corresponding row of
\(M\) in the proof is a nonzero integer vector, since \(a_i>0\), and thus
maps \(\mathbb T^q\) onto \(\mathbb T\). Every boundary hyperplane of such a
box has measure zero. This proves (3.8) from (3.3) and also handles degenerate
arcs.

For \(0\le d_i<1\), the exact event
\(\exists j_i\ge0:\ |b_i^{j_i}-n!|\le d_i n!\) corresponds to the closed
phase arc

\[
 I_i=\left[-\log_{b_i}(1+d_i),-\log_{b_i}(1-d_i)\right]\pmod1,
 \tag{3.9}
\]

where an interval of length at least one means the whole circle. This is the
exact equivalence proved in the foundation note. Therefore the joint density
is the right side of (3.8) with these arcs. It is a product of the individual
arc lengths whenever \(\Lambda_a=\{0\}\); a nontrivial relation requires
integration on \(H_a\) instead.

### Example 3.3: pairwise independence does not imply joint independence

Take

\[
 b_1=e,\qquad
 b_2=\exp(1/\sqrt2),\qquad
 b_3=\exp\bigl(1/(1+\sqrt2)\bigr).
 \tag{3.10}
\]

Their reciprocal logarithms are \((1,\sqrt2,1+\sqrt2)\). The three distinct
pairwise logarithmic ratios, in one orientation, are
\(\sqrt2\), \(1+\sqrt2\), and \(1+1/\sqrt2\), all irrational. Nevertheless,

\[
 X_{n,3}=X_{n,1}+X_{n,2}\pmod1\qquad\text{for every }n.
 \tag{3.11}
\]

The limiting law is \((U,V,U+V\pmod1)\), where \(U,V\) are independent
uniform circle variables. Each pair is independent, whereas the triple lies
on a two-dimensional subtorus. For a numerical distinction, if
\(J=[0,1/4)\), then

\[
 \Pr(U\in J,V\in J,U+V\pmod1\in J)=\frac1{32},
 \qquad |J|^3=\frac1{64}.
 \tag{3.12}
\]

The first probability is the area of the triangle
\(0\le U,V\) and \(U+V<1/4\). This counterexample uses real bases. It does
not assert the existence of the same kind of relation for the integer bases
\(2,3,5\), and this note makes no claim that their reciprocal logarithms are
rationally independent.

## 4. A finite two-dimensional discrepancy inequality

For points \(z_1,\ldots,z_N\in\mathbb T^2\), let

\[
 D_N^{\square}(z)=
 \sup_{I,J}\left|\frac1N\#\{n\le N:z_n\in I\times J\}-|I|\,|J|\right|,
 \tag{4.1}
\]

where the supremum is over circular arcs, with any choices of included or
excluded endpoints. Singletons, empty arcs, and the whole circle are allowed.
Write

\[
 r(h)=\max(1,|h_1|)\max(1,|h_2|),\qquad
 E_N(h)=\frac1N\sum_{n=1}^Ne(h\cdot z_n).
\]

### Lemma 4.1: an explicit box inequality

For every integer \(H\ge1\),

\[
 D_N^{\square}(z)
 \le\frac5{H+1}
 +12\sum_{\substack{h\in\mathbb Z^2\\0<\|h\|_\infty\le H}}
                  \frac{|E_N(h)|}{r(h)}.
 \tag{4.2}
\]

**Proof.** Put \(\delta=1/(H+1)\). For a closed proper nondegenerate arc
\(I\) of length \(\ell\), Theorem E.4 of Montgomery–Vaughan gives real
trigonometric polynomials \(T_I^-\le\mathbf1_I\le T_I^+\), of degree at
most \(H\), with means \(\ell\pm\delta\). In particular \(T_I^+\ge0\).
Their one-sided \(L^1\) errors equal \(\delta\). Hence, for
\(0<|k|\le H\),

\[
 |\widehat T_I^\pm(k)|
 \le |\widehat{\mathbf1_I}(k)|+\delta
 \le\frac1{\pi|k|}+\delta
 \le\frac2{|k|},
 \qquad |\widehat T_I^\pm(0)|\le2.
 \tag{4.3}
\]

For the whole circle or the empty arc, take respectively
\(T_I^\pm=1\pm\delta\) or \(T_I^\pm=\pm\delta\). These choices satisfy
the same bounds and mean identities. A singleton, and other endpoint
conventions, can instead be obtained by limits after the estimate below.

Given two arcs \(I,J\), write \(U_1=T_I^+\), \(L_1=T_I^-\),
\(U_2=T_J^+\), and \(L_2=T_J^-\), and define

\[
 P^+=U_1U_2,\qquad
 P^-=L_1U_2+U_1L_2-U_1U_2.
 \tag{4.4}
\]

Products here separate the two coordinates. They obey
\(P^-\le\mathbf1_{I\times J}\le P^+\). To verify the lower inequality
directly, put \(u_i=\mathbf1_{I_i}\),
\(d_i=U_i-u_i\ge0\), and \(v_i=u_i-L_i\ge0\). Expansion gives

\[
 P^-=u_1u_2-d_1d_2-v_1U_2-v_2U_1\le u_1u_2.
\]

This is the two-dimensional product minorant in Theorem F.10. If
\(\ell_1=|I|\), \(\ell_2=|J|\), the constant coefficients are

\[
 \begin{split}
 \widehat P^+(0)&=\ell_1\ell_2+\delta(\ell_1+\ell_2)+\delta^2,\\
 \widehat P^-(0)&=\ell_1\ell_2-\delta(\ell_1+\ell_2)-3\delta^2.
 \end{split}
 \tag{4.5}
\]

Their errors relative to \(\ell_1\ell_2\) are at most \(5\delta\).
Equation (4.3) bounds every Fourier coefficient of each product term in
(4.4) by \(4/r(h)\), so \(|\widehat P^\pm(h)|\le12/r(h)\).
Average the pointwise bounds over \(z_1,\ldots,z_N\), expand the finite
Fourier sums, and subtract \(\ell_1\ell_2\). This proves (4.2) for the
arcs considered so far.

For any fixed finite sample, closed arcs whose endpoints move monotonically
toward desired endpoints can include or exclude each boundary sample point
as prescribed, while their lengths tend to the desired length. A decreasing
closed arc gives a singleton. Applying the same uniform bound and taking
these limits proves every endpoint convention in (4.1), without an added
constant. \(\square\)

The complete weight sum in (4.2) is

\[
 W_H:=\sum_{0<\|h\|_\infty\le H}\frac1{r(h)}
      =\left(1+2\sum_{k=1}^H\frac1k\right)^2-1
      \le(3+2\log H)^2-1.
 \tag{4.6}
\]

Both positive and negative frequencies and the two coordinate axes are
included. In particular there is no missing frequency multiplicity in the
constants below.

## 5. K4.13: an effective bound for two independent integer bases

### Theorem 5.1: elementary logarithmic rate, with a finite bound

Let \(b_1,b_2\ge2\) be fixed integers that are multiplicatively independent:
\(b_1^u b_2^v=1\), for integers \(u,v\), implies \(u=v=0\). Define

\[
 L_i=\log b_i,\qquad Q=b_1b_2,\qquad
 a_* =L_1^{-1}+L_2^{-1}.
\]

For \(X_n=(\log_{b_1}(n!),\log_{b_2}(n!))\pmod1\), every pair of
integers \(N,H\ge1\) satisfies

\[
 D_N^{\square}(X)
 \le\min\left\{1,\frac5{H+1}
 +\frac{480W_H}{\sqrt N}
       \left(\sqrt{a_*H}+\sqrt{L_1L_2}\,Q^{H/2}\right)\right\}.
 \tag{5.1}
\]

Consequently,

\[
 D_N^{\square}(X)\ll_{b_1,b_2}\frac1{\log N}\qquad(N\longrightarrow\infty).
 \tag{5.2}
\]

The finite estimate (5.1) has numerical constants and supplies a computable
bound for every \(N\). It does not conceal an ineffective constant from a
Diophantine approximation theorem.

**Remark (size of the bound).** For \(b_1=2\), \(b_2=3\) the right side of
(5.1), minimized over \(H\), equals the trivial value 1 for every
\(N\le10^{13}\). A floating-point evaluation of the formula gives about
0.949 at \(N=10^{14}\) (\(H=5\)), 0.813 at \(10^{15}\), 0.708 at
\(10^{16}\), 0.558 at \(10^{18}\), 0.455 at \(10^{20}\), 0.228 at
\(10^{30}\), 0.110 at \(10^{50}\) and 0.046 at \(10^{100}\). The bound
therefore says nothing about the computed range \(N\le10^6\) of K4.4 and
K4.17; its content is the effective rate (5.2).

**Proof.** For a nonzero integer vector \(h\) with
\(\|h\|_\infty\le H\), write

\[
 \beta_h=\frac{h_1}{L_1}+\frac{h_2}{L_2}
         =\frac{h_1L_2+h_2L_1}{L_1L_2}.
 \tag{5.3}
\]

With \(h_i^+=\max(h_i,0)\) and \(h_i^-=\max(-h_i,0)\), define the
positive integers

\[
 A=b_2^{h_1^+}b_1^{h_2^+},\qquad
 B=b_2^{h_1^-}b_1^{h_2^-}.
\]

Multiplicative independence gives \(A\ne B\), and
\(\max(A,B)\le Q^H\). Integration of \(1/t\) between the two distinct
integers gives

\[
 |\log(A/B)|\ge\frac{|A-B|}{\max(A,B)}\ge Q^{-H}.
\]

Thus every frequency in the box obeys both bounds

\[
 \frac{Q^{-H}}{L_1L_2}\le|\beta_h|\le a_*H.
 \tag{5.4}
\]

Lemma 2.1 now yields

\[
 |E_N(h)|
 \le\frac{40}{\sqrt N}
       \left(\sqrt{a_*H}+\sqrt{L_1L_2}\,Q^{H/2}\right).
 \tag{5.5}
\]

Substitution into (4.2), followed by (4.6), proves (5.1); the additional
bound \(D_N^{\square}\le1\) is immediate from the definition.

For \(N\ge Q^2\), take

\[
 H=\left\lfloor\frac{\log N}{2\log Q}\right\rfloor\ge1.
 \tag{5.6}
\]

Then \(5/(H+1)\le10\log Q/\log N\) and \(Q^{H/2}\le N^{1/4}\).
In particular, the following more directly evaluable version holds with
this \(H\):

\[
 D_N^{\square}(X)
 \le\min\left\{1,
 \frac{10\log Q}{\log N}
 +480W_H\left(\sqrt{\frac{a_*H}{N}}
                      +\sqrt{L_1L_2}\,N^{-1/4}\right)\right\}.
 \tag{5.7}
\]

Here \(H=O_{b_1,b_2}(\log N)\) and
\(W_H=O_{b_1,b_2}((1+\log\log N)^2)\), so the second term is
\(o(1/\log N)\). This proves (5.2). For \(N<Q^2\), (5.1) or the trivial
bound one remains available. \(\square\)

### Corollary 5.2: an effective simultaneous relative-proximity law

Under Theorem 5.1, for any fixed \(d_1,d_2\ge0\), put

\[
 p_b(d)=
 \begin{cases}
 \min\left(1,\dfrac{\log((1+d)/(1-d))}{\log b}\right),&0\le d<1,\\
 1,&d\ge1.
 \end{cases}
\]

If \(C_N\) counts the indices \(1\le n\le N\) satisfying both
\(\exists j_i\ge0:\ |b_i^{j_i}-n!|\le d_i n!\), then

\[
 \left|\frac{C_N}{N}-p_{b_1}(d_1)p_{b_2}(d_2)\right|
 \le D_N^{\square}(X).
 \tag{5.8}
\]

For \(d_i<1\), use the exact closed arc in (3.9); for \(d_i\ge1\), the
choice \(j_i=0\) shows the event holds for every \(n\ge1\). Thus zero
tolerance, saturation, and closed endpoints require no additional error.
Combining (5.8) with (5.2) gives
\(C_N=Np_{b_1}(d_1)p_{b_2}(d_2)+O_{b_1,b_2}(N/\log N)\), uniformly in
the tolerances. Uniformity also permits one fixed pair of tolerances chosen
for each horizon \(N\); it does not by itself prove a theorem for
tolerances varying separately with every index \(n\).

## 6. K4.14: a conditional polynomial rate

### Theorem 6.1: explicit Diophantine hypothesis and conclusion

Let \(b_1,b_2>1\) be fixed real bases. Suppose that specified constants
\(c>0\) and \(\kappa\ge1\) satisfy

\[
 \left|\frac{h_1}{\log b_1}+\frac{h_2}{\log b_2}\right|
 \ge c\,\|h\|_\infty^{-\kappa}
 \qquad\text{for every }h\in\mathbb Z^2\setminus\{0\}.
 \tag{6.1}
\]

Put \(a_*=(\log b_1)^{-1}+(\log b_2)^{-1}\) and
\(B_* =\sqrt{a_*}+c^{-1/2}\). With \(X_n\) as in Theorem 5.1,

\[
 D_N^{\square}(X)
 \le\min\left\{1,\frac5{H+1}
             +480B_*W_H N^{-1/2}H^{\kappa/2}\right\}
 \quad(N,H\ge1).
 \tag{6.2}
\]

For every integer \(N\ge10000\), the explicit consequence

\[
 D_N^{\square}(X)
 \le\min\left\{1,
 (5+12000B_*)N^{-1/(\kappa+2)}
              (\log(2N))^{4/(\kappa+2)}\right\}
 \tag{6.3}
\]

holds. In particular this is a polynomial discrepancy rate, up to the
displayed logarithmic factor, conditional on (6.1).

**Proof.** At frequencies \(0<\|h\|_\infty\le H\), (6.1) gives
\(|\beta_h|\ge cH^{-\kappa}\), while the triangle inequality gives
\(|\beta_h|\le a_*H\). Since \(\kappa\ge1\), Lemma 2.1 implies

\[
 |E_N(h)|\le40N^{-1/2}
              \left(\sqrt{a_*}\,H^{1/2}+c^{-1/2}H^{\kappa/2}\right)
           \le40B_*N^{-1/2}H^{\kappa/2}.
\]

Equation (4.2) proves (6.2). To obtain (6.3), set
\(p=\kappa+2\), \(L=\log(2N)\),
\(t=(N/L^4)^{1/p}\), and \(H=\lfloor t\rfloor\).
For \(N\ge10000\), we have \(N\ge L^4\), hence \(H\ge1\).
One verification of this threshold is that \(\log(20000)<10\) and that
\(N/(\log(2N))^4\) is increasing once \(\log(2N)>4\).

Since \(H+1>t\), the first term of (6.2) is at most \(5/t\). Also
\(H\le t\le N\) and \(L\ge1\), so (4.6) gives
\(W_H\le(3+2\log H)^2\le25L^2\). The second term is therefore at most

\[
 12000B_*N^{-1/2}t^{\kappa/2}L^2
 =12000B_*N^{-1/p}L^{4/p}.
\]

Together with \(5/t=5N^{-1/p}L^{4/p}\), this is (6.3).
\(\square\)

### Example 6.2: a concrete real-base pair satisfying the hypothesis

For \(b_1=e\) and \(b_2=\exp(1/\sqrt2)\), we have
\(\beta_h=h_1+\sqrt2h_2\). For \(h\ne0\),
\(h_1^2-2h_2^2\) is a nonzero integer. Hence

\[
 |h_1+\sqrt2h_2|
 \ge\frac1{|h_1-\sqrt2h_2|}
 \ge\frac1{(1+\sqrt2)\|h\|_\infty}.
\]

Thus (6.1) holds with \(c=(1+\sqrt2)^{-1}\) and \(\kappa=1\), giving the
unconditional rate \(O(N^{-1/3}(\log N)^{4/3})\) for this particular
real-base pair. This elementary quadratic-irrational example does not verify
(6.1) for the integer bases \(2,3\).

## 7. Exact scope and remaining questions

The new results concern the distribution of factorial logarithms and the
relative-proximity events derived from that distribution. They impose no
new restriction on solutions of \(n!+1=m^2\).

- **Arbitrary fixed real bases:** Theorem 3.1 identifies the limiting measure
  exactly. It gives no common numerical discrepancy rate over all choices
  of real bases; small nonzero reciprocal-logarithm relations can delay
  equidistribution.
- **Two independent integer bases:** Theorem 5.1 supplies an explicit,
  unconditional bound tending to zero. The elementary separation used here
  is exponential in the Fourier cutoff, which explains the logarithmic
  rate. No optimality claim is made.
- **Three or more bases:** Independence of each pair is insufficient, as
  Example 3.3 proves. Multiplicative independence of integer bases concerns
  relations among their logarithms; the exact criterion here concerns
  their reciprocal logarithms. This note neither proves nor assumes full
  independence for the integer triple \(2,3,5\).
- **A faster rate:** Theorem 6.1 gives a complete implication from the
  stated Diophantine lower bound. Establishing such a bound for a desired
  integer-base pair from an appropriate, inspected theorem on linear forms
  in logarithms would be a separate research step, with its own constants
  and hypotheses.
- **Changing windows:** The estimates are uniform over a box at a fixed
  horizon. A simultaneous tolerance that genuinely varies with each index
  requires additional reasoning; it is not asserted from fixed-box
  discrepancy alone.

All statements use \(n=1,\ldots,N\). Adding \(n=0\), or deleting a fixed
initial segment, changes empirical probabilities by at most the length of
that segment divided by \(N\), and leaves the limiting measures unchanged.
