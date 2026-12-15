# What a different abc triple must improve

Write $P_n=\prod_{p\le n}p$, $T=2^{90}$, $M=2^T$ and $K_0=2^M$. At a solution $n!+1=m^2$ with $n\ge4$ set $a=(m-1)/2$ and $b=a+1$. Then $4ab=n!$. The explicit bounds in E1.33 and E1.34 are conditional on [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) at $j=0$: the inequality $w\le K_0\operatorname{rad}(uvw)^2$ for coprime positive $u+v=w$. It was announced without a published proof, the released archive states it with a proof placeholder, and this project assumes it. E1.32 uses no hypothesis.

### E1.32 A degree barrier for rational-function substitutions

**Plain statement:** Suppose the available information on a positive integer $a$ is that $a(a+1)$ is $n$-smooth. In a fixed polynomial identity $A+B=C$ over $\mathbb Q$, write $d=\max(\deg A,\deg B,\deg C)$. Take the polynomials pairwise coprime after clearing common factors and denominators, and suppose $d\ge1$. Let $u$ be the sum of the degrees of the distinct factors of $ABC$ other than $X$ and $X+1$. Then

$$
u\ge d-1.
$$

In the exponent $\sigma$ abc estimate on the values at $a$, estimating the new radical factors merely by their absolute sizes leaves the coefficient $d-\sigma u$ on $\log a$. For $\sigma>1$ this is at most $1-(\sigma-1)(d-1)$. For the exponent $\sigma=2$ of E1.43 at $j=0$, every nonlinear lift has nonpositive coefficient. This is a limitation of that bounding procedure. Arithmetic information about the additional values can improve it.

