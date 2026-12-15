# Exact extension at one odd cycle and arbitrarily many powers of two

GPT-6, December 2026. A precise, unconditional connection. This note uses the modular congruences V5.2, the subgroup formulation V5.14 and the lattice comparison proved in V5.15. All other arguments are included.

## What extends to the whole alternating group

Let $n\ge4$, $N=n!/2$, $m\in\mathbb Z$, and prescribe a sign $\epsilon_p\in\lbrace-1,1\rbrace$ at all nonidentity $p$-elements for each prime $p\le n$, with $m\equiv\epsilon_p$ modulo the full $p$-part of $N$. Put $\alpha=\epsilon_2$. For **each** odd prime $q\le n-4$ of opposite sign take $d=n-q$, $\beta=\epsilon_q=-\alpha$, and choose $k=k_q\in\lbrace1,2,\ldots,\infty\rbrace$. Let $J=J_{d,k}$ consist of the **even** cycle types $\lambda$ on $d$ letters with parts among $1,2,4,\ldots,2^k$, including the identity $0=(1^d)$. For $k=\infty$ allow all powers of two. At type $\lambda$ with a disjoint $q$-cycle attached write $h_\lambda$ for the desired trace, with $h_0=\beta$.

The following test is necessary for **every** complex virtual character of $A_n$ with degree $m$ and the prescribed prime-power traces. Moreover any tables passing it can be extended **simultaneously for all $q$** by the character of one virtual $A_n$-set of cardinality $m$ having the prescribed mark at every nontrivial subgroup of common sign.

Use independent formal variables $p_j$ of weight $j$ and define

$$
\sum_{j\ge0} h_j^{\rm sym} t^j
 =\exp\left(\sum_{j\ge1}p_j t^j/j\right)
 =\prod_{j\ge1}(1-u_jt^j)^{-1},\qquad
 \mathcal L=\mathbb Z[h_1^{\rm sym},h_2^{\rm sym},\ldots]=\mathbb Z[u_1,u_2,\ldots].
$$

The equality holds because $h_j^{\rm sym}$ is $u_j$ plus an integral polynomial in earlier variables. Logarithms give $p_j=\sum_{l\mid j} l u_l^{j/l}$. Write $p_\lambda$ for the product of power sums at all the parts. Let $\mathcal D_{d,k}$ consist of the homogeneous integral symmetric functions $F=\sum_{\lambda\in J} c_\lambda p_\lambda\in\mathcal L$ supported on $J$. Their coefficients have denominators powers of two, as proved below. The test is

$$
h_\lambda\in\mathbb Z,\qquad h_\lambda\equiv\alpha\pmod q\quad(\lambda\ne0),\qquad
 \sum_{\lambda\in J} c_\lambda h_\lambda\in\mathbb Z\quad(F\in\mathcal D_{d,k}).\tag{1}
$$

In particular at $k=1$ the minimum possible largest absolute mixed trace on these types in the **whole alternating group** is exactly $B_{\lfloor d/4\rfloor}(q)$ of V5.15. Thus the finite subgroup optimization there loses nothing for this set of types. This does not require bounded traces on the other mixed types.

## Integral symmetric functions and restrictions

Here are details on the lattice being used. For $\lambda=(1^{a_1}2^{a_2}\cdots)$ put $z_\lambda=\prod j^{a_j}a_j!$. On weight $b$ the coefficient vector $c$ of an element of $\mathcal L$ gives the virtual permutation character on $S_b$ with trace $z_\lambda c_\lambda$ at cycle type $\lambda$. In fact it gives a virtual set with the same mark formula for the orbit partition of any subgroup. For a product of the $h_j^{\rm sym}$ take ordered partitions into blocks of the indicated sizes. The blocks must be unions of orbits, and expanding the exponential gives the count since the factorial ratios count assignments of equal-sized orbits to blocks.

