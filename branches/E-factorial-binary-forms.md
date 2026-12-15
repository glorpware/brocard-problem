# Coupled square and cube equations with factorial divisibility

Let $a,b,c,d$ be positive integers with $\gcd(a,b)=1$ and $n!\mid b$.
Consider the two equations

$$
a^2-6b^2=c^2,\qquad a^2+6b^2=d^k.
$$

| Exponent | Conclusion |
| --- | --- |
| $k=2$ | For every $n$ there are infinitely many solutions, unconditionally. Under ordinary abc, for each $A>0$ all solutions at sufficiently large $n$ satisfy $\max(a^2,b^2)>(n!)^A$. |
| $k\ge3$ | Under ordinary abc there are only finitely many tuples $(n,a,b,c,d,k)$ across all exponents together. For each fixed $k\ge3$, finiteness also follows unconditionally by descent. |

Both rows concern the same four linear forms in $U=a^2$, $V=b^2$. The change of exponent determines how large the product of the distinct primes in those four values can be. An elliptic curve constructs solutions in the first row. All conditional statements below assume ordinary integer abc over $\mathbb Q$, in the form used in E1.1. They require no specified value of an abc constant.

**Constructive follow-up for the fixed four-square system.**
[E6](E-factorial-elliptic-denominators.md) gives all primitive positive tuples,
an exact index period for $n!\mid b$, and a stronger unconditional height
barrier. This uses the full Mordell–Weil group of the specific curve
$y^2=x^3-36x$; the general binary-form result below retains its abc hypothesis.

### E1.18 A radical inequality with the small-prime factors retained

**Plain statement:** Fix nonconstant homogeneous forms $F_i\in\mathbb Z[X,Y]$ of degrees $d_i$. Suppose their product $G$ has degree $D\ge3$ and no repeated linear factor over $\overline{\mathbb Q}$. Take coprime integers $u,v$ with $G(u,v)\ne0$, let $H=\max(|u|,|v|)$, and fix an index $n\ge0$. For each form choose an integer $k_i\ge2$. Assume every prime $p>n$ dividing $F_i(u,v)$ occurs in that value to exponent at least $k_i$.

Write $S_i$ for the positive part of $|F_i(u,v)|$ supported on primes at most $n$, including their full multiplicities. Set

$$
\delta=D-2-\sum_i\frac{d_i}{k_i}.
$$

Under abc, for every $\eta>0$,

$$
H^{\delta-\eta}\prod_i S_i^{1/k_i}\le C_{\eta,\mathbf F}\thinspace4^n.\tag{1}
$$

The constant is independent of the coordinates, index and exponent labels.

**Proof idea:** Granville's Theorem 5 gives $H^{D-2-\eta}\ll_{\eta,G}\operatorname{rad}(|G(u,v)|)$ under ordinary abc. Its hypotheses concern the roots of the fixed binary form and primitivity of the pair. It permits roots at infinity. For each $i$ the product of the large prime divisors of $F_i(u,v)$ is at most $(|F_i(u,v)|/S_i)^{1/k_i}$. Small primes cost at most $\prod_{p\le n}p\le4^n$ in total, even when a prime divides several values. Finally $|F_i(u,v)|\le C_i H^{d_i}$, with $C_i$ the sum of the absolute coefficients. Inserting these estimates gives (1), uniformly since $C_i^{1/k_i}\le C_i$. [Granville, Theorem 5, p. 994 and proof on p. 999](https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf#page=4)

### E1.19 Finiteness and height at the boundary

**Plain statement:** Impose $n!\mid |G(u,v)|$ in E1.18. If $\delta>0$, there are only finitely many triples $(n,u,v)$ across all eligible choices of the $k_i$. If $\delta=0$, for every $A>0$ there is $N_{A,\mathbf F}$ such that $H>(n!)^A$ for all eligible points with $n\ge N_{A,\mathbf F}$.

**Proof idea:** Repeat the label $k_i$ exactly $d_i$ times. There are then $D$ labels, and $\delta=D-2-\sum 1/k$ over these labels. Every positive value of $\delta$ is at least $1/42$. For $D\ge5$, $\delta\ge D/2-2\ge1/2$. For $D=4$, increasing any one of four twos gives $\delta\ge1/6$. For $D=3$, order the labels $p\le q\le r$. If $p\ge3$, a positive defect is at least $1-1/3-1/3-1/4=1/12$. If $p=2$, the first positive possibilities at $q=3$ and $q=4$ are $r=7$ and $r=5$ respectively. For $q\ge5$ the reciprocal sum is at most $1/2+2/5$, and $q=2$ gives no positive defect. The least positive value is therefore attained at $(2,3,7)$.

