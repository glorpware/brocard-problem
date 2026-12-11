# Symmetric gap packing and multiplicity-layer counting

Date: 2026-12-11. Final continuation of the dedicated review2 Brown-counting
branch at 5c6bbe13bd2a76f18595ad8d374b1b3c29bcd778.

Evidence: **unregistered written proof candidates, sequentially author-checked**.
No new independent hostile referee or pinned Lean build is available. The
previous independently reviewed C5.20--C5.25 keep their evidence status.
Neither abc, GRH, a conjectural announcement, nor a finite Brown search
is used below. All logarithms are natural.

## 1. Statements

Put \(a=\log 2+\frac12\log 3\). For unrestricted Brown indices,
\[
\boxed{B(X)\le \frac{\pi^2}{12a^2}(\log X)^3+
  O((1+\log X)^2).} \tag{1}
\]
The coefficient is approximately 0.5327927838355025. This halves the
coefficient of the preceding one-sided sliding-window proof. It matches
the gap-sensitive leading coefficient independently developed on r3
(4e4b8d920ebc69671c33008bf418aad49f874723), with an improved remainder:
that manuscript states \(O((1+\log X)^{5/2})\). The symmetric integral
argument here supplies a direct proof with quadratic-log remainder. No
smaller order than cubic logarithm for unrestricted Brown indices is claimed.

For fixed \(P\in\mathbb Z[X]\) of degree \(d\ge2\), fixed nonzero
integer \(s\), suppose P has a repeated root. Let r be the degree
of its squarefree radical over Q, i.e. the number of distinct complex
roots. With notation
\[
 P=c_0\prod_{j=1}^v f_j^{e_j},\qquad d_j=\deg f_j,\quad
 d=\sum_j e_jd_j,\quad r=\sum_j d_j,
\]
where the factors are distinct primitive irreducible integer polynomials,
assume at least one root is simple and define
\[
 d_k=\sum_{j:e_j\mid k}e_jd_j,\quad
 m=\operatorname{lcm}(e_1,\ldots,e_v),\quad
 \eta=\frac1m\sum_{k=1}^m(1/d_k-1/d)>0.
\]
Then the following stronger coefficient is obtained:
\[
\boxed{
\limsup_{X\to\infty}
 \frac{B_{P,s}(X)(\log\log X)^2}{(\log X)^3}
 \le \frac{\pi^2(r-1)}{24d^2\eta^2}.} \tag{2}
\]
Here \(B_{P,s}\) counts indices, with one witness per index, not tuples.
If no root is simple, the index set is finite (the previously noted
Bertrand-prime obstruction). Equation (2) improves the earlier
coefficient \(4(d-1)/(3d^2\eta^2)\); no uniformity for varying
P or s is asserted.

For \(P(t)=4t^2(t-1)(t+1)\), \(s=1\), we have \(d=4,r=3\),
and \(d_k=2\) for odd k, 4 for even k, hence \(\eta=1/8\).
Writing \(B_{\rm dbl}\) for the number of indices admitting
\(n!=4t^2(t^2-1)\) with integral t,
\[
\boxed{
B_{\rm dbl}(X)\le (\pi^2/3+o(1))
 \frac{(\log X)^3}{(\log\log X)^2}.} \tag{3}
\]
This is an upper asymptotic coefficient, not an asymptotic equality.
It replaces the previous coefficient 16 by approximately 3.289868133696453
(a factor \(\pi^2/48\)). It applies to the actual exact-coefficient
quartic and hence to its Brown-index subclass via
\(n!+1=(2t^2-1)^2\). It does not show that the subclass is finite.
For a completely nonsplit polynomial the stronger separate O(log X)
candidate is recorded on r3/r4; (2) does not use or improve that theorem.

## 2. A symmetric sliding lemma (finite, real positions)

Let \(y_1,\ldots,y_K\in[A,B]\) be a finite list of real positions, with
\(A\le B\), and fix \(c>0\). Suppose a positive integrable function q on
\(J=[A-c,B+c]\) satisfies the following inequality for each anchor t
(or almost every anchor). For every choice of nonnegative weights
\(b_i\) supported on the active positions \(|y_i-t|\le c\),
\[
 \sum_{i,j}b_i b_j(c-|y_i-y_j|)
 \le q(t)\sum_i b_i^2. \tag{4}
\]
Then
\[
\boxed{K\le \frac{\pi^2}{8c^2}\int_J q(t)\,dt.} \tag{5}
\]
The empty family satisfies it immediately. Neither distinctness nor
uniform spacing of the positions is needed in this abstract lemma.

