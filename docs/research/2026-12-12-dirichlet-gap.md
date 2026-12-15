# What Dirichlet GRH alone would force in a short pair

**PRO-11. Conditional on [B3.15](../../ai/B3.15.md).** We narrow the use of nonabelian fields in the [bounded-degree argument](2026-12-12-bounded-fields.md). The input here is that every Dirichlet $L$-function has all its zeros in the open critical strip on the critical line. No proof of the input is claimed by this project.

Suppose $n,R$ are integers with $n\ge10^9$, $n+1\le R$, $\log R\le\sqrt n/107$ and

$$
x^2=1+n!,\quad y^2=1+R n!,\qquad x,y\in\mathbb Z_{>0}. \tag{1}
$$

Under Dirichlet GRH the following are necessary.

1. For one of the two ratios $\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$ we have

   $$\gamma_\pm=z^4,\qquad z=\sqrt2\thinspace v,\quad v\in K=\mathbb Q(\sqrt R),\qquad N_{K/\mathbb Q}v=1/2. \tag{2}$$

   In particular **every prime $r\equiv3,5\bmod8$ has even valuation in $R$**.
2. With the cells defined in §2 below, the plus case requires $q$ square, $k$ a fourth power and $\sqrt q\thinspace D+\sqrt k$ square. The minus case requires $p$ square, $\ell$ a fourth power and $\sqrt p\thinspace C+\sqrt\ell$ square.
3. For $R=(n+1)\cdots(n+j)$ and fixed $j$, the valuation constraint alone restricts the starts to a set of natural density zero. At $j=3$, $t=n+2$ must be a multiple of eight or congruent to $\pm1\bmod16$. The exact prime constraint is stronger.
4. For every fixed $\delta>0$ and all sufficiently large $n$, **no pair** of Brown indices $n,n+j$ has

   $$n^\delta\le j\le \frac{\sqrt n}{108\log n}. \tag{3}$$

   Here a prime contradicting the valuation constraint exists for every such $n,j$. Its construction in §3 is unconditional.

The exclusion (3) leaves open bounded gaps and gaps growing more slowly than every power of $n$. Density zero for a restriction on starts is a measure of how often the test on $R$ is available. The project already has a much smaller unconditional count of Brown indices.

## 1. Two tests using abelian fields

In the [bounded-degree proof](2026-12-12-bounded-fields.md) the square and $\mathbb Q(\sqrt2)$ cases of $R$ were excluded unconditionally. Write

$$
M_s=K(\zeta_{2^s}),\qquad
 \sigma(\sqrt R)=-\sqrt R,\quad \sigma(\zeta_{2^s})=\zeta_{2^s}^{-1},
 \qquad F_s=M_s^{\langle\sigma\rangle},\quad
 \mathcal T_s=\lbrace w\in M_s^\times:w\sigma(w)=1\rbrace.
$$

We will use $s=2,4$. For $s=4$ we know unconditionally that neither $\gamma$ is an eighth power in $\mathcal T_4$. For each sign take a maximal extraction $\gamma=z^{2^a}$, $0\le a\le2$, $z\in\mathcal T_4$. Multiply by a root of unity to make $z$ positive. As in §3 of that proof, $z\in K$ or $z\in\sqrt2 K$ since $z^2\in K$ and $z\in K(\sqrt2)$.

When both $z$'s lie in $K$, the quantities $d(z)=2+z+1/z$ are rational. The four fields used in the prime estimate are then subfields of a compositum of a cyclotomic field and rational quadratic fields. Dirichlet GRH suffices for (7) of that proof. Indeed, each such field $H$ is in a cyclotomic field. For an odd prime $p$, the sum $g=\sum_{a\bmod p}(a/p)\zeta_p^a$ has $\bar g=(-1/p)g$ and $g\bar g=p$ by substituting $a=tb$ in the double sum and summing first over $b\ne0$. Use also $i$ and $\sqrt2\in\mathbb Q(\zeta_8)$. Pull back the Galois characters of $H$ to Dirichlet characters by restriction of cyclotomic automorphisms. At a prime away from the modulus with Frobenius of order $f$ in $H$, the character values over the whole dual run over the $f$-th roots of unity, each $[H:\mathbb Q]/f$ times. Thus the product of the Dirichlet Euler factors equals the Dedekind Euler factor for $H$ there. Removing the finitely many other factors changes no zeros or poles in $0<\Re s<1$, and the identity continues from $\Re s>1$. Consequently the contradiction of the bounded-degree proof shows at least one $z$ lies outside $K$.

