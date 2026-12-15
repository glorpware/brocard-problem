# Arbitrary powers and the size of the first unit

Use the notation of [the ray proof](2026-12-11-ray-profiles.md). For $n\ge4$, let $F=n!=Ds^2$ with $D>1$ squarefree. Let $\eta>1$ generate the totally positive units in the maximal order of the field $\mathbb Q(\sqrt D)$. Suppose $\beta=A+B\sqrt F=\eta^h$ with $A,B,h$ positive integers. Write $T=\operatorname{Tr}\eta$. For $i=0,1$, take the primes $p\ge5$ of odd valuation in $F$ with $p\mid T-2(-1)^i$. Write $W_i$ for the product of their entire factorial powers and $h_i$ for the part of $h$ supported on those primes.

Then

$$
W_i\mid (T-2(-1)^i)h_i^2,\qquad
 \log\beta\ \ge\ h\max_{i=0,1}(\log W_i-2\log h_i-\log4).
                                                               \tag{1}
$$

This controls every exponent in the **maximal order**, including odd exponents, with no assumption that the generator has integral coordinates in the basis $1,\sqrt D$. In particular, with $R=(\log n)^{3/4}(\log\log\log n)^{1/4}$, uniformly in $h$ and the coefficient $B$,

$$
\log\beta\ge h(\tfrac14\log F-\log h-O(nR)).
                                                               \tag{2}
$$

For each fixed integer $k\ge1$, uniformly for all $h\ge k$,

$$
\log B\ge (k/4-1/2)\log F-O_k(nR).                          \tag{3}
$$

In particular at sufficiently large Brown solutions $h\in\lbrace1,2\rbrace$ and $h=2$ exactly when the upper neighbor $b=(m+1)/2$ is square. The qualitative index restriction has unreviewed precedents in A6.23 and A6.28 for the integer-coordinate order. Formula (1) keeps track of which part of the exponent can cancel which trace factor.

**Proof.** Write $\eta=U+V\sqrt D$ where $2U,2V$ are integers. At $p$ in either set the number $U$ is a $p$-adic unit because $U^2-DV^2=1$ and $p\mid D$. For an integer $r$ prime to $p$, the coefficient of $\sqrt D$ in $\eta^r$, divided by $V$, reduces modulo $p$ to $r U^{r-1}$. In the $p$-th power this quotient has valuation exactly one. Indeed its first term is $pU^{p-1}$, the interior terms contain both $p$ and $DV^2$, and the last term is $(DV^2)^{(p-1)/2}$ of valuation at least two. The same calculation applies to every positive power of $\eta$, so the coefficient of $\sqrt D$ in $\eta^h$ has valuation $v_p(V)+v_p(h)$. That coefficient is $Bs$, so

$$
v_p(T^2-4)=v_p(4DV^2)=v_p(F)+2v_p(B)-2v_p(h).
$$

Just one trace factor contains $p$. In fact if $B_i$ is the part of $B$ supported on $W_i$, then the part of $T-2(-1)^i$ supported there equals $W_iB_i^2/h_i^2$. This proves divisibility in (1), and $T+2<4\eta$ gives the rest. The mass in $W_0 W_1$ is $\tfrac12\log F+O(nR)$ by [the digit estimate](2026-12-11-growing-digits.md) (6), the loss at 2 and 3 costing $O(n)$. Average the two lower bounds and use $h_0h_1\le h$ to get (2).

To obtain (3) first take $k\le h\le(\log F)^2$ in (2). The factor in parentheses is positive and at least $\tfrac14\log F-O(nR)$ for large $n$. For larger $h$ use $\eta\ge(3+\sqrt5)/2$, from the integral trace $T\ge3$. In either case apply $\beta\le3B\sqrt F$. This step avoids any uniformity issue when the negative $\log h$ in (2) becomes large. With $B=1$ take $k=3$. For every Brown solution, if $h$ is even, then $z=\operatorname{Tr}(\eta^{h/2})$ satisfies $z^2=2m+2$ so $z$ is even and $b=(z/2)^2$. Conversely for $b=u^2$, the element $u+\sqrt{u^2-1}$ is a totally positive algebraic integer of norm one in the same quadratic field, with square $m+\sqrt F$, so $h$ is even.

As a sign control, $\beta=71+\sqrt{7!}$ is the square of $6+\sqrt{35}$. At $n=5$, $11+\sqrt{120}$ has trace 22 and its upper neighbor is 6. Only the square implies evenness of the unit exponent here. No asymptotic threshold is inferred from these examples.