**Proof.** For \(u,r\in[-c,c]\), define \(\sigma_u(r)=1\) if \(r\le u\),
and \(-1\) otherwise. Then exactly
\[
 c-|u-v|=\tfrac12\int_{-c}^c\sigma_u(r)\sigma_v(r)\,dr. \tag{6}
\]
The two signs disagree on an interval of length \(|u-v|\), so this
identity holds also when the kernel is negative. In particular it is
a Gram kernel on a window of width \(2c\), despite not being
pointwise nonnegative.

Use \(f(u)=\cos(\pi u/(2c))\) on \([-c,c]\), zero outside. This f is
nonnegative, which is essential when applying (4). Put
\[
 S_r(t)=\sum_{i:|y_i-t|\le c} f(y_i-t)\sigma_{y_i-t}(r),\quad
 A_f=\tfrac12\int_{-c}^c\left(\int_{-c}^c f(u)\sigma_u(r)du\right)^2 dr,
 \quad Q_f=\int_{-c}^c f(u)^2du.
\]
By (4) and (6),
\(\frac12\int S_r(t)^2dr\le q(t)\sum_i f(y_i-t)^2\).
Divide by q(t), integrate in t over J, and apply weighted
Cauchy--Schwarz to \(S_r\) for each r:
\[
 \int_J S_r(t)^2/q(t)\,dt\ge
    (\int_J S_r(t)dt)^2/\int_J q(t)dt.
\]
If a reciprocal integral is infinite the inequality is interpreted
in the extended nonnegative sense; in the applications (4) bounds it
and q is bounded below. Every row's full support lies inside J.
Changing variables \(u=y_i-t\) gives
\[
 \int_J S_r(t)dt=K\int_{-c}^c f(u)\sigma_u(r)du,\qquad
 \int_J\sum_i f(y_i-t)^2dt=K Q_f.
\]
The sums are finite and measurable; the quadratic integrals after
division are nonnegative, so the exchanges of integrals are legitimate.
Consequently \(K^2 A_f/\int_J q\le K Q_f\).
For the chosen f,
\[
 Q_f=c,\qquad
 \int f(u)\sigma_u(r)du=-\frac{4c}{\pi}\sin(\pi r/(2c)),\qquad
 A_f=8c^3/\pi^2.
\]
For \(K>0\) cancellation proves (5).

The nonnegative scalar taper constant is optimal in the following
restricted sense. For any compactly supported nonnegative square
integrable f of total mass \(M_f\), let \(F(t)=\int_{-\infty}^t f\)
and \(Q_f=\int f^2>0\). The double integral of
\((c-|u-v|)f(u)f(v)\) equals
\(cM_f^2-2\int F(t)(M_f-F(t))dt\), by integration over the
interval between u and v. Cauchy--Schwarz and the substitution
\(s=F(t)\) give
\[
 Q_f\int F(M_f-F)\ge
   \left(\int_0^{M_f}\sqrt{s(M_f-s)}ds\right)^2
   =\pi^2 M_f^4/64 .
\]
Thus the double integral divided by \(Q_f\) is at most
\(c z-\pi^2 z^2/32\le 8c^2/\pi^2\), with \(z=M_f^2/Q_f\).
The symmetric cosine attains this. This only optimizes the
translation-integrated scalar taper with the given gap kernel;
it does not assert an optimal Brown constant among other methods.

A useful finite corollary avoids any integral notation in the
arithmetic hypotheses. Suppose Euclidean rows \(z_i\) at positions
\(n_i\in[N,U]\) have squared norms at most M, distinct-row inner
products at most \(E+b|n_i-n_j|\), where \(E\ge0,b>0\), and their
nonnegative weighted sums obey
\(\|\sum a_i z_i\|^2\ge W(\sum a_i)^2\).
If \(w=W-E>0\), expand the weighted norm and subtract
\(E(\sum a_i)^2\). This gives
\[
 \sum_{i,j}a_i a_j(w-b|n_i-n_j|)
     \le (M-E)\sum_i a_i^2\le M\sum_i a_i^2 .
\]
It implies (4) with \(c=w/b,q(t)=M/b\) (if M=0, W>0 rules
out every nonempty family). Hence
\[
\boxed{K\le\frac{\pi^2 M b}{8w^2}(U-N)
              +\frac{\pi^2 M}{4w}.} \tag{7}
\]
This finite statement includes singleton and empty intervals. The
boundary term pays for the full taper support and is not discarded
in a truncated shell.