Take $\eta=1/84$ in (1). Dropping the factors $S_i^{1/k_i}\ge1$ gives $H\le (C4^n)^{84}$, while $n!\le |G(u,v)|\ll_{\mathbf F}H^D$. A factorial eventually exceeds every fixed exponential. Hence $n$ is bounded, then $H$ is bounded, which gives a finite set of integer coordinates. The conclusion counts projected triples because labels can be unrestricted when a value has no prime factor above $n$.

The zero-defect lists, by the same ordering, are $(2,3,6)$, $(2,4,4)$, $(3,3,3)$ and $(2,2,2,2)$. In particular every $k_i\le6$. All prime factors of $n!$ are at most $n$, so $n!\mid\prod_i S_i$, and (1) gives $(n!)^{1/6}\le C_{\eta,\mathbf F}4^n H^\eta$. Given $A>0$, choose $0<\eta<1/(6A)$. A point with $H\le(n!)^A$ would satisfy $(n!)^{1/6-A\eta}\le C_{\eta,\mathbf F}4^n$, which fails for all sufficiently large $n$. E1.21 constructs points for every factorial index in a zero-defect system.

**Brocard specialization.** Take $G=XY(X+Y)$ at $(u,v)=(n!,1)$ with labels $(5,5,2)$. If $n!+1=m^2$, the prime multiplicity condition holds at every $p>n$ and $\delta=1/10$. The finiteness clause recovers E1.1. More generally the signature criterion connects to Darmon and Granville's fixed-coefficient generalized Fermat theorem. Here the factorial divisibility condition varies with $n$, and the prime multiplicity condition is imposed only above $n$. [Darmon and Granville, Theorem 2 and §5.2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

### E1.20 A square and a higher power on the same four linear forms

**Plain statement:** Under abc, the system $a^2-6b^2=c^2$, $a^2+6b^2=d^k$, $\gcd(a,b)=1$, $n!\mid b$ has only finitely many positive solutions and factorial indices in total as $k$ ranges over all integers $k\ge3$. The same uniform finiteness holds for the moving-coefficient family

$$
a^2-6(n!)b^2=c^2,\qquad a^2+6(n!)b^2=d^k,\qquad \gcd(a,n!b)=1,\quad k\ge3,
$$

without a separate divisibility condition on $b$.

**Proof idea:** Apply E1.19 to the four distinct forms $U,V,U-6V,U+6V$, with labels $(2,2,2,k)$. In the first family take $(U,V)=(a^2,b^2)$, and in the second take $(a^2,n!b^2)$. Both pairs are primitive, and the product of the forms is divisible by $n!$. In the second case every prime above $n$ dividing $V$ has even valuation. The defect is $1/2-1/k\ge1/6$. Finitely many projected triples $(n,U,V)$ remain. For each, $d^k=U+6V>1$ implies $d\ge2$ and $k\le\log_2(U+6V)$, and the positive roots are then determined.

For the first family and **each fixed** $k\ge3$ one can remove abc. Write $(a-c)/b=u/v$ in lowest positive terms. The first equation gives $(a+c)/b=6v/u$, hence $a/b=(u^2+6v^2)/(2uv)$. Set $L=\gcd(u^2+6v^2,2uv)$, which divides $12$ because $\gcd(u,v)=1$. Primitivity gives $a=(u^2+6v^2)/L$, $b=2uv/L$. The second equation becomes

$$
(Ld)^k=L^{k-2}(u^4+36u^2v^2+36v^4).
$$

The quartic has four simple projective roots. At finite points its derivative vanishes only at $u/v=0$ or $(u/v)^2=-18$, where its dehomogenization takes values $36$ and $-288$. Its leading coefficient is one. For each $L\mid12$ the form on the right is fixed, the solution is proper since $u,v$ are coprime, and $2/4+1/k<1$. Darmon and Granville's Proposition 2.1 gives finitely many such solutions unconditionally. Each resulting $b$ admits finitely many $n$ with $n!\mid b$. This descent fixes the exponent before applying the theorem. [Darmon and Granville, Proposition 2.1, p. 523](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=11)

For this particular set of four forms the needed radical bound also follows directly from one ordinary abc triple. Put $S=U^2+36V^2$, $G=UV(U-6V)(U+6V)$ and $H=\max(|U|,|V|)$. The identity

