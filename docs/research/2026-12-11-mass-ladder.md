# Descending through powers with the order rows

Use the notation of [the real-order calculation](2026-12-11-redei.md). The results here concern even a single integer $F=Ds^2$, $s\ge1$ integral, $D>1$ squarefree, $4\mid F$. Use all odd primes dividing $F$ for the rows, replacing $p\le n$ by $p\mid F$. At those primes let

$$
r_p=\begin{cases}1&p\mid D,\cr v_2(p-(D/p))&p\nmid D,\end{cases}
 \quad e_p=v_p(F),\qquad
 W'=\prod_{r_p=1}p^{e_p}.
$$

Thus the extra blocks in $W'$ beyond $W$ have $(-D/p)=-1$. Write $d=C_+>1$ as in A6.84. Define a bit $b_p$ by $p\mid d$ at the ramified primes, and by $(d/p)=-1$ at the unramified primes, with value 1 for truth.

Suppose $m^2=F+1$, $m>0$, $m+\sqrt F=\eta^h$ and $u=v_2(h)$. Put

$$
A_j=\tfrac12\operatorname{Tr}(\eta^{h/2^j}),\qquad 0\le j\le u.
$$

These are integers greater than 1. Indeed $A_0=m$, and the square of the next trace is $2A_{j-1}+2$, so an integral previous half-trace implies an even next trace. Thus $A_{j-1}=2 A_j^2-1$. In particular $A_1^2=(m+1)/2$ when $u\ge1$. Conversely a square upper part forces $u\ge1$ by taking the square root unit in A6.94, an argument using only $F=m^2-1$.

## Local rules with no unit computation

For $\lambda_p=v_2(\operatorname{ord}(\eta\bmod p\mathcal O))$ we have $\lambda_p\le r_p$ and equality holds exactly at $b_p=1$. At ramified primes this is A6.84. At an unramified prime take the totally positive generator $\alpha$ of the ramified product with $\alpha/\bar\alpha=\eta$ and norm $d$, as in A6.84. It is a unit at that prime. Under the isomorphism $x\mapsto x/\bar x$ from the local residue units modulo scalars to the norm-one group, the quadratic character is the residue norm followed by the Legendre symbol, since norms of scalars are squares and the norm is surjective. Thus maximal 2-part of the order is equivalent to $(d/p)=-1$.

We have $\lambda_p\le u+1$ by A6.80, whose local argument works for each $p\mid F$. At level $j$ the unit giving $A_j$ has order exponent $\max(0,\lambda_p-u+j)$. The following congruences are necessary.

$$
\begin{array}{c|c}
 \text{condition} & \text{congruence}\cr \hline
 r_p\le u-j & A_j\equiv1\bmod p^{e_p}\\
 r_p=u-j+1 & A_j\equiv(-1)^{b_p}\bmod p^{e_p}\\
 r_p=u-j+2,\ b_p=1 & A_j\equiv0\bmod p^{e_p/2}.
\end{array}                                                       \tag{1}
$$

In the last line $e_p$ is even. For the proof,

$$
F=4^j(A_j^2-1)\prod_{i=1}^{j} A_i^2 .
$$

If the order exponent at level $j$ is 0 or 1, the reduction in the residue field or product is $+1$ or $-1$. Its odd part there is trivial since its $2^j$-th power is the reduction of $m+\sqrt F$, a sign. At ramification one uses the residue field, as the square-zero part of the algebra has odd order in the principal units. The half-trace has that sign as well. Earlier half-traces are units, giving the full valuation of the corresponding neighbor. At exponent two the local norm-one element has order four in the reduced algebra, hence trace zero. All earlier half-traces are units and $A_j^2-1$ is a unit, giving $2v_p(A_j)=e_p$. This last case cannot occur at level 0 since $\lambda_p\le u+1$.

## Consequences

* If $u\ge1$ then $W'\mid(m-1)/2$ by the first line at $j=0$. Thus $W'(W'+1)>F/4$ rules out upper squares. With $u=0$, $d=\operatorname{sf}((m+1)/2)$ by the odd-power trace identity $\operatorname{Tr}(\eta^h)+2=(\operatorname{Tr}\eta+2)c^2$ for some integer $c$. Indeed the ratio of $\eta^{h/2}+\eta^{-h/2}$ to $\eta^{1/2}+\eta^{-1/2}$ is an alternating symmetric Laurent sum in $\eta$ with integer coefficients, hence integral and rational. Thus $d\mid D$, is nonidentity and belongs to $W_{f_2}$. In this case $(m-1)/2$ is determined modulo $W'$ by the second line of (1). When $W'(W'+1)>F/4$ the least nonnegative representative is the only candidate. This gives a test at every such $F$ using the projected rows for the list of vectors and one Chinese remainder reconstruction per nonidentity vector. In that reconstruction also evaluate $(d/p)$ at the unramified primes with $r_p=1$ omitted by the projection. Conversely a positive candidate $a$ with $4a(a+1)=F$ supplies a solution.
* If $u\ge2$ then $W'\mid A_1-1$, while $A_1=2A_2^2-1$ is odd. Hence $A_1\ge 2W'+1$, so