## 3. Brown application with quadratic-log remainder

### 3.1 Common Euclidean layers

Use C5.20--C5.22 from the independently reviewed baseline
6519db78269952e8c950922b4236dbd10d629089. At any Brown index
\(i\ge4\), \(T_i=i!/4\), \(M_i=\log T_i\), take the even signed
root \(x_i\) of \(x_i(x_i+1)=T_i\). Exactly one signed root is even.
Every prime-power block in \(T_i\) lies on exactly one of \(x_i,x_i+1\);
the full 2-part is on the root side. Let \(s_i(p)\) record this
assignment by signs. For a finite set of indices, make one common
Euclidean coordinate for each prime-power layer (p,l),
\(1\le l\le\max_i v_p(T_i)\), and let
\[
 z_i(p,l)=
 \begin{cases}s_i(p)\sqrt{\log p},&l\le v_p(T_i),\\0,&\text{otherwise.}\end{cases}
\]
The rows are zero-padded, not assigned incompatible norms in
different spaces. In particular \(\|z_i\|^2=M_i\).
For \(i<j\), their common support is precisely the layers of \(T_i\).
The agreeing full blocks have product \(D_{ij}=\gcd(T_i,x_i-x_j)\);
the difference is nonzero by strict factorial growth. The signed
height bound \(|x_i-x_j|\le4\sqrt{T_j}\) gives
\[
 \langle z_i,z_j\rangle=2\log D_{ij}-M_i
 \le M_j-M_i+4\log2. \tag{8}
\]
This is the actual-gap layered bound also used independently
on r3 and the unsuffixed branch, not the earlier frozen-anchor ceiling.

Fix a finite prime set S containing 2. Let
\(c=\sum_{p\in S}\log p/(p-1)\) and restrict to indices large
enough for these primes to divide \(T_i\). Partition by their
signs at \(S\setminus\{2\}\), into at most \(2^{|S|-1}\) classes.
Within one class project onto all S-prime layers. The common
aligned inner product before normalization, for \(i\le j\), is
\(\sum_{p\in S}v_p(T_i)\log p=ci+O_S(\log i)\) by Legendre.
No sign flip at other primes is performed.

### 3.2 Log-squared index coordinate

Normalize \(V_i=z_i/\sqrt i\), denote its S-projection by \(P_i\),
and put \(u_i=\log i,\ y_i=u_i^2/2\).
Use anchors t with \(|y_i-t|\le c\), and write \(L=\sqrt{2t}\).
For sufficiently large t, all active \(u_i=L+O_S(1/L)\).
For \(i\le j\) active, \(\delta=u_j-u_i=O_S(1/L)\), so
\[
 \langle P_i,P_j\rangle
   =c e^{-\delta/2}+O_S(u_i/i)\ge c-O_S(1/L).
\]
For distinct rows \(i<j\), (8) and the elementary factorial
increment bound give
\[
 \langle V_i,V_j\rangle
 \le (j-i)u_j/\sqrt{ij}+4\log2/\sqrt{ij}
 =2\sinh(\delta/2)u_j+O(1/i)
 \le y_j-y_i+O_S(1/L).
\]
For the last inequality, \(y_j-y_i=\delta(u_i+u_j)/2\);
the difference from \(\delta u_j\) is \(\delta^2/2=O_S(1/L^2)\),
and the sinh Taylor error is \(O_S(u_j\delta^3)=O_S(1/L^2)\).
The diagonal satisfies \(\|V_i\|^2\le u_i\le L+O_S(1/L)\).

We need the old local count to absorb the approximation error,
not the desired improved coefficient. An active y-window of
fixed width \(2c\) has integer index endpoints with ratio
\(1+O_S(1/L)\) and width \(O_S(N/\log N)\) at its integer lower
endpoint N, for all sufficiently large t. Cover it by actual
disjoint closed blocks of diameter
\(\lfloor N/(10\log(2N))\rfloor\), with step one more than that
diameter and the last block shortened. The function
\(N/\log(2N)\) is increasing here; C5.22 therefore applies at
each block's own lower endpoint. There are \(O_S(1)\) blocks,
each with at most \(O_S(L)\) rows. Thus the active row count
is \(O_S(L)\), including empty windows.