We also need a smaller base. Suppose **neither** $\gamma$ is a square in $\mathcal T_2$. Repeat the proof there with $M_2=K(i)$, $F_2=\mathbb Q(\sqrt{-R})$, and $a=0$, $z=\gamma$ for both. In the local splitting step a sign is a square of a fourth root of unity, still of relative norm one. The discriminant bounds only improve since the cyclotomic contribution is at most $\log2$, the base degree is 2 instead of 8, and the same two valuations control the two extensions. In particular (5)–(7) and the contradiction in §4 hold with the same upper bounds. Both $d(\gamma)$ are rational, so again Dirichlet GRH suffices. Thus at least one ratio is a square in $\mathcal T_2$. Its positive square root is real and in $K(i)$, hence in $K$ and of norm one.

There cannot be two such ratios. Their quotient is $(\sqrt R+1)/(\sqrt R-1)$, whose $d$ is $4R/(R-1)$. For any square of a norm-one element of $K$, $d$ is a rational square by taking the square of the trace of the root. But $R$ and $R-1$ are coprime and $R$ is nonsquare.

The ratio with a positive norm-one square root in $K$ can have $a=1$ or 2. For the other ratio $a=1$ with $z\in\sqrt2 K$ would imply $d(\gamma)$ is twice a rational square. This is impossible. Indeed $d$ is multiplicative modulo squares on positive norm-one elements of $K$, since $d(w)=(1+w)^2/w$ and $(1+w_1w_2)/((1+w_1)(1+w_2))$ is invariant under conjugation. Thus the remaining $d(\gamma)$ has class $R(R-1)$. This cannot be 2, since coprimality would make $R$ square or twice a square. Nor can that other ratio have $a=2$, since then $z^2\in K$ would already be a norm-one square root. Hence the only $z$ outside $K$ occurs at $a=2$ for the first ratio, proving (2).

Now $N(2v)=2$. For any odd $r$ with odd valuation in $R$, write $2v=u+w\sqrt D$ with $D=\operatorname{sf}(R)$, $u,w\in\mathbb Q$. In $u^2-Dw^2=2$ the two valuations have opposite parity when both are finite. The smaller must be zero, hence $u$ is a unit at $r$ and $Dw^2$ vanishes modulo $r$. Thus 2 is a square modulo $r$, as claimed.

## 2. Additional restrictions on the cells

Use the notation of [the cross-factor identities](2026-12-12-cross-factors.md),

$$
(x-1)/2=AB,\quad (x+1)/2=CD,\quad (y-1)/2=pAC,\quad(y+1)/2=qBD,\qquad pq=R,
$$

$$
k=qD^2-pA^2,\quad\ell=pC^2-qB^2,\qquad k\ell=R-1 .
$$

Substitution gives $d(\gamma_+)=4qD^2/k$ and $d(\gamma_-)=4pC^2/\ell$. For example $Rx+R-1-y=2qD(pC-B)=2q\ell D^2$. In the plus case of (2) we have $q=Q^2$, $k=Z^2$ by coprimality, and the positive square root $z^2$ of $\gamma_+$ has trace $2QD/Z$. Since $z\in\sqrt2 K$ and $\sigma(z)=1/z$, the square of $z+1/z$ is twice a rational square. Therefore $1+QD/Z$ is a rational square. Now $k$ is coprime to $qD$ by $k=qD^2-pA^2$ and $\gcd(qD,pA)=1$. Thus the reduced fraction $(Z+QD)/Z$ has square numerator and denominator. For the minus ratio exchange $q,D,k$ with $p,C,\ell$ in this argument, using $\gcd(pC,qB)=1$.

For $R=(n+1)\cdots(n+j)$, fix $j$ and take primes $r>j$, $r\equiv3\bmod8$. Each such $r$ forbids $j(r-1)$ distinct starts modulo $r^2$ from exact valuation one. The Chinese remainder theorem bounds the upper density by the product of $1-j(r-1)/r^2$ over any finite set of those primes. The product tends to zero since the sum of their reciprocals diverges, for example by the lower bound of Ramaré and Rumely, Theorem 1 at modulus 8, and partial summation. At $j=3$ each odd prime occurs in at most one term. Each of the three odd parts must be $\pm1\bmod8$, since every prime $3$ or $5\bmod8$ occurs to even exponent. If $t$ is even, $t-1,t+1$ force $8\mid t$. Otherwise $t\equiv1$ or $-1\bmod8$ and respectively $(t+1)/2$ or $(t-1)/2$ must be $\pm1\bmod8$, giving the stated condition modulo 16.