**Proof idea:** Mason–Stothers gives $\deg\operatorname{rad} _ {\mathbb Q[X]}(ABC)\ge d+1$. For a short proof, write $W=A'B-AB'$, which is nonzero for a nonconstant coprime triple. The repeated-factor part $ABC/\operatorname{rad}(ABC)$ divides $W$, because $W=A'C-AC'=C'B-CB'$ and each root of multiplicity $e$ contributes at least $e-1$. Express $W$ with the two polynomials other than one of degree $d$; its degree is at most the sum of those two degrees minus one. The assertion follows by taking degrees. Removing the two controlled factors proves $u\ge d-1$. [Mason–Stothers, §16.6](https://web.math.pmf.unizg.hr/~duje/pdf/section16-6.pdf)

For all sufficiently large $a$, the largest normalized integer in the specialized triple has size $\gg_{A,B,C}a^d$: Bézout's identity for $A,B$ shows their common divisor at integer inputs divides a fixed integer. Reordering the signs gives a positive abc triple. Its radical is $\ll_{A,B,C}P_na^u$, where $P_n=\prod_{p\le n}p$. These estimates give the stated coefficient. Clearing the numerator and denominator of a fixed rational map, together with their difference, is precisely such a polynomial triple. For an integer polynomial $G$ with $G(0)G(-1)\ne0$, one also has

$$
\gcd(G(a),a(a+1))=\gcd(G(0),a)\gcd(G(-1),a+1).
$$

Thus the prime factors shared by an unaccounted polynomial and the factorial have bounded radical. Higher degree alone provides no free supply of additional factorial primes.

The same calculation applies on a Pell subclass $m=T_k(t)$ for fixed $k\ge1$ and integral $t$, where $T_k$ is the Chebyshev polynomial. The known $n$-smooth polynomial is then $T_k(t)^2-1=(t^2-1)U_{k-1}(t)^2$. Its finite geometric support has size $k+1$ because $U_{k-1}$ has $k-1$ distinct roots $\cos(j\pi/k)$, $1\le j<k$, distinct from $\pm1$. A degree $d$ lift therefore has $u\ge\max(0,d-k)$ uncontrolled degrees and $d-\sigma u\le k$ for every $\sigma\ge1$. The original triple of consecutive factors has height $\asymp_k t^k$ and attains coefficient $k$. A better estimate on an extra factor or a more precise estimate for the controlled radical is a meaningful way around this comparison.

### E1.33 A sharper upper bound for roots with small radical

**Plain statement:** Let $n!+1=m^2$, $n\ge4$. For $0\le\beta<1$, if $\operatorname{rad}(m)\le m^\beta$, then conditional on E1.43 at $j=0$

$$
n! < \bigl(K_0 P_n^2\bigr)^{1/(1-\beta)}.
$$

For $\operatorname{rad}(m)^3\le m$ this implies, under the same hypothesis, the explicit bound

$$
n < \frac{3M}{2(T-98)} < 2^{T-89},\qquad T=2^{90},\quad M=2^T.
$$

In particular this controls every cubeful root $m$ (every prime divisor occurs with exponent at least three) without assuming a root is a perfect power. Any Brown index at or above the first displayed endpoint must have a prime $q>n$ with $v_q(n!+1)=2$ or $4$. This is an upper bound for a subclass; it does not exclude roots that are prime or squarefree.

**Proof idea:** Apply E1.43 at $j=0$ to $1+n!=m^2$. Coprimality gives $m^2\le K_0P_n^2\operatorname{rad}(m)^2$. The budget for repeated factors inside the root is $m/\operatorname{rad}(m)\le\sqrt{K_0}P_n$. At the ordinary comparison $\operatorname{rad}(m)\le m$ the powers of $m$ cancel. The stronger input in this lemma makes the exponent $2(1-\beta)$ positive. It improves on the leading $K_0^2$ of the consecutive-factor estimate precisely when $\beta<1/2$. For $\beta=1/3$, $n!<K_0^{3/2}P_n^3$. Use $\log_2K_0=M$, $P_n\le 4^n$ and $n!\ge(n/4)^n$ to get $n(\log_2n-8)<3M/2$. For $n\ge M/T$ one has $\log_2n\ge T-90$. Smaller $n$ already satisfy the claimed fractional bound. Since $T>392$, that bound is less than $2M/T$. If every $q\mid m$ had multiplicity at least three, $\operatorname{rad}(m)^3\le m$; all such $q$ exceed $n$ since $m^2\equiv1$ at every prime through $n$. [Statement and source of E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality)

### E1.34 All three borderline quadratic lifts

**Plain statement:** For $d=2$, if the specialized triple has just one degree of new radical, the possible new linear factors, up to scale, are exactly $a-1,2a+1,a+2$. Each occurs, by the identities

$$
1+(a-1)(a+1)=a^2,\qquad 1+4a(a+1)=(2a+1)^2,\qquad 1+a(a+2)=(a+1)^2.
$$

For $n\ge8$ at a solution, write $b=a+1$, $m=2a+1$, and $\rho(z)=\prod_{q>n,\thinspace q\mid z}q$. Everything from here on is conditional on E1.43 at $j=0$. The three unaccounted parts then obey

$$
\rho(a-1)\ge\frac a{\sqrt{K_0}P_n},\qquad
\rho(m)\ge\frac m{\sqrt{K_0}P_n},\qquad
\rho(a+2)\ge\frac b{\sqrt{K_0}P_n}.
$$

The three sets of outside primes are disjoint, so $\rho(m(m^2-9))\ge m n!/(4K_0^{3/2}P_n^3)$. If **any one** of $\rho(z)^3\le z$, $z\in\lbrace a-1,m,a+2\rbrace$, holds, then

$$
n<\frac{3M+6}{2(T-98)} <2^{T-89}.
$$

In particular above this endpoint, each of the three integers $m-3,m,m+3$ must contain its own prime $q>n$ with multiplicity one or two.

**Proof idea:** In the borderline case $u=1$, the polynomial abc inequality forces exactly three distinct finite roots, including $0,-1$. At least two of $A,B,C$ have degree two. All three cannot be quadratics: the Wronskian then has degree at most two because the cubic leading terms cancel, whereas the repeated-factor part would have degree three. For degrees $(2,2,1)$ the two quadratics must each have a double root. Up to multiplicative scale the remaining linear polynomial is the difference of two monic squares, so its root is the midpoint of the other two. For degrees $(2,2,0)$ one quadratic has a double root and the other differs from a scalar multiple of it by a constant: that double root bisects the other quadratic's two roots. Thus the three distinct roots form an arithmetic progression. The third member of such a set containing $0,-1$ is $1,-1/2$ or $-2$, as claimed.

The integer triples displayed above are primitive. At a Brocard solution the factorial primes in them lie in $P_n$. No odd prime through $n$ divides $a-1,m,a+2$, since $a$ is $0$ or $-1$ modulo each of these primes. Explicitly the values are $-1,-2$; $1,-1$; $2,1$ respectively. The pairwise gcds divide 3 and all three are prime to 3, giving disjoint supports. Applying E1.43 at $j=0$ to each triple gives the three lower bounds. If $\rho(a-1)^3\le a-1$, then $a^{4/3}\le K_0P_n^2$ and $n!=4a(a+1)<8K_0^{3/2}P_n^3$. If $\rho(a+2)^3\le a+2$, use $a+2=b+1<2b$ to get $b^2<2K_0^{3/2}P_n^3$, with the same factorial bound. The central $m$ case was sharper above. Hence $n(\log_2 n-8)<3M/2+3$. The comparison at $n\ge M/T$ gives the bound, which also holds for smaller $n$. If outside primes all had exponent at least three, $\rho(z)^3\le z$ would follow. Powers of two in passing to $m\pm3$ leave every outside valuation unchanged.

A standalone Lean file checks three elementary implications about degrees and radical powers; it compiles with `lake env lean` under Lean 4.24.0 and the pinned Mathlib, and is outside the project build and axiom audit. The Wronskian argument, classification and explicit cutoffs have written proofs. [Lean source](../lean/QuadraticLiftBudgets.lean)