For nonnegative active \(b_i\), orthogonal projection gives
\(\|\sum b_i P_i\|^2\le\|\sum b_i V_i\|^2\). The preceding
bounds imply
\[
 \sum_{i,j}b_i b_j(c-|y_i-y_j|)
 \le (L+O_S(1/L))\sum_i b_i^2+
       O_S(1/L)(\sum_i b_i)^2 .
\]
Nonnegativity of the weights justifies the use of entrywise
inner-product upper bounds. By the local count and Cauchy--Schwarz
the second term is \(O_S(1)\sum_i b_i^2\).
There is a fixed \(C>0\) so (4) holds with
\(q(t)=\sqrt{2t}+C\) at every sufficiently large anchor.

### 3.3 Integrate over all anchors

Take all indices of one class in \(n_0\le i\le X\) where \(n_0\)
is fixed sufficiently large that \(y(n_0)-c\) lies beyond the
threshold and is positive. Apply (5) with
\(A=y(n_0),B=(\log X)^2/2\). Its anchor integral is
\[
 \int_{A-c}^{B+c}(\sqrt{2t}+C)dt
 =(\log X)^3/3+O_S((1+\log X)^2).
\]
The upper extension by c contributes only \(O_S(\log X)\)
to the square-root term, and the constant term is
\(O_S((\log X)^2)\). The finite prefix is absorbed.
Summing classes proves the coefficient
\(2^{|S|-1}\pi^2/(24c^2)\), with quadratic-log remainder.
Choose S={2,3} to obtain (1). The previously checked optimization
of fixed S (in the one-sided sliding proof) applies unchanged,
since the objective is still \(2^{|S|-1}/c^2\). This is only
optimal among those fixed-prime grouping coefficients.

The old C5.23 cubic-log proof and the one-sided sliding proof
remain intact. The symmetric lemma genuinely gains a factor two
over the one-sided coefficient because the pair ceiling is a gap
in a common layered space, not a displacement from the same
frozen factorial anchor. The error-control argument does not
assume the new theorem.

## 4. Polynomial application: a smaller diagonal using the radical degree

### 4.1 Good primes and label coordinates

Choose one integer witness \(x_i\) for each distinct solution index
\(i\in[N,U]\), \(N\ge2\), of \(P(x_i)=s i!\). All witnesses are
distinct: equality of x would force equality of factorials since
s is nonzero. All factors \(f_j(x_i)\) are nonzero.
Let the fixed finite bad set \(\mathcal B\) contain all primes
dividing \(c_0s\), leading coefficients, discriminants of the
factors, and pairwise resultants. Linear-factor discriminants
are interpreted as 1, or one can use the derivative resultant.
At any good p, the factors have their proper degrees modulo p,
are squarefree and have disjoint roots. Choose \(d_j\) label slots
for factor j of multiplicity \(e_j\). Inject its actual roots mod p
into these slots in any fixed order; dummy unused slots are harmless.
The assignment may differ at each p, but is fixed for all rows
at that p. Thus the total multiplicity of the slots is exactly d.
If \(p\le i\) is good, there is exactly one occupied label
\(\alpha(i,p)\), from a factor with multiplicity \(m_\alpha=e_j\).
Hensel lifting of the simple root of \(f_j\) is unique at each level.
In particular
\[
 m_{\alpha(i,p)}v_p(f_j(x_i))=v_p(i!)=k_{i,p}
\]
and its multiplicity divides \(k_{i,p}\). If no label is available
there is no witness at that index.

