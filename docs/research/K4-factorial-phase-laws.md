# K4: factorial logarithms and relative proximity to a fixed base

**Evidence status:** derived written proofs, following the independent
[hostile-referee review](K4-phase-laws-review.md). None of the analytic theorems below is claimed to have been checked in
Lean. These arguments are unconditional and do not use the repository's standing
abc hypothesis. No novelty is claimed.

Prepared on 2026-12-09 for `research/K4-factorial-log-discrepancy`. The intended
claim mapping is K4.1 (fixed relative tolerance), K4.2 (discrepancy), K4.3
(two fixed bases), and K4.5 (a tolerance that varies with the index).

## 1. Definitions and inspected sources

Throughout, `log` means the natural logarithm,
\(\log_b y=\log y/\log b\), \(e(t)=\exp(2\pi i t)\), and
\(\{t\}=t-\lfloor t\rfloor\). The base \(b>1\) is a fixed real number;
integer bases are a special case. Indices start at \(n=1\), and power exponents
are nonnegative integers. Write

\[
 f_b(x)=\frac{\log\Gamma(x+1)}{\log b},\qquad
 f_b(n)=\log_b(n!).
\]

For real points \(u_1,\ldots,u_N\), use the normalized interval discrepancy

\[
 D_N(u)=\sup_{0\le a<t\le1}
 \left|\frac1N\#\{n\le N:a\le\{u_n\}<t\}-(t-a)\right|.
 \tag{1.1}
\]

Changing endpoint conventions, allowing an arc to wrap around zero, or allowing
a singleton changes the relevant bounds by at most an absolute factor. A
singleton bound also follows by decreasing an enclosing arc to the point. In
particular, statements about closed proximity windows retain the error terms
proved below.

The following are the literature inputs. Their statements, including the
displayed hypotheses used here, were inspected on 2026-12-09.

