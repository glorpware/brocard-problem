# Variable factorial moduli and positive-definite Brown packing

**DRAFT — independent mathematical review and pinned Lean build pending.**
Written unconditional deductions, not new registered derived/formalized claims.
All logarithms are natural. This is a continuation of C6.1–C6.4 at
1fced8440d0086a4ac2ab8e83257d02f9815b3c3 (the verified remote tip of research/chatgpt-brown-packing-20261210).
The original unavailable checkpoint is not an asserted ancestor. The new
files do not change the claims register, generated index, or other branches.

The previous two-prime coefficient was 8/(3c²), where
\(c=\log 2+\frac12\log 3\). The result of this note is the stronger estimate
\[
 B(X)\le \frac{8}{9c^2}(\log X)^3+O((1+\log X)^2),\qquad X\ge1.
\tag{1}
\]
The coefficient is approximately 0.5758207519393 (one third of C6.4).
The error constant is absolute for the chosen two primes. This is not a
claim of optimality over all packing methods or of publication priority.

## 1. Variable-modulus arithmetic

For each Brown index \(i\ge4\), set \(T_i=i!/4\), \(M_i=\log T_i\).
Take the even signed root \(x_i\) of \(x_i(x_i+1)=T_i\), as in C6.1.
For every prime \(p\mid T_i\), let \(s_i(p)\) be +1 if the entire
\(p^{v_p(T_i)}\) divides \(x_i\), and -1 if it divides \(x_i+1\).

Use one Euclidean coordinate for each pair \((p,k)\) with \(p\) prime
and \(k\ge1\). On a finite collection of indices all vectors have finite
support. Define \(v_i(p,k)=\sqrt{\log p}\,s_i(p)\) when
\(k\le v_p(T_i)\), and zero otherwise. Then
\[
 \|v_i\|^2=M_i.
\]
For \(i<j\), the common support consists exactly of the prime-power
layers of \(T_i\). Let \(A_{ij}\) be the product of those full prime-power
blocks of \(T_i\) at which the two signs agree. Exactly as in C6.1,
\(A_{ij}=\gcd(T_i,x_i-x_j)\); the signed roots are distinct because
their quadratic values are distinct. Their absolute values are at most
\(2\sqrt{T_i}\), \(2\sqrt{T_j}\), respectively. Thus
\[
 \langle v_i,v_j\rangle
 =2\log A_{ij}-M_i
 \le M_j-M_i+C_0,\qquad C_0=4\log 2.
\tag{2}
\]
Using different weights in an ordinary fixed-modulus Gram argument
would be invalid; the additional coordinates above are why (2) is a
genuine common inner product. The error now involves the *actual* gap
in log-factorials, not the position in a chosen short window.

Fix a finite set \(S\) of primes containing 2. Restrict to indices large
enough that each prime in \(S\) divides \(T_i\). Divide the Brown indices
into \(2^{|S|-1}\) classes according to the signs at \(S\setminus\{2\}\);
the sign at 2 is always +1. For a class let
\[
 W_i=\sum_{p\in S}v_p(T_i)\log p,\qquad
 c_S=\sum_{p\in S}\frac{\log p}{p-1}.
\]
Legendre's digit-sum formula gives \(W_i=c_S i+O_S(\log i)\).
Within one class the projection onto all coordinates at these primes
has inner product \(W_{\min(i,j)}\).

## 2. An exact finite-band inequality

Take integers \(U\ge N\ge4\) sufficiently large that the fixed primes
are present and \(w=W_N-C_0>0\). Consider one class of \(K\) Brown indices
in the closed interval. Put \(t_i=M_i\), \(D=M_U-M_N\), and \(m=M_U-C_0\).
For arbitrary nonnegative real weights \(\lambda_i\), Gram expansion,
(2), and alignment on all the layers at \(S\) already present at \(N\)
give
\[
 \sum_{i,j}(w-|t_i-t_j|)\lambda_i\lambda_j
 \le \sum_i (M_i-C_0)\lambda_i^2.
\tag{3}
\]
Indeed the common-layer projection contributes at least
\(W_N(\sum_i\lambda_i)^2\); the off-diagonal constant \(C_0\) can be
moved to the left by subtracting it from both this coefficient and
every diagonal \(M_i\). Empty collections are permitted.