Use a copy of the real space of label slots at every (good p,l)
with \(l\le v_p(U!)\). On a slot space put the weighted Euclidean
inner product \(\langle u,v\rangle_m=\sum_\alpha m_\alpha u_\alpha v_\alpha\).
Write \({\bf e}_\alpha\) for the coordinate vector, and let
\(b_0\) be the vector with all coordinates \(1/d\). Define the
centered vector for label \(\alpha\) by
\[
 v_\alpha={\bf e}_\alpha/m_\alpha-b_0 .
\]
These satisfy the exact formulas
\[
 \langle v_\alpha,v_\beta\rangle_m
     ={\bf1}_{\alpha=\beta}/m_\alpha-1/d,\qquad
 \|v_\alpha\|_m^2=1/m_\alpha-1/d. \tag{9}
\]
Let \(z_i(p,l)=\sqrt{\log p}\,v_{\alpha(i,p)}\) if \(p\le i\) and
\(l\le k_{i,p}\), zero otherwise. Use the orthogonal direct sum
of the slot spaces as the common Euclidean space. For bookkeeping,
\(M_i=\log i!\) and
\[
 F_i=\sum_{\substack{p\le i\\p\notin\mathcal B}}k_{i,p}\log p,
 \qquad 0\le M_i-F_i\le C_{\mathcal B}i,\quad
 C_{\mathcal B}=\sum_{p\in\mathcal B}\log p/(p-1).
\]
The bad-prime loss is explicitly linear in i, not O(1).

### 4.2 Pair ceiling from Hensel divisibility

For \(i<j\), the common support has the \(k_{i,p}\) layers of
the earlier factorial at every good p. If the labels agree there,
both witnesses belong to the same simple-root lift modulo
\(p^{k_{i,p}/m_\alpha}\). The exponent is integral by the exact
valuation relation, and the later factorial has at least this depth.
Consequently the sum of the agreement terms in (9), over all
common layers, is at most \(\log|x_i-x_j|\), by divisibility of
that nonzero integer. The entire negative centroid mass is
\(-F_i/d\). Polynomial growth supplies fixed \(C_1\ge1\) with
\(|x_i|\le C_1(i!)^{1/d}\); it applies to both signs. Hence
\[
 \langle z_i,z_j\rangle
 \le\log|x_i-x_j|-F_i/d
 \le (M_j-M_i)/d+C_{\mathcal B}i/d+\log(2C_1).
 \tag{10}
\]
On the shell this is bounded above by \(E+b|i-j|\), with
\(b=(\log U)/d>0\) and \(E=C_{\mathcal B}U/d+\log(2C_1)\ge0\).
Using min-depth instead of the earlier depth would give the
same result here, because factorial valuations are monotone.

### 4.3 The decisive diagonal improvement

The generic degree-d bound on the centered squared norm
would use \(1-1/d\) per unit of factorial mass. But the exact
factorization accounts for the actual norm:
\[
 \|z_i\|^2=
 \sum_{p\le i,\ p\notin\mathcal B}
 \frac{k_{i,p}}{m_{\alpha(i,p)}}\log p-F_i/d
 \le\sum_j\log |f_j(x_i)|-F_i/d .
\]
At good p only the selected factor is divisible by p, so the
first sum is precisely the corresponding sum of its prime
valuations. Dropping restrictions on prime support only increases
the upper bound, since all factor values are nonzero integers.
Each fixed factor satisfies
\(|f_j(x_i)|\le C_j(i!)^{d_j/d}\) with \(C_j\ge1\):
use the polynomial growth bound on \(x_i\) and the sum of
absolute coefficients. Therefore
\[
 \|z_i\|^2\le ((r-1)/d) M_i+C_{\mathcal B} i/d+C_2,
 \quad C_2=\sum_j\log C_j\ge0.
\]
A uniform diagonal bound on [N,U] is thus
\[
 M=((r-1)/d)\log U!+C_{\mathcal B}U/d+C_2. \tag{11}
\]
This replaces \(d-1\) by \(r-1\), and is valid even for
nonmonic or nonlinear irreducible factors. No assertion about
equidistribution of actual factor assignments is needed.

### 4.4 A common direction on stable valuation bands

If P has no simple root, all multiplicities exceed one. For
all sufficiently large i, a prime \(p\in(i/2,i]\) from Bertrand
lies outside the bad set, and \(v_p(i!)=1\) is incompatible
with every root multiplicity. There are only finitely many
indices in that case. Henceforth assume at least one simple
root and at least one repeated root: \(d_k>0,r\ge2,\eta>0\).

