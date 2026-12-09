# K4: a quantitative law for adjacent factorial phases

**Evidence status: derived written proofs, following the independent
[review](K4-quantitative-pairs-review.md).** The arguments establish K4.10
and K4.11. They are unconditional,
do not use abc, and are not claimed to have been checked in Lean. No novelty
claim is made.

Prepared on 2026-12-09 on the research branch, extending the reviewed
[adjacent-correlation laws](K4-adjacent-correlations.md). The principal
improvement is a bound uniform over two circular arcs, including arcs that
shrink with the observation horizon:

\[
 \sup_{I,J}
 \left|\frac1N\#\{n\le N:(x_n,x_{n+1})\bmod1\in I\times J\}
                  -\mu_{\tau_N}(I\times J)\right|
 \ll_b N^{-1/3}\bigl(\log(2N)\bigr)^{2/3}.
 \tag{1}
\]

The target measure still varies with \(\tau_N=\log_bN\bmod1\). This estimate
does not replace that measure by independent uniform coordinates. A
shrinking-window consequence retains the full varying profile, including
the transition across its density's jump.

## 1. Definitions, target law, and primary inputs

Fix a real base \(b>1\), and write
\[
 L=\log b,\qquad e(t)=\exp(2\pi i t),\qquad
 x_n=\log_b(n!),\qquad \mathbb T=\mathbb R/\mathbb Z.
 \tag{2}
\]
The logarithm without a base is natural. Uniform measure on a torus is
normalized to have mass one. For integers \(N\ge2\), let
\[
 \nu_N=\frac1N\sum_{n=1}^N\delta_{(x_n,x_{n+1})\bmod1},
 \qquad \tau_N=\log_bN\bmod1.
 \tag{3}
\]
Thus the last observed pair contains \(N!\) and \((N+1)!\).

For \(\tau\in\mathbb T\), let \(\mu_\tau\) be the law of
\[
             (U,\ U+\tau+\log_bT\bmod1),
 \tag{4}
\]
where \(U,T\) are independent uniforms on \((0,1)\). Equivalently,
\[
 \begin{split}
 w_b(s)&=\frac{L b^s}{b-1}\quad(0\le s<1),\\
 \rho_\tau(u,v)&=w_b(\{v-u-\tau\}),\\
 m_b&=\frac{L}{b-1},\qquad M_b=\frac{bL}{b-1}.
 \end{split}
 \tag{5}
\]
The density of \(\mu_\tau\) relative to uniform measure on \(\mathbb T^2\)
is \(\rho_\tau\), and
\[
                         m_b\le\rho_\tau\le M_b.
 \tag{6}
\]
The value at a jump may be assigned arbitrarily. To verify (5), the real
variable \(\log_bT\) has density \(Lb^y\) on \(y<0\); summing over its
integer translates gives \(Lb^s/(b-1)\). Translating by \(\tau\), then
adding the independent uniform \(U\), gives the stated joint density.

For integers \(h,k\), put \(A=h+k\) and \(t_k=2\pi k/L\). Direct integration
in (4) gives the Fourier moment
\[
 \int e(hu+kv)\,d\mu_\tau(u,v)
   =
   \begin{cases}
       0,& A\ne0,\\[2pt]
       e(k\tau)/(1+i t_k),& A=0.
   \end{cases}
 \tag{7}
\]
In particular, the moments on \(h+k=0\) generally do not vanish.

The primary analytic inputs were inspected directly. Their use is limited
to the following statements; the frequency estimates and probability
consequences are derived below.