$$
F\ge16 W'(W'+1)(2W'+1)^2 .                                      \tag{2}
$$

Consequently **full column rank for $W_{f_3}$ together with strict failure of (2) excludes a solution**. Indeed the only remaining exponents have $u\le1$ and the real-order argument (3)–(4) forces $C_+\in W_{f_3}$, nonidentity. This works even if $d$ uses a ramified factor 2 outside $D$. Equality in (2) occurs at $F=97^2-1=2^6\cdot3\cdot7^2$, $\eta=2+\sqrt3$, $h=4$, $W'=3$, $C_+=6$. The ramified 3-row leaves $1,6$ and the selected prime 7 kills 6. This is a nonfactorial example.
* When $u=1$, the second and third lines of (1) determine $A_1$ modulo

$$
W'\prod_{r_p=2,\ b_p=1} p^{e_p/2}.
$$

If this modulus is at least $F^{1/4}$, then the least nonnegative representative is the only possible $A_1$, since $A_1^2=(m+1)/2<\sqrt F$. Test $A_1>1$ and $4 A_1^2(A_1^2-1)=F$. The vector $d$ here is searched among all nonidentity elements of $W_{f_3}$. If the modulus for a vector is too small, this test leaves it unresolved.

## How often is the first modulus alone large?

Specialize to $F=n!$ for $n\ge4$. For any fixed $\epsilon>0$ the number of $n\le X$ with

$$
W'(W'+1)\le F/4
$$

is $O_\epsilon(X^{11/12+\epsilon})$. This is an assertion about **all** indices before testing for a Brown solution. B8.32 already used the underlying character bias to bound the number of doubled solutions.

Indeed for $X\le n<2X$, such an index has $\log W'\le\tfrac12\log F$. The odd ramified mass alone is $(1/2+o(1))\log F$ by A7.9, so the mass from even-valuation primes with $(-D/p)=-1$ is $o(\log F)$. Take fixed $1/2<\alpha<\beta<1$. In the band $X^\alpha<p\le(2X)^\beta$ the even-valuation primes carry $((\beta-\alpha)/2+o(1))\log F$ by the same law, since the endpoints on the base $n$ log scale change by $O(1/\log X)$. Their stripped units times $-1$ have Legendre symbol $(-D/p)$. Replacing $e_p/n$ by $1/p$ costs $O(X^{\beta-1})$ in total after weighting by $\log p$ since $p^2>n$ and $\vartheta(y)\ll y$. Thus the sum $T(n)$ of B8.32 with twists $(-1/p)$ is at least $(\beta-\alpha)\log X/3$ eventually. Its second-moment proof (uniform in those fixed twists) bounds the count by $O_{\alpha,\beta}(X^{1-(1-\beta)/6}\log^3 X)$. Choose $\beta$ close enough to $1/2$, and sum over dyadic intervals.

This does not prove that the order rows reject all other indices. A large $W'$ lets the remaining individual vectors be checked directly, and no small bound for their number is assumed.

## Finite reconstruction and sharp controls

The strict inequality in the first test is necessary too. At $n=7$ one has $W'=35$, $W'(W'+1)=7!/4$ and $t=A_1=6$. The vector $d=14$ uses the extra column 2. At 3 the order has 2-part four and $(14/3)=-1$, so the root is zero modulo 3. At 5 and 7 its signs are respectively positive and negative. These specify $t=6$ modulo 105. At $n=6$ the corresponding sole vector for the root is $d=5$, giving $t=9\bmod 15$, already too large. For the other threshold $F=9408$ in (2), the ramified test at 3 leaves just $d=1,6$ and $(6/7)=-1$ removes the last nonzero vector at level 3. A non-strict rejection there would falsely rule out $m=97$.

Run `.venv/bin/python -O -I scripts/modular/order_descent.py` for $4\le n\le736$. For the complementary range $737\le n\le8192$ the [earlier replay](2026-12-11-order-replay.md) already left no candidate. This comparison tests the mechanism of the rejection inside a range where the [Lean classification](../../branches/P-problem.md) is already much longer.

* With the strengthened mass and rank conditions alone, 51 of the original 159 indices remain, the last at 474. The bound excluding $u\ge2$ succeeds everywhere in the initial interval. There are 52 indices where $W'(W'+1)\le F/4$.
* Check all 43 nonidentity projected vectors at level 2 for $a=(m-1)/2$ and all 195 nonidentity full vectors at level 3 for $t$. Every individual modulus suffices in its corresponding test. Of the latter 195 vectors, just 18 need the root check after the first size exclusion. A small first modulus can coexist with a sufficient root modulus. These counts do not suggest that the test must always be conclusive.
* Require $0<4a(a+1)\le F$ for the least representative, with $a=t^2-1$ and $t>1$ on the second branch. Among necessary reconstructions this leaves $n=4,5,7,19$. At 19 the vector $55$ gives $a=94\thinspace796\thinspace624$ modulo $282\thinspace907\thinspace625$. But $v_2(a)=4$, $a+1$ is odd and $v_2(19!/4)=14$. Imposing just the dyadic divisibility therefore leaves precisely the known three, with $a=2,5,35$. Direct equality is also checked separately.

The script first compares the row and column constructions of B5.18. One reconstruction uses valuation floors, Euler powers, the order $p-(D/p)$ and successive modular inverses for $a$ or $t$. The other strips the actual powers from a running factorial and uses a table of squares on each residue field. The latter detects $r_p=1$ by odd valuation or nonsquareness of the negative stripped unit, and among the remaining primes detects $r_p=2$ by $p\equiv3,5\bmod8$. This follows since $(-D/p)=1$ on the remaining primes. It uses a sum of orthogonal idempotents for $m$ or $t$, and checks size and divisibility in terms of $m^2-1$. The programs compare representatives, periods, both size thresholds, dyadic checks and equality verdicts. The computation uses the general field argument only to justify which congruences are necessary.
