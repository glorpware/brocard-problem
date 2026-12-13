# Dirichlet-character bias and residue-class support in factorial neighbors

**AI mathematical deductions, pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Pure written mathematics. No human review or formal
verification is recorded. No research code, experiments, numerical searches,
or counterexample searches were used.

**The Brocard--Ramanujan conjecture remains open.** This note proves eventual
necessary restrictions on the prime powers in both normalized neighbors of
a hypothetical solution. It excludes no new individual index or finite
range. The asymptotic onset is not evaluated. The classical analytic method
and the Euler constants are not claimed as new.

## 0. Reservation and scope

- Key: **character-template-distance**, a new direction.
- Branch: research/web-character-template-distance.
- Sole edited manuscript: docs/research/web-character-template-distance.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reservation commit: [fee59e7ccd8685f9a87515f4e6df2d779cbe8703](https://github.com/glorpware/brocard-problem/commit/fee59e7ccd8685f9a87515f4e6df2d779cbe8703).
- Question: how far must the exact prime-power assignment of a Brown
  solution depart from fixed real Dirichlet-character patterns on primes?
- Method: a factorial mean theorem, Euler logarithmic derivatives, elementary
  sign certificates, and an exact comparison with the consecutive factors.
  The main characters are modulo three and eight.
- Scope boundary: the signs depend on the residue class of the **prime**,
  not on the parity of its factorial valuation. This differs from A7/C10
  valuation-sign work, from the live odd power-free-part manuscript, and
  from the reserved Pell-period, quadratic-order, Kummer and Wilson topics.

Read on main: AGENTS.md, README.md, ai/DIGEST.md, ai/P.md, the PRO
integration and source guides, and the relevant proof-tree, prime-block
and support notes. The additional paths ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md referred to by the repository were
unavailable in this environment; their contents were not inferred.
The current user instructions require pure mathematics and this manuscript
alone, overriding repository instructions to add Lean or registry entries.

The eight live PRO branches were inspected and were already ancestors of
main. The five other research scopes inspected were web-A6.109,
web-E2.12, web-factorial-order-exponent, web-odd-kummer-rigidity, and
wilson-smooth-density-2026-12-13. Reservations were rechecked immediately
after pushing and during development. Later changes to the A6.109, odd-Kummer and Wilson manuscripts retained
their distinct scopes. The final Wilson continuation concerns higher-power
row rank and does not overlap this reservation. No open pull request was
present at these checks.

Ordinary abc and the project's additional standing hypotheses are **not
used**. No GRH, finite Brocard search, special-function numerical value,
or announced unproved result is needed. Every modulus below is fixed.

## 1. Principal results

All logarithms are natural. A Brown index is an integer n for which
\(n!+1=m^2\) with m a positive integer. For n at least four set
\[
N=N_n=\frac{n!}{4},\qquad
a=\frac{m-1}{2},\quad b=\frac{m+1}{2}.
\]
Then \(ab=N\), \(b-a=1\), and \(\gcd(a,b)=1\). Every complete prime-power
block \(p^{e_p}\), where \(e_p=v_p(N)\), belongs to exactly one neighbor.

For a positive integer d define
\[
I_3(d)=\prod_{p\equiv2\pmod3}p^{v_p(d)},\qquad
J_3(d)=\prod_{p\equiv5\pmod6}p^{v_p(d)},\qquad
I_8(d)=\prod_{p\equiv3,5\pmod8}p^{v_p(d)}.                 \tag{1}
\]
Empty products are one. These are products of **full prime powers**;
they are not radicals or squarefree parts.

### Theorem A: simultaneous residue-class support

There exists an integer \(n_0\) such that for every Brown index
\(n\ge n_0\), and each \(d\in\{a,b\}\),
\[
\boxed{I_3(d)>e^{n/6},\qquad I_8(d)>e^{n/500}.}          \tag{2}
\]
Every prime in \(I_8(d)\) is odd. Thus the second restriction forces
a substantial odd-prime contribution on **both** sides, independently
of the location of the dyadic block.

If o is the odd neighbor, then \(J_3(o)=I_3(o)>e^{n/6}\).
Let u be the neighbor not divisible by three, and put
\[
c_0=\frac16-\frac12\log\frac43>0.
\]
Then, after increasing \(n_0\) if needed,
\[
\boxed{J_3(u)>e^{c_0n}.}                               \tag{3}
\]
If o is also not divisible by three, the sharper bound is
\[
\boxed{J_3(o)>
 \exp\left(\left(\frac16+\frac{\log3}{2}\right)n\right).} \tag{4}
\]

The threshold \(n_0\) is existential in this manuscript. The constants in
the exponents are explicit; this is not an explicit excluded range.

### Theorem B: distance from a fixed character template

Let \(\chi\) be a fixed nonprincipal real Dirichlet character modulo q.
Extend it to signs \(t(p)\in\{-1,1\}\) on all primes by choosing signs
\(\tau_p\) at \(p\mid q\). Define
\[
K_t=
-\frac{L'(1,\chi)}{L(1,\chi)}
-2\sum_{\chi(p)=-1}\frac{\log p}{p^2-1}
+\sum_{p\mid q}\tau_p\frac{\log p}{p-1}.                 \tag{5}
\]
The correction sum is absolutely convergent.

Orient a unitary split \(N=uv\) by assigning sign \(+1\) to blocks in u
and \(-1\) to blocks in v. Let \(W_t(u,v;n)\) be the sum of
\(e_p\log p\) over the blocks where this assignment differs from t.
For Brown neighbors and every fixed \(A>0\),
\[
\boxed{
W_t(u,v;n)\ge\frac{|K_t|}{2}n
-O_{t,A}\left(\frac{n}{(\log n)^A}\right).
}                                                        \tag{6}
\]
Both orientations are allowed. A nonzero \(K_t\) excludes the exact
template, and all perturbations with weight below its threshold, eventually.

### Theorem C: the distance threshold is sharp under relaxed balance

If \(K_t\ne0\), there is a fixed integer r such that for every sufficiently
large integer n there exists a unitary split \(N_n=uv\) with
\[
|\log(u/v)|\le2(r-1)\log n,\qquad
W_t(u,v;n)=\left(\frac{|K_t|}{2}+o(1)\right)n.            \tag{7}
\]
This is a proved existence construction, not an experiment. No adjacency
is claimed for the constructed factors. It identifies why the specified
relaxed balance alone cannot improve (6).

## 2. The analytic input and the factorial mean

The external analytic input is the classical prime number theorem in
**fixed** arithmetic progressions. For fixed q and \((c,q)=1\),
\[
\psi(x;q,c)=\frac{x}{\varphi(q)}
+O_q\!\left(xe^{-c_q\sqrt{\log x}}\right),\qquad c_q>0.  \tag{8}
\]
A source with this precise fixed-modulus scope is [LR, Section 2, p. 2].
In particular any fixed power of \(\log x\) can replace the exponential
saving, with constants depending on q and that power. No statement
uniform in a growing modulus is used.

### Lemma 2.1: signed factorial mean with a controlled floor error

For every fixed nonprincipal Dirichlet character \(\chi\), real or
complex, the increasing-prime sum
\[
\kappa_\chi=\sum_p\frac{\chi(p)\log p}{p-1}              \tag{9}
\]
converges, and for every fixed \(A>0\),
\[
\sum_{p\le n}\chi(p)v_p(n!)\log p
=\kappa_\chi n+
O_{\chi,A}\left(\frac{n}{(\log n)^A}\right).             \tag{10}
\]

**Proof.** Define
\[
g(d)=
\begin{cases}
\chi(p)\log p,&d=p^j,\ j\ge1,\\
0,&\text{otherwise},
\end{cases}
\qquad G(x)=\sum_{d\le x}g(d).
\]
The coefficient is \(\chi(p)\), not \(\chi(p)^j\).
By character orthogonality and (8), the summatory function of
\(\chi(d)\Lambda(d)\) is \(O_{\chi,B}(x/(\log x)^B)\)
for every fixed B. Its difference from G is supported on proper
prime powers and has size
\[
O\left(\sum_{j\ge2}\vartheta(x^{1/j})\right)
=O(\sqrt x\log x).
\]
Chebyshev's bound therefore gives, for every fixed B,
\[
G(x)\ll_{\chi,B}\frac{x}{(\log x)^B},\qquad
\sum_{d\le x}|g(d)|\le\psi(x)\ll x.                    \tag{11}
\]
Partial summation, with \(B>1\), yields convergence and the tail bound
\[
\sum_{d>y}\frac{g(d)}d
=-\frac{G(y)}y+\int_y^\infty\frac{G(t)}{t^2}\,dt
\ll_{\chi,B}(\log y)^{1-B}.                            \tag{12}
\]
The proper-prime-power terms are absolutely summable, so this limit
is precisely (9). This justifies the grouping of the conditionally
convergent prime contribution.

Legendre's formula gives the exact divisor sum
\[
S_\chi(n):=\sum_p\chi(p)v_p(n!)\log p
=\sum_{d\le n}g(d)\left\lfloor\frac nd\right\rfloor.     \tag{13}
\]
Fix A, put \(y=n/(\log n)^A\) and \(k_0=\lfloor n/y\rfloor\).
For large n, \(y\ge3\). Splitting at y and expanding the remaining
floor as a count gives
\[
S_\chi(n)=
\sum_{d\le y}g(d)\left\lfloor\frac nd\right\rfloor
+\sum_{k\le k_0}\bigl(G(n/k)-G(y)\bigr).                \tag{14}
\]
A term with \(n/k=y\) vanishes, so real cutoff endpoints cause no
problem. Equations (11)--(12) make the first term
\[
n\kappa_\chi+
O_{\chi,B}\left(\frac{n}{(\log y)^{B-1}}\right)+O(y).
\]
The second has absolute value at most
\[
O_{\chi,B}\left(
 \frac{n(1+\log k_0)}{(\log y)^B}\right),
\]
because \(n/k\ge y\) and \(k_0y\le n\).
Now \(\log y\sim\log n\); choose \(B=A+2\).
All errors are \(O_{\chi,A}(n/(\log n)^A)\).
This proves (10). \(\square\)

Simply replacing every floor in (13) by \(n/d\) would leave an
\(O(n)\) error and would not identify the drift. The split in (14)
is an essential part of the proof.

### Lemma 2.2: Euler correction and normalization

For a real nonprincipal character,
\[
\kappa_\chi=
-\frac{L'(1,\chi)}{L(1,\chi)}
-2\sum_{\chi(p)=-1}\frac{\log p}{p^2-1}.               \tag{15}
\]
Moreover, for the extended template t and \(N=n!/4\),
\[
T_t(n):=\sum_{p\le n}t(p)e_p\log p
=K_t n+O_{t,A}\left(\frac{n}{(\log n)^A}\right).        \tag{16}
\]

**Proof.** For real \(s>1\), the Euler logarithmic derivative is
\[
-\frac{L'(s,\chi)}{L(s,\chi)}
=\sum_{p,j\ge1}\frac{\chi(p)^j\log p}{p^{js}}.
\]
At a prime of character value \(-1\), replacing \(\chi(p)^j\)
by \(\chi(p)\) subtracts
\(2\log p/(p^{2s}-1)\); at all other primes it changes nothing.
The correction converges absolutely down to \(s=1\). Equation (12)
justifies taking the Abel limit of the remaining convergent series.
The classical nonvanishing \(L(1,\chi)\ne0\) then gives (15).
For the characters used below positivity is also shown directly.

The exact normalization identity is
\[
T_t(n)=S_\chi(n)+
 \sum_{p\mid q}\tau_pv_p(n!)\log p-2t(2)\log2.          \tag{17}
\]
For each fixed prime p, Legendre's digit formula gives
\(v_p(n!)=n/(p-1)+O_p(\log n)\).
Insert (10) into (17). The finitely many digit errors and the constant
dyadic subtraction are absorbed by the error in (16). \(\square\)

## 3. The transfer from a drift to both neighbors

Here is a general capacity statement used twice.

### Lemma 3.1: a prime class heavier than half the factorial

Let \(\mathcal P\) be a fixed set of primes and define its component
\[
P(n)=\prod_{\substack{p\le n\\p\in\mathcal P}}p^{e_p},
\qquad Q(n)=N/P(n).
\]
Suppose
\[
\log(P(n)/Q(n))=\Delta n+
 O_A\left(\frac{n}{(\log n)^A}\right),\qquad\Delta>0.   \tag{18}
\]
For Brown neighbors \(ab=N\), write \(P(d)\) and \(Q(d)\) for the
corresponding components of a divisor d. For either ordered choice
\((u,v)=(a,b)\) or \((b,a)\),
\[
\boxed{
\log P(u)=\log Q(v)+\frac{\Delta}{2}n
+O_A\left(\frac{n}{(\log n)^A}\right)
+\frac12\log(u/v).
}                                                       \tag{19}
\]
In particular, for every fixed \(c<\Delta/2\), both \(P(a),P(b)>e^{cn}\)
at all sufficiently large Brown indices.

**Proof.** The exact identities \(P(a)P(b)=P(n)\) and
\(Q(a)Q(b)=Q(n)\) imply
\[
\log P(u)-\log Q(v)
=\log P(n)-\log v
=\frac12\log(P(n)/Q(n))+\frac12\log(u/v).
\]
Apply (18), use \(\log Q(v)\ge0\), and note
\[
|\log(u/v)|=\log(1+1/a)\le1/a.
\]
This proves the assertion. \(\square\)

The argument works more generally whenever \(|\log(u/v)|=o(n)\).
Consequently its conclusion uses much less than adjacency. This is a
limitation, not an extra exclusion theorem.

## 4. Modulo three: a strictly positive drift with no numerical evaluation

Let \(\chi=\chi_{-3}\), with values \(+1,-1,0\) in the classes
\(1,2,0\bmod3\), and define
\[
S_3=\sum_{p\equiv2\pmod3}\frac{\log p}{p^2-1},\qquad
\Delta_3=\frac{L'(1,\chi)}{L(1,\chi)}+2S_3-\frac{\log3}{2}.
                                                               \tag{20}
\]
We will prove
\[
\boxed{
\Delta_3>
c_*:=\frac{\log5}{5}+\frac1{12}\log\frac{1280}{729}
>\frac13.
}                                                               \tag{21}
\]

### Lemma 4.1: an elementary logarithmic-derivative bound

\[
0<L(1,\chi)<\frac23,\qquad
\frac{L'(1,\chi)}{L(1,\chi)}>\frac{\log5}{5}.             \tag{22}
\]

**Proof.** The paired series
\[
L(s,\chi)=\sum_{k\ge0}
 \bigl((3k+1)^{-s}-(3k+2)^{-s}\bigr)
\]
and its derivative converge locally uniformly on real \(s>0\):
on a compact interval with \(s\ge\alpha>0\), paired terms and their
derivatives are respectively
\(O(k^{-1-\alpha})\) and
\(O((1+\log k)k^{-1-\alpha})\), by the mean value theorem.
Termwise differentiation at one is valid.

Put \(f(x)=\log x/x\) and \(g(x)=(\log x-1)/x^2=-f'(x)\).
The function g is positive and strictly decreasing for \(x\ge5\).
Indeed \(g'(x)=(3-2\log x)/x^3\), and
\[
\log5=2\sum_{j\ge0}\frac{(2/3)^{2j+1}}{2j+1}
>\frac43+\frac{16}{81}=\frac{124}{81}>\frac32.
\]
Regrouping consecutive derivative terms, with a vanishing endpoint
term, gives
\[
L'(1,\chi)
=f(2)-f(4)+\sum_{k\ge0}(f(5+3k)-f(7+3k))
=\sum_{k\ge0}\int_{5+3k}^{7+3k}g(x)\,dx.
\]
The first two units of a length-three interval contain more than
two thirds of the integral of a positive strictly decreasing function.
Thus
\[
L'(1,\chi)>\frac23\int_5^\infty g(x)\,dx
=\frac{2\log5}{15}.                                   \tag{23}
\]
For the denominator,
\[
L(1,\chi)=\frac12+
 \sum_{k\ge1}\int_{3k+1}^{3k+2}\frac{dx}{x^2}.
\]
Each selected interval is the last third of
\([3k-1,3k+2]\); these larger intervals partition \([2,\infty)\).
Since \(x^{-2}\) strictly decreases,
\[
0<L(1,\chi)<\frac12+\frac13\int_2^\infty x^{-2}\,dx
=\frac23.
\]
Combine this with (23). \(\square\)

Keep only the positive Euler terms at the primes two and five:
\[
2S_3\ge\frac{2\log2}{3}+\frac{\log5}{12}.
\]
Together with (22), this proves the first inequality in (21).
For the second, use
\[
\frac{1280}{729}>\frac32,\qquad
\log\frac32=2\sum_{j\ge0}\frac{(1/5)^{2j+1}}{2j+1}>\frac25.
\]
Then \(c_*>3/10+1/30=1/3\).
These are exact analytic inequalities, not evaluations of an infinite
prime sum.

### The factorial bias and Theorem A modulo three

Take \(\mathcal P_3=\{p:p\equiv2\bmod3\}\). The sign which is negative
on \(\mathcal P_3\) and positive elsewhere is \(\chi_{-3}\) extended
positively at three. Equations (15)--(17) give
\[
\log\frac{I_3(N)}{N/I_3(N)}
=\Delta_3 n+
O_A\left(\frac{n}{(\log n)^A}\right).                  \tag{24}
\]
The constant normalization at two is already included in (17).
Apply Lemma 3.1 and the strict inequality \(\Delta_3/2>1/6\).
This proves the first assertion of (2).

If \(3\nmid u\), all of the three-power block is in its opposite
neighbor v, and that block is in \(Q(v)\) in (19). Therefore
\[
\log I_3(u)\ge
 \left(\frac{\Delta_3}{2}+\frac{\log3}{2}\right)n
 +O_A\left(\frac{n}{(\log n)^A}\right).                \tag{25}
\]
Removing a possible dyadic block subtracts at most \(n\log2\).
Thus
\[
\log J_3(u)\ge
 \left(\frac{\Delta_3}{2}-\frac12\log\frac43\right)n
 +O_A\left(\frac{n}{(\log n)^A}\right).
\]
Since \(\log(4/3)<1/3\), (3) follows with the stated positive \(c_0\).
For the odd neighbor no dyadic subtraction is required. Equations
(2) and (25) then give (4) and the assertion preceding (3).

A compact placement summary, where E and O are the even and odd
neighbors, is:

| Placement | Forced odd \(5\bmod6\) contribution, eventually |
| --- | --- |
| \(3\mid E\) | \(J_3(O)>\exp((1/6+(\log3)/2)n)\) |
| \(3\mid O\) | \(J_3(O)>e^{n/6}\) and \(J_3(E)>e^{c_0n}\) |

### Corollary 4.2: a restricted count of prime divisors

If \(3\nmid O\), then O has at least three distinct prime divisors
congruent to five modulo six, eventually.

**Proof.** If it had at most two, monotonicity of
\(\log x/(x-1)\) and Legendre's bound give
\[
\log J_3(O)\le n\left(\frac{\log5}{4}
                         +\frac{\log11}{10}\right)<\frac{2n}{3}.
\]
On the other hand (4) exceeds \(2n/3\), because \(\log3>1\).
For exact elementary bounds, \(8/3<e<3\), and
\((8/3)^5>125>121\), imply
\(\log5<5/3\), \(\log11<5/2\), and \(\log3>1\).
The bounds for e follow from its positive series, with a geometric
upper bound on its tail. \(\square\)

## 5. Modulo eight: odd-prime mass on both sides

Let \(\chi=\chi_8\) take values \(+1\) at \(1,7\bmod8\),
\(-1\) at \(3,5\bmod8\), and zero on even integers. Put
\[
S_8=\sum_{p\equiv3,5\pmod8}\frac{\log p}{p^2-1},\qquad
\Delta_8=\frac{L'(1,\chi)}{L(1,\chi)}+2S_8-\log2.
                                                               \tag{26}
\]
We prove the exact lower bound
\[
\boxed{\Delta_8>\frac{121}{25200}.}                    \tag{27}
\]

The generating function of the periodic character gives
\[
L(1,\chi)=\int_0^1\frac{1-x^2-x^4+x^6}{1-x^8}\,dx
=\int_0^1\frac{1-x^2}{1+x^4}\,dx.
\]
Integration first up to a radius less than one and Abel convergence
justify the identity. Since \(0<(1-x^2)/(1+x^4)<1-x^2\)
for \(0<x<1\),
\[
0<L(1,\chi)<\frac23.                                  \tag{28}
\]

Again write \(f(x)=\log x/x\). It strictly decreases for \(x\ge3\).
The derivative series grouped in consecutive pairs is
\[
L'(1,\chi)=b_0-b_1+b_2-b_3+\cdots,\qquad
b_k=f(4k+3)+f(4k+5).
\]
The \(b_k\) strictly decrease to zero. Termwise differentiation is
justified by grouping full periods, as in Lemma 4.1. Thus
\[
L'(1,\chi)>b_0-b_1
=\frac{\log3}{9}+\frac{\log5}{5}-\frac{\log7}{7}
=:B>0.
\]
Using (28),
\[
\frac{L'(1,\chi)}{L(1,\chi)}
>\frac{\log3}{6}+\frac{3\log5}{10}-\frac{3\log7}{14}.
\]
The four inert primes \(3,5,11,13\) contribute
\[
2S_8\ge\frac{\log3}{4}+\frac{\log5}{12}
              +\frac{\log11}{60}+\frac{\log13}{84}.
\]
Consequently
\[
\Delta_8>
\frac5{12}\log3+\frac{23}{60}\log5-\frac3{14}\log7
+\frac1{60}\log11+\frac1{84}\log13-\log2.               \tag{29}
\]

For completeness, a rational certificate for the sign of (29) follows.
It uses only finite exact inequalities:
\[
\log3>\frac{13}{12},\quad \log5>\frac85,\quad
\log7<2,\quad\log11>\frac73,\quad\log13>\frac52,\quad
\log2<\frac7{10}.                                      \tag{30}
\]
First, the exponential series gives
\[
e<1+1+\frac12+\frac16+\frac1{24}\sum_{j\ge0}5^{-j}
=\frac{87}{32}<\frac{11}{4}.
\]
For \(0<x<1\), \(e^x<1/(1-x)\). Hence
\(e^{13/12}<(11/4)(12/11)=3\).
Also \(e^2<(87/32)^2<37/5\), since \(37845<37888\).
It follows that \(e^8<(37/5)^4<5^5\), since
\(37^4=1874161<1953125=5^9\). These prove the first two
lower bounds in (30). The positive series for \(e^2\) gives
\[
e^2>1+2+2+\frac43+\frac23=7.
\]
Further,
\[
e^7<(11/4)^7<11^3
 \quad(14641=11^4<16384=4^7),
\]
\[
e^5<(11/4)^5<13^2
 \quad(161051=11^5<173056=13^2\,4^5).
\]
Finally,
\(e^{7/10}>1+7/10+(7/10)^2/2+(7/10)^3/6
=12013/6000>2\).
This verifies every inequality in (30). Substitution in (29) gives
\[
\Delta_8>
\frac{65}{144}+\frac{46}{75}-\frac37
 +\frac7{180}+\frac5{168}-\frac7{10}
=\frac{121}{25200}.
\]
No decimal value of an L-function or prime sum was used.

The template positive at two and equal to \(\chi_8\) at odd primes
has drift \(-\Delta_8\). Consequently
\[
\log\frac{I_8(N)}{N/I_8(N)}
=\Delta_8n+O_A\left(\frac{n}{(\log n)^A}\right).
\]
Apply Lemma 3.1 and
\[
\frac{\Delta_8}{2}>\frac{121}{50400}>\frac1{500}.
\]
This proves the second assertion in (2).

## 6. Why the Euler constants appear

The two reduced residue classes modulo three each have relative density
one half among primes. That leading fact does not decide the balance of the factorial
components. A small prime contributes about
\(n\log p/(p-1)\) to the logarithm of its factorial block, so the
second term has size n and can have a persistent sign.

For coprime c,q, let
\[
Z_{q,c}(s)=\prod_{p\equiv c\pmod q}(1-p^{-s})^{-1},
\qquad
\gamma(q,c)=\lim_{s\downarrow1}
 \left(\frac{Z'_{q,c}(s)}{Z_{q,c}(s)}
                         +\frac{1}{\varphi(q)(s-1)}\right).
\]
These Euler constants are studied in [LM], including the formulas for
modulus three in Section 4.3. Euler-factor comparison gives
\[
\kappa_{\chi_{-3}}=\gamma(3,2)-\gamma(3,1),\qquad
\gamma(3,1)+\gamma(3,2)=\gamma+\frac{\log3}{2}.
\]
Thus
\[
\boxed{\Delta_3=\gamma-2\gamma(3,2).}                  \tag{31}
\]
Here \(\gamma\) is Euler's constant. This is an exact identification;
none of the numerical tables in [LM] is needed.

The relevant prime classes also have a quadratic-field interpretation:
\(2\bmod3\) primes are inert in \(\mathbb Q(\sqrt{-3})\);
\(3,5\bmod8\) primes are inert in \(\mathbb Q(\sqrt2)\).
The present restriction is on their **total factorial prime-power mass**.
It does not assert that a neighbor fails to be a norm: the parity of
individual inert valuations is a separate condition.

The Euler-product corrections in (15) are closely related to those
used for norm-representation generating functions; compare [MT, Section 5]
and [BM, Section 4.2]. The factorial application here follows from the
mean theorem and exact factor balance. No novelty claim is made for the
underlying Euler-product identities.

## 7. General template distance and prime counts

Let \(\varepsilon(p)=+1\) on the complete blocks of u and \(-1\) on
those of v. The exact identity is
\[
\log(u/v)
=T_t(n)-2\sum_{\varepsilon(p)\ne t(p)}t(p)e_p\log p.
\]
By the triangle inequality,
\[
2W_t(u,v;n)\ge|T_t(n)-\log(u/v)|.
\]
Use (16) and the Brown estimate
\(|\log(u/v)|\le1/a\). This proves Theorem B.

More generally, suppose a required prime-block product has logarithm
at least \(dn-o(n)\), where d is positive, and every prime in the
product exceeds a real \(Y\ge2\). The function
\(\lambda(x)=\log x/(x-1)\) strictly decreases for \(x>1\), since
\(\log x>1-1/x\). Legendre's inequality gives
\[
e_p\log p\le\frac{n\log p}{p-1}
\le\frac{n\log Y}{Y-1}.
\]
Hence its number of distinct prime divisors is at least
\[
\boxed{(d-o(1))\,\frac{Y-1}{\log Y}.}                 \tag{32}
\]
The inequality is valid for a moving \(Y=Y(n)\), provided the stated
roughness premise holds. Applied to (6), take \(d=|K_t|/2\).
Applied to Theorem A, use any strictly smaller constant than the
proved drift half. Without roughness, a fixed small prime can supply
linear logarithmic mass; no growing support follows automatically.

If a fixed finite set F of prime signs is flipped in t, the new drift is
\[
K_{t,F}=K_t-2\sum_{p\in F}t(p)\frac{\log p}{p-1}.        \tag{33}
\]
An eventual exclusion of that modified template requires nonvanishing
of this new constant. It is not licensed by nonvanishing of \(K_t\).

## 8. Sharpness under relaxed balance: proof of Theorem C

Fix t with \(K_t\ne0\), and choose a fixed integer \(r\ge2\) such that
\[
H_r-1>|K_t|,\qquad H_r=\sum_{j=1}^r\frac1j.
\]
This is possible because the harmonic sums diverge.

For large n, primes in \((n/r,n]\) avoid the fixed modulus primes
and satisfy \(p^2>n\), so
\(e_p=\lfloor n/p\rfloor\le r-1\).
The two signs of a nonprincipal real character occupy equal numbers
of reduced residue classes. Thus fixed-modulus PNT gives
\[
\begin{aligned}
\sum_{\substack{n/r<p\le n\\
       t(p)=\operatorname{sgn}(K_t)}} e_p\log p
&=\frac n2\sum_{j=1}^{r-1}
 j\left(\frac1j-\frac1{j+1}\right)+o(n)\\
&=\frac n2(H_r-1)+o(n)>\frac{|T_t(n)|}{2}.             \tag{34}
\end{aligned}
\]
There are only finitely many bands, since r is fixed.

Start with the unitary split prescribed by t. Flip blocks of the sign
\(\operatorname{sgn}(K_t)\) from the band in (34), until their cumulative
logarithmic weight first reaches \(|T_t(n)|/2\).
The sign of \(T_t(n)\) equals that of \(K_t\) eventually.
Every flipped block has weight at most \((r-1)\log n\), so the overshoot
is at most that amount. The resulting split satisfies
\[
|\log(u/v)|\le2(r-1)\log n,\qquad
W_t=\frac{|T_t(n)|}{2}+O_r(\log n).
\]
Together with (16), this is (7). The construction flips only primes
above \(n/r\), so it also uses only \(O_r(n/\log n)\) changed primes.

This construction respects the full factorial exponents and unitarity.
It preserves the constant in (6) sharply under the relaxed balance
condition. The factors have ratio at most \(n^{2(r-1)}\); they are
not claimed to be adjacent. Actual Brown neighbors require
\(|\log(u/v)|\) of order \(N^{-1/2}\), which is much smaller than
the allowed logarithmic error here.

For clarity, the obstruction also applies to a proposed uniform upper-distance
lemma using any **fixed finite family** of templates. The general triangle
inequality in Section 7 applies to the relaxed splits just constructed.
Since their logarithmic imbalance is \(O(\log n)=o(n)\), it gives
\[
W_t(u,v;n)\ge |K_t|n/2-o(n)
\]
simultaneously for every t in that family and for both orientations; take
the maximum of the finitely many error constants. Thus none of those
splits satisfies an upper threshold \((|K_t|/2-\eta)n\) with a fixed
positive \(\eta\). This asserts simultaneous lower bounds, not simultaneous
sharpness for every template.

## 9. First gap, next lemma, and scope of the narrowing

The proved results constrain **what a further solution would have to
look like**. They do not show that these simultaneous residue-class
requirements are incompatible. The same prime, for example a prime
congruent to five modulo twenty-four, may contribute to both products
in (2); their support counts must not be added as if disjoint.

The first unresolved gap is the absence of a reason that a Brown
assignment must be sufficiently close to one of finitely many fixed
character templates. Equation (6) gives a necessary lower distance.
It supplies no matching upper distance. Theorem C together with the final paragraph of Section 8 proves that
unitarity, exact factorial blocks and the specified relaxed logarithmic
balance alone do not provide the missing improvement.

A precise **sufficient next lemma**, currently open, is:

> There exist a finite family \(\mathcal T\) of fixed nonzero-drift
> character templates, a real \(\eta>0\), and an integer \(n_1\), such
> that for every Brown index \(n\ge n_1\), one orientation of its
> normalized neighbors satisfies
> \[
> W_t(u,v;n)\le\left(\frac{|K_t|}{2}-\eta\right)n
> \]
> for some \(t\in\mathcal T\).

Theorem B would contradict this lemma and prove eventual nonexistence.
No derivation of the lemma is supplied; it would have to use additional
arithmetic, such as the exact gap one, beyond the relaxed hypotheses
of Theorem C. To finish by combining this asymptotic argument with finite verification,
an explicit onset and coverage of the remaining finite interval would
still be needed to classify the solutions as exactly \(4,5,7\).

A separate next task is to make the threshold in Theorem A explicit
from suitable fixed-modulus prime-counting error constants. This would
make the structural implication effective; it would still not exclude
all indices beyond that threshold.

### Audit checklist for the written argument

- The mean proof retains the floor error and justifies the conditionally
  convergent prime sum; pointwise Legendre asymptotics alone do not suffice.
- The Euler correction uses \(\chi(p)\) on every factorial layer, whereas
  the L-function uses \(\chi(p)^j\). Omitting the correction changes the result.
- Equation (17) includes the factor four exactly before asymptotic absorption.
- The signs at ramified primes are explicit; no prime dividing the modulus
  is assigned an undefined character sign.
- The derivatives at one are justified by convergent grouped series.
- Every sign certificate is an exact inequality. No numerical L-value or
  finite Brocard census supports the proof.
- Every eventual conclusion has an existential threshold; no coverage from
  the repository's finite verification endpoint is inferred.
- Prime-power mass is not a radical, a count, or a valuation-parity statement.
- The sharpness construction concerns relaxed splits whose adjacency is not
  controlled. It neither asserts nor rules out adjacency and supplies no
  counterexample to Brocard.

**Evidence status:** all new statements in this manuscript remain AI
mathematical deductions pending review. Separate AI agents developed and
cross-checked the analytic mean, the modulo-three bounds and the
modulo-eight certificate. This is not human review, formal verification,
or a promotion to a registry status.

Three cross-audits read the full draft at
[705b9bed14f08932740ea43dc59042e2411a062d](https://github.com/glorpware/brocard-problem/commit/705b9bed14f08932740ea43dc59042e2411a062d).
They independently checked the floor decomposition, Abel limit, normalization,
both constant certificates, both-neighbor transfer, placement refinements,
rough-support bound and harmonic-band construction. No defect was found in
those proofs. One scope correction was required: the sharpness construction
does not prove its factors nonadjacent. The principal statement and checklist
now state that adjacency is not controlled. The finite-family obstruction is
also made explicit using the general distance inequality. These AI audits
do not establish human acceptance or literature priority.

## 10. Verified sources and precise use

**[LR]** Steve Lester and Zeev Rudnick, course *Sieve Theory and its
applications*, Tel Aviv University, Spring 2015. Lecture note
[*Primes in arithmetic progressions: fixed modulus*](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf),
dated 26 May 2015, Section 2, p. 2.
The [course page](https://www.math.tau.ac.il/~rudnick/courses/sieves2015.html)
identifies the instructors; the note itself is unsigned. Used only for
the established fixed-modulus PNT statement (8). Its statement was read.

**[LM]** Alessandro Languasco and Pieter Moree,
*Euler constants from primes in arithmetic progression*,
Mathematics of Computation **95** (2026), 363--387,
[DOI 10.1090/mcom/4057](https://doi.org/10.1090/mcom/4057).
Read version: [arXiv:2406.16547v2](https://arxiv.org/pdf/2406.16547v2),
12 July 2024, definition preceding equation (4), equations (14) and (17),
and Section 4.3. Used to identify the established Euler-constant framework
and the modulus-three formulas, not to import a numerical value.

**[MT]** Pieter Moree and Herman J. J. te Riele,
*The hexagonal versus the square lattice*,
Mathematics of Computation **73** (2004), 451--473,
[arXiv:math/0204332](https://arxiv.org/pdf/math/0204332).
Section 5 was inspected for the logarithmic-derivative corrections of
quadratic norm-representation generating functions. Context only;
none of its computational inequalities is used.

**[BM]** Bruce C. Berndt and Pieter Moree,
*Sums of two squares and the tau-function: Ramanujan's trail*,
[arXiv:2409.03428v3](https://arxiv.org/pdf/2409.03428v3),
5 September 2025; [DOI 10.1016/j.exmath.2025.125721](https://doi.org/10.1016/j.exmath.2025.125721).
Sections 4.1--4.2, especially equations (4.10)--(4.12), were inspected
for the relation between Euler constants and the quadratic Euler products.
Context only. All Brocard consequences above are proved in this note.

The source formulas and background are classical or published.
No claim is made that these sources proved the Brocard restrictions
stated here, or that this manuscript establishes literature priority.


## 11. Continuation: finite-correction rigidity, explicit one-flip exclusion,
## exact congruences and restricted counts

13 December 2026. Continuation from
[2b3b029f22fd4ed48cb5f91e7e12f2621bf8d4a3](https://github.com/glorpware/brocard-problem/commit/2b3b029f22fd4ed48cb5f91e7e12f2621bf8d4a3).
**All results in Sections 11--16 are AI written deductions pending review.**
The current continuation has a same-author proof audit only; the independent
audits recorded above were for the previous draft, not these new sections.
No Lean, research code, experiments or counterexample searches. No abc,
GRH or announced conjectural hypothesis. The only external analytic input
is the same fixed-modulus PNT (8), already sourced in Section 10; all new
arithmetic and counting arguments are supplied here.

Reservation recheck: live main remained 5cd33a380926705e083a3addbebe7515b05ac389;
the other research heads were unchanged since the previous final check except
web-A6.109, whose continuation at a31dceefe3d1c5fc3bea7d8d1cae3db2dbab146e
still concerns continued-fraction cycle heights. No open PR was present.
The work here remains on the existing character-template branch. It is
distinct from the valuation-band and moving-label restrictions C10.8--9,
C10.34--36. Section 15 explicitly uses the established C8.1/C8.2 packing
mechanism; its application to fixed prime-class biases is the contribution,
not a new general packing principle.

### Lemma 11.1: an exponential-logarithmic error

For a fixed template t of Section 1 there exists c_t>0 such that, writing
L=log n,
\[
T_t(n)=K_t n+O_t(n\exp(-c_t\sqrt L)).
\tag{35}
\]
The same conclusion holds after any fixed finite modification of t,
with the drift changed by (33).

Proof. In Lemma 2.1 the PNT error (8), together with the proper-prime-power
error, gives G(x)=O(x exp(-c sqrt(log x))) for some c>0. Partial summation
bounds the tail in (12) by O((1+sqrt(log y))exp(-c sqrt(log y)));
indeed substitute v=sqrt(log x) into the tail integral. Take
y=n exp(-d sqrt(L)), with a fixed 0<d<c. For large n,
sqrt(log y)>=sqrt(L)-d, and log(k_0)=O(sqrt L).
The short part in (14) has errors O(y) and n times the above tail.
The long part costs O(n(1+log k_0)exp(-c sqrt(log y))).
Decrease the exponential constant to absorb polynomial factors in sqrt L.
The finitely many ramified-prime weights and the normalization in (17)
have errors O(log n), as do fixed finite flips. These prove (35). No
uniformity in a varying modulus or varying set of fixed flips is asserted.

For later use, Legendre's digit formula also gives uniformly for p<=n
\[
0\le\lambda_p-\frac{v_p(N_n)\log p}{n}
\le\frac{\log n+\log p+2\log2}{n},
\qquad
\lambda_p=\frac{\log p}{p-1}.
\tag{36}
\]
Indeed the base-p digit sum is at most (p-1)(1+log n/log p), and
normalizing by four subtracts two powers at p=2. All lambda_p are positive,
decrease with p and tend to zero.

### Theorem 11.2: a unique possible finite correction

For an orientation of a Brown split let F_n be the set of mismatched
prime signs relative to t. For every fixed integer k>=0, at most one
finite set F with |F|<=k satisfies
\[
\sum_{p\in F}t(p)\lambda_p=K_t/2. \tag{37}
\]
If none exists, all sufficiently large Brown indices, in both orientations,
have more than k mismatches. If F exists, for every fixed Y containing
F, all sufficiently large Brown splits with <=k mismatches satisfy
\[
F_n\cap[2,Y]=F.
\tag{38}
\]
Here [2,Y] in a prime-set identity means the primes in that interval.
If |F|=k this forces F_n=F. The threshold can depend on k,t,Y.

Proof. Distinct finite sets with the same sum would give a nontrivial
rational linear relation among logarithms of distinct primes: clear
the positive denominators p-1 and exponentiate. Unique factorization
prohibits this. For compactness, take any sequence of sets of size
<=k, pass to a subsequence of constant cardinality, order their elements,
and successively extract subsequences so that every coordinate is
constant or tends to infinity. The finite limits are distinct. The
sum of signed lambda weights converges to the sum over those limits.
Thus the possible finite sums of at most k terms form a compact subset
of R, including the empty sum. The same argument applies if the sets
are restricted by membership of any specified finite list of primes.

The exact log-ratio identity in Section 7 and (35)--(36) give at any
Brown split with |F_n|<=k
\[
\sum_{p\in F_n}t(p)\lambda_p
=K_t/2+O_{t,k}(\exp(-c_t'\sqrt{\log n})),
\tag{39}
\]
for some c_t'>0. We used the bounded number of Legendre errors and
the fact that |log(u/v)|<=1/a. In any unbounded sequence of such
splits, the compactness argument makes the limiting finite set satisfy
(37). If none exists this is impossible. If F exists but (38) fails
infinitely often, choose a prime of the fixed range at which membership
fails on a subsequence; the limiting set then differs from F, contrary
to uniqueness. This proves all assertions.

In particular, if no finite set at all solves (37), the minimum
Hamming distance (minimum number of flipped prime signs over the
two orientations) tends to infinity along any unbounded sequence
of Brown indices. This is an implication, not a proof of the required
nonvanishing for every finite sum. The signed lambda weights are
rationally independent, but K_t is an Euler-product constant and
its independence from their rational span has not been established.

### Corollary 11.3: quantitative escape in the exceptional case

Assume (37) holds for F, |F|<=k. Put s=k-|F|. By (38), for all large
qualifying n, F is contained in F_n, and the residual set H_n=F_n\F
has size <=s. If s>=1 and H_n is nonempty, there is a constant C>0
depending only on t,F,k such that
\[
\max H_n>C(\log n)^{1/(2s)}. \tag{40}
\]
If all residual signs t(p), p in H_n, are equal, then for some c'>0
\[
\min H_n>\exp(c'\sqrt{\log n}). \tag{41}
\]

Proof. Subtract (37) from (39). The nonzero residual sum has absolute
value <=O(exp(-c_t' sqrt(L))). If all its primes are <=Y, let
D=product_{p in H_n}(p-1)<=Y^s. Multiplying the sum by D gives log(U/V)
for distinct positive integers U,V, by unique factorization. Both
are <=exp(D s log2) because each lambda_p<=log2. By integration of 1/x,
|log(U/V)|>=1/max(U,V). Thus the residual sum is at least
\[
Y^{-s}\exp(-s\log2\,Y^s)
\]
in absolute value. Taking Y=C L^{1/(2s)}, with C sufficiently small
that s log2 C^s<c_t'/2, contradicts (39) eventually. For equal signs
each summand is bounded by the absolute residual sum. If a prime is
<=exp(c_t' sqrt(L)/2), monotonicity of lambda and this upper limit
give a weight larger than O(exp(-c_t' sqrt(L))) eventually.
This proves (41) with c'=c_t'/2. The mixed-sign conclusion is about
the largest prime only, and does not assert (41) without its sign
hypothesis. An empty residual set needs no escape bound.

## 12. The modulo-three drift avoids every single prime weight

### Theorem 12.1

For the precise modulo-three template of Section 4 (positive at three)
one has
\[
\boxed{\quad \frac{\log11}{10}<\frac{\Delta_3}{2}
                    <\frac{\log5}{4}.\quad} \tag{42}
\]
Thus at sufficiently large Brown indices neither orientation can
differ from that template at at most one prime.

We give an exact analytic certificate, using no numerical value of
an L-function, no prime search and no Brown computation.

For the paired series in Lemma 4.1, retain the first three terms and
bound the remaining integrals by one third of the integral on
[8,infinity). This gives
\[
\frac{11}{20}<L(1,\chi_{-3})<
\frac12+\frac1{20}+\frac1{56}+\frac1{24}
=\frac{64}{105}.
\]
The lower bound keeps the first two positive terms. Write f(x)=log x/x
and g(x)=(log x-1)/x^2, as before. In the derivative formula, retain
the first integral over [5,7] exactly and view every subsequent
selected interval [8+3j,10+3j] as the last two thirds of
[7+3j,10+3j]. The decreasing g gives
\[
\frac{2\log5}{15}<L'(1,\chi_{-3})
<f(5)-f(7)+\frac23 f(7)=f(5)-f(7)/3.
\]
Consequently the logarithmic derivative exceeds (7/32) log5.

The following rational bounds suffice for the lower comparison:
\[
\log2>69/100,\quad \log5>8/5,\quad
\log3<11/10,\quad\log11<12/5,\quad
\log17>14/5,
\]
\[
\log23,\log29>3,\quad
\log41,\log47,\log53>7/2,\quad\log59>4.
\]
For explicit checks: log2>56/81 by its positive atanh series;
log5>8/5 was proved in (30). The first six terms (orders 0--5)
of exp(11/10) sum to 36015101/12000000>3.
Also e>163/60 from orders 0--5 of its series, and
exp(2/5)>559/375 from orders 0--3. Thus
exp(12/5)>(163/60)^2(559/375)>11, the numerator being
14852071>14850000 on denominator 1350000.
Using log(1+x)>2x/(2+x) for x>0 (the first atanh term),
log17>4(69/100)+2/33>14/5 and
log41>5(69/100)+18/73>7/2.
Finally e<11/4 gives e^3<23 and e^4<59. These verify all
the displayed bounds; the inequalities also apply to the indicated
larger integers by monotonicity.

In the positive Euler sum 2 S_3 keep the explicit prime terms
2,5,11,17,23,29,41,47,53,59. They are all 2 mod 3 and prime
(by trial divisibility by 2,3,5,7 as needed). This is just a finite
analytic lower certificate for a convergent positive series.
From (20),
\[
\Delta_3-\frac{\log11}{5}>
\frac{29}{96}\log5+\frac23\log2-\frac12\log3
-\frac{11}{60}\log11
+\sum_{p=17,23,29,41,47,53,59}\frac{2\log p}{p^2-1}.
\]
The first four terms together exceed
29/60+23/50-11/20-11/25=-7/150.
The seven last terms respectively exceed
19/1000, 11/1000, 7/1000, 4/1000, 3/1000, 2/1000, 2/1000,
by the preceding bounds and their exact denominators
144,264,420,840,1104,1404,1740. Their sum exceeds
48/1000=6/125>7/150. This proves the strict lower half of (42).

For the upper half, from log5<5/3 and log7>log5>3/2
the logarithmic derivative is less than
(1/3-1/14)/(11/20)=10/21.
Every prime 2 mod 3 other than 2 lies in the progression 5+6j.
The function h(x)=log x/(x^2-1) decreases for x>=5, by
differentiation. The sum over the progression from 11 onward is
bounded by (1/6) integral_5^infinity h(x) dx. Since
h(x)<=(25/24)log x/x^2 for x>=5, we obtain
\[
2S_3\le \frac{2\log2}{3}+\frac{\log5}{12}
 +\frac{25}{72}\frac{\log5+1}{5}
<\frac7{15}+\frac5{36}+\frac5{27}.
\]
Here log2<7/10 and log5<5/3 as proved earlier. Also log3>1.
Therefore
\[
\Delta_3<\frac{10}{21}+\frac7{15}+\frac5{36}+\frac5{27}
-\frac12<\frac45<\frac{\log5}{2}.
\]
For instance the four positive rational terms are less than
48/100,47/100,14/100,19/100 respectively, proving the middle
inequality. This completes (42).

The template has K_t=-Delta_3. A single flip solving (37) would
have negative template sign, so p would be 2 mod 3. For p=2,5
its weight is >=lambda_5, whereas for all others p>=11
its weight is <=lambda_11. Neither is in the strict interval
(42); the empty correction is also impossible. Theorem 11.2
with k=1 completes the claim. This proof excludes a specified
class of assignments, not an entire set of indices.

### Corollary 12.2: stronger support when five lies on the even side

Write o for the odd neighbor of a Brown solution. For all sufficiently
large such indices, the number of primes 5 mod 6 dividing o is at least:
one without further restrictions; two if 5 does not divide o; three
if 3 does not divide o; and five if neither 3 nor 5 divides o.

Proof. Equation (19) with (24) gives
log J_3(o)>=(Delta_3/2-o(1))n; when 3 does not divide o,
it gives log J_3(o)>=(Delta_3/2+(log3)/2-o(1))n.
The case 5 absent and at most one such prime would have capacity
<=n lambda_11, contradicting (42). The case 3 absent alone was
proved in Corollary 4.2. If both are absent and at most four such
primes occur, the capacity is at most
n(lambda_11+lambda_17+lambda_23+lambda_29).
Using e>8/3 gives log17<3 and log23,log29<4. Hence
\[
\lambda_{17}+\lambda_{23}+\lambda_{29}
<3/16+2/11+1/7<13/24<(\log3)/2
\]
by (30). Thus (42) and the refined lower bound contradict the
capacity. This proves the claimed five-prime restriction.

## 13. A gap-one congruence for the modulo-eight defect set

Take t(2)=+1, t(p)=chi_8(p) for odd primes, where chi_8=(2/·).
Orient the Brown split with the even neighbor on the positive
side, so the odd neighbor o is on the negative side. For n>=8,
v_2(N_n)>=3; adjacency implies o=+1 or -1 modulo 8. Both have
chi_8 value +1. Thus with F_n the mismatched primes, we have the
exact syndrome
\[
\sum_{\substack{p\in F_n\\p\equiv3,5\ (8)}}v_p(n!)
\equiv Q(n)\pmod2,\qquad
(-1)^{Q(n)}=\chi_8(U_2(n)),
\tag{43}
\]
where U_2(n)=n!/2^{v_2(n!)} is the odd factorial unit.

Indeed the odd neighbor contains precisely the negatively signed
inert prime blocks except for the inert primes in F_n; other primes
do not affect chi_8(o). Its character is one, so the parity of
the inert valuations remaining there is zero. This proves (43).
Unlike Section 3, this step uses exact adjacency (or the necessary
congruence o=+/-1 mod 8). A large mass from even-exponent flipped
blocks cannot pay for an odd value of Q(n).

### Theorem 13.1: explicit digit formula and uniform dyadic balance

Write n=sum_{j>=0} b_j 2^j with b_j in {0,1} and finitely
many nonzero bits. Then in F_2
\[
Q(n)=\sum_{j\ge2}b_j+b_0b_1+\sum_{j\ge0}b_jb_{j+2}. \tag{44}
\]
On every aligned dyadic interval of length 2^l (integer l>=1),
the difference between the counts of Q=0 and Q=1 has absolute
value at most 2^{ceil(l/2)}. In particular Q=1 has natural
density one half and the counting error through X is O(sqrt X).

Proof. Removing the even multipliers in n! gives the exact
recursion U_2(n)=U_2(floor(n/2)) product_{k<=n,k odd} k.
The product of chi_8(k) on a complete length-eight block of odd
integers is +1; on an incomplete initial block it is -1 exactly
when n mod 8 is 3 or 4. Hence Q(n) is the parity of occurrences
of 011 or 100 in the binary digit triples (b_{j+2},b_{j+1},b_j),
including leading zeros. The indicator modulo two is
(b_{j+2}+b_{j+1})(1+b_{j+1}+b_j)
=b_{j+2}+b_{j+2}b_{j+1}+b_{j+2}b_j+b_{j+1}b_j.
Summing telescopes the adjacent-pair contributions except b_0 b_1,
yielding (44).

In an aligned dyadic interval the high bits are fixed and the
lowest l bits range freely. The quadratic terms among the free
bits have edges j--j+2 and, when l>=2, the edge 0--1.
The first family gives two paths (even and odd positions) joined
at their initial vertices by 0--1, so the graph is one path on
l vertices. Fixed high bits add only linear terms and constants.
The matrix of the polar bilinear form of this quadratic
polynomial over F_2 is the path adjacency matrix. Its kernel
has dimension 0 for l even and 1 for l odd: along the path the
kernel equations force the second coordinate zero, all even
coordinates zero and all odd coordinates equal; the last equation
kills the latter when l is even. This also gives the stated rank
for l=1. Therefore its rank r is 2 floor(l/2).

For completeness let P be this quadratic polynomial and
S=sum_{x in F_2^l}(-1)^{P(x)}. Squaring and setting y=x+h,
\[
|S|^2=\sum_h\sum_x(-1)^{P(x+h)+P(x)}.
\]
The inner sum vanishes unless h is in the kernel of the polar
form, since its exponent then has a nonzero linear part in x;
otherwise its absolute value is 2^l. There are 2^{l-r} kernel
elements, so |S|<=2^{l-r/2}=2^{ceil(l/2)}.
This is exactly the difference of the two counts. Decomposing
[0,X) for integral X into aligned dyadic intervals using its
binary expansion uses at most one block of each length; the
geometric sum of errors is O(sqrt X). Real endpoints differ by
at most one. This proves the density claim.

Corollary: on a density-one-half family defined by explicit binary
digits, any Brown split in this orientation must have an odd
number of inert mismatches of odd factorial valuation. In particular
it is impossible to repair the template using only flipped inert
blocks of even valuation at those indices, regardless of how much
logarithmic mass is moved or how the other primes are assigned.
This is not a density-one-half exclusion of Brown indices themselves:
odd-valuation mismatches may satisfy (43). The statement is
self-contained and does not require the substantially stronger
repository digit-independence result A7.17. That claim would permit
additional joint restrictions with fixed odd-prime valuations,
but is not invoked in this proof.

## 14. Exact gap-one forces separation between indices near the same template

Let M_i=log(i!/4), w_p(i)=v_p(i!/4) log p. For any Brown index
i, orient its two factors arbitrarily, choose the signed root
x_i=a_i if its positive side is the lower neighbor and x_i=-b_i
otherwise. Then x_i(x_i+1)=i!/4, and all positively signed blocks
divide x_i, all negatively signed blocks divide x_i+1.
Writing m_i=sqrt(i!+1), we have x_i+1/2=+/- m_i/2.

For distinct Brown indices n<m, the product of all prime-power
blocks of n!/4 whose signs agree in the two orientations divides
the nonzero integer x_n-x_m. The complementary block product divides
the nonzero integer x_n+x_m+1. Both absolute values are <=m_m,
since m_n<m_m. In particular if W_n,W_m are the two log weights of
mismatches from the same template (at their respective factorials),
then the weight of disagreeing blocks of n!/4 is at most W_n+W_m:
each disagreement is a mismatch from the common template on at
least one index and w_p(n)<=w_p(m). We get the exact inequality
\[
\boxed{2M_n-M_m\le 2(W_n+W_m)+\log5.} \tag{45}
\]
Indeed the agreeing product has logarithm at least M_n-W_n-W_m,
and 2 log m_m=log(4 exp(M_m)+1)<=M_m+log5.
This is the exact-gap divisibility mechanism of C8.1, applied to
a fixed template. It does not require its drift or prime distribution.
Orientations need not have been chosen consistently by parity.

### Theorem 14.1: restricted logarithmic count with explicit leading bound

For a fixed template t and C>=0 let B_{t,C}(X) count Brown indices
i<=X admitting an orientation with W_i<=Ci. Then
\[
\limsup_{X\to\infty}\frac{B_{t,C}(X)}{\log X}
\le\frac1{\log2}. \tag{46}
\]
For any fixed 0<=alpha<1/4 define B_{t,alpha}^{rel}(X) by
W_i<=alpha M_i. Then
\[
\limsup_{X\to\infty}\frac{B_{t,\alpha}^{rel}(X)}{\log X}
\le\frac{1}{\log((1-\alpha)/(1/2+\alpha))}. \tag{47}
\]
Both conclusions permit any fixed finite collection of templates,
with the corresponding sum of upper bounds. In particular each
fixed bound on the number of flips satisfies (46), by
w_p(i)<=i log2.

Proof. In (45), when W_i<=Ci, any pair n<m with m/n bounded by
2-epsilon would have M_m/M_n<=2-epsilon/2 for all large n by
Stirling, uniformly on that range. But (45) forces this ratio
>=2-O_C(1/log n), a contradiction. Thus for every fixed epsilon>0
the ratio of successive qualifying indices beyond a threshold is
>=2-epsilon. Counting a geometric progression and then taking
epsilon to zero proves (46), also for a finite solution set.
For the relative version (45) yields
(1-alpha)M_n <= (1/2+alpha)M_m+(log5)/2.
As (1-alpha)/(1/2+alpha)>1, the same bounded-ratio Stirling
argument gives successive index ratios at least this constant
minus arbitrary positive epsilon. This proves (47).
The orientation for each qualifying i may be chosen once;
all pair bounds then apply to those choices.

This uses more than near balance: the large block products divide
actual differences of signed integer roots. It does not prohibit
a single isolated large Brown index. The estimate concerns
closeness to the same template; no separation across different
templates follows from (45).

## 15. Counting any macroscopic character or prime-class imbalance

This section applies the existing weighted-sign packing principle
(C8.2) to projection onto a fixed prime function, rather than just
the common dyadic coordinate or valuation-band direction.

### Theorem 15.1

Fix any function f on primes with real values in [-1,1], constants
c>0 and beta>=0. Count Brown indices i<=X where, in one (equivalently
either, after absolute values) orientation,
\[
\left|\sum_{p\le i} f(p)s_i(p)w_p(i)\right|
\ge c(\log i)^{-\beta} M_i. \tag{48}
\]
Their number is
\[
O_{c,\beta}((1+\log X)^{1+4\beta}). \tag{49}
\]
The constant is uniform in the chosen f. At beta=0 the count is
O_c(log X); for beta<1/2 it improves the general cubic logarithmic
bound on this restricted family. It is not an improvement for
the unrestricted count. A different fixed f may even be selected
for each dyadic shell, if common to all tested indices in that shell.

Proof. On a shell Y<=i<2Y set
rho=min(1,c(log(2Y))^{-beta}). If the original threshold exceeds
one the corresponding index is impossible; otherwise (48) implies
the lower bound rho M_i. Orient each qualifying row to make the
projection nonnegative. Partition the shell into consecutive
integer blocks with H=floor(rho^2 Y/32) as the maximum difference
of indices, the final block possibly shorter. There are at most
1+32/rho^2 blocks, since H+1>rho^2Y/32.

At a block with anchor N>=Y, let M=M_N and
D=H log(2Y). Then M_i-M<=D, and by Stirling, eventually
M>=Y log(2Y)/4, so D<=rho^2 M/8. Use anchor vectors
v_i=(sqrt(w_p(N))s_i(p))_{p<=N},
z=(sqrt(w_p(N))f(p))_{p<=N}. Their squared norms are M and
<=M respectively. Removing the added weight from the full
projection loses at most D, hence
\[
\langle v_i,z\rangle\ge\rho M-D\ge(7/8)\rho M.
\]
By the two divisibility bounds of Section 14, now at anchor N,
distinct rows have inner product <=D+log5. For the stated
rho, rho^2 M tends to infinity, so eventually D+log5<=rho^2M/4.
For k qualifying rows in the block, Cauchy--Schwarz gives
\[
k^2(49/64)\rho^2 M
\le\left\|\sum_i v_i\right\|^2
\le kM+k(k-1)\rho^2 M/4.
\]
If z=0 there are no such rows, and k=0 is harmless.
Otherwise this implies k<2/rho^2. The shell therefore contains
O(rho^{-4}) qualifying indices. Summing over Y=2^j up to X
gives (49). All inequalities hold for the signed representatives,
so no independent sign flip after imposing pair bounds is used.

### Corollary 15.2: fixed residue classes must balance in any abundant family

For a fixed modulus q>=2 and a reduced residue r modulo q, let
C_r(i)=sum_{p<=i,p=r mod q} w_p(i).
For each fixed epsilon>0, Brown indices for which either neighbor
contains at least (1/2+epsilon) C_r(i) of that logarithmic mass
number O_{q,epsilon}(log X) through X. The union over reduced
classes has the same order for fixed q. More generally for
epsilon=c/(log i)^beta the count is
O_{q,c,beta}((1+log X)^{1+4beta}).

Proof. Character orthogonality and Lemma 2.1 give
C_r(i)=M_i/phi(q)+O_q(i), since the finitely many prime blocks at
primes dividing q have total O_q(i). Use the indicator f of the
class in Theorem 15.1; a majority of fraction 1/2+epsilon gives
an absolute signed sum >=2epsilon C_r(i). For large i this
is >=epsilon M_i/phi(q). Apply (49) and take a finite union.
For the trivial case epsilon>1/2 the assertion is empty whenever
C_r(i)>0, which holds eventually. This is a count of exceptional
solution indices, not an assertion of equidistribution at every
individual solution or the existence of an abundant sequence.

## 16. Audit, first gaps and precise continuation target

The previous drift bound is now supplemented by three genuinely
different restrictions: sparse-correction rigidity (with an explicit
one-prime exclusion modulo three and sharper support counts),
an exact modulo-eight syndrome expressed by a binary quadratic
polynomial, and logarithmic counts for structurally biased solutions.
The first two are single-index necessary conditions with unspecified
eventual onset where indicated; the third exploits exact divisibility
between different Brown roots. None excludes a new individual n or
an entire additional finite interval.

Same-author audit:
- The finite-set uniqueness uses independence of logs of distinct
  primes over rational coefficients, not any unproved independence
  of Euler constants. Compactness allows primes to escape to infinity.
- In (39) the approximation error is uniform only because the number
  of flips is fixed. In the escape argument the logarithm has a
  nonzero rational argument different from one, and its height
  is bounded before comparison with the analytic error. Mixed
  signs cannot be treated as a sum of absolute values.
- The lower and upper certificates in (42) retain the prime three
  ramified normalization; the log11 subtraction is 2 lambda_11.
  All estimates are rational or from positive series and integrals.
  No estimate on a growing modulus is assumed.
- The digit syndrome uses n>=8 to ensure the entire power of two
  in the even normalized neighbor is divisible by eight. The free
  low-bit quadratic graph really is a path; a bound for rank alone
  would not prove the sign of the character at an individual n.
- The packing proof compares differences of signed roots, not
  of arbitrary coprime factors. Distinct indices ensure the
  differences used are nonzero even with opposite orientations.
  The shell anchor weights are bounded before Cauchy--Schwarz.
  The projection argument fixes the function within the shell.
- Neither a positive lower density of forbidden templates nor a
  logarithmic count is an all-index obstruction. No independent
  review of this continuation is recorded. The new results remain
  pending review.

First unresolved single-index gap: show that every possible
assignment, not just the template with zero or one flips, violates
the exact congruence/height constraints. For larger finite correction
sets, the arithmetic of the constants in (37) remains unresolved.
A sufficient next analytic lemma would exclude K_t/2 from the
compact set of at most k signed lambda weights for a specified
k>=2, with an analytic certificate separating it from every
candidate sum. One can use (42) to restrict the small primes in such
a certificate, but no such bound for all k is proved. For the
exceptional zero-drift case, exploit the exact gap to exclude
the escaping corrections of Corollary 11.3, not merely their
asymptotic weights.

A separate structural target is to force substantial projection
onto a controlled finite family of prime-class directions for all
Brown indices. Even if obtained, Theorem 15.1 would give restricted
logarithmic sparsity, not eventual nonexistence. To prove classification
one still needs a pointwise obstruction with an onset overlapping
the existing finite verification. We do not assume either target.

No literature priority claimed. The fixed-progression PNT and Euler
constant framework are cited in Section 10; the weighted-packing
predecessors are the repository's C8.1--2 and C10.8--9, read on main
during this continuation. All new proofs are contained in these
sections and require no new external computational inputs.