For unit weights, the exact identity for sorted \(t_1\le\cdots\le t_K\)
is
\[
 \sum_{i,j}|t_i-t_j|
 =2\sum_{j=1}^{K-1}j(K-j)(t_{j+1}-t_j)
 \le2\lfloor K^2/4\rfloor D.
\]
Thus for \(K>0\) and \(D<2w\), (3) gives
\[
 K\le \frac{m}{w-D/2}.
\tag{4}
\]
The factor 1/2 is sharp for unrestricted point configurations clustered
at the two endpoints; it does not assert such configurations are Brown.

To use (3) on much larger bands, choose the weights to be the indicator
of a sliding interval of width \(h>0\) in the \(t\)-coordinate. Integrate
over its real starting point; two points of distance \(d\) are
simultaneously active over a set of starts of length \((h-d)_+\).
Define the even compactly supported kernel
\[
 L_{w,h}(z)=(w-|z|)(h-|z|)_+,\qquad
 A_{w,h}=\int_{\mathbb R} L_{w,h}(z)\,dz=h^2(w-h/3).
\]
Then
\[
 \sum_{i,j}L_{w,h}(t_i-t_j)\le h\sum_i(M_i-C_0)\le hmK .
\tag{5}
\]
The kernel may have negative values; positivity of its Fourier
transform, not pointwise positivity, is the needed property.

For \(0<h\le3w\), the Fourier transform with convention
\(\widehat L(\xi)=\int L(z)e^{-i\xi z}dz\) is nonnegative. At zero its
value is \(A_{w,h}\); at nonzero frequency direct integration by parts
on \([0,h]\) gives
\[
 \widehat L(\xi)=\frac{2}{\xi^2}
 [w+h+(h-w)\cos(\xi h)-2h\sin(\xi h)/(\xi h)].
\tag{6}
\]
To see the bracket is nonnegative for all real \(y=\xi h\ne0\), use
\[
 \frac{\sin y}{y}\le\frac{2+\cos y}{3}.
\]
For \(0<y\le\pi\), the difference after multiplication by \(3y\) has
derivative \(2\sin(y/2)(2\sin(y/2)-y\cos(y/2))\ge0\), since
\(\tan z\ge z\) on \([0,\pi/2)\). The limit at zero is zero.
For \(y\ge\pi\), \(\sin y/y\le1/\pi<1/3\).
Evenness covers negative \(y\).
Inserting this inequality into (6) bounds the bracket below by
\((w-h/3)(1-\cos y)\). This also proves the Fourier transform is
integrable (continuous near zero and \(O_{w,h}(\xi^{-2})\) at infinity).

For \(h<3w\) periodize \(L\) with period \(P>D+h\).
The periodized kernel agrees with the unperiodized kernel on every
pair difference in the interval: every nonzero translate has absolute
value at least \(P-D>h\). Its absolutely convergent Fourier series has
nonnegative coefficients \(\widehat L(2\pi k/P)/P\). The zero mode gives
\[
 \sum_{i,j}L_{w,h}(t_i-t_j)\ge A_{w,h}K^2/P.
\tag{7}
\]
Equivalently this follows by expanding the series and writing each mode
as a squared modulus of a sum of exponentials.
For \(K>0\) combine (5)–(7) and take \(P\downarrow D+h\).
For \(K=0\) the resulting nonnegative bound is immediate.
Taking \(h=3w/2\), which maximizes \(A_{w,h}/h=h(w-h/3)\), gives
\[
 \boxed{K\le
 \frac{4(M_U-C_0)(M_U-M_N+3w/2)}{3w^2}.}
\tag{8}
\]
This is an exact bound on every sufficiently late finite integer band,
with no requirement that \(U\le 2N\).

### Simpler asymptotic cross-check

For fixed \(r>1\), use shells
\(N_j=\lfloor r^j\rfloor,\ U_j=N_{j+1}-1\), discarding the finitely
many early repeated starts. Then \(M_U\sim rN\log N\),
\(M_U-M_N\sim(r-1)N\log N\), \(w\sim c_SN\).
Summing (8) over the shells (including the full final clipped shell as
an upper bound) and over all sign classes yields
\[
 \limsup_{X\to\infty}\frac{B(X)}{(\log X)^3}
 \le \frac{4\cdot2^{|S|-1}r(r-1)}{9c_S^2\log r}.
\]
Here the sum of the squared logs of the shell starts is asymptotic to
\((\log X)^3/(3\log r)\); the fixed-r little-oh errors sum to little-oh
of the same scale. Take \(r\downarrow1\) only *after* taking the limsup.
For \(S=\{2,3\}\) this proves the claimed improved coefficient, separately
from the following stronger global argument.