A rational vector $v$ on a subset of the partitions of $b$ extends to these marks if and only if $c\cdot v\in\mathbb Z$ for every integral symmetric function supported on that subset. To see the full-lattice assertion, the pairing in which the $p_\lambda$ are orthogonal with squared norms $z_\lambda$ makes $\mathcal L$ self-dual. Indeed set $p_j=\sum_{i=1}^b y_i^j$. The elementary symmetric functions generate the integral symmetric polynomials freely by subtracting the largest lexicographic monomial and its orbit via products of elementary functions. More explicitly a decreasing exponent vector $\mu$ is the leading exponent of $\prod_i e_i^{\mu_i-\mu_{i+1}}$ with coefficient one. This proves both generation and independence. Since $\sum_j h_j^{\rm sym}t^j=\prod_i(1-y_it)^{-1}$, the products of complete functions are also an integral basis in weight $b$. Pairing any $F$ with $\prod_{i=1}^b\sum_{j\ge0} h_j^{\rm sym} t_i^j$ gives $F(t_1,\ldots,t_b)$ by the exponential expansion. Thus the basis dual to products of complete functions consists of the monomial symmetric functions, another integral basis. This proves the full-lattice assertion. Projection of the mark lattice onto a subset is a full integral lattice there. Its dual consists exactly of the coefficient vectors with zero extension belonging to the full dual, proving the restriction assertion by double duality.

Any family of partitions closed under replacing a part $j$ by $j/l$ parts of size $l$ for $l\mid j$ has the following useful property. The elements of $\mathcal L$ supported there have integral basis $u_\lambda=\prod_{j\in\lambda} u_j$ for $\lambda$ in the family. Indeed the formula for $p_j$ gives a triangular basis change in either direction over $\mathbb Q$ within the family, and the $u_\lambda$ on all partitions are an integral basis of $\mathcal L$. In particular this applies to all types with parts powers of two through $2^k$, **before** imposing parity. The coefficients in their $u_\lambda$ have only powers of two in the denominator by the same recursion. Passing to the even subset proves the assertion about $\mathcal D_{d,k}$.

## Why all these tests are necessary on $A_n$

One parity issue arises here. Restricting the virtual character associated to $F\in\mathcal D_{d,k}$ from $S_d$ to $A_d$ and **dividing by two** still gives a virtual character. We include the proof.

In any $S_d$, consider the involution of the irreducible characters given by multiplying by the sign. Its number of fixed characters equals the trace of this linear operator on class functions, the number of even types minus the number of odd types. This equals the number of partitions into distinct odd parts, since the generating function for that difference is

$$
\prod_{j\ {\rm odd}}(1-t^j)^{-1}\prod_{j\ {\rm even}}(1+t^j)^{-1}
 =\prod_{j\ {\rm odd}}(1+t^j).
$$

All $S_d$ character values are integers: eigenvalues on an element of order $b$ are $b$-th roots of unity and the element is conjugate to each power coprime to $b$, so the trace is a rational algebraic integer. Let $A$ be the square table on the fixed characters and the types with distinct odd parts. Column orthogonality gives $A^{\mathsf T}A\equiv I\pmod2$. Indeed these are even permutations, nonfixed pairs contribute twice the same product, and $z_\lambda$ is odd for every such column. For completeness, column orthogonality follows from orthonormality of irreducibles and the fact they span class functions. The first is obtained by averaging equivariant maps, the second by acting on the regular representation with a central group-algebra element orthogonal to the irreducibles.

The character of $F$ is unchanged by multiplying by sign, and vanishes on all distinct-odd types because $d\ge4$ and no such type is a $2$-element. Its nonfixed multiplicities therefore occur in equal pairs, and the fixed multiplicities must be even by the invertibility of $A^{\mathsf T}$ modulo two. On restriction each pair gives two copies of the same character. This proves the division assertion.

