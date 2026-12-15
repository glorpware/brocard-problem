# An explicit fifth-power test from Dirichlet GRH

**PRO-11.** Suppose $n,R$ are integers, $n\ge10^9$, $n+1\le R$, $N=n!$, $L=\log n$, and $x^2=N+1$, $y^2=RN+1$ for positive integers $x,y$. Put $K=\mathbb Q(\sqrt R)$ and $\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$ as in the [odd-exponent proof](2026-12-12-odd-exponents.md).

**Assume [Dirichlet GRH](../../ai/B3.15.md).** Neither ratio can be a fifth power in $K$ when

$$
n\ge10^9,\qquad \log R\le .45 n^{3/10}.
$$

This includes all gaps from one through ten. Indeed $10\log(n+10)<.45 n^{3/10}$ at the left endpoint and the ratio decreases. The displayed upper bound implies the previous $\log R\le\sqrt n/45$. This test concerns the odd exponent of either original ratio. It leaves the exceptional fourth power open.

For $d=5$ the proof of (6)–(7) still works. Here $h/(2d)=2/5$. The primes $r\mid M$, $r\ne5$, must split in an abelian field of degree four. Indeed $w^2$ has order five at them, so they are unramified in $K$ since conjugation is trivial on a ramified residue field. They satisfy $r\equiv1\pmod5$ at split primes, $r\equiv-1\pmod5$ at inert primes. If $K\subset\mathbb Q(\zeta_5)$ only the split case is possible, since complex conjugation fixes $K$. Use $F=\mathbb Q(\zeta_5)$ then. Otherwise use the fixed field $F$ of simultaneous quadratic conjugation and cyclotomic inversion in $K(\zeta_5)$.

Write $E=\mathbb Q(\sqrt5)$ and $\mathcal P_H$ for the rational primes split completely in $H$. Then $\mathcal P_F\subseteq\mathcal P_E$, the latter being the primes $r\equiv\pm1\pmod5$. Set

$$
a=10^5,\qquad Y=n^{3/5},\qquad Z=4n,\qquad B=\log R,
 \qquad \theta(t)=\sum_{r\in\mathcal P_E,\ r\le t}\log r.
$$

## A smoothed decomposition

The odd-power proof will give a contradiction if

$$
\sum_{r\le n,\ r\in\mathcal P_F}\frac{\log r}{r-1}<.4 L-.41.
 \tag{10}
$$

In fact the left side controls the factorial part of (7) divided by $n$, while (6) and (8) require at least $.4(L-1)-.001$.

For $H=E,F$ and $v>u\ge a$, put

$$
I_H(u,v)=\int_u^v\frac{2S_H(t)}{[H:\mathbb Q]t^2}\thinspace dt,
 \qquad
 C(a)=\sum_{r\le a,\ r\in\mathcal P_E}\log r
 \left(\frac1{r-1}-\frac2a+\frac{r}{a^2}\right).
$$

Here $S_H$ is the smoothed prime-power sum of the [bounded-fields note](2026-12-12-bounded-fields.md). The left side of (10) is at most

$$
C(a)+I_E(a,Y)+I_F(Y,Z)+\frac{2\theta(n)}Z+.001.
 \tag{11}
$$

Indeed, a split prime in the integral contributes at least $(\log r)/r$ times

$$
(1-r/v) _ +^2-(1-r/u) _ +^2,
$$

where $x_+=\max(x,0)$. These differences telescope for $r\in\mathcal P_F$. At $r\le a$ the term of $C(a)$ supplies the missing lower endpoint plus the difference between $1/(r-1)$ and $1/r$. The terms of $C(a)$ are nonnegative. At $r>a$ the difference costs at most $2\int_{a-1}^\infty(\log t)/t^2\thinspace dt<.001$ even summing over integers. The upper endpoint costs at most $2\theta(n)/Z$.

## Bounds for the three ranges

Ramaré and Rumely, Theorems 1 and 2, give for $t\ge1$

$$
.497 t-4.144\sqrt t\le\theta(t)\le.503 t+2\sqrt t.
$$

For the upper bound use the sharpened estimate for $\psi$ at modulus five. Thus $2\theta(n)/Z<.252$. The following two elementary bounds suffice at 200,

$$
\theta(200)>.43\cdot200,\qquad
 \sum_{r\le200,\ r\in\mathcal P_E}\frac{\log r}{r-1}<1.39.
$$

The primes are $11,19,29,31,41,59,61,71,79,89,101,109,131,139,149,151,179,181,191,199$. For $k=\lfloor\log_2r\rfloor$, $t=(r-2^k)/(r+2^k)$, use $.693k+2t<\log r<.694k+2t+2t^3/3+.002$, from the same series as in §3 of the odd-exponent proof. Hence by partial summation

$$
\sum_{r\le a,\ r\in\mathcal P_E}\frac{\log r}{r-1}
 \le 1.39+\frac{201}{200}
 \left(.503+2/\sqrt a-.43+4/\sqrt{200}+.503\log(a/200)\right)<4.901.
$$

The correction to subtract is

$$
\frac{\theta(a)}a+\frac1{a^2}\int_0^a\theta(t)\thinspace dt
 \ge\tfrac32\cdot.497-\tfrac53\cdot4.144/\sqrt a>.723.
$$

This proves $C(a)<4.18$.

For either field write $f=[H:\mathbb Q]$ and $\rho_H=\log|\Delta_H|/f$. Then

$$
\rho_E=\tfrac12\log 5<.81,\qquad
 \rho_F\le\tfrac34\log 5+\tfrac12\log(4R)<1.91+B/2.
$$

Use the cyclotomic discriminant $5^3$ and the quadratic bound from the two-radicals note. Under Dirichlet GRH the cyclotomic argument of the Dirichlet-gap note allows the first inequality of Grenié and Molteni, Theorem 1.1. For $t\ge a$ it gives

$$
\frac{S_H(t)}f
 \le\frac{t}{2f}+\sqrt t\thinspace(.545\rho_H+1.66)+\log t+5.
$$

Indeed $.5375+1.0155/\sqrt t+t^{-3/2}<.545$, $-1.0355+5.3879/f<1.66$, and $8.3419/f+4/(ft)<5$. Here the larger coefficient $.545$ in place of $.538$ allows $t$ below $10^9$.
Consequently

$$
I_H(u,v)\le\frac{\log(v/u)}f+
   \frac{4(.545\rho_H+1.66)}{\sqrt u}
   +\frac{2(\log u+6)}u.
$$

At $(H,u)=(E,a)$ the error is below $.028$. At $(F,Y)$ it is below $.022+1.09 B/n^{3/10}$, using $Y\ge10^{5.4}$.

In (11) the main terms of the two integrals add to $.4L-\tfrac12\log a+\tfrac14\log4$. The whole bound is therefore at most

$$
.4L+4.18-5.756+.347+.028+.022+1.09\cdot.45+.252+.001
 <.4L-.43.
$$

This proves (10).

Sources as in the odd-power note. The [first estimate of Grenié and Molteni, Theorem 1.1](https://arxiv.org/pdf/1312.4465#page=3), was read for the lower threshold used here.