## 3. Global energy proof with a quadratic-logarithmic remainder

Normalize \(v_i\) by \(\sqrt i\) and change coordinates:
\[
 u_i=\log i,\qquad z_i=\tfrac12u_i^2,\qquad
 V_i=v_i/\sqrt i,\qquad \lambda_i=u_i^{-1/2}.
\]
In this section write \(c=c_S\), choose \(h=3c/2\),
\(L=L_{c,h}\) and \(A=\int L=h^2(c-h/3)>0\).
All constants may depend on the fixed set of primes. Take a fixed
initial threshold \(N_0\) sufficiently large that \(z_{N_0}-h>0\),
all primes in \(S\) are present, and the estimates below hold.
We count only one sign class with \(N_0\le i\le X\); its size is \(K\).
Omitting the finitely many smaller indices adds a fixed constant.

For a pair \(i\le j\) with \(d=z_j-z_i\le h\), put
\(\delta=u_j-u_i\). Then \(0\le\delta\le h/u_i\), and
\[
 \frac{W_i}{\sqrt{ij}}=c e^{-\delta/2}+O_S(u_i/i)
 \ge c-O_S(1/u_i).
\tag{9}
\]
This is the inner product of the aligned-prime projections of \(V_i,V_j\).
For distinct indices, using
\[
 M_j-M_i\le(j-i)u_j,\quad
 (j-i)/\sqrt{ij}=2\sinh(\delta/2),\quad
 d=\delta(u_i+u_j)/2,
\]
equation (2) yields
\[
 \langle V_i,V_j\rangle
 \le d+O_S(1/u_i).
\tag{10}
\]
For example the ratio \(u_j/((u_i+u_j)/2)=1+O_S(u_i^{-2})\);
the sinh factor divided by \(\delta\) is also \(1+O_S(u_i^{-2})\),
with its continuous value at zero. The additive \(C_0/\sqrt{ij}\)
is \(O(1/i)\). The diagonal bound is \(\|V_i\|^2=M_i/i\le u_i\).

On any sliding interval of width \(h\) in the \(z\)-coordinate, apply
the weighted Gram expansion with \(\lambda_i\) on the active rows and
zero weights elsewhere. Subtract the aligned-prime projection squared
norm from the total squared norm, which leaves a nonnegative squared
norm. Equations (9)–(10) and the diagonal bound give
\[
 \sum_{i,j\ {\rm active}}(c-|z_i-z_j|)\lambda_i\lambda_j
 \le \sum_{i\ {\rm active}}u_i\lambda_i^2+
 O_S\!\left(\sum_{i,j\ {\rm active}}
      \frac{\lambda_i\lambda_j}{\min(u_i,u_j)}\right).
\]
The projection estimate includes the diagonal; the pair-distance term
there is zero. Integrate over the sliding start as in (5), using
\(u_i\lambda_i^2=1\). For the atomic measure
\(\mu=\sum_i\lambda_i\delta_{z_i}\), write
\(\mathcal E(\nu,\eta)=\iint L(s-t)\,d\nu(s)d\eta(t)\).
We get
\[
 \mathcal E(\mu,\mu)\le hK+
 O_S\!\left(\sum_{\substack{i,j\\|z_i-z_j|\le h}}
 \frac{\lambda_i\lambda_j}{\min(u_i,u_j)}\right).
\tag{11}
\]

We use the old C6.3 bound here, not the conclusion of the current
energy proof. A fixed-width \(z\)-window centered at \(z_i\) has index
range of length \(O_S(i/u_i)\), endpoints \(i(1+O_S(1/u_i))\).
Indeed \(|u_j-u_i|=O_S(1/u_i)\) and exponentiation gives this
range. It can be partitioned into \(O_S(1)\) of the integer windows
of C6.3 (each admits a span comparable to \(i/(10u_i)\)),
so at most \(O_S(u_i)\) Brown indices are in it.
For such pairs \(\lambda_i\lambda_j/\min(u_i,u_j)=O_S(u_i^{-2})\).
The sum in (11) is therefore \(O_S(\sum_i u_i^{-1})\).
C6.3's cumulative \(B(X)\ll (1+\log X)^3\), by partial summation,
gives \(\sum_{N_0\le i\le X,\ i\ {\rm Brown}}u_i^{-1}
=O((\log X)^2)\). The same argument gives
\(\sum_i u_i^{-2}=O(\log X)\).
Hence
\[
 \mathcal E(\mu,\mu)\le hK+O_S((\log X)^2).
\tag{12}
\]
This is a noncircular use of the already available cubic estimate to
control the error, not an assumption of the improved leading constant.