## 3. Finding an odd valuation uniformly in growing intervals

We prove the following unconditionally. For fixed $0<\delta<1/2$, all sufficiently large $n$ and **every integer** $n^\delta\le j\le\sqrt n$, there are $\gg_\delta j/\log j$ primes

$$
3j/4<r\le4j/5,\quad r\equiv3\bmod8,\qquad v_r((n+j)!/n!)=1 . \tag{4}
$$

This suffices for (3).

Write $I=(3j/4,4j/5]$. The sum of $\log r$ over primes of the specified class in $I$ is $\gg j$, using the relative error $.023269$ in Ramaré and Rumely's Theorem 1. We need the following special case of the [prime oscillation argument](2026-12-12-cross-factors.md). For fixed $b\ge1$ with $n/j^b\ge j^{1/2}$, the fractional parts $\lbrace n/r^b\rbrace$ are equidistributed in this weighted list, uniformly in the indicated $j$. For any fixed nonzero integer frequency $h$ the log-weighted sum of $\exp(2\pi i h n/r^b)$ is $o(j)$. Here are the details of the transfer.

Use the single term $f(x)=h n/x^b$ in the derivative proof there, with scale $j$ and parameter $T=n/j^b\in[n^{\delta/2},n]$. There is no need to remove neighborhoods of reciprocal integers since we have imposed the power lower bound on $T$ directly. On a dyadic box $u\asymp U,v\asymp V,UV\asymp j$, the derivatives of positive order $k$ in $u$ have magnitude comparable to $TU^{-k}$ for $f(uv)$, and to $T|v-w|U^{-k}/V$ for $f(uv)-f(uw)$, with constant signs. For short convolutions in Vaughan's identity the class of $uv\bmod8$ is imposed by splitting $u$ modulo 8, which preserves the derivative bounds on the rescaled interval. In the long boxes use the four character expansion of the class indicator on the odd residues, absorbing each multiplicative weight into the coefficients. Take the short cutoff $j^{1/4}$, so the variable of summation in the short terms has scale $\gg j^{1/2}$, and both variables in the long boxes have scale $\gg j^{1/4}$. The near pairs $|v-w|\le Vn^{-\delta/8}$ and diagonal in Cauchy–Schwarz cost a power saving by proportion, and all other derivative parameters are $\gg n^{3\delta/8}$. The same fixed number of differencings, chosen in terms of $\delta$, then gives a power saving as proved in that argument. Approximating an interval indicator from above and below by continuous functions and then by trigonometric polynomials gives the equidistribution assertion.

For $b=1$ restrict to primes with $\lbrace n/r\rbrace<1/2$. This leaves half the weight up to $o(j)$. Since $5/4\le j/r<4/3$, exactly one multiple of $r$ occurs. A second power can spoil exact valuation only if a multiple of $r^2$ occurs. If $n/j^2\ge j^{1/2}$ this requires $\lbrace n/r^2\rbrace\ge 1-2/j$ for large $j$. The equidistribution just proved for $b=2$ bounds the exceptional weight by $o(j)$ by first enclosing that moving interval in any fixed final interval. If $n/j^2< j^{1/2}$, write such a multiple as $m r^2$ with $m\ll j^{1/2}$. For each $m$ the allowable interval for $r$ has length at most $j/(2\sqrt{mn})\le1$. This costs $O(j^{1/2}\log j)=o(j)$ weight. This proves (4). In particular there is no need to prove joint independence of the two fractional parts.

## Sources and scope

The abelian argument reuses the explicit [prime-ideal estimate and discriminant proof](2026-12-12-bounded-fields.md#4-counting-the-two-quadratic-extensions) from L. Grenié and G. Molteni (2016), [Explicit smoothed prime ideals theorems under GRH](https://doi.org/10.1090/mcom3039), *Mathematics of Computation* 85, 1875–1899, Theorem 1.1. The progression estimates are from O. Ramaré and R. Rumely (1996), [Primes in arithmetic progressions](https://doi.org/10.1090/S0025-5718-96-00669-2), *Mathematics of Computation* 65, 397–425, [Theorem 1](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2). The explicit estimate for the radical fields is used only when their Galois characters come from Dirichlet characters.

The prime condition leaves genuine test cases. At $t=8$, $R=504=2^3\cdot3^2\cdot7$, it holds while $6!+1=721$ is not a square. This small control illustrates only the valuation filter, not the occurrence of (2). The unresolved step is to eliminate (2) or to control the remaining nonabelian prime estimate without assuming it.