| Source | Inspected location | Role |
| --- | --- | --- |
| [NIST DLMF, polygamma functions](https://dlmf.nist.gov/5.15#E1) | Equation 5.15.1 | Exact series for \(\psi'(z)\), where \(\psi=(\log\Gamma)'\). |
| [Montgomery and Vaughan, *Multiplicative Number Theory II*, author-hosted manuscript](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf) | Theorem 16.7, printed p. 8 (PDF page 18) | Second derivative bound for exponential sums. |
| Same manuscript | Theorem F.3, printed p. 396 (PDF page 406) | Erdős–Turán inequality, uniform in the target arc. |
| Same manuscript | Theorem F.5, printed p. 405 (PDF page 415) | Multidimensional Weyl criterion. |
| [Diaconis, *The distribution of leading digits and uniform distribution mod 1*, Ann. Probab. 5 (1977), 72–81](https://web.williams.edu/Mathematics/sjmiller/public_html/BrownClasses/197/benford/Diaconis_DistrLeadingDigitsAndUnifDistrMod1.pdf) | Theorems 1 and 3, pp. 74–75; [DOI](https://doi.org/10.1214/aop/1176995891) | Historical context: factorial Benford behavior is an established result. The proofs below do not require its conclusion as an additional hypothesis. |

For precision, the two quantitative inputs have the following forms. If a
twice differentiable real phase \(F\), on an interval of length at most a
positive integer \(L\), satisfies
\(\lambda\le F''\le A\lambda\), with \(\lambda>0\), then Theorem 16.7 gives

\[
 \left|\sum_{n\in I\cap\mathbb Z}e(F(n))\right|
 \ll_A L\sqrt\lambda+\lambda^{-1/2}.
 \tag{1.2}
\]

The same estimate holds when \(-A\lambda\le F''\le-\lambda\), by complex
conjugation. Theorem F.3 gives, for any positive integer \(H\) and any circular
arc \(I\),

\[
 \left|\#\{n\le N:\{u_n\}\in I\}-N|I|\right|
 \le \frac{N}{H+1}
       +3\sum_{h=1}^H\frac1h
          \left|\sum_{n=1}^N e(hu_n)\right|.
 \tag{1.3}
\]

The applications, integral comparisons, endpoint treatment, and moving-window
argument below are deductions written out here. The original L98
Graham–Kolesnik citation is not needed as a separate input: (1.2) is taken
directly from the inspected Montgomery–Vaughan statement.

## 2. Curvature and a reusable discrepancy lemma

### Lemma 2.1: factorial curvature

For every real \(x\ge1\),

\[
 \frac{1}{(x+1)\log b}
 \le f_b''(x)
 \le \frac{1}{x\log b}.
 \tag{2.1}
\]

**Proof.** Differentiating the definition of \(f_b\) gives
\(f_b''(x)=\psi'(x+1)/\log b\). DLMF 5.15.1 supplies
\(\psi'(x+1)=\sum_{k=0}^\infty(x+1+k)^{-2}\). Comparing this positive decreasing
summand with its integral gives

\[
 \frac1{x+1}
 \le\sum_{k=0}^{\infty}\frac1{(x+1+k)^2}
 \le\frac1{x+1}+\frac1{(x+1)^2}
 \le\frac1x.
\]

The last inequality is equivalent to \(x(x+2)\le(x+1)^2\). Division by
\(\log b>0\) proves (2.1). \(\square\)

### Lemma 2.2: phases with curvature comparable to \(1/x\)

Let \(x_0\ge1\), and let \(F:[x_0,\infty)\to\mathbb R\) be twice continuously differentiable.
Suppose that, for fixed positive constants \(c_1,c_2\),

\[
 \frac{c_1}{x}\le F''(x)\le\frac{c_2}{x}\qquad(x\ge x_0).
 \tag{2.2}
\]

Extend the integer sequence \(F(n)\) arbitrarily over the finitely many missing
initial indices. There is a constant depending only on \(c_1,c_2,x_0\) such
that, uniformly for integers \(N\ge2\) and \(h\ge1\),

\[
 \left|\sum_{n\le N}e(hF(n))\right|
 \ll_{c_1,c_2,x_0}\sqrt{hN}+\sqrt{N/h},
 \tag{2.3}
\]

and

\[
 D_N(F)\ll_{c_1,c_2,x_0}N^{-1/3}.
 \tag{2.4}
\]

These conclusions also hold if \(-F\) satisfies (2.2).

**Proof.** Partition the integers above a fixed initial cutoff into dyadic
blocks \([M,2M)\), with a final truncated block. On such a block,

\[
 \frac{hc_1}{2M}\le(hF)''(x)\le\frac{hc_2}{M}.
\]

Apply (1.2) with \(\lambda=hc_1/(2M)\), ratio \(A=2c_2/c_1\), and interval
length parameter at most \(M\). This bounds the block sum by a constant times
\(\sqrt{hM}+\sqrt{M/h}\). The last truncated block has the same bound.
The sum of \(\sqrt M\) over these blocks is \(O(\sqrt N)\), so (2.3) follows;
the fixed number of initial terms is absorbed into the constant. Endpoint
duplication can be avoided by using disjoint half-open integer blocks.

Divide (1.3) by \(N\) and insert (2.3). The needed sums satisfy

\[
 \sum_{h\le H}h^{-1/2}\le2\sqrt H,
 \qquad \sum_{h\le H}h^{-3/2}\le3.
\]

Consequently, uniformly in the target arc,

\[
 \frac1N\left|\#\{n\le N:\{F(n)\}\in I\}-N|I|\right|
 \ll \frac1{H+1}+\sqrt{H/N}+N^{-1/2}.
 \tag{2.5}
\]

Take \(H=\lfloor N^{1/3}\rfloor\). This proves (2.4). The arbitrary finite
extension changes a count by only \(O_{x_0}(1)\), independently of the values
assigned there. Replacing \(F\) by \(-F\) conjugates the exponential sums.
\(\square\)

### K4.2: quantitative factorial phase distribution

For every fixed real \(b>1\), there is a constant \(C_b\) such that, for all
integers \(N\ge2\),

\[
 D_N\bigl(\log_b(n!)\bigr)\le C_bN^{-1/3}.
 \tag{2.6}
\]

This follows from Lemmas 2.1 and 2.2, using
\(c_1=1/(2\log b)\), \(c_2=1/\log b\), and \(x_0=1\).
The constant may depend on the fixed base; no uniformity for a base growing
with \(N\) is asserted.

Two consequences of (2.4) will also be used. For every fixed point \(t\) of
the circle,

\[
 \#\{n\le N:\{F(n)\}=t\}=O(N^{2/3}).
 \tag{2.7}
\]

Indeed, enclose the point in an arc of length \(\varepsilon\), apply (2.5),
and then let \(\varepsilon\downarrow0\). Also,

\[
 \sum_{n\le N}\{F(n)\}=\frac N2+O(N^{2/3}).
 \tag{2.8}
\]

For (2.8), use the identity
\(\{F(n)\}=\int_0^1\mathbf1_{\{F(n)\}>t}\,dt\), sum it, and integrate the
uniform interval-count bound. These observations include phases with a finite
initial extension as in Lemma 2.2.

## 3. K4.1: a fixed relative tolerance

For \(d\ge0\), define

\[
 A_b(N,d)=\#\{1\le n\le N:\exists j\in\mathbb Z_{\ge0},
                   |b^j-n!|\le d\,n!\}.
 \tag{3.1}
\]

For \(0\le d<1\), put

\[
 \ell_b(d)=\frac{\log((1+d)/(1-d))}{\log b},\qquad
 p_b(d)=\min(1,\ell_b(d)).
 \tag{3.2}
\]

Then, uniformly over \(0\le d<1\),

\[
 A_b(N,d)=Np_b(d)+O_b(N^{2/3}).
 \tag{3.3}
\]

In particular, \(A_b(N,d)/N\to p_b(d)\) for each fixed such \(d\).
For \(d\ge1\), \(A_b(N,d)=N\) exactly.

**Proof.** Since \(b>1\) and \(n!>0\), the proximity inequality for
\(0\le d<1\) is equivalent to

\[
 f_b(n)+\log_b(1-d)\le j\le f_b(n)+\log_b(1+d).
 \tag{3.4}
\]

The upper endpoint is nonnegative. Thus existence of an integer in this
interval is equivalent to existence of a nonnegative integer: if a negative
integer lies in the interval, then zero lies in it as well.

The event therefore holds precisely when \(\{f_b(n)\}\) belongs to the
projection onto the circle of

\[
 [-\log_b(1+d),-\log_b(1-d)].
 \tag{3.5}
\]

If \(\ell_b(d)<1\), this is one closed circular arc of length
\(\ell_b(d)\). Apply (2.6), including its closed-endpoint version, to obtain
(3.3). At \(d=0\) it is a singleton, handled by (2.7). If
\(\ell_b(d)\ge1\), every real closed interval of that length contains an
integer, so (3.4) holds for every \(n\); (3.3) is then exact. Finally,
\(j=0\) gives \(|1-n!|\le n!\) for \(d\ge1\). \(\square\)

### Saturation and exact equality

Solving \(\ell_b(d)\ge1\) shows that the saturation threshold is

\[
 \tau_b=\frac{b-1}{b+1}.
 \tag{3.6}
\]

For every \(d\ge\tau_b\), every \(n\ge1\) satisfies the event. In
particular, the two small arcs adjoining zero must not be added as disjoint
sets once this threshold is reached.

For \(d=0\), (3.3) gives density zero for every real base \(b>1\). If
\(b\ge2\) is an integer, there is a stronger elementary statement: only
finitely many factorials are powers of \(b\). Choose a prime \(p\nmid b\).
For \(n\ge p\), \(p\mid n!\), whereas \(p\nmid b^j\) for every
\(j\ge0\). This finite-equality observation is not used in (3.3).

## 4. K4.5: tolerance depending on the factorial index

Fix real numbers \(b>1\), \(c>0\), and \(\alpha>0\). Define

\[
 A_{b,c,\alpha}(N)=
 \#\{1\le n\le N:\exists j\in\mathbb Z_{\ge0},
        |b^j-n!|\le c n^{-\alpha}n!\}.
 \tag{4.1}
\]

There is a fixed integer \(n_0=n_0(b,c,\alpha)\) such that, for every
integer \(N\ge n_0\),

\[
 A_{b,c,\alpha}(N)=
 \sum_{n=n_0}^N
 \frac{\log((1+c n^{-\alpha})/(1-c n^{-\alpha}))}{\log b}
 +O_{b,c,\alpha}(N^{2/3}).
 \tag{4.2}
\]

The count on the left includes the finite initial segment \(1\le n<n_0\).
Its contribution is absorbed into the error; no undefined logarithm with
\(c n^{-\alpha}\ge1\) occurs on the right.

In the range \(0<\alpha<1/3\), the more explicit conclusion is

\[
 A_{b,c,\alpha}(N)=
 \frac{2c}{(1-\alpha)\log b}N^{1-\alpha}
 +O_{b,c,\alpha}\bigl(N^{2/3}+N^{1-3\alpha}\bigr),
 \tag{4.3}
\]

and therefore

\[
 A_{b,c,\alpha}(N)\sim
 \frac{2c}{(1-\alpha)\log b}N^{1-\alpha}.
 \tag{4.4}
\]

This is a statement about the genuinely varying tolerance \(c n^{-\alpha}\),
not a replacement of it by a tolerance fixed across \(1\le n\le N\).

**Proof.** Put \(u(x)=c x^{-\alpha}\), and define the endpoint phases,
where \(u(x)<1\), by

\[
 F_-(x)=f_b(x)+\log_b(1-u(x)),\qquad
 F_+(x)=f_b(x)+\log_b(1+u(x)).
 \tag{4.5}
\]

For \(s\in\{-1,1\}\), direct differentiation gives

\[
 \frac{d^2}{dx^2}\log_b(1+s u(x))
 =\frac{s\alpha u(x)(\alpha+1+s u(x))}
        {x^2(1+s u(x))^2\log b}.
 \tag{4.6}
\]

If \(u(x)\le1/2\), its absolute value is at most

\[
 \frac{4\alpha c(\alpha+3/2)}{\log b}\,x^{-\alpha-2}.
 \tag{4.7}
\]

For example, choose an integer \(n_0\ge2\) large enough that

\[
 c n_0^{-\alpha}\le\min(1/2,\tau_b/2),\qquad
 n_0^{\alpha+1}\ge16\alpha c(\alpha+3/2).
 \tag{4.8}
\]

Both inequalities then hold for every \(x\ge n_0\). Combining (2.1) with
(4.7) gives

\[
 \frac1{4x\log b}\le F_\pm''(x)
       \le\frac5{4x\log b}\qquad(x\ge n_0).
 \tag{4.9}
\]

Thus each endpoint phase satisfies Lemma 2.2. Extend each by arbitrary values
for \(n<n_0\); (2.7) and (2.8) hold with constants depending on
\(b,c,\alpha\).

For \(n\ge n_0\), the interval \([F_-(n),F_+(n)]\) has length
\(\ell_b(u(n))<1\), by (3.6) and (4.8). Also
\((1-u(n))n!\ge n!/2\ge1\), so its lower endpoint is nonnegative.
Consequently it contains at most one integer, and its integer count equals
the indicator of the event in (4.1).

For all real \(L\le U\), the exact endpoint identity is

\[
 \#(\mathbb Z\cap[L,U])
   =\lfloor U\rfloor-\lfloor L\rfloor+\mathbf1_{L\in\mathbb Z}
   =(U-L)+\{L\}-\{U\}+\mathbf1_{L\in\mathbb Z}.
 \tag{4.10}
\]

The indicator in (4.10) is necessary because the lower endpoint is included.
Sum this identity for \(L=F_-(n)\), \(U=F_+(n)\), over \(n_0\le n\le N\).
By (2.8), each fractional-part sum is
\((N-n_0+1)/2+O_{b,c,\alpha}(N^{2/3})\), so their difference is
\(O_{b,c,\alpha}(N^{2/3})\). By (2.7), the lower-endpoint integer hits
also contribute \(O_{b,c,\alpha}(N^{2/3})\). The width term is precisely
the sum in (4.2). Adding the at most \(n_0-1\) earlier indices proves (4.2).

For \(0\le u\le1/2\), the Taylor series with positive terms gives

\[
 \log\frac{1+u}{1-u}=2u+O(u^3).
 \tag{4.11}
\]

If \(0<\alpha<1/3\), elementary integral comparison gives

\[
 \sum_{n=n_0}^N n^{-\alpha}
     =\frac{N^{1-\alpha}}{1-\alpha}+O_{n_0,\alpha}(1),\qquad
 \sum_{n=n_0}^N n^{-3\alpha}=O_{\alpha}(N^{1-3\alpha}).
\]

Substitution into (4.2) proves (4.3). Both error powers are strictly smaller
than \(1-\alpha\) in this range, proving (4.4). \(\square\)

### What the exponent restriction means

Equation (4.2) holds for every fixed \(\alpha>0\). For
\(1/3\le\alpha<1\), expansion of its main sum still gives

\[
 A_{b,c,\alpha}(N)=
 \frac{2c}{(1-\alpha)\log b}N^{1-\alpha}
 +O_{b,c,\alpha}(N^{2/3}+1+\log N),
 \tag{4.12}
\]

but this error does not establish an asymptotic. For \(\alpha=1\), the
corresponding width sum grows like \((2c/\log b)\log N\); for
\(\alpha>1\), it is bounded. In those cases the same discrepancy error is
larger than the width sum. No inference about finiteness, eventual absence,
or the optimal shrinking exponent follows from that fact.

The two one-sided windows also have equal leading-order counts. Applying
(4.10) to \([f_b(n),F_+(n)]\) and \([F_-(n),f_b(n)]\) gives, separately,

\[
 \#\{n\le N:\exists j\ge0,\ n!\le b^j\le(1+c n^{-\alpha})n!\}
 \sim\frac{c}{(1-\alpha)\log b}N^{1-\alpha},
 \tag{4.13}
\]

and the same asymptotic for
\((1-c n^{-\alpha})n!\le b^j\le n!\), when
\(0<\alpha<1/3\). Here the quadratic error in each one-sided logarithm
contributes \(O(\sum_{n\le N}n^{-2\alpha})\), which is still
\(o(N^{1-\alpha})\); the discrepancy error is also smaller. Initial
indices and equality at \(n!\) are handled as above.

## 5. K4.3: two fixed bases

Let \(b_1,b_2>1\) be fixed real bases such that
\(\log b_1/\log b_2\notin\mathbb Q\). Equivalently, no positive integer
powers of the two bases are equal. Then

\[
 \bigl(\{\log_{b_1}(n!)\},\{\log_{b_2}(n!)\}\bigr)
\]

is uniformly distributed in the two-dimensional unit torus.

For any fixed tolerances \(d_1,d_2\in[0,1)\), let \(E_i(n)\) be the
event \(\exists j\ge0:\ |b_i^j-n!|\le d_i n!\). Then

\[
 \lim_{N\to\infty}\frac1N\#\{n\le N:E_1(n)\text{ and }E_2(n)\}
     =p_{b_1}(d_1)p_{b_2}(d_2).
 \tag{5.1}
\]

This includes bases \(2\) and \(3\). A tolerance at least one simply gives
an event that always holds, reducing to the corresponding one-base result.

**Proof.** For any nonzero vector \((h_1,h_2)\in\mathbb Z^2\), set

\[
 \beta=\frac{h_1}{\log b_1}+\frac{h_2}{\log b_2}.
\]

If \(\beta=0\) and one coefficient is zero, both are zero. Otherwise the
same equality would give
\(\log b_1/\log b_2=-h_1/h_2\in\mathbb Q\), contrary to the hypothesis.
Therefore \(\beta\ne0\).

The same dyadic second-derivative calculation as in Lemma 2.2, now applied
to \(\beta\log\Gamma(x+1)\) and conjugating if \(\beta<0\), yields

\[
 \left|\sum_{n\le N}e\bigl(\beta\log(n!)\bigr)\right|
 \ll \sqrt{|\beta|N}+\sqrt{N/|\beta|}
 =O_{\beta}(\sqrt N)=o_{\beta}(N).
 \tag{5.2}
\]

Every fixed nontrivial Fourier mode therefore tends to zero after division
by \(N\). Theorem F.5 gives uniform distribution on the torus. By (3.5),
the two proximity events form a product of circular arcs, whose boundary
has two-dimensional measure zero; their measures are the two factors in
(5.1). Degenerate singleton arcs have measure zero and are covered either
by the same criterion or by the one-base singleton bound. Saturated arcs
are the whole circle. This proves (5.1). \(\square\)

### Scope of the independence conclusion

The statement concerns limiting frequencies when the same index is chosen
uniformly from \(1,\ldots,N\). It does not assert independence between
different indices of the deterministic factorial sequence.

The constant in (5.2) depends on the nonzero Fourier coefficient \(\beta\),
which can become small as \((h_1,h_2)\) varies. Consequently the argument
does not provide an \(O(N^{-1/3})\) rate for the joint distribution. A
quantitative joint statement needs additional control of these coefficients.
No joint shrinking-window asymptotic is asserted.

For more than two fixed bases, the same Fourier proof would require
rational independence of \(1/\log b_1,\ldots,1/\log b_r\). Pairwise absence
of common powers does not supply that hypothesis. This note makes no
unconditional extension to three or more specified bases.

## 6. Consequences, verification targets, and limitations

The fixed-base discrepancy statement also supplies the usual Benford
frequencies for any specified finite leading digit block, by taking its
logarithmic interval. This is consistent with Diaconis's established
factorial result. The contribution here is an explicit proof and evidence
record for the repository's particular proximity questions.

The proofs make the following boundary cases available for independent
checking: \(n=1\); exponent \(j=0\); \(d=0\); exactly
\(d=\tau_b\); \(d\ge1\); equality at either moving endpoint; parameters
with \(c n^{-\alpha}\ge1\) in the initial segment; dependent bases such as
\(2,4\); and the distinction between \(n^{-\alpha}\) and
\(N^{-\alpha}\). The threshold \(\alpha=1/3\) is a limit of the present
error estimate, not a proved transition in the underlying sequence.

The analytic laws do not certify the historical K4.4 counts. That claim
requires its own reproducible finite computations, including a specified
index convention and reliable treatment of threshold equality. Agreement
of two implementations is evidence about the stated finite range only.

Two obstructions prevent an inference to Brocard's equation. First, the
relative tolerance associated with a fixed additive difference \(+1\) is
\(1/n!\), far below the polynomial windows for which (4.4) dominates its
error. Second, the base of a prospective square \(m^2\) varies with \(n\),
whereas every base here is fixed. An unbounded union over bases cannot be
deduced from a fixed-base density theorem.

The next mathematical questions are quantitative joint distribution with
explicit Diophantine control of the two logarithms, and stronger discrepancy
estimates that would widen the shrinking-window range. Neither is assumed
in the four results proved in this draft. Their registry status must remain
`heuristic` until an independent hostile-referee review is recorded; any
Lean helper about the exact logarithmic window checks only that helper's
statement, not the analytic estimates in this note.