For real \(s>0\) write \(u(s)=\sqrt{2s}\), and define the compactly
supported density
\[
 g(s)=\sqrt{u(s)}\,
 \mathbf 1_{[z_{N_0}-h,\,z_X+h]}(s),\qquad z_X=\tfrac12(\log X)^2 .
\]
For \(X\ge N_0\), every atom is at least \(h\) from both ends of this
support, so the kernel convolution encounters no missing boundary mass.
Inside the support the derivative of \(\sqrt{u(s)}\) is
\(1/(2u(s)^{3/2})\). For \(|s-z_i|\le h\), the mean value theorem
and \(u(s)\asymp u_i\) give
\[
 (L*g)(z_i)=A\sqrt{u_i}+O_S(u_i^{-3/2}).
\]
This estimate uses \(\int |L|<\infty\), not pointwise nonnegativity.
Consequently
\[
 \mathcal E(\mu,g\,ds)=AK+O_S\!\left(\sum_i u_i^{-2}\right)
 =AK+O_S(\log X).
\tag{13}
\]

For the bulk energy, split the support into its two boundary strips of
width \(h\) and its interior (if strips overlap use their union).
On the interior the same mean-value estimate gives
\(g(s)(L*g)(s)=Ag(s)^2+O_S(1/u(s))\).
The integral of \(1/u(s)\) is \(O(\log X)\), because \(ds=u\,du\).
On the strips the contribution and the leading term are each
\(O_S(1+\log X)\) by bounded kernel integral and \(g^2=O(1+\log X)\).
The extended support changes the integral of \(g^2\) by
\(O_S(1+\log X)\) at the endpoints. Thus
\[
 \mathcal E(g\,ds,g\,ds)=A\int g(s)^2 ds+O_S(1+\log X)
 =\frac A3(\log X)^3+O_S(1+\log X).
\tag{14}
\]
Indeed \(g^2=u(s)\) and the substitution \(ds=u\,du\) gives the cube.

From (6), \(\widehat L\) is nonnegative and integrable, so for every
finite compactly supported real signed measure \(\nu\),
\[
 \mathcal E(\nu,\nu)=\frac1{2\pi}\int_{\mathbb R}
 \widehat L(\xi)\left|\int e^{i\xi s}d\nu(s)\right|^2d\xi\ge0.
\]
Fourier inversion applies to the continuous kernel; Fubini is justified
by integrability of its transform and finiteness of the measure.
Choose \(\nu=\mu-\beta g(s)ds\) with \(\beta=h/A>0\).
Expansion gives the lower bound
\[
 \mathcal E(\mu,\mu)
 \ge 2\beta\mathcal E(\mu,g\,ds)-\beta^2\mathcal E(g\,ds,g\,ds).
\]
Substitute (12)–(14), taking the error with its absolute magnitude:
\[
 hK+O_S((1+\log X)^2)
 \ge 2hK-\frac{h^2}{3A}(\log X)^3-O_S(1+\log X).
\]
Rearrangement proves
\[
 K\le \frac{h}{3A}(\log X)^3+O_S((1+\log X)^2)
 =\frac{4}{9c_S^2}(\log X)^3+O_S((1+\log X)^2).
\tag{15}
\]
Sum over the fixed \(2^{|S|-1}\) classes and restore the finite prefix.
For \(S=\{2,3\}\), (1) follows. No equidistribution of Brown indices,
prime signs or log-factorial gaps is assumed.

## 4. Best fixed prime set within this method

