# Which runs of consecutive factors admit a polynomial Pell unit?

**PRO-11. An unconditional obstruction to a method for pairs.** Write

$$
P_d(X)=\prod_{i=0}^{d-1}(X-i),\qquad d\ge1 .
$$

The ratio $(n+d)!/n!$ is $P_d(n+d)$. Two Brown indices $n,n+d$ give $y^2-P_d(n+d)x^2=1-P_d(n+d)$. At distances two and four the project uses a small unit of the associated homogeneous norm equation to classify the pairs [C5.6](../../ai/C5.6.md). At distance six [R4.20](../../ai/R4.20.md) proves by elliptic reduction that a polynomial unit cannot play this role.

**Theorem.** Over $\mathbb C[X]$ the equation

$$
A^2-P_d B^2=1,\qquad B\ne0 \tag{1}
$$

has a solution exactly for $d=2,4$. For every even $d\ge6$ the impossibility persists after any nonconstant polynomial substitution $X=\phi(T)$, even after removing square factors from $P_d(\phi(T))$. Nonzero constant twists of the radicand or the right hand side make no difference over $\mathbb C$.

This classifies the geometric polynomial construction, including rational and integral identities. It does not bound the specialized minimum unit from above or exclude units at any single nonsquare integer value. A polynomial identity for an odd gap after a substitution can exist, as the square cases for [gap three](2026-12-12-regulator-gap.md) illustrate.

## 1. Reduce to a rational sign pattern

Odd $d$ is impossible by degree. For $d=2$ take $A=2X-1$, $B=2$. For $d=4$ take $A=X^2-3X+1$, $B=1$. Now suppose $d=2e\ge6$ and a complex solution exists. Write $m=\deg A=\deg B+e$ and choose the sign of $B$ so the leading coefficients agree. After dividing both by this common coefficient we have monic polynomials $U,V$ with

$$
U-V\sqrt{P_d}=O(X^{-m})
$$

as formal Laurent series on the branch with leading term $X^e$. This follows by multiplying by the conjugate, since the norm is a nonzero constant.

These linear conditions over $\mathbb Q$ have a unique solution at the given degrees. For another monic pair $U_1,V_1$ we have $UV_1-U_1 V=O(X^{-e})$, so the polynomial vanishes. The constant norm makes $U,V$ coprime. Uniqueness and rational linear algebra give $U,V\in\mathbb Q[X]$. With $c=U^2-P_d V^2\in\mathbb Q^\times$ the pair

$$
((U^2+P_d V^2)/c,\ 2UV/c)
$$

solves (1) over $\mathbb Q$. Hence take a **rational** solution $A,B$ of least positive $\deg A$.

Color the root $i$ by $t_i=0$ if $A(i)=1$ and by $t_i=1$ if $A(i)=-1$. Put $f_b=\prod_{t_i=b}(X-i)$ for $b=0,1$. Since $A-1$ and $A+1$ are coprime with product $P_d B^2$, there are monic rational $C_0,C_1$ and a common nonzero leading coefficient $a$ with

$$
A-1=a f_0 C_0^2,\qquad A+1=a f_1 C_1^2. \tag{2}
$$

The coloring cannot be constant. Otherwise negate $A$ if needed so all roots have color zero. Evaluating $A+1=a C_1^2$ at a root shows $a=2b^2$ with $b$ rational. Then $(b C_1)^2-P_d(b C_0)^2=1$ has half the positive degree, a contradiction.

## 2. Two tests force the coloring to be constant

At each $i$, evaluating the nonvanishing side of (2) gives

$$
a\prod_{t_j\ne t_i}(i-j)\ \in\ 2(-1)^{t_i}\mathbb Q^{\times 2}. \tag{3}
$$

In the next two tests, sums of colors are taken modulo two.

**The real sign.** By (3)

$$
t_i+\sum_{j>i}(t_i+t_j)
$$

is independent of $i$. Adding its values at $i$ and $i+1$ gives $(d-i)(t_i+t_{i+1})=0$. Thus $t_i=t_{i+1}$ for every odd $i\le d-2$.

**One prime.** Take an odd prime $p$ with $2p\le d<3p$, whose existence is checked below. Since $p^2\ge 3p>d-1$, the $p$-valuation of any nonzero difference in (3) is zero or one. For each residue class $S$ modulo $p$ in the list of roots, (3) gives

$$
|S|t_i+\sum_{j\in S}t_j=c_p\quad (i\in S),
 \tag{4}
$$

where $c_p=v_p(2/a)\bmod 2$ is the same for all classes. Each class has two or three elements. A triple must be monochromatic by subtracting equations within it, and then $c_p=0$. Every pair has color sum $c_p$. In all cases