| Primary source | Inspected location | Input |
|---|---|---|
| [NIST DLMF](https://dlmf.nist.gov/5.15.E1) | Equation 5.15.1 | The series \(\psi'(x+1)=\sum_{j\ge0}(x+1+j)^{-2}\). |
| [Montgomery and Vaughan, *Multiplicative Number Theory II*, author-hosted manuscript](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf) | Theorem 16.7, printed p. 8, PDF page 18 | If a second derivative has constant sign and magnitude between \(\lambda\) and a fixed multiple of \(\lambda\), an integer sum on an interval of length \(M\) is \(O(M\sqrt\lambda+\lambda^{-1/2})\). |
| Same manuscript | Theorem E.4, printed p. 363, PDF page 373 | Degree-\(H\) trigonometric majorants and minorants of a circle arc, with integrals \(\ell\pm1/(H+1)\). |
| Same manuscript | Theorem F.10, printed pp. 410–411, PDF pages 420–421 | Product-set majorants and minorants; the two-dimensional inequality needed here is also proved explicitly below. |

The qualitative context and its relation to the local Benford literature of
Cai, Hildebrand and Li, and to Xu's logarithmic distribution laws, are
recorded in [K4-adjacent-correlations.md](K4-adjacent-correlations.md).
The present calculation supplies quantitative control for this repository's
specific adjacent-pair events. It does not assert that any of the underlying
analytic techniques or distributional models are new.

## 2. A finite Fourier bound for rectangles and a bounded target density

Define \(r(j)=\max(1,|j|)\). Let \(\nu,\mu\) be probability measures on
\(\mathbb T^2\), and suppose \(\mu\) has a density bounded above by \(M\).
For integers \(h,k\), write
\[
 \Delta(h,k)=\int e(hu+kv)\,d(\nu-\mu)(u,v).
 \tag{8}
\]
Then, for every integer \(H\ge1\),
\[
 \sup_{I,J}|(\nu-\mu)(I\times J)|
 \le \frac{8M}{H+1}
   +12\!\!\sum_{\substack{|h|,|k|\le H\\(h,k)\ne(0,0)}}
                \frac{|\Delta(h,k)|}{r(h)r(k)}.
 \tag{9}
\]
The supremum permits wrapped circular arcs and any choice of endpoints.
Singletons, empty arcs, and the full circle are included.

### Proof of (9)

First consider nondegenerate closed arcs of length less than one. Put
\(\delta=1/(H+1)\). Theorem E.4 supplies real trigonometric polynomials
\(U_I,L_I\) of degree at most \(H\) such that
\[
 L_I\le{\bf1}_I\le U_I,\qquad
 \int U_I=|I|+\delta,\qquad \int L_I=|I|-\delta.
 \tag{10}
\]
In particular \(U_I\ge0\), \(U_I-L_I\ge0\), and each of the two one-sided
approximation errors has integral \(\delta\). For \(0<|j|\le H\), with
Fourier coefficients defined using \(e(-ju)\),
\[
 \begin{split}
 |\widehat U_I(j)|,\ |\widehat L_I(j)|
 &\le |\widehat{{\bf1}_I}(j)|+\delta\\
 &\le\frac1{\pi|j|}+\delta\le\frac2{|j|}.
 \end{split}
 \tag{11}
\]
The first inequality follows from the one-sided errors' \(L^1\) norms.
The zero coefficients have absolute value at most \(2\). Thus every
coefficient in (11), including zero with the modified denominator, is at
most \(2/r(j)\). The full-circle case can instead use \(U_I=L_I=1\);
the empty case can use both zero.

For \(R=I\times J\), form
\[
 \begin{split}
 Q^+&=U_I U_J,\\
 Q^-&=L_I U_J+U_I L_J-U_I U_J.
 \end{split}
 \tag{12}
\]
Both are polynomials with coordinate degrees at most \(H\).
Pointwise \(Q^-\le{\bf1}_R\le Q^+\). To check the minorant without any
positivity assumption on \(L_I,L_J\), put
\[
 a={\bf1}_I,\quad c={\bf1}_J,\quad
 d_I=U_I-a,\quad d_J=U_J-c,\quad
 \epsilon_I=a-L_I,\quad\epsilon_J=c-L_J.
 \tag{13}
\]
All four error functions are nonnegative, and expansion of (12) gives
\[
 Q^-=ac-d_I d_J-\epsilon_I U_J-\epsilon_J U_I\le ac.
 \tag{14}
\]
This also explains why \(L_I L_J\) is not a valid general replacement for
the minorant in (12).

The coefficient bounds (11) imply
\[
 |\widehat Q^\pm(h,k)|\le\frac{12}{r(h)r(k)}
                  \qquad(|h|,|k|\le H).
 \tag{15}
\]
For the majorant alone the constant \(4\) would suffice. Also,
\[
 \begin{split}
 Q^+-Q^-&=(U_I-L_I)U_J+(U_J-L_J)U_I\ge0,\\
 \int(Q^+-Q^-)
 &\le 2\delta(1+\delta)+2\delta(1+\delta)\le8\delta.
 \end{split}
 \tag{16}
\]
The inequality permits full or empty arcs as well. Since the density of
\(\mu\) is at most \(M\), either one-sided approximation error, integrated
against \(\mu\), is at most \(8M\delta\). It follows that
\[
 |(\nu-\mu)(R)|
 \le8M\delta+
       \max_{\pm}\left|\int Q^\pm\,d(\nu-\mu)\right|.
 \tag{17}
\]
Expand these finite polynomials and use (15). The zero-frequency
contribution vanishes because \(\Delta(0,0)=0\), proving (9).

For completeness, closed-arc estimates also extend to singletons by
decreasing enclosing closed arcs to a point. Open or half-open arcs are
increasing unions of closed subarcs. Apply the estimate to these
approximating rectangles and use continuity of finite measures. All
constants are uniform in the arcs, so these limits preserve (9).
\(\square\)

## 3. Mixed moments with their full frequency dependence

Define the discrepancy of an individual Fourier moment by
\[
 \Delta_N(h,k)=
 \frac1N\sum_{n=1}^N e(hx_n+kx_{n+1})
       -\int e(hu+kv)\,d\mu_{\tau_N}(u,v).
 \tag{18}
\]
There is a constant depending only on \(b\) such that, uniformly for all
integers \(N\ge2,h,k\), the following bounds hold.

If \(A=h+k\ne0\), then
\[
 |\Delta_N(h,k)|
 \ll_b
 \sqrt{\frac{|A|}{N}}
 +\frac1{\sqrt{|A|N}}
 +\frac{1+|k|/|A|}{N}.
 \tag{19}
\]
If \(h+k=0\) and \(k\ne0\), then
\[
 |\Delta_N(-k,k)|
 \le\frac{4+|t_k|\log(N+1)}{N}
 \ll_b\frac{1+|k|\log(2N)}{N}.
 \tag{20}
\]
Finally \(\Delta_N(0,0)=0\) exactly.

### 3.1 Nonresonant frequencies

The exact factorial ratio \(x_{n+1}=x_n+\log_b(n+1)\) supplies the smooth
real phase
\[
 F_{h,k}(x)=
       \frac{A\log\Gamma(x+1)+k\log(x+1)}L.
 \tag{21}
\]
Its value at \(n\) is \(hx_n+kx_{n+1}\). The DLMF series and integral
comparison give, for \(x\ge1\),
\[
 \frac1{x+1}\le\psi'(x+1)\le\frac1x.
 \tag{22}
\]
Consequently
\[
 F_{h,k}''(x)=
       \frac{A\psi'(x+1)-k/(x+1)^2}L.
 \tag{23}
\]

Assume \(A\ne0\), and set
\[
 x_0=\max\left(1,\frac{4|k|}{|A|}\right),\qquad m_0=\lceil x_0\rceil.
 \tag{24}
\]
For \(x\ge x_0\), the \(\psi'\) contribution has magnitude at least
\(|A|/(2x)\), and the other contribution has magnitude at most
\(|k|/x^2\le |A|/(4x)\). Thus \(F_{h,k}''\) has the sign of \(A\), and
\[
 \frac{|A|}{4Lx}\le |F_{h,k}''(x)|
                           \le\frac{5|A|}{4Lx}.
 \tag{25}
\]
On a dyadic block \(M\le x\le2M\), starting with \(M=m_0\), this lies
between \(\lambda=|A|/(8LM)\) and \(10\lambda\). The second derivative
estimate therefore bounds its integer sum by
\[
                    O_b\bigl(\sqrt{|A|M}+\sqrt{M/|A|}\bigr).
 \tag{26}
\]
The same bound applies to the final truncated block. Disjoint integer
blocks avoid duplication; endpoint changes of at most one term are
absorbed by (26). The sum of \(\sqrt M\) over the blocks is \(O(\sqrt N)\).

The omitted initial segment contains at most
\(O(1+|k|/|A|)\) terms. This remains a valid upper bound if it includes
all \(N\) terms, so there is no hidden restriction on \(h,k\) relative
to \(N\). We obtain
\[
 \left|\sum_{n\le N}e(hx_n+kx_{n+1})\right|
 \ll_b \sqrt{|A|N}+\sqrt{N/|A|}
                         +1+\frac{|k|}{|A|}.
 \tag{27}
\]
In this case the target moment (7) is zero. Division by \(N\) proves
(19). In particular, the frequency-dependent initial segment has not
been absorbed into a constant.

### 3.2 The resonant line \(h+k=0\)

Here the sum in (18) is exactly
\[
                   \frac1N\sum_{n=1}^N(n+1)^{i t_k}.
 \tag{28}
\]
For every real \(t\), summing the elementary integral comparison on
\([n,n+1]\) gives
\[
 \left|\sum_{n=1}^N n^{it}
                  -\int_1^{N+1}x^{it}\,dx\right|
       \le |t|\log(N+1),
 \tag{29}
\]
because \(|(x^{it})'|=|t|/x\). Evaluation of the integral and adjustment
of its upper endpoint show
\[
 \left|\sum_{n=1}^N n^{it}
                       -\frac{N^{1+it}}{1+it}\right|
          \le2+|t|\log(N+1).
 \tag{30}
\]
Replacing \(n^{it}\) by \((n+1)^{it}\) changes the sum by
\((N+1)^{it}-1\), of absolute value at most \(2\). Finally
\[
 \frac{N^{it_k}}{1+it_k}
                   =\frac{e(k\tau_N)}{1+it_k}
 \tag{31}
\]
is exactly the target moment (7). This proves (20), uniformly even
when \(|k|\) grows with \(N\). \(\square\)

## 4. K4.10: uniform quantitative approximation by the moving law

### Theorem 4.1

For every fixed \(b>1\), there exists \(C_b<\infty\) such that, for every
integer \(N\ge2\),
\[
 D_N^{\mathrm{pair}}
 :=\sup_{I,J}|(\nu_N-\mu_{\tau_N})(I\times J)|
 \le C_b E_N,\qquad
 E_N=N^{-1/3}\bigl(\log(2N)\bigr)^{2/3}.
 \tag{32}
\]
All circular arcs, including their locations, lengths and endpoints, may
depend on \(N\). The base is fixed. No uniformity as the base approaches
one or grows with \(N\) is asserted.

More precisely, for every integer \(H\ge1\),
\[
 D_N^{\mathrm{pair}}\ll_b
 \frac1{H+1}
 +\sqrt{\frac HN}\log(2H)
 +\frac{\log^2(2H)+\log(2N)\log(2H)}{N}.
 \tag{33}
\]

### Proof

Apply (9) with \(\mu=\mu_{\tau_N}\), whose density has the uniform upper
bound \(M_b\). Write \(q_H=\log(2H)\). The elementary harmonic estimates
needed for the weighted frequency sum are
\[
 \sum_{|j|\le H}\frac1{r(j)}\ll q_H,\qquad
 \sum_{|j|\le H}\frac{\sqrt{|j|}}{r(j)}\ll\sqrt H.
 \tag{34}
\]

For the first term of (19), use
\(\sqrt{|h+k|}\le\sqrt{|h|}+\sqrt{|k|}\). Then
\[
 \sum_{\substack{|h|,|k|\le H\\h+k\ne0}}
       \frac{\sqrt{|h+k|}}{r(h)r(k)}
                     \ll\sqrt H\,q_H.
 \tag{35}
\]
For its second term the crude estimate \(|h+k|^{-1/2}\le1\) gives
\[
 \sum_{\substack{|h|,|k|\le H\\h+k\ne0}}
       \frac{|h+k|^{-1/2}}{r(h)r(k)}\ll q_H^2.
 \tag{36}
\]

The constant part of the last term of (19) contributes \(O(q_H^2/N)\).
For the remaining initial-segment term, \(|k|/r(k)\le1\), and, for
each fixed \(h\),
\[
 \sum_{\substack{|k|\le H\\h+k\ne0}}\frac1{|h+k|}
              \le2\sum_{j=1}^{2H}\frac1j\ll q_H.
 \tag{37}
\]
Consequently
\[
 \sum_{\substack{|h|,|k|\le H\\h+k\ne0}}
      \frac{|k|}{|h+k|r(h)r(k)}\ll q_H^2.
 \tag{38}
\]
Thus all the frequency-dependent discarded indices contribute only
\(O_b(q_H^2/N)\) after summation.

On the resonant line \(h=-k\ne0\), (20) gives
\[
 \sum_{1\le|k|\le H}
          \frac{|\Delta_N(-k,k)|}{k^2}
       \ll_b\frac{1+\log(2N)q_H}{N}.
 \tag{39}
\]
This uses both \(\sum k^{-2}=O(1)\) and
\(\sum_{k\le H}k^{-1}=O(q_H)\).

Combining (9), (35)--(39) first gives
\[
 D_N^{\mathrm{pair}}\ll_b
 \frac1{H+1}
 +\sqrt{\frac HN}\,q_H
 +\frac{q_H^2}{\sqrt N}
 +\frac{q_H^2+\log(2N)q_H}{N}.
 \tag{40}
\]
Since \(q_H\ll\sqrt H\) for all integers \(H\ge1\), its third term is
absorbed into the second. This proves (33).

For sufficiently large \(N\), take
\[
 H=\left\lceil
           \frac{N^{1/3}}{(\log(2N))^{2/3}}
      \right\rceil.
 \tag{41}
\]
The first two terms of (33) are \(O(E_N)\). Its last term is
\(O((\log(2N))^2/N)=O(E_N)\). Increasing the constant covers the
finitely many smaller \(N\), proving (32). \(\square\)

The constant in (32) has not been numerically evaluated here. The theorem
is a quantitative asymptotic estimate, and does not by itself provide a
numerically certified error interval at a stated finite horizon.

## 5. K4.11: shrinking proximity windows fixed across each horizon

For \(0\le d<1\), define
\[
 E_d(n)=
 \{\exists q\in\mathbb Z_{\ge0}:\ |b^q-n!|\le d\,n!\},
 \qquad
 I_d=[-\log_b(1+d),-\log_b(1-d)]\bmod1,
 \tag{42}
\]
and let
\[
 \ell(d)=\min\left(1,\frac{\log((1+d)/(1-d))}{L}\right).
 \tag{43}
\]
A real interval of length at least one projects to the whole circle;
\(I_0\) is a singleton. The exact equivalence
\[
                         E_d(n)\ \Longleftrightarrow\
                         x_n\bmod1\in I_d
 \tag{44}
\]
was proved in the adjacent-correlation note. Briefly, taking logarithms
turns the event into an integer in
\([x_n+\log_b(1-d),x_n+\log_b(1+d)]\). Its upper endpoint is
nonnegative. If it contains a negative integer, it also contains zero,
so allowing all integer exponents does not change the event.

For possibly different tolerances, write
\[
 \begin{split}
 A_N(d_0,d_1)
   &=\#\{1\le n\le N:E_{d_0}(n),\ E_{d_1}(n+1)\},\\
 P_{b,d_0,d_1}(\tau)
   &=\int_{I_{d_0}\times I_{d_1}}
                           w_b(\{v-u-\tau\})\,du\,dv.
 \end{split}
 \tag{45}
\]
The power exponents in the two events are chosen separately.

### Theorem 5.1

For every \(N\ge2\) and \(d_0,d_1\in[0,1)\),
\[
 A_N(d_0,d_1)
       =N P_{b,d_0,d_1}(\tau_N)
          +O_b\bigl(N^{2/3}(\log(2N))^{2/3}\bigr),
 \tag{46}
\]
uniformly over both tolerances. The exact profile satisfies
\[
 m_b\ell(d_0)\ell(d_1)
       \le P_{b,d_0,d_1}(\tau)
       \le M_b\ell(d_0)\ell(d_1)
                \qquad(\tau\in\mathbb T).
 \tag{47}
\]

Consequently, let \(d_{0,N},d_{1,N}\in[0,1)\) be any sequences, and put
\(\ell_{i,N}=\ell(d_{i,N})\). If
\[
                 \frac{\ell_{0,N}\ell_{1,N}}{E_N}
                            \longrightarrow\infty,
 \tag{48}
\]
then
\[
 \frac{A_N(d_{0,N},d_{1,N})}
          {N P_{b,d_{0,N},d_{1,N}}(\tau_N)}
   =1+O_b\!\left(\frac{E_N}{\ell_{0,N}\ell_{1,N}}\right)
   \longrightarrow1.
 \tag{49}
\]

**Proof.** Use (44) and the uniform rectangle estimate (32) to obtain
(46). Integrating the pointwise density bounds (6) over the rectangle
proves (47). Its lower bound permits division of the error in (46) by
the main term, proving (49). Condition (48) ensures that the lengths
and main term are positive for all sufficiently large \(N\).
\(\square\)

### Polynomial examples and the quantifiers on the tolerance

For a common tolerance \(d_N=cN^{-\alpha}\), with \(c>0\) and
\(0<\alpha<1/6\), the tolerance is eventually nonsaturated and
\[
 \ell_N:=\ell(d_N)
     =\frac{2c}{L}N^{-\alpha}
                           +O_{b,c}(N^{-3\alpha}).
 \tag{50}
\]
Thus \(\ell_N^2/E_N\to\infty\), and (49) gives
\[
 A_N(d_N,d_N)
      =N P_{b,d_N,d_N}(\tau_N)(1+o(1))
      =\Theta_{b,c,\alpha}(N^{1-2\alpha}).
 \tag{51}
\]
The factor \(P_{b,d_N,d_N}(\tau_N)/\ell_N^2\) must be retained; it
usually has no limit. More generally, two positive power exponents
\(d_{i,N}=c_iN^{-\alpha_i}\) satisfy (48) whenever
\(\alpha_0+\alpha_1<1/3\).

In (45)--(51), a tolerance depending on \(N\) is held fixed for all
starting indices \(1\le n\le N\), including both members of each pair.
These statements do not count events with tolerance \(c n^{-\alpha}\)
changing within the sum. The latter requires a separate argument.

The equality \(\alpha=1/6\) does not satisfy (48) for a pure power
tolerance; the error proved here then exceeds the window area by a
logarithmic factor. This is a restriction of the present estimate, not
a proved transition in the sequence. For a common small tolerance,
condition (48) is equivalently
\(d_N/[N^{-1/6}(\log(2N))^{1/3}]\to\infty\).

## 6. The small-window profile at and away from the density jump

This section identifies the coefficient retained in (51). It also explains
why evaluation of the density at a single point cannot be uniform in the
horizon phase.

For a common nonsaturated tolerance with arc length \(0<\ell<1\), define
\[
 P_\ell(\tau)=P_{b,d,d}(\tau).
 \tag{52}
\]
It depends on \(d\) only through \(\ell\): the common arc midpoint cancels
from \(v-u\). Unwrapping that arc and integrating according to the
difference of its two coordinates gives the exact identity
\[
 \begin{split}
 P_\ell(\tau)
   &=\int_{-\ell}^{\ell}(\ell-|y|)
                                      w_b(\{y-\tau\})\,dy,\\
 \frac{P_\ell(\tau)}{\ell^2}
   &=\int_{-1}^1(1-|z|)
                                      w_b(\{\ell z-\tau\})\,dz.
 \end{split}
 \tag{53}
\]
Periodicity makes this valid for wrapped arcs as well.

Let \(\theta\in[-1/2,1/2)\) be the signed representative of \(\tau\).
For \(0<\ell\le1/4\) and \(|\theta|\ge\ell\), the interval
\(\ell z-\theta\), \(-1\le z\le1\), does not cross a jump, except
possibly at an endpoint of measure zero. On each smooth part,
\(|w_b'|\le LM_b\). Therefore
\[
 \frac{P_\ell(\tau)}{\ell^2}
                 =w_b(\{-\tau\})+O_b(\ell)
            \qquad(|\theta|\ge\ell).
 \tag{54}
\]
The bound is uniform throughout this stated region. For example, integrating
the derivative estimate in (53) gives an absolute error at most
\(LM_b\ell\int_{-1}^1|z|(1-|z|)\,dz=LM_b\ell/3\).

For the transition region define the triangular distribution function
\[
 F_\triangle(s)=
 \begin{cases}
  0,&s\le-1,\\
  (s+1)^2/2,&-1<s\le0,\\
  1-(1-s)^2/2,&0<s<1,\\
  1,&s\ge1,
 \end{cases}
 \qquad
 Q_b(s)=m_b+(M_b-m_b)F_\triangle(s).
 \tag{55}
\]
For each fixed \(C>0\), uniformly when \(|\theta|\le C\ell\) and
\(\ell\to0\),
\[
              \frac{P_\ell(\tau)}{\ell^2}
                         =Q_b(\theta/\ell)+O_{b,C}(\ell).
 \tag{56}
\]

To prove (56), put \(s=\theta/\ell\) in (53). For sufficiently small
\(\ell\), the argument \(y=\ell(z-s)\) lies between \(-1/2\) and \(1/2\).
When \(z<s\), its density is \(M_b b^y=M_b+O_{b,C}(\ell)\);
when \(z>s\), it is \(m_b b^y=m_b+O_{b,C}(\ell)\). The point \(z=s\)
has zero measure. Integration against \(1-|z|\) now gives
\[
 M_b\int_{\{z\in[-1,1]:z<s\}}(1-|z|)\,dz
   +m_b\int_{\{z\in[-1,1]:z>s\}}(1-|z|)\,dz
       =Q_b(s),
 \tag{57}
\]
The two integrals have values \(F_\triangle(s)\) and
\(1-F_\triangle(s)\), respectively.
This proves (56). In particular,
\[
                 \lim_{\ell\downarrow0}\frac{P_\ell(0)}{\ell^2}
                     =\frac{m_b+M_b}{2}.
 \tag{58}
\]
Assigning any single point value to \(w_b\) at its jump does not make
the point-density approximation uniform in \(\tau\); (56) varies
throughout a phase interval of width comparable to \(\ell\).

### Consequences for normalized shrinking pair counts

Suppose \(d_N\to0\), \(\ell_N=\ell(d_N)>0\) eventually, and
\(\ell_N^2/E_N\to\infty\). Equation (46) becomes
\[
 \frac{A_N(d_N,d_N)}{N\ell_N^2}
    =\frac{P_{\ell_N}(\tau_N)}{\ell_N^2}
                        +O_b(E_N/\ell_N^2).
 \tag{59}
\]
Consequently:

1. If a subsequence satisfies \(\tau_N\to\tau\ne0\) on the circle, its
   normalized count in (59) tends to \(w_b(\{-\tau\})\), by (54).
2. If its signed phases satisfy \(\theta_N/\ell_N\to s\in\mathbb R\),
   its normalized count tends to \(Q_b(s)\), by (56).
3. The cluster set of the normalized counts over all horizons is exactly
   \([m_b,M_b]\).

For the third assertion, (47) and (59) place every cluster value in this
interval. For each fixed \(t\in(0,1)\), choose
\(N_j=\lceil b^{j+t}\rceil\). Then \(\tau_{N_j}\to t\), so assertion 1
gives the cluster value \(w_b(1-t)\). As \(t\) runs through \((0,1)\),
these values fill \((m_b,M_b)\). A bounded real sequence has a closed
cluster set, which therefore also contains both endpoints. This proves
assertion 3 and, since \(m_b<M_b\), proves failure of a constant
asymptotic coefficient.

The particularly natural horizons \(N_j=\lceil b^j\rceil\) illustrate
the transition region. Their signed phases are \(O_b(1/N_j)\).
The assumption \(\ell_N^2/E_N\to\infty\) implies \(N\ell_N\to\infty\),
so \(\theta_{N_j}/\ell_{N_j}\to0\). Their normalized count therefore tends
to \((m_b+M_b)/2\), by assertion 2. This applies to every real \(b>1\);
when \(b\) is an integer these horizons are exact powers.

In the polynomial case (50), multiplying by
\(\ell_N^2N^{2\alpha}\to4c^2/L^2\) gives the equivalent cluster interval
\[
 \operatorname{Clust}_{N\to\infty}
       \frac{A_N(cN^{-\alpha},cN^{-\alpha})}{N^{1-2\alpha}}
   =
 \left[\frac{4c^2}{L(b-1)},
       \frac{4bc^2}{L(b-1)}\right],
                  \qquad 0<\alpha<1/6.
 \tag{60}
\]
Thus (51) gives a relative approximation by an explicit oscillating
profile, and (60) quantifies the failure of a single leading constant.

## 7. Methods that do not justify stronger conclusions

The earlier fixed-frequency estimates alone cannot establish (32):
their implicit constants may grow with the frequency cutoff. Equations
(19)--(20), especially the initial-segment term in (19), are needed
before the finite Fourier sum is taken.

The resonant line \(h+k=0\) is an essential part of the main law.
Discarding it would incorrectly replace \(\mu_{\tau_N}\) by independent
uniform coordinates. On that line the moments generally have nonzero
size, while their discrepancies from the correct target are small.

The product of two one-dimensional minorants need not be a minorant of
the product event, because both can be negative outside their arcs.
The correction in (12)--(14) is required.

The estimate does not establish a shrinking-pair asymptotic for every
positive power exponent, an event count with tolerance changing at each
index, or a rate for a block whose length grows with \(N\). A higher
fixed block has a singular limiting law, so the bounded-density rectangle
argument does not automatically transfer to that setting. The exponent
and logarithmic factor in (32) have not been proved optimal.

Equations (53)--(58) explicitly retain the density-jump transition.
The replacement \(P_\ell(\tau)\sim\ell^2w_b(\{-\tau\})\) is justified
away from that transition, but is not uniform over all phases.

These are relative proximity questions for a fixed base. They neither
control the relative scale \(1/n!\) of a fixed additive unit shift nor
turn all squares into powers of one fixed base. They therefore do not
prove finiteness of Brocard solutions.

## 8. Proposed claim mapping and review scope

| Proposed claim | Statement in this note | Evidence before review |
|---|---|---|
| K4.10 | Uniform adjacent-pair rectangle error (32), with full cutoff estimate (33) | Draft written proof using inspected primary inputs |
| K4.11 | Horizon-dependent shrinking pair windows (46)--(51), the transition profile (53)--(58), and normalized cluster values (59)--(60) | Draft written proof, conditional only on the explicit window-size hypotheses |

Review should check the mixed-frequency constants' permitted dependence,
the sign and cutoff in (25), the discarded initial indices, the rectangle
minorant's sign, endpoint limits, the resonant Fourier phase, the uniformity
needed for (48), and the orientation of the density jump in (55).
No numerical experiment is used as evidence for the unrestricted claims.
