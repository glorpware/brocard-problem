# How far can internal congruence data go?

The [ray test](2026-12-11-ray-profiles.md) uses the actual quadratic field. This control keeps the local algebras, the internal valuations and the conductor, but varies the field and the height. The distinction matters because a full set of simultaneous **relative** ray data at internal primes can be identical even when the answer to the square test changes.

## Statement

Let $n\ge6$, $F=n!=Ds^2$ with $D>1$ squarefree, and $P=\prod_{p\le n}p$. Fix a positive integer $r$, signs $\sigma_p=\pm1$ at every prime $p\le n$, and take $q=1$ or any prime $q>n$.

There are infinitely many distinct squarefree $D'>1$ with

$$
D'\equiv D\bmod P^r,\qquad v_p(D')=v_p(D),\qquad
 D'/D\in(\mathbb Z_p^\times)^2\quad(p\le n),
$$

such that the generator above one of the totally positive units in the maximal order of $\mathbb Q(\sqrt{D'})$ is

$$
\eta'=m+qs\sqrt{D'},\qquad m>0,\quad
 m\equiv\sigma_p\bmod p\ (p\le n\text{ odd}),\quad
 m\equiv\sigma_2\bmod4 .
$$

Thus $F'=D's^2$ has the factorial valuations at all $p\le n$, conductor $s$ relative to $\mathbb Z[\sqrt{D'}]$ and the same absolute conductor as $\mathbb Z[\sqrt F]$ relative to its maximal order. The least positive norm-one unit above one in $\mathbb Z[\sqrt{F'}]$ has coefficient $B=q$. In particular $F'+1$ is square for $q=1$ and nonsquare for any of the other choices. With fixed signs, all simultaneous finite images of the totally positive unit group supported on $p\le n$ coincide as subgroups under the identifications below. This includes every ratio of a narrow ray number to its base narrow class number at such moduli, and every internal scalar rank. No equality of absolute narrow class numbers is required.

## Construction

At each $p\le n$ prescribe

$$
m^2\equiv1+q^2 F\bmod p^{v_p(F)+r+3}
$$

with the indicated sign. At odd $p$ lift the simple roots. At 2, $v_2(F)\ge4$ and both signs modulo 4 lift because a 2-adic unit congruent to 1 modulo 8 is a square. Explicitly at precision $2^k$, $k\ge3$, adding $2^{k-1}$ to an odd representative toggles the next bit of the square while preserving previous square bits and the residue modulo 4. For $q>1$ impose also $m\equiv1+q^2\bmod q^3$. The Chinese remainder theorem gives an arithmetic progression of positive $m$ with fixed step $M$. For $m>1$,

$$
D'=(m^2-1)/(q^2s^2)
$$

is a positive integer, prime to $q$ when $q>1$, and $v_p(D'-D)\ge v_p(D)+r+3$ at every $p\le n$. This gives the local congruences, valuations and squareclasses. The absolute conductor is unchanged since $D'$ and $D$ agree modulo 8.

For any prime $\ell>n$ distinct from $q$, $\ell^2\mid D'$ exactly when $m\equiv\pm1\bmod\ell^2$. Among the first $T$ progression terms this removes at most $2T/\ell^2+2$. Only $\ell\le\sqrt{m_{\max}+1}$ matter since an odd square divides a single neighbor. With $m_{\max}=O_M(T)$ for the fixed progression, at most

$$
2T\sum_{j>n}1/j^2+O_M(\sqrt T)\le 2T/n+O_M(\sqrt T)
$$

terms are removed. A positive proportion remain with $D'$ squarefree and tending to infinity. No assumption on general squarefree polynomial values enters.

The displayed $\eta'$ is integral, of norm one and totally positive. Every totally positive unit $\xi>1$ of the maximal order has $\xi-\xi^{-1}=b\sqrt{D'}$ for an integer $b\ge1$, so $\xi>\sqrt{D'}$. Any proper power above one exceeds $D'$, whereas $\eta'<2m<D'$ eventually. This proves primitivity in the maximal order. The unit also belongs to $\mathbb Z[\sqrt{F'}]$ and hence generates the positive subgroup there. A unit of coefficient one at $q>1$ would be smaller, since $\sqrt{1+y^2 F'}+y\sqrt{F'}$ increases with positive $y$.

## Identical internal subgroup data

Choose $u_p\in\mathbb Z_p^\times$ with $D'=Du_p^2$ and identify local algebras by $\sqrt{D'}\mapsto u_p\sqrt D$. This preserves maximal integral orders since integrality is intrinsic. For $p\le n$ put $w=v_p(s)$. For $k\ge w$ let $U_p(k)$ consist of

$$
A+y\sqrt D,\qquad A,y\in\mathbb Z_p,\quad A^2-Dy^2=1,\quad y\in p^k\mathbb Z_p,
$$

with $A\equiv1\bmod p$ for odd $p$ and $A\equiv1\bmod4$ for $p=2$. These form a group by the multiplication law since $2w+v_p(D)=v_p(F)\ge1$ and $v_2(F)\ge4$. For each $y\in p^k\mathbb Z_p$ there is exactly one $A$ of the required sign. At odd primes use simple lifting. At 2 the square criterion gives existence and the two roots are negatives with opposite signs modulo 4. Coordinates are unique also at a split prime.

For every $j\ge1$ the index $[U_p(w):U_p(w+j)]$ equals $p^j$. The coefficient of the quotient of two pairs $(A,y),(C,z)$ in the larger group is $yC-zA$. Now

$$
C-A=D(z-y)(z+y)/(A+C)
$$

where $v_p(A+C)=0$ at odd $p$ and 1 at 2. In $(y-z)A+y(C-A)$ the second term has valuation strictly larger than $v_p(y-z)$ for $y\ne z$. Thus the quotient belongs to the smaller group exactly when $y\equiv z\bmod p^{w+j}$, giving the index.

The image $g_p=\sigma_p\eta'$ belongs to $U_p(w)$ with coefficient valuation $w$. When the coefficient of an element has valuation $k$, the coefficient in its $p$-th power has valuation $k+1$. At 2 this coefficient is $2Ay$. For odd $p$, divide by $y$. The first term is $pA^{p-1}$, the interior terms contain both $p$ and $Dy^2$, and the last is $(Dy^2)^{(p-1)/2}$. The last term has valuation at least two by $p\ge5$ or by $v_3(F)\ge2$ when $p=3$. Hence $g_p$ generates the quotient of order $p^j$.

Compare two choices of $D',q$ with the same $n$ and signs. At each internal prime the two generators of this quotient differ by an exponent $k_p$ prime to $p$. Take one positive $k$ congruent to $k_p\bmod p^j$ simultaneously. It is odd by the condition at 2. Raising one $\eta'$ to $k$ matches the other in every quotient, with the original signs intact. As $j$ grows the groups $U_p(w+j)$ lie inside arbitrarily deep congruence neighborhoods of 1, since $(A-1)(A+1)=Dy^2$ gives $v_p(A-1)\ge2(w+j)+v_p(D)-1$. Reverse the comparison for equality of the image subgroups in every simultaneous finite quotient. The exponent may vary with the precision.

By [Kopp and Lagarias, Corollary 6.7](https://arxiv.org/pdf/2212.09177v3#page=34), [full citation](2026-12-11-ray-profiles.md), each relative ray number is the residue unit group size divided by the image subgroup size. The internal projective orders and relative conductor indices agree by taking scalar quotients. The local identifications also preserve every order $\mathbb Z_p+p^a\mathcal O_p$ and $\mathbb Z_p+p^a\mathbb Z_p\sqrt D$. The cyclic subgroup generated in each finite quotient is the same, so the orbit decomposition under multiplication is the same, even if the generator changes.

## What this rules out

[Earlier packing controls](brown-packing-continuation-2026-12-11.md) §4 retain the internal factorial profile while the fundamental coefficient can be a large prime. W4.11 discusses arbitrary signs for unrestricted multipliers. Here both $B=1$ and arbitrary outside primes $B=q$ occur with identical simultaneous restricted unit subgroups. The squarefree kernel changes outside the internal primes. The argument does not say that the labels of the actual factorial fields are arbitrary.