$$
t_{i+p}=t_i+c_p,\qquad 0\le i<d-p. \tag{5}
$$

In particular all colors in the first $p$ positions agree. For $0\le i\le p-2$ odd this is the real sign test. For $i$ even apply that test to $i+p,i+p+1$, and use (5) twice.

If $d>2p$, a triple exists, so $c_p=0$ and all colors agree. If $d=2p$, the two halves are each constant. Take a prime $p<q<2p$. At $q$ the same argument has singletons, forcing $c_q=0$, and the pair $0,q$ thus has equal colors. Again all colors agree. This contradicts minimality and proves the first assertion.

**Prime ranges.** For $d\ge202$, Rosser and Schoenfeld's Theorems 9–10 give

$$
\theta(d/2)-\theta(d/3)>(0.84/2-1.01624/3)d>\log(d/2),
$$

where $\theta(x)$ sums the logs of primes through $x$. Thus one can take $p<d/2$ strictly. For the even lengths from 6 to 200 the intervals $[2p,3p)$ for

$$
p=3,5,7,11,13,19,23,31,43,61,89
$$

cover the list. Choosing the first applicable prime requires the equality case only at $d=6,10,22$, where one can take $q=5,7,13$ respectively.

## 3. Polynomial changes of parameter

Let $P=P_d$ have even degree $2e$, $d\ge6$. Suppose $P(\phi(T))=H(T)^2D(T)$ with $\phi$ nonconstant and the factors in $\mathbb C[T]$. If $D$ is constant the factored norm equation admits only constant units. This would require $P(\phi)$ to be a square, which is impossible. Indeed over each of the $d$ distinct roots of $P$ all fiber multiplicities of $\phi$ would be even. In each such fiber at least half the degree of $\phi$ would be used in zeros of $\phi'$, exceeding the degree of that derivative in total.

Suppose $U^2-D V^2=1$ with $V\ne0$, so $m=\deg U>0$. Over the field $\mathbb C(X,Y)$ with $Y^2=P(X)$ form

$$
W=\prod_{\phi(t)=X}\big(U(t)+YV(t)/H(t)\big)=A(X)+Y B(X),
$$

where the rational coefficients are obtained by symmetry. Its conjugate under $Y\mapsto-Y$ is its inverse. Each factor is integral over $\mathbb C[X]$ since it satisfies $Z^2-2U(t)Z+1=0$ and $t$ is integral there. Thus $A$ is polynomial by integral closedness, and $P B^2=A^2-1$ with $P$ squarefree makes $B$ polynomial too.

At infinity take $Y\sim X^e$. All roots $t$ tend to infinity as $X$ tends to positive infinity. The ratio $YV(t)/(H(t)U(t))$ tends to the same sign at every root. Its square tends to one by the norm equation, and replacing $Y$ by $\phi(t)^e$ in the ratio gives a rational function of $t$ with the same limit. Negate $V$ if necessary to make the sign positive. Then all factors in $W$ grow in modulus like $2|U(t)|$. This gives a nonconstant polynomial unit for $P$, a contradiction.

## 4. Scope and sources

A linear change of variable gives the same classification for roots in any nondegenerate arithmetic progression. For the smooth hyperelliptic model of $Y^2=P_d(X)$ at even $d$, the result says the two infinities have nontorsion difference for every $d\ge6$. Indeed torsion would give a nonconstant function with divisor supported there. It and its inverse are regular on the smooth affine curve, so it has polynomial coordinates and its norm is a nonzero constant. Scaling would give (1).

