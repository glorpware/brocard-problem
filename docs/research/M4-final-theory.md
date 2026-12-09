# M4 final round: unrestricted bases and bounded index gaps

Research notes, 9 December 2026. These are written mathematical deductions;
their status is recorded in the claims database, and sections 2 to 4 were
refereed on 2026-12-09 by a fresh Claude agent. No novelty
claim is made. All statements in this file are unconditional unless a hypothesis
is explicitly displayed; none uses abc.

Throughout,

\[
n!+p=b^i,\qquad (n+t)!+p=b^{i+d},
\tag{1}
\]

where \(n,t,p,i,d\ge1\) and \(b\ge2\) are integers. There is no restriction
on the magnitude or prime support of \(b\). Write

\[
F=n!,\quad R=(n+t)!/n!,\quad A=R-1,\quad
Q=b^i=F+p,\quad H=b^d-1.
\]

The earlier exact reduction gives

\[
FA=QH,\qquad \gcd(Q,H)=1,\qquad Q>F,\qquad 0<H<A.
\tag{2}
\]

## 1. A rejected strengthening of the support argument

M4.3 says that **some** base prime divides \(R-1\). It does not say that
every base prime does. Similarly M4.4 supplies some base prime exceeding
\(t\), not a lower bound on every base prime.

The existing solution \((n,t,p,b,i,d)=(5,3,81,201,1,1)\) is a counterexample
to both proposed strengthenings: \(3\mid b\) and \(3=t\), whereas
\(R-1=335=5\cdot67\) is not divisible by 3. Thus neither
\(\operatorname{rad}(b)\mid R-1\) nor coprimality of the entire
\(t\)-smooth part of \(n!\) with \(b\) may be assumed.

The results below instead use the exact factorial valuations and the first
exponent \(i\).

## 2. Exponent and valuation obstructions

### Exponent barrier

From \(H<A\) we have \(b^d<R\), while \(b^i>F\). Consequently

\[
\frac{i}{d}>\frac{\log F}{\log R},\qquad
i>\frac{n\log n-n+1}{t\log(n+t)}.
\tag{3}
\]

The second assertion uses \(d\ge1\),
\(\log(n!)\ge n\log n-n+1\), and
\(R\le(n+t)^t\). These inequalities apply also when the first lower bound
is zero.

There is an integer version useful for finite computations. If \(d\ge i\),
then \(H=b^d-1\ge b^i-1\ge F\), so

\[
F<A.
\tag{4}
\]

In particular (4) is necessary when \(i=1\). More generally, if an integer
\(k\ge1\) satisfies \(R^k\le F\), then (3), or direct comparison of
powers, forces \(i>k\).

### An exact prime obstruction

For a prime \(q\), put \(e=v_q(F)\). If \(q\mid b\), then
\(v_q(H)=0\), and (2) gives

\[
e+v_q(A)=i\,v_q(b).
\tag{5}
\]

If \(q\nmid b\), then

\[
v_q(H)=e+v_q(A)\ge e.
\tag{6}
\]

It follows immediately that if \(i\nmid e\), then \(q\mid AH\). A
weighted form is stronger: if \(a\ge1\), \(e\ge1\), and
\((a+1)e\le i\), then

\[
q^{ae}\mid AH^a.
\tag{7}
\]

Indeed, in the first case (5) gives
\(v_q(A)\ge i-e\ge ae\); in the second case (6) gives
\(v_q(H^a)\ge ae\). Products of (7) for distinct primes remain divisors
of \(AH^a\).

### A simple interval product

For every \(n\ge1\), every prime \(n/2<q\le n\) occurs exactly once
in \(n!\): \(q\le n<2q\le q^2\). Define

\[
L(n)=\prod_{n/2<q\le n,\ q\ \mathrm{prime}}q.
\]

If \(i\ge2\), (7) with \(a=e=1\) gives

\[
L(n)\mid AH,\qquad L(n)<A^2.
\tag{8}
\]

An exact, stronger finite filter avoids using the size of \(A\) twice:
primes in this interval which do not divide \(A\) cannot divide \(b\).
Their product therefore divides \(H\), yielding

\[
\frac{L(n)}{\gcd(L(n),A)}<A\qquad(i\ge2).
\tag{9}
\]

For \(n=1\) the product is empty and equals one, so the same necessary
condition remains valid without a small-index exception.

## 3. An effective bound for every fixed gap

Let \(\vartheta(x)=\sum_{q\le x}\log q\), with the sum over primes.
Rosser--Schoenfeld [RS, Theorem 4, (3.14), and Theorem 9, (3.32)] give