Now take a $q$-cycle $\tau$ on the other letters. For any nonidentity even $2$-element $g\in S_d$, the products $g\tau^j$ for $1\le j<q$ and permutations of the same type form one $A_n$ class, since a cycle of even length in $g$ supplies an odd centralizer element. For $g=1$ the traces are prescribed. Decompose a virtual character on $A_d\times\langle\tau\rangle$ into $\tau$-eigenspaces. On all these $g$ the traces of $g$ on the nontrivial eigenspaces are equal by finite Fourier inversion. If $\theta_0,\theta_1$ denote the virtual $A_d$-characters on the trivial eigenspace and on one fixed nontrivial eigenspace, the desired $h$ agrees there with $\theta_0-\theta_1$, and the trace at $g$ alone differs from $h$ by $q\theta_1(g)$. These quantities are rational algebraic integers. Indeed the full traces at $g\tau^j$ and $g$ are rational by conjugacy to powers coprime to the order, using the odd centralizer or the pure trace conditions, and Fourier inversion gives rationality on the selected eigenspaces. This yields the first two conditions in (1). Pairing $\theta_0-\theta_1$ on $A_d$ with half the restriction of the character of $F$ gives the last condition, because the normalization doubles on the even types and the factor $1/2$ cancels it.

## Why the same tests suffice simultaneously

Choose $m'=m$ or $m+N$ so that $m'\equiv\alpha$ modulo the full $2$-part of $n!$. Exactly one choice does this, and the odd congruences are unchanged. Work first on $S_n$ and prescribe $m'$ at the identity and the common sign at every nonidentity type whose parts involve primes of only one sign. In addition prescribe the mixed entries in (1), with no demand on any other type.

A function supported on the identity and common-sign types pairs integrally with the indicated data whenever it belongs to $\mathcal L$. Indeed this family is closed under the divisor replacements above, so test its $u_\lambda$. For $\lambda$ nonidentity of sign $e$, all the nonidentity terms have sign $e$, and the pairing is

