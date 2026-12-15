# A conditional proof of the Brocard–Ramanujan classification

*An explicit reduction to a height inequality for real quadratic units*

## Result and strategy

**Theorem.** Assume the height assertion H in §1. For natural numbers $n,m$, including zero,

$$
n!+1=m^2\quad\Longleftrightarrow\quad
 (n,m)\in\lbrace(4,5),(5,11),(7,71)\rbrace.
$$

The only external hypothesis in the theorem is [H](#1-the-height-input). The [source comparison](conditional-height-sources.md) gives two ways to supply it from the OpenAI Math Release.

- [G](conditional-height-sources.md#2-the-cyclic-source-statement-implies-h) is the general cyclic inequality used inside the Lean proof of Beal’s conjecture.
- [C](conditional-height-sources.md#3-the-printed-inequality-implies-h) combines a two-layer height inequality in a companion preprint with rules for first-order coefficients.

**Either input suffices.** They share the spectral method. The proof below keeps H explicit. Separately, [Lean checked a proof of G, its implication H and the resulting classification](height-verification.md), using the [4.36.0 port](../../lean/patches/README.md). The final theorem `conjecture_from_source` has no mathematical premise. Neither this deduction nor that proof uses an abc hypothesis.

The arithmetic content can be stated without heights. For a positive integer $N$ let $R$ be the product of its distinct prime divisors and $S$ the product of those occurring just once. Empty products are 1. The two estimates below cannot hold for the same $N$.

| Setting | Bound for $\log N-7\log R-4\log S$ |
| --- | --- |
| $N=a(a+1)\ge2^{72}$ with $3^5\mid N$, assuming H ([§2](#2-from-a-trace-to-consecutive-factors)) | At most $72$ |
| $N=n!/4$ with $n\ge100\thinspace000$, unconditionally ([§§3–4](#3-a-finite-factorial-inequality)) | Greater than $72+109n/4320$ |

A solution with $n\ge100\thinspace000$ would satisfy both rows with $a=(m-1)/2$. Thus the first row alone is a sufficient hypothesis for classification. The remainder of the paper shows how a general height input gives that row and why the second row holds for all these factorials.

The key unit is $t=m+\sqrt{n!}$. Its inverse is $m-\sqrt{n!}$. For $\varepsilon=\pm1$,

$$
(t-\varepsilon)^2=2(m-\varepsilon)t.
$$

At a prime of $n!/4$ the exponent is concentrated in one of $(m-1)/2$ and $(m+1)/2$. The identity measures proximity to the corresponding sign. The source comparison uses both $t$ and $-t$, so either placement gives the same total gain. A prime occurring just once costs more. For the large indices at issue, those primes lie in the top half of the factorial. A short factorial identity bounds their contribution.

The [last step](#5-the-finite-range) uses the existing finite theorem P4 through $100\thinspace000$ and gives a reproducible check.

## 1. The height input

All logarithms are natural. At a prime $p$, write $V$ for the additive valuation on $\overline{\mathbb Q} _ p$ and its extension to $\mathbb C_p$, normalized by $V(p)=1$ and $V(0)=+\infty$. Here $\overline{\mathbb Q} _ p$ means an algebraic closure of $\mathbb Q_p$. Write $\mathcal O$ for its valuation ring.

A **jet** in this note is a function $D:\mathcal O\to\mathbb C_p$ such that for all $x,y\in\mathcal O$,

$$
\begin{aligned}
 V(D(x+y)-Dx-Dy)&\ge0,\\
 V(D(xy)-x\thinspace Dy-y\thinspace Dx)&\ge V(x)+V(y).
\end{aligned} \tag{1}
$$

We use the notation $J_p(x;c,d)$ for the assertion that $x\in\mathcal O$, $V(x)\ge c$, and $V(Dx)\ge d$ **for every** such $D$. No continuity or exact derivation rule is assumed. The zero function is an example. The product rule at $0\cdot0$ forces $D0=0$.

**Hypothesis H (quadratic units).** Let $k\ge2^{36}$ be an integer. Assign nonnegative integers $e_p$ to the rational primes, with finite support and $e_3\ge5$. Suppose the following tests hold for every prime $p$ and each root $z$ of $z^2+1=kz$ in $\overline{\mathbb Q} _ p$.

- If $e_p=0$, require $J_p(z;0,0)$.
- If $e_p>0$, require a sign $\varepsilon\in\lbrace1,-1\rbrace$ such that
  $J_p(z-\varepsilon;e_p/2,e_p/2-1)$. The sign may depend on $p$ and $z$ and must work for every jet.

Then

$$
\sum_p g(p,e_p)\log p\le \tfrac13\log k+3,\qquad
 g(p,e)=
 \begin{cases}
  0 & e=0,\\
  -1/2 & e=1,\\
  7(e-5)/30 & p=3,\ e\ge5,\\
  7(e-2)/30 & p\ne3,\ e\ge2.
 \end{cases} \tag{H}
$$

Only the indicated cases are used. Equivalently the exponent assignment is encoded by a positive integer $N=\prod_p p^{e_p}$. This is how the [Lean statement](../../lean/drafts/ConditionalHeight/Height.lean) presents H. The [Lean audit](../../lean/AuditHeight.lean) checks the equivalence in both directions using the piecewise gains above. The input refers to arbitrary integral traces and local tests. It contains no condition on a factorial or a search interval. Section 2 verifies all its local hypotheses for the traces we need.

A separate [analysis of all trace assignments](height-traces.md) reduces H to
the arithmetic inequality (T), using a [normalized jet](height-jets.md)
for the converse. A [finite search](height-range.md) and an
[opposite-sign and source audit](height-sources.md) test complementary
parts of the argument. None of these additional checks is a premise of
the deduction from H to the classification.

## 2. From a trace to consecutive factors

For a positive integer $N$ define

$$
\theta(N)=\sum_{p\mid N}\log p,\qquad
 \theta_1(N)=\sum_{v_p(N)=1}\log p,
$$

where both sums are over primes. We will show that H implies

$$
\boxed{\log N\le 7\theta(N)+4\theta_1(N)+72}
 \quad\text{if}\quad N=a(a+1)\ge2^{72},\quad a\in\mathbb Z_{>0},
 \quad v_3(N)\ge5. \tag{2}
$$

### Local lemma

Put $k=4a+2$ and $e=v_p(N)$. Each root $z$ of $z^2+1=kz$ is a unit. Indeed, both $z$ and $z^{-1}$ solve this monic integral equation. We prove the tests of §1 without any size restriction on $a$.

Fix an arbitrary jet $D$. By (1) at $1\cdot1$ we have $V(D1)\ge0$. By addition, $V(Dj)\ge0$ for positive integers $j$. This holds for negative integers as well by applying the sum rule to $j+(-j)=0$. If $j\ne0$ and $v_p(j)=b>0$, then

$$
V(Dj)\ge b-1. \tag{3}
$$

In fact, induction using (1) on $p\cdot p^{b-1}$ gives this for $p^b$, and a further multiplication by the integral unit $j/p^b$ preserves the bound.

**When $e=0$**, the prime is odd since $N$ is even. From $z^2+1=kz$ and (1) we obtain $V((2z-k)Dz)\ge0$. Here $Dk$ and $D1$ are integral, and every error in (1) is integral. Now

$$
(2z-k)^2=k^2-4=16N
$$

is a unit. It follows that $V(Dz)\ge0$.

**When $e>0$**, exactly one of $a,a+1$ is divisible by $p$. Choose $\varepsilon=1$ in the first case and $-1$ in the second. Set

$$
c=k-2\varepsilon,\quad L=z-\varepsilon,\quad
 h=V(2),\quad r=e/2,\quad s=r+h .
$$

Then $c$ is four times the divisible factor, $V(c)=2s$ and $L^2=cz$. Thus $V(L)=s$. From $z=L+\varepsilon$ we get $V(Dz)\ge\min(0,V(DL))$. The product errors for both $L^2$ and $cz$ have valuation at least $2s$. Using (3) on $c$ gives

$$
h+s+V(DL)=V(2L\thinspace DL)
 \ge\min\lbrace2s-1,\ 2s+V(DL)\rbrace.
$$

If $DL=0$ the required bound is immediate. Otherwise the second term on the right is strictly larger than the left because $s>h$. Hence $h+s+V(DL)\ge2s-1$, or $V(DL)\ge r-1$. This proves $J_p(L;r,r-1)$. The same calculation handles $p=2$ and the case $e=1$. In particular the factor 2 in $2L$ costs exactly the extra $h$ already present in $s$.

### Summing the gains

Take $N$ as in (2) and $e_p=v_p(N)$. Since $k^2=16N+4$ we have $k\ge2^{36}$. Apply H. The gain on the support is $7(e_p-2)/30$, corrected by $-4/15$ at every simple prime and by $-7/10$ at 3. The corrections are disjoint. Unique factorization gives

$$
\frac7{30}\log N-\frac7{15}\theta(N)
 -\frac4{15}\theta_1(N)-\frac7{10}\log3
 \le\tfrac13\log k+3
 \le\tfrac16\log N+4.
$$

The last step follows from $k^2\le32N$ and $\log2<0.694$. Subtract $(\log N)/6$ and multiply by 15. Since $60+(21/2)\log3<72$, this proves (2). The logarithm bounds are verified in §4.

## 3. A finite factorial inequality

Write $F(x)=\log(\lfloor x\rfloor!)$ for $x\ge0$. Define

$$
Q(x)=F(x)-F(x/2)-F(x/3)-F(x/5)+F(x/30).
$$

Let $n\ge100\thinspace000$ be an integer and $N=n!/4$. All primes up to $n$ divide $N$. The ones occurring exactly once are those in $(n/2,n]$. This follows by counting multiples, since $v_2(N)\ge\lfloor n/2\rfloor-2>1$ even after division by 4.

We claim the exact upper bound

$$
7\theta(N)+4\theta_1(N)
 \le 11\sum_{i=0}^{4} Q(n/6^i)-4Q(n/2)
       +\frac{11}{7776}F(n). \tag{4}
$$

Here is a prime-by-prime proof. Counting multiples of each prime power in a factorial gives

$$
F(x)=\sum_{p^j\le x,\ j\ge1}\lfloor x/p^j\rfloor\log p .
$$

For $Q(x)$ the coefficient of $\log p$ at power $p^j$ is therefore $f(\lfloor x/p^j\rfloor)$, where

$$
f(u)=u-\lfloor u/2\rfloor-\lfloor u/3\rfloor-\lfloor u/5\rfloor
         +\lfloor u/30\rfloor .
$$

The integer function $f$ is periodic modulo 30, since $30-15-10-6+1=0$. Its value is 1 on residues $1,2,3,4,5,7,8,9,11,13,14,17,19,23,29$ and 0 on the others, by substitution.

Fix $p^j\le n$ and put $u=\lfloor n/p^j\rfloor$. Then

$$
\sum_{i=0}^4 f(\lfloor u/6^i\rfloor)+\frac{u}{7776}\ge1. \tag{5}
$$

Indeed if $u\ge6^5$ the last term suffices. Otherwise choose the largest $i$ with $6^i\le u$. Then $0\le i\le4$ and $\lfloor u/6^i\rfloor\in\lbrace1,2,3,4,5\rbrace$. Multiplying (5) by 11 and subtracting $4 f(\lfloor u/2\rfloor)$ leaves at least 7, and at least 11 if $u=1$. At $j=1$ these are the required weights on the left of (4). All higher powers contribute nonnegatively. This proves (4), including the sign of its negative term.

## 4. The analytic comparison

For $t\ge1$,

$$
|F(t)-(t\log t-t)|\le1+\log t,
 \qquad F(n)\ge n\log n-n+1\quad(n\in\mathbb Z_{\ge1}). \tag{6}
$$

For $l=\lfloor t\rfloor$ the sum $\sum_{j=1}^l\log j$ lies between $\int_1^l\log s\thinspace ds$ and this integral plus $\log l$. Also $0\le\int_l^t\log s\thinspace ds\le\log t$. These facts prove (6). For $0<t<1$ the absolute error is $t(1-\log t)\le1$, by monotonicity on this interval.

Since $1-1/2-1/3-1/5+1/30=0$, the terms in $x\log x-x$ cancel in $Q(x)$. The remaining linear coefficient is $\log(2)/2+\log(3)/3+\log(5)/5-\log(30)/30$. Thus for $1\le x\le n$,

$$
|Q(x)-\kappa x|\le5(1+\log n),\qquad
 \kappa=\tfrac7{15}\log2+\tfrac3{10}\log3+\tfrac16\log5
 <0.925. \tag{7}
$$

For clarity, here is all the numerical input. For $0<u<1$, integrate $2/(1-s^2)$ from 0 to $u$, bounding the remainder $2s^4/(1-s^2)$ by $2s^4/(1-u^2)$. This gives

$$
2u+\tfrac23 u^3\le\log\frac{1+u}{1-u}
 \le 2u+\tfrac23 u^3+\frac{2u^5}{5(1-u^2)}.
$$

Use $u=1/3,1/5,1/9$ for $2,3/2,5/4$ and add the appropriate multiples of $\log 2$. We obtain

$$
0.69<\log2<0.694,\quad
 1.09<\log3<1.10,\quad
 1.6<\log5<1.62.
$$

In particular $\kappa<6929/7500<0.925$ and $11.45<\log100\thinspace000<12$. All decimals stand for rationals.

### An unconditional gap

Let $n\ge100\thinspace000$, $N=n!/4$ and let $B(n)$ denote the right side of (4). Apply (7) to its six arguments, using the *lower* bound at $n/2$. Even the smallest factorial argument $n/(30\cdot6^4)$ exceeds 1. As $\sum_{i=0}^4 6^{-i}<6/5$ and $F(n)=\log N+\log4$,

$$
\begin{aligned}
 B(n)+72-\frac{11}{7776}\log N
 &\le \left(11\cdot\frac65-2\right)\kappa n
 {}+ (11\cdot5+4)\cdot5(1+\log n)+72+\frac{11}{7776}\log4\\
 &<10.36n+295(1+\log n)+73 .
\end{aligned} \tag{8}
$$

The tangent bound $\log x\le x-1$ at $x=n/100\thinspace000$ gives

$$
1+\log n \le \log 100\thinspace000+n/100\thinspace000
 \le 13n/100\thinspace000 .
$$

Now $295\cdot13+73=3908<4000$. Thus the left side of (8) is less than $10.40n$. On the other hand, (6) gives

$$
\log N\ge n(\log n-1)+1-\log4>10.44n.
$$

Subtracting gives a quantitative separation for **every** such factorial, without H.

$$
\begin{aligned}
 \log N-7\theta(N)-4\theta_1(N)-72
 &\ge \log N-B(n)-72\\
 &>\left(\frac{7765}{7776}\cdot10.44-10.40\right)n
 =\frac{109}{4320}n.
\end{aligned}
$$

This contradicts (2) whenever $N$ is a product of consecutive integers and the other hypotheses of (2) hold. No estimate for the distribution of primes enters the comparison.

## 5. The finite range

Suppose $n!+1=m^2$ and $n\ge100\thinspace000$. Then $m>1$ is odd, so $a=(m-1)/2$ is a positive integer and

$$
N=n!/4=a(a+1).
$$

We have $v_2(N)\ge\lfloor n/2\rfloor-2\ge72$, so $N\ge2^{72}$. Also $v_3(N)\ge\lfloor n/3\rfloor\ge5$. Thus all hypotheses of (2) hold, contradicting §4.

For $0\le n\le100\thinspace000$ we invoke [P4, the finite classification](../../lean/Brocard/Problem/CertifiedSieve.lean#L189). Its exact statement is that under this upper bound on $n$ the solution predicate is equivalent to the displayed list of ordered pairs. The project's [P4 record](../../ai/P4.md) identifies the previously checked declaration. The two ranges overlap at $100\thinspace000$. Finally $4!+1=25$, $5!+1=121$, and $7!+1=5041$. Each has exactly one natural square root. This proves both directions of the theorem. $\square$

### Finite check without a proof assistant

For reproducibility here is a small separate check of the endpoint argument. For each modulus $p$ on the list below, form the set $R_p$ of all values $j^2\bmod p$ for $0\le j<p$. Keep a common set of candidate indices, initially every integer from 0 to 100000. For each $p$, start with $f=1$ and visit the indices in increasing order, **including those previously discarded**. Remove $n$ if $(f+1)\bmod p\notin R_p$. Then set $f\gets (n+1)f\bmod p$. At the test, $f\equiv n!\pmod p$ by induction, so no solution can be removed. This test needs no primality assertion.

The first replay uses the following moduli from P4.

```text
100003 100019 100043 100103 100151 100183 100207 100267 100271
100279 100291 100343 100363 100379 100391 100403 100411
```

In order, the candidate counts are

```text
49730 24878 12469 6262 3146 1566 742 370 177 87 42 21 10 8 7 4 3
```

The second replay finds the 18 primes $p\equiv1\bmod4$ in $[100001,100420)$ by trial division. It updates one factorial residue modulo their product and requires $(n!+1)^{(p-1)/2}\bmod p\in\lbrace0,1\rbrace$ at every such $p$. This is necessary for a square by Fermat’s little theorem, including the separate case of residue zero. The prime sets are disjoint. Both runs leave $\lbrace4,5,7\rbrace$. Omitting the final modulus in the first run also leaves $53194$, and omitting the final prime in the second also leaves $83656$. These are controls on the implementations. The proof above relies on P4.

## Verification and reproduction

From the root of this research checkout run

```sh
python3 -I scripts/geometry/conditional_height.py
```

The [script](../../scripts/geometry/conditional_height.py) uses only integers and rational arithmetic from the Python standard library. It checks the numerical comparisons, all six rows of the [flag table](conditional-height-sources.md#marks-and-flags), the 30 residues, the finite part of (5) and both sieves. [Tests](../../tests/test_conditional_height.py) include the two omissions, small direct examples and reconstruction of factorial ratios. At $n=100\thinspace000$ a separate test sieves the prime products $R,S$ and uses integer arithmetic to compare $n!/4$ with $2^bR^7S^4$, where $0.69b>72+109n/4320$. These computations neither justify H nor replace the all-index argument in §§2–4.

See the [claim and source guide](../../branches/E8-conditional-height.md) for the assumptions, review scope and Lean declarations. The project’s [solution predicate](../../lean/Brocard/Problem/Statement.lean) uses the [Formal Conjectures statement of Erdős problem 398](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b/FormalConjectures/ErdosProblems/398.lean#L39). Its existing statements [A1.1](../../lean/Brocard/Arithmetic/ConsecutiveFactors.lean) and P4 predate this argument. The Brocard deduction is AI-authored and has had independent AI review. No human verification of this deduction is recorded. The [Lean files](../../lean/drafts/ConditionalHeight) are optional. The [separate build and axiom checks](height-verification.md#module-and-axiom-checks) include both the proof under H and the proof that supplies H.