\[
\vartheta(x)>x\left(1-\frac1{2\log x}\right)
\quad(x\ge563),\qquad
\vartheta(x)<1.01624x\quad(x>0).
\tag{10}
\]

Therefore, for \(n\ge563\),

\[
\begin{aligned}
\log L(n)
&=\vartheta(n)-\vartheta(n/2)\\
&>n\left(0.49188-\frac1{2\log n}\right)
>\frac25n.
\end{aligned}
\tag{11}
\]

For the last inequality, \(\log n>6\) suffices:
\(0.49188-1/12>2/5\).

**Effective necessary condition.** Every solution of (1) with \(n\ge563\)
satisfies

\[
\boxed{\ n<5t\log(n+t).\ }
\tag{12}
\]

If \(i\ge2\), combine (8) and (11) with
\(\log A<\log R\le t\log(n+t)\). If \(i=1\), (4) gives \(F<A\).
For \(n\ge563\), \(\log F\ge n\log n-n+1>n/5\), which proves
(12) in this case too.

This gives an entirely explicit finite search domain for a prescribed largest
gap \(T\ge1\). Let

\[
k=\lfloor\log_2(10T)\rfloor+1,\qquad
N(T)=\max\{563,10Tk\}.
\tag{13}
\]

Then every solution with \(1\le t\le T\) has

\[
\boxed{\ n<N(T).\ }
\tag{14}
\]

**Proof.** Put \(N_0=10Tk\). We have \(10T<2^k\) and \(k\ge4\),
so

\[
\log(N_0+T)<k\log2+\log(k+1/10)<2k=N_0/(5T).
\]

The last strict inequality follows from \(\log2<1\) and
\(\log(k+1/10)<k\). The function
\(x/(5T)-\log(x+T)\) is strictly increasing for \(x>4T\), and
\(N_0>4T\). Thus every \(n\ge N(T)\) violates (12), since
\(t\log(n+t)\le T\log(n+T)\). This proves (14). ∎

For example,

| Maximum gap \(T\) | Complete index domain |
| ---: | ---: |
| 1 | \(n<563\) |
| 10 | \(n<700\) |
| 20 | \(n<1600\) |
| 100 | \(n<10000\) |

There is no base-prime ceiling in these conclusions. The bound is deliberately
conservative so that its implementation uses an integer bit length and has no
floating-point decision. Finite enumeration can use (4) and (9) to reject most
pairs before factoring \(A\). The programs may use the weaker first-exponent
test \(F<R\) in place of (4); this safely retains extra candidates rather
than discarding any solution.

## 4. An asymptotically stronger unrestricted-gap bound

For integers \(K\ge1\) and \(n>(K+1)^2\), define

\[
B_K(n)=\prod_{n/(K+1)<q\le n,\ q\ \mathrm{prime}}
q^{\lfloor n/q\rfloor}.
\tag{15}
\]

Every prime in this product exceeds \(\sqrt n\), so its factorial valuation
is exactly \(e=\lfloor n/q\rfloor\), and \(1\le e\le K\). Hence,
whenever \((a+1)K\le i\), (7) gives

\[
B_K(n)^a\mid AH^a,
\qquad
\log A>\frac{a}{a+1}\log B_K(n).
\tag{16}
\]

The strict inequality follows from \(H<A\).

### An explicit logarithmic lower bound

Write \(x=n/(K+1)\) and suppose also \(x\ge319\). Let
\(M(y)=\sum_{q\le y}\log q/q\). Rosser--Schoenfeld
[RS, Theorem 6, (3.21)--(3.22)] give, in this range,

\[
\log y+E-\frac1{2\log y}<M(y)
<\log y+E+\frac1{2\log y}.
\tag{17}
\]

Using \(\lfloor n/q\rfloor\ge n/q-1\), (10) and (17),

\[
\begin{aligned}
\log B_K(n)
&\ge n\bigl(M(n)-M(x)\bigr)-\vartheta(n)+\vartheta(x)\\
&>n\left(
\log(K+1)-1.01624
-\frac1{2\log n}-\frac1{2\log x}
\right).
\end{aligned}
\tag{18}
\]

In particular, for every fixed integer \(a\ge1\), choosing

\[
K=\left\lfloor\frac{\log n}{(a+1)\log\log n}\right\rfloor
\tag{19}
\]

gives

\[
\log B_K(n)\ge(1-o(1))n\log\log n.
\tag{20}
\]

All range requirements in (15) and (18) hold eventually for this choice. The
integer \(a\) is fixed before the limit, so no uniformity in a growing
auxiliary parameter is needed.

### Uniform conclusion