For a good prime whose exact factorial valuation is k at
every index of the shell, all occupied labels satisfy
\(m_\alpha\mid k\). Define a vector in its slot space by
\[
 h_k(\alpha)=\frac{{\bf1}_{m_\alpha\mid k}}{d_k}-\frac1d,\qquad
 \eta_k=1/d_k-1/d.
\]
Using the multiplicity-weighted inner product, directly
\[
 \|h_k\|_m^2=\eta_k,\qquad
 \langle v_\alpha,h_k\rangle_m=\eta_k\quad(m_\alpha\mid k).
 \tag{12}
\]
These identities allow dummy labels even if some eligible
factor does not have a root mod p; the bound then merely loses
potential gain. The allowed multiplicity total is d_k, not
a number of root labels.

Put a vector h in the common layer space by taking
\(\sqrt{\log p}h_k\) at every stable selected prime p and its
k layers, and zero elsewhere. With
\(W=\sum_{\rm selected}\eta_k k\log p\), we have
\(\|h\|^2=W=\langle z_i,h\rangle\) for every row of the shell.
If W>0, Cauchy--Schwarz proves
\(\|\sum a_i z_i\|^2\ge W(\sum a_i)^2\). In particular we
have a shared direction of precisely the surplus mass.
We do not pretend that this direction is constant on primes
whose factorial valuation varies across the shell.

### 4.5 Stable mass on wider shells

Use integer anchors \(N\) tending to infinity. Write
\(\ell=\log N,\lambda=\log\ell\) and choose
\[
 H=\lfloor N\lambda^2/\ell\rfloor,\quad U=N+H,\quad
 J=\lfloor N/(2H)\rfloor .
\]
For sufficiently large N, \(1\le H=o(N)\),
\(J\sim\ell/(2\lambda^2)\), and \(J\to\infty\).
For \(1\le k\le J\) select the half-open prime band
\[
 \mathcal P_k=\{p\ {\rm prime}:(N+H)/(k+1)<p\le N/k\}.
\]
It has positive length since \(kH\le N/2\); the bands are
pairwise disjoint. Their lower endpoints are of order at
least \(N/\ell\) for all k, so every selected p is eventually
good and \(p^2>U\), uniformly in k. The open lower endpoint
and closed upper endpoint give \(kp\le N\le i\le U<(k+1)p\),
and Legendre gives exact valuation k at every integer i
of the shell.