For the general geometric interpretation and polynomial changes of parameter compare J. Kollár (2020), [Pell surfaces](https://arxiv.org/pdf/1906.08818), *Acta Mathematica Hungarica* 160, 478–518, §4, ¶¶23–28 and ¶31. The proof above uses only the explicit norm construction for the substitution. The prime bounds are from J. B. Rosser and L. Schoenfeld (1962), [Approximate formulas for some functions of prime numbers](https://doi.org/10.1215/ijm/1255631807), *Illinois Journal of Mathematics* 6, 64–94, p. 71.

The argument depends on the ordered **set** of roots. At four terms, the signs at $X=0,1,2,3$ are $+,-,-,+$, consistent with the sign equation. The prime argument cannot start there. A nonconsecutive set of six roots can also admit a polynomial solution. For instance $P=(X^3-3X)^2-1$ is squarefree (the critical values of $X^3-3X$ are $\pm2$) and has a unit of degree three by construction.

## 5. All rational vertices for the gap-three substitution

The odd gap three permits a different experiment. Center the three factors at $t=n+2$, and write $G(t)=t^3-t$. A rational quadratic polynomial has the form $t=c+\lambda(T-b)^2$ with $c,b,\lambda$ rational and $\lambda\ne0$. The vertex value $c$ matters.

**Theorem.** After removing square factors, $G(c+\lambda(T-b)^2)$ admits a nonconstant polynomial Pell unit over $\mathbb C$ exactly when

$$
c\in\lbrace-2,-1,0,1,2\rbrace.
$$

By a polynomial Pell unit for $D$ we mean $U^2-DV^2=1$ with $V\ne0$. We work over $\mathbb C$, so by an affine change take $t=c+T^2$.

If $c=0,\pm1$, remove the factor $T^2$. The remaining product of two distinct linear factors in $t$ admits a polynomial unit by an affine change to $X^2-1$. If $c=\pm2$, the polynomial $(t-c)G(t)$ has four consecutive roots, hence a unit by §1. Substituting $t=c+T^2$ absorbs $T$ in the second coordinate.

Otherwise $G(c+T^2)$ is squarefree. Suppose $U(T)+V(T) S$ is a nonconstant unit of norm one for $S^2=G(c+T^2)$. Multiply it by $U(-T)-V(-T) S$. The product has the form $A(t)+B(t)Y$ for polynomials $A,B$ and $Y=TS$, since the scalar coefficient is even and the coefficient of $S$ odd. This is a unit on

$$
Y^2=(t-c)t(t-1)(t+1).
$$

It is nonconstant. On the branch $S\sim T^3$ choose the sign so the first factor grows like twice the leading term of $U$. As $\deg U=\deg V+3$, the second factor has the same growth in absolute value. Thus the product has a pole.

As in [R4.19–20](../../branches/R-factorial-pell-surfaces.md), the divisor of the unit would make the difference of the two infinities torsion. Set $x=c/t,\ y=cY/t^2$ to obtain a nonsingular cubic

$$
y^2=(x-1)(x-c)(x+c).
$$

The transformation is birational, and the two infinities map to $P=(0,c)$ and $-P$. With the usual point at infinity $O$ as origin their difference represents $2P$. Thus $P$ would be torsion. Equivalently, on a smooth cubic the tangent line and vertical line show $2[P-O]=[2P-O]$ in the degree-zero divisor class group, and distinct points give distinct classes (a function with a single simple pole would make a genus-one curve rational).

Write $c=A/B$ in lowest terms with $B>0$. Scale $x,y$ by $B^2,B^3$, respectively. The resulting integral model has

$$
y^2=x^3+u x^2+v x+w,\qquad
 (u,v,w)=(-B^2,-A^2B^2,A^2B^4),\qquad P=(0,AB^2).
$$

The tangent gives

$$
x(2P)=B^2+A^2/4,\qquad y(2P)=(A/2)(A^2/4-B^2).
$$

For any point $Q$ with $y(Q)\ne0$, writing $x=x(Q)$, the same formula gives

$$
x(2Q)=\frac{(x^2-v)^2-4w(2x+u)}{4y(Q)^2}.
$$

If $v_2(x)<0$, the leading terms in numerator and cubic have strictly lowest valuation, so $v_2(x(2Q))=v_2(x)-2$. Iterating gives infinitely many distinct points. This already applies at $2P$ if $A$ is odd.

If $A=2a$ then $B$ is odd and $y(2P)=a(a^2-B^2)\ne0$ by the excluded vertices. When $a$ is even, $x(2P)$ is odd, $v,w$ even and the numerator at $2P$ odd, so $x(4P)$ has negative valuation. When $a$ is odd, $x(2P)\equiv2\bmod 8$, $8\mid y(2P)$ and $v_2(w)=2$. Now

$$
x(2P)^2-v=(a^2-B^2)^2+8a^2B^2
$$

is divisible by 8. Since $2x(2P)+u$ is odd, the numerator for $x(4P)$ has valuation exactly 4 and its denominator valuation at least 8. Again $P$ has infinite order. This contradiction proves the theorem.

For $t=n+2$ with $n$ a positive integer, each of the five vertices permits a unit greater than one of polynomial size in the full ring of integers of $\mathbb Q(\sqrt{G(t)})$ when $t-c$ is a positive integer square. This is used in the [gap-three exclusion](2026-12-12-regulator-gap.md#6-effective-exclusions-at-distances-three-five-and-six). The classification of substitutions is geometric. It does not say that an arbitrary rational $\lambda$ makes the unit rational, or that all small units after specialization come from a fixed polynomial formula.

**Another gap-five check.** If the second or fourth term of five consecutive factors is square, dropping it leaves three consecutive roots together with a fourth whose distance from their center is 3. This quartic has no nonconstant polynomial unit. Indeed its pullback by $t=\pm3+T^2$ would give just the forbidden unit above. This explains a limitation of the construction at the two interior off-center positions.