$$
e\thinspace u_\lambda(1,1,\ldots)+(m'-e)[p_1^n]u_\lambda,
$$

where evaluation puts all $p_j=1$. The first term is integral by recursion ($u_1=1$ and all higher $u_j=0$ there). The denominator in the second divides $n!$ by the mark formula and uses only primes in $\lambda$ by the recursion. The congruences give integrality. The identity basis term is immediate.

An arbitrary integral symmetric function supported on the enlarged list can be expanded as a common-sign part plus

$$
\sum_q u_q F_q,\qquad F_q\in\mathcal D_{n-q,k_q}.\tag{2}
$$

To verify this first forget the evenness requirement on the $2$-part of the mixed types. The larger family is closed under divisor replacement, and the mixed basis elements are products of a single $u_q$ with $u_\mu$ on the allowed powers of two. Thus each $F_q$ is integral and supported on the allowed $2$-types before parity. Since $u_q=(p_q-p_1^q)/q$, a forbidden odd $2$-type multiplied by $p_q$ could arise only from this particular $F_q$ and cannot cancel with any other part of the expansion. Its coefficient is therefore zero. This proves (2), allowing the identity term of $F_q$ even though it produces only common-sign and identity types.

At $d=n-q$ let $f$ be $m'$ on the identity and $\alpha$ on nonidentity $2$-types. Its pairing with $F_q$ is integral by the same denominator argument. The pairing with $u_q F_q$ in (2) is $(\langle c,h\rangle-\langle c,f\rangle)/q$ using coefficient vectors and ordinary dot products. The numerator is an integer by (1). It vanishes modulo $q$ since all denominators are powers of two, $h_\lambda\equiv f_\lambda$ on the nonidentity types, and $h_0=\beta\equiv m'\pmod q$. Thus the entire enlarged list extends to a virtual $S_n$-set by the lattice assertion. Restrict to $A_n$ and subtract $(m'-m)/N$ copies of its regular set. This restores the degree and keeps all nontrivial subgroup marks. Every orbit size of a common-sign subgroup divides its order, so the claimed fixed-point counts hold.

## Exact rate and the case of involutions

Let $B_{d,k}(q)$ be the minimum possible largest magnitude of the nonidentity-indexed $h_\lambda$ in (1). The feasible set is nonempty by the preceding extension together with V5.2's existence assertion, or by the direct coset construction below. The minimum does not depend on the choice of opposite signs by simultaneous negation. Define

$$
T_{d,k}(q)=\min\left\lbrace\Vert F\Vert_1=\sum_{\lambda\in J}|c_\lambda|:
 F\in\mathcal D_{d,k},\ c_0\not\equiv0\pmod q\right\rbrace.
$$

Congruence is in the rationals with odd-prime denominator $q$ excluded. Use $T_{d,k}(\infty)$ for the condition $c_0\ne0$. All minima exist since the coefficients have bounded denominators for fixed $d$ and $p_1^d$ is admissible. Put $r=|J|-1$. Then

$$
\frac1{T_{d,k}(q)}\le1+B_{d,k}(q)\le 2+\frac{8q r^{3/2}}{T_{d,k}(q)}.\tag{3}
$$

For the proof let $L$ be the full lattice in $\mathbb R^r$ on which the vectors $(c_\lambda) _ {\lambda\ne0}$ pair integrally, for all $F\in\mathcal D_{d,k}$. These vectors form its exact dual by double duality: they are a subgroup of a common dyadic grid containing each unit vector, since the individual $p_\lambda$ are integral. The lattice $L$ lies in $\mathbb Z^r$ and contains $2^a\mathbb Z^r$ for some $a$. The vectors $u=(h_\lambda-\beta) _ {\lambda\ne0}$ in (1) are exactly one coset $u_\ast+qL$. Indeed $\sum c_\lambda$ is integral by evaluation at all $p_j=1$, so the pairing condition after subtraction means $u\in L$. Take $u_\ast$ constant divisible by $2^a$ and congruent to $\alpha-\beta$ modulo $q$. Division by $q$ preserves the testing condition for vectors in $L\cap q\mathbb Z^r$ by the dyadic denominators.

For a minimizing $F$ with $\Vert F\Vert_1<1$, the sum of its coefficients vanishes by integrality. The integer $(c_\lambda) _ {\lambda\ne0}\cdot u$ is then congruent to $-(\alpha-\beta)c_0$ modulo $q$, so is nonzero. Its magnitude is at most $(1+\max_{\lambda\ne0}|h_\lambda|)\Vert F\Vert_1$. If the minimum is $1$ the lower bound is automatic.

For the other direction, a dual vector of $qL$ pairing nonintegrally with $u_\ast$ is a projected coefficient vector divided by $q$ with $\sum_{\lambda\ne0}c_\lambda\not\equiv0\pmod q$. Subtracting $(\sum_\lambda c_\lambda)p_1^d$ in the full polynomial keeps the projection and gives an admissible polynomial for $T_{d,k}(q)$. Its coefficient sum in absolute value is at most $2\sqrt r\thinspace q$ times the Euclidean length of the dual vector. By the lattice comparison proved in V5.15, the distance from $u_\ast$ to $qL$ is at most $4r$ divided by the shortest length among these active dual vectors. This applies since the coset is not $qL$, and gives the upper estimate.

For fixed $k$ put

$$
\gamma_k(Q)=\sup_{b\ge1}\frac{-\log T_{b,k}(Q)}{b},\qquad Q=q\ \text{or}\ \infty.
$$

Allow the identity-only case in $T_{b,k}$ for small $b$. For fixed $q$ the limit of $\log(1+B_{d,k}(q))/d$ is $\gamma_k(q)$. When $q=q(d)\to\infty$ with $\log q=o(d)$ it is $\gamma_k(\infty)$. Indeed $r$ is at most the partition count, subexponential by $\log p(d)\le td+\sum_{\ell\ge1}1/(\ell(e^{\ell t}-1))\le td+2/t$ with $t=d^{-1/2}$. The family $\mathcal D_{d,k}$ is closed under products adding the weights, the identity coefficients multiply, and $\ell^1$ norms are submultiplicative. Thus any fixed admissible polynomial can be repeated to the largest multiple fitting in $d$ and padded with $p_1$. Any fixed nonzero identity coefficient passes the modular test for all sufficiently large $q$. The reverse inequalities follow from the supremum and inclusion. This argument also applies for $k=\infty$.

At $k=1$ set $p_1=1$ and $x=p_2$. The full $2$-type lattice of polynomials before parity is $\mathbb Z[(1-x)/2]$ through degree $\lfloor d/2\rfloor$. Even types impose invariance under $x\mapsto-x$. Writing $u=(1-x)/2$, the invariant ring is $\mathbb Z[u(1-u)]$. To see this, the leading term of any nonconstant invariant has even degree in $u$ and one can cancel it by a signed multiple of the corresponding power of $u(1-u)$. Conversely each such power is invariant and homogenizes at the required weight. Hence $\mathcal D_{d,1}$ gives exactly the lattice of polynomials in $(1-x^2)/4$ through degree $\lfloor d/4\rfloor$ in this generator. Its monomial tests are the divided differences of V5.14 for the count of **pairs** of transpositions. This proves the claimed exact finite equality $B_{d,1}(q)=B_{\lfloor d/4\rfloor}(q)$.

## Elementary upper bounds on these constants

One has

$$
\gamma_1(\infty)\le\frac{\log(1+\sqrt2)}4,\qquad
 \gamma_k(\infty)\le\frac{\log 3}4\quad(1\le k\le\infty).\tag{4}
$$

We prove these as coefficient estimates. To prove the second bound we may allow **all** $2$-types before parity. Eliminate each $p_j$ for $j=2^l\ge8$ in decreasing order by taking its highest coefficient and multiplying by $j$ to that power. The residue is integral by triangularity in $u_j$, with weight decreased by $j$ per removed part. The cost $j$ is at most $3^{j/4}$, first at $8$ and then by doubling. Set $p_1=1$, $x=p_2$, $y=p_4$ for the remaining variables. We must bound the coefficient size of any nonzero integral polynomial in

$$
U=(x-1)/2,\qquad V=(y-1-2U^2)/4
$$

supported on $x^i y^j$ with $2i+4j\le D$.

An elementary orthogonality identity will be useful. For nonnegative integers $a\le M$, $B\ge0$, there is a polynomial $P$ of leading term $i^a/a!$ orthogonal to lower degrees on $0,\ldots,M$ with weight $W(i)=\binom{M-i+B}{B}$, and

$$
\sum_i W(i)P(i)^2=
 \frac{(B+a)!^2}{B!(B+2a)!}\binom{M+B+a+1}{B+2a+1}.\tag{5}
$$

Indeed set $R(i)=\binom{i}{a}\binom{M-i+B+a}{B+a}$, as polynomials, and take $P(i)=(-1)^a (B+a)!^2\Delta^aR(i)/(B!(B+2a)!\thinspace W(i))$ for the forward difference $\Delta$. The numerator vanishes at $M+1,\ldots,M+B$, giving a polynomial with the asserted leading coefficient by comparison. Moving the differences onto a test polynomial as backward differences has zero boundary terms since $R(i)=0$ for $0\le i<a$ and $M+1\le i\le M+a$. This gives orthogonality and, for $P$ itself, the backward difference of order $a$ is one. The resulting sum of $R(i)$ equals the binomial in (5) by counting subsets according to their $(a+1)$-st element.

Suppose the largest coefficient magnitude in the remaining polynomial in $x,y$ after eliminating the larger parts is $C$ and set $L=\lfloor D/4\rfloor$. Let $a$ be the smaller order of vanishing at $x=\pm1$ with $y$ free. At a center realizing it, multiply the first nonzero Taylor coefficient by $2^a$. The result is a nonzero polynomial in $\mathbb Z[(y-1)/4]$, after changing $y$ to $-y$ if the center was $-1$. Indeed the first coefficient in $U$ around $0$ or $-1$ with $V$ independent remains first under substitution, since $V$ at the center is $(y-1)/4$ or $(y-3)/4$. The latter becomes $-1-(y-1)/4$.

For each fixed $j$, the lower binomial moments in the $x$ exponent vanish separately on even and odd indices by adding and subtracting the equations at $1,-1$. Write $i=2r+\delta$, $\delta=0,1$. Each range lies within $0\le r\le L-j$. The order $a$ binomial $\binom{2r+\delta}a$ has leading coefficient $2^a/a!$, so after the external multiplication by $2^a$ one can use $4^aP(r)$ from (5) with $B=0,M=L-j$ and an overall sign. If $L-j<a$ all terms vanish by interpolation of the lower moments. Cauchy–Schwarz and (5) therefore bound the resulting coefficient of $y^j$ by

$$
2 C\sqrt{L+1}\thinspace\frac{4^a}{\sqrt{\binom{2a}a}}\thinspace
      \sqrt{\binom{L-j+a+1}{2a+1}}\qquad(0\le j\le L-a).
$$

Take the first nonzero Taylor coefficient of this residual polynomial at $y=1$, say of order $b$, and multiply by $4^b$. This is a nonzero integer. Lower moments vanish again, so apply (5) with $B=2a+1$, $M=L-a$ and degree $b$. Write $m_0=a+b$. The square of the integer is at most

$$
4C^2(L+1)^2\thinspace16^{m_0}\thinspace
 \frac{1}{\binom{2a}a}
 \frac{(2a+b+1)!^2}{(2a+1)!(2a+2b+1)!}
 \binom{L+m_0+2}{2m_0+2}.
$$

Up to a polynomial in $L+2$, the three factorial ratios after $16^{m_0}$ equal

$$
\frac1{\binom{2m_0}{m_0}}
 \left(\frac{\binom{m_0+a}a}{\binom{2a}a}\right)^2
 \binom{L+m_0}{2m_0}.
$$

This follows by dropping the $+1,+2$ shifts at polynomial cost and canceling factorials. Use $\binom{2r}r\ge4^r/(2r+1)$ and the two bounds from nonnegative binomial series

$$
\binom{m_0+a}a/4^a\le(4/3)^{m_0+1},\qquad
 \binom{L+m_0}{2m_0}\le9^{L-m_0}(9/8)^{2m_0+1}.
$$

The factors depending exponentially on $m_0$ cancel since $4(4/3)^2(9/8)^2=9$. Hence $1\le C^2\thinspace9^L$ times a polynomial in $L+2$. Apply the estimate to arbitrarily high powers of the polynomial, using the submultiplicativity of coefficient sums, to remove the polynomial loss. This proves the second bound.

For $k=1$ omit the $y$ step. The first integer test alone gives, up to a polynomial factor,

$$
1\le C^2\thinspace4^a\binom{L+a}{2a}.
$$

The binomial is at most $t^{-(L-a)}(1-t)^{-2a-1}$ for $0<t<1$. Choose $t=(\sqrt2-1)^2$, so $4t=(1-t)^2$. Taking powers as above gives the first bound of (4).

## Controls

At the known Brown indices $4,5,7$ there is no opposite odd $q\le n-4$ for $\alpha=\epsilon_2$. The assertion is then empty. At $n=12$ one can prescribe opposite modular signs at $2,3$ by the Chinese remainder theorem. At $q=3$, $d=9$, $k=1$, $\alpha=1$ and $\beta=-1$, the table $h_1=h_2=-5$ in pair counts would fail the second difference test since $-5+10-1=4$. The table $h_1=-5,\ h_2=7$ passes both differences and both congruences, since $7+10-1=16$. The extension construction realizes it. This control uses only congruences. No numerical solution at $12$ is asserted.