**Theorem.** For every real \(\varepsilon>0\), there is an integer
\(n_0(\varepsilon)\) such that every solution of (1) with
\(n\ge n_0(\varepsilon)\) satisfies

\[
\boxed{\ t>(1-\varepsilon)
\frac{n\log\log n}{\log n}.\ }
\tag{21}
\]

Equivalently, along any sequence of solutions with \(n\to\infty\),

\[
\liminf\frac{t\log n}{n\log\log n}\ge1.
\tag{22}
\]

**Proof.** It suffices to treat \(0<\varepsilon<1\). If the assertion
fails, there is a sequence of solutions with \(n\to\infty\) and
\(t\log n/(n\log\log n)\le c=1-\varepsilon<1\).
Then \(t=o(n)\),

\[
\log A<\log R\le t\log(n+t)
\le(c+o(1))n\log\log n.
\tag{23}
\]

The exponent barrier (3) implies

\[
i>\left(\frac1c-o(1)\right)
\frac{\log n}{\log\log n}.
\tag{24}
\]

Choose a fixed integer \(a\ge1\) with \(a/(a+1)>c\), and take \(K\)
as in (19). Since \(1/c>1\), (24) implies \((a+1)K\le i\) for all
sufficiently large members of the sequence. Equations (16) and (20) then give

\[
\log A>\left(\frac{a}{a+1}-o(1)\right)n\log\log n,
\]

contradicting (23). This proves (21) and (22). ∎

An equivalent upper-index formulation is useful. For every \(\varepsilon>0\)
there is \(T_0(\varepsilon)\) such that every solution with \(t\ge T_0\)
satisfies

\[
\boxed{\ n<(1+\varepsilon)
\frac{t\log t}{\log\log t}.\ }
\tag{25}
\]

To see this, (14) with \(T=t\) first gives \(n=O(t\log t)\) uniformly.
If \(n\le t\), (25) is automatic for large \(t\). Otherwise
\(\log n/\log t\to1\) and \(\log\log n/\log\log t\to1\)
uniformly, and (21) with a smaller positive error yields (25).

No numerical cutoff is asserted for (21) or (25). The explicit bound (14)
is separate and remains available for certified finite computations.

## 5. Relation to the earlier bounds and limitations

M4.15 required the largest base prime \(P\) to grow at least on the scale
\(n\log\log n/\log n\). The present argument requires the **gap itself**
to grow on that scale, without placing any ceiling on the base primes.
Since M4.4 supplies a base prime greater than \(t\), (22) also implies the
same largest-prime necessary condition. It does not imply the stronger
short-gap claim \(t\ge(1-o(1))n\). It does make the short-gap clause of the
earlier notes empty: by (21) no sequence of solutions with \(n\to\infty\) has
\(t=o(n/\log n)\).

These are exclusion bounds, not existence results. They show that every fixed
gap admits an effectively finite search over the smaller index, after which
the unitary-divisor algorithm gives finitely many shifts and base descriptions.
They do not classify unbounded gaps or resolve the Brocard--Ramanujan problem.

As a separate literature check, Broughan [B, Theorem 1] proves that the
squarefree part \(s(n!)\) has
\(\log s(n!)=n\log2+O(\sqrt n)\). For even \(i\), the unweighted
obstruction gives \(s(n!)\mid AH\), hence an initial weaker gap bound
\(t\log n/n\ge\log2/2-o(1)\). Odd exponents can be handled by the
valuation bands 1, 2 and 4, whose prime-product logarithm is
\((43/60+o(1))n\). The weighted argument above supersedes this weaker
uniform bound; it does not rely on [B].

## Sources inspected

- **[RS]** J. B. Rosser and L. Schoenfeld, *Approximate formulas for some
  functions of prime numbers*, Illinois Journal of Mathematics 6 (1962),
  64--94, DOI [10.1215/ijm/1255631807](https://doi.org/10.1215/ijm/1255631807).
  [Scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
  The exact inputs are Theorem 4, (3.14), p. 70; Theorem 6,
  (3.21)--(3.22), p. 70; and Theorem 9, (3.32), p. 71.
- **[B]** Kevin A. Broughan, *Asymptotic Order of the Square-free Part of
  N!*, Integers 2 (2002), A10,
  DOI [10.5281/zenodo.7585064](https://doi.org/10.5281/zenodo.7585064).
  [Author manuscript](https://kevinbroughan.nz/papers/nfac2.pdf);
  [journal volume index](https://math.colgate.edu/~integers/vol2.html).
  Theorem 1 and its proof, pp. 3--4, and the valuation-band discussion in
  Section 5 were read. This reference is contextual, not a dependency of
  (12)--(25).