For the bounded periodic \(\eta_k\) of mean \(\eta>0\),
\[
 W=\sum_{k=1}^J \eta_k k\sum_{p\in\mathcal P_k}\log p
   =N\eta\log J+O_{P,s}(N)
   =(\eta+o(1))N\lambda. \tag{13}
\]
Here are the analytic details to ensure the estimate is
uniform over the varying bands. The classical unconditional
PNT error
\(\vartheta(x)=x+O(x e^{-c'\sqrt{\log x}})\) with some \(c'>0\)
suffices; Johnston--Yang, J. Math. Anal. Appl. 527 (2023),
127460, Corollary 1.2, supplies this form after absorbing
the log power by decreasing the constant. The primary
publisher text was rechecked:
https://doi.org/10.1016/j.jmaa.2023.127460 .
Both endpoints are at least of order \(N/\ell\).
Each Chebyshev difference multiplied by k is therefore its
main term plus \(O(N e^{-c''\sqrt{\ell}})\), uniformly for
k<=J, for a fixed positive c''. Since J=O(ell), the total
weighted error is o(N). Its main term is exactly
\[
 k(N/k-(N+H)/(k+1))=N/(k+1)-kH/(k+1).
\]
The H term totals O(HJ)=O(N); bounded partial sums of
\(\eta_k-\eta\) imply
\(\sum_{k\le J}\eta_k/(k+1)=\eta\log J+O_P(1)\)
by partial summation. Finally \(\log J=\lambda-2\log\lambda+O(1)\).
This proves (13). The choice of wider shells is deliberate:
their span is a factor asymptotic to loglog N greater than
the previous disjoint-window diameter. It preserves the
full leading stable mass while reducing the boundary cost.
No short prime interval theorem of a power-saving length
or distribution law for small-prime factorial valuations
is needed.

### 4.6 Apply the finite gap lemma and telescope

On [N,U] equations (10)--(13) supply (7), with
\[
 w=W-E\sim\eta N\lambda,\quad
 M\sim((r-1)/d)N\ell,\quad b\sim\ell/d.
\]
The strict denominator margin holds eventually because
\(E=O_{P,s}(N)\), while \(W\) is order \(N\lambda\).
Equation (7) gives the uniform bound
\[
 K\le
 \left(\frac{\pi^2(r-1)}{8d^2\eta^2}+o(1)\right)\ell .
 \tag{14}
\]
Indeed the main term is \(\pi^2 M b H/(8w^2)\),
with \(H\sim N\lambda^2/\ell\); the boundary term is
\(O(\ell/\lambda)=o(\ell)\). Empty families and singleton
shells are included. Every error here depends only on the
fixed polynomial and multiplier, not on the witnesses.

Cover the integers from a sufficiently large fixed \(N_0\)
by the disjoint closed blocks [N,N+H(N)], using
\(N'=N+H(N)+1\). Truncate the last block at floor X, and
charge it at most its full bound. Put \(G(t)=t^3/(\log t)^2\).
Then \(\log N'-\ell\sim\lambda^2/\ell\);
\(G'(\ell)=(3+o(1))\ell^2/\lambda^2\).
The mean value theorem gives
\(G(\log N')-G(\ell)=(3+o(1))\ell\).
Thus the ratio of (14) to the positive potential increment
is at most \(\pi^2(r-1)/(24d^2\eta^2)+o(1)\).
For any fixed epsilon>0, start sufficiently late that all
such ratios are bounded by that constant plus epsilon.
Telescope the complete blocks. The last block costs O(log X),
which is \(o(G(\log X))\), and the finite prefix costs O(1).
This proves (2) and (3), including real X.

## 5. Boundaries, provenance and the isolated-index obstruction

The two predecessor notes at 5c6bbe13bd2a... were reread:
- the frozen-anchor, one-sided sliding proof uses a
  correct nonnegative taper and full anchor support; its coefficient
  remains valid but is superseded by (1);
- the stable-valuation determinant proof uses exact labels only
  on disjoint stable bands, loses O(N) at bad primes, handles
  absent simple roots and telescopes disjoint integer blocks.
  Its log-log saving is retained. The final bound improves its
  coefficient via (9)--(14).

The r3 gap-sensitive proof at 4e4b8d92... independently reaches
the same unrestricted leading constant using rank-based sine
weights and shorter shells. The unsuffixed branch at 8fd75043...
uses variable layers and a positive-definite rectangular-window
kernel and obtains coefficient \(8/(9a^2)\).
The r4 branch at 059e22bc... independently obtains the repeated-root
coefficient 16 using stable valuations. This final note gives
a symmetric signed-integral derivation of the r3 constant with
a smaller remainder, and combines it with the radical-degree
diagonal for repeated roots. This is cross-branch corroboration,
not a new independent hostile review of the final manuscript.
No parallel claims are silently imported as registered results.
No priority claim is made relative to the larger sieve, the
polynomial-factorial literature or other research branches.

The previous C5.24 all-fixed-polynomial cubic-log proof remains
the general independently reviewed statement. Its proof and the
new repeated-root proof have different scopes. If all roots are
simple and rational, \(\eta_k=0\) at every k, so (13) gives
no growing gain. In particular the unrestricted Brocard polynomial
\(X^2-1\) is not eligible for (2). The bound in (1) controls
clusters but still allows an infinite sparse index set. The
projection inequality for a single row is only \(W\le\|z_i\|^2\);
none of the new counting inequalities forces that row to be
absent.

For a concrete pointwise limitation, in the integer order
\(\mathbb Z[\sqrt{n!}]\), write the fundamental positive norm-one
unit as \(A+B\sqrt{n!}\), with \(B\ge1\). A Brown solution
exists exactly if \(B=1\): a coefficient-one unit is the least
positive unit because \(A=\sqrt{1+n! B^2}\) and the height increases
with B. At n=10 the first coefficient is 4301, although the
factorial-prime conductor profile is flat. The exact-dilation and
external-conductor side branch (current head 9bb66d2a...) explains
why all internal valuation tests can pass, and why external
coefficient divisors would settle the remaining case only if a
uniform exclusion or an effective useful search horizon were
proved. We do not infer such an exclusion from the present
counting theorem, or from the finite profile.

The retained finite replay verifies (6) by exact weighted
integration and a separate direct pair formula for rational
step tapers, including a nonconstant q and negative kernel terms.
It also checks (9), (12), exact padded layers, and same-label
valuations on synthetic split polynomials. These are finite
controls of algebra and endpoint handling, not a proof of
the PNT input or a new numerical Brown search. See the final
handoff for precise counts, source hashes and unavailable checks.