For a fixed cardinality, the coefficient in (15) after summing classes
is minimized by taking the smallest primes, because
\(a(p)=\log p/(p-1)\) decreases for \(p>1\). Let \(c_k\) be the sum over
the first \(k\) primes. The ratio of the coefficient at \(k+1\) to that at
\(k\) is \(2c_k^2/(c_k+a(p_{k+1}))^2\).
Adding 3 improves it because \(a(3)/c_1>1/2>\sqrt2-1\).
Every subsequent addition worsens it: \(a(5)/c_2<1/3<\sqrt2-1\),
the first inequality following from \(125<144\) after taking logs,
and the later ratios \(a(p)/c_k\) only decrease. Thus 2 and 3 are
optimal within this fixed-prime partition and rectangular sliding
kernel method. No claim is made about adaptive assignments or other
positive-definite kernels.

## 5. Hostile sequential audit, scope and remaining obstruction

* Different modulus weights alone would not define one Gram matrix.
  Layer coordinates with zero padding solve this and give exactly
  the smaller factorial's mass on each pair.
* Negative kernel values occur for \(w<|z|<h\). Discarding them or
  claiming positivity pointwise would be wrong. Equation (6) proves
  the necessary Fourier positivity instead. For \(h>3w\) the zero
  frequency is negative, so the argument would be invalid.
* Periodizing without the extra width \(h\) can insert spurious
  wrap contributions. The finite replay exhibits the case
  \(w=2,h=3,D=5,P=6\), where a difference 5 wraps to -1.
* The global proof pads the continuous density by \(h\) on both sides;
  without the padding, the uniform convolution approximation at
  the endpoint atoms would fail. Bulk boundary strips are controlled
  separately.
* The \(O(1/u_i)\) pairwise errors are summed using the old local and
  global counts, not assumed negligible per pair. This avoids
  replacing a possibly large sum of errors with a pointwise estimate.
* One cannot infer finiteness, an effective last index, an improved
  exponent, or exclusion of an individual isolated Brown solution.
  In particular the conductor-flat but coefficient-4301 example at
  \(n=10\) remains outside this method. The sibling branch
  research/side-pell-exact-dilation-spectrum independently closes
  further factorial-prime conductor-depth tests; it does not solve
  the prescribed coefficient. No duplicate Pell claim is made here.

The candidate proof uses elementary arithmetic, Fourier inversion,
and the previous self-contained C6.3 bound, without abc, GRH or any
new finite Brown search assumption. The established published
comparison is Bui, Pratt and Zaharescu, Advances in Mathematics 422
(2023), 109021, DOI 10.1016/j.aim.2023.109021. No new priority assertion
is made. The trigonometric inequality used in (6) is of Cusa–Huygens
type; the entire required real-line version is proved above.

## 6. Verification and provenance

The remote branch was read at the start of this continuation, and
its tip matched 1fced8440d0086a4ac2ab8e83257d02f9815b3c3; its verified tree was fe9e8e5581f1d6eb9d7bd316cf06265dde10fa1e.
Other current counting branches r2, r3, r4 and review2 were compared
with their common main base, and the counting notes and r3 refinement
were inspected. They contain independent fixed-modulus proofs and
a two-prime refinement; the new layer/energy argument is not copied
from them. The Pell dilation sibling note was inspected separately.
No other branch or main is modified.

This session has no independently dispatchable research worker, no
authenticated shell checkout, and no Lean/Lake. Thus only clearly
labelled sequential mathematical passes and finite replay were
performed; independent review is pending. The whole-project checker
and pinned build were not rerun. No claim statuses, existing Lean
imports, or generated files are changed. The new scalar Lean file is
a standalone **unbuilt draft**, not a formalization of the Fourier
argument. The full owner workspace is not available.

Exact finite diagnostics:
\[
\begin{array}{ll}
\text{CRT assignment pairs, }4\le i<j\le12&9344\\
\text{actual signed pairs, scan }4\le n\le100&12\\
\text{rational kernel configurations}&2379\\
\text{among them, negative-lobe configurations}&833\\
\text{signed atom-minus-density energies}&2835
\end{array}
\]
The exact checks compare the direct pair kernel sum to a sweep over
the breakpoints of sliding windows, independently evaluate period
margin and pair distance identities, and test the signed energy
inequality for atoms and overlapping rational step densities.
These are finite stress tests, not proofs of the asymptotic theorem.
The same diagnostics pass under both python3 -I and python3 -OI
on Python 3.13.5. The script uses explicit exceptions rather than
removable asserts. The validation record states the commands,
finite ranges and content hash. No search beyond the known range
is claimed.