$$
(U^2-36V^2)^2+(12UV)^2=S^2
$$

has nonzero terms. Its common divisor is at most $432^2$, since $\gcd(S,V)=1$, $\gcd(S,U)\mid36$ and hence $\gcd(S,12UV)\le432$. After dividing by the common divisor, the radical of the resulting triple is at most $6\operatorname{rad}(|G|)S$. For $0<\varepsilon<1$ ordinary abc gives

$$
\operatorname{rad}(|G|)\gg_\varepsilon S^{2/(1+\varepsilon)-1} \ge H^{4/(1+\varepsilon)-2}
$$

where $S\ge H^2$. Given $0<\eta<2$, taking $\varepsilon\le\eta/(4-\eta)$ yields the required exponent $2-\eta$. The use of primitivity to control the common divisor is essential. Without it for $k=3$ the substitution $(a,b,c,d)\mapsto(t^3a,t^3b,t^3c,t^2d)$ preserves both equations, and can insert arbitrary divisibility whenever an initial solution exists.

### E1.21 The four-square boundary is attained

**Plain statement:** For every integer $M\ge1$ there are infinitely many positive coprime pairs $(a,b)$ with $M\mid b$ for which both $a^2-6b^2$ and $a^2+6b^2$ are squares. This existence theorem is unconditional. Taking $M=n!$, E1.19 further shows under abc that their heights $\max(a^2,b^2)$ eventually exceed every fixed power of $n!$, uniformly over the pairs.

**Proof idea:** Use the rational elliptic curve

$$
E:\quad y^2=x(x-6)(x+6).
$$

The point $P=(12,36)$ has infinite order. The tangent formula gives $x(2P)=25/4$, while Lutz–Nagell makes the coordinates of a finite affine torsion point integral on this model. For a nontorsion point $Q$ and any root $e\in\lbrace0,6,-6\rbrace$, denote the other roots by $e',e''$. Doubling gives

$$
x(2Q)-e=\left(\frac{(x(Q)-e)^2-(e-e')(e-e'')}{2y(Q)}\right)^2.\tag{2}
$$

Indeed, after translating $t=x-e$ the cubic is $t^3+A t^2+B t$ with $B=(e-e')(e-e'')$. The tangent slope is $(3t^2+2At+B)/(2y)$, and the translated doubled coordinate is its square minus $A+2t$. Clearing denominators gives (2). All three values are positive because a multiple of $P$ cannot be a point of order two. [Milne, *Elliptic Curves*, Chapter II, doubling and Theorem 5.1](https://www.jmilne.org/math/Books/ectext6.pdf#page=72)

It remains to prescribe **the same multiple** at every $p\mid M$. The finite product of the groups $E(\mathbb Q_p)$ over these primes is compact, including at $p=2,3$. In this product a subsequence $j_i(2P)$ converges. Taking the indices strictly increasing, the positive differences $j_{2i}-j_i\ge i$ yield multiples of $2P$ tending to the identity $O$ in every factor. The function $x$ has a pole at $O$, so eventually $v_p(x)\le-2v_p(M)$ for each $p\mid M$. For example in the chart $t=X/Y$, $w=Z/Y$ at $O$, the equation is $w(1+36tw)=t^3$, so $x=t/w$ has a double pole. For $M=1$ any positive multiple of $2P$ suffices. [Milne, Chapter II, Theorem 4.1 and its proof](https://www.jmilne.org/math/Books/ectext6.pdf#page=70)

Write the coordinate of any such multiple as $x=a^2/b^2$ in lowest terms, using (2) with $e=0$ and choosing $a,b>0$. The valuation bounds give $M\mid b$. Formula (2) with $e=\pm6$ gives $a^2\pm6b^2$ as squares in $\mathbb Q$ and hence as integer squares. Infinitely many of the multiples are distinct, and at most two points have the same affine $x$ coordinate. This proves the existence assertion. The labels are now $(2,2,2,2)$, of defect zero, so E1.19 applies to their heights. One may take $n!\mid b$ as large as desired without violating primitivity.

**Verification.** The four results are written proofs with independent AI referee review. Lean 4.24.0 separately checks the three polynomial identities used in the direct abc argument and the doubling formula. The analytic height bounds, the descent and the elliptic existence theorem retain written-proof status. [Lean identities and axiom checks](../lean/FactorialPencilIdentities.lean)
