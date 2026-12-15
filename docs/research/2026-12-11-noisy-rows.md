# Distinct squarefree assignments with few disagreements

Use $\beta_\ast$ and the absolute constant $D$ of the [prime profile proof](2026-12-11-prime-profile.md). Let $D_F=\operatorname{sf}(n!/4)$, $n\ge4$. For each positive divisor $k\mid D_F$ define its row output at odd primes $p\mid D_F$ by

$$
s_p(k)=
 \begin{cases}
 (k/p)&p\nmid k,\\
 (-(D_F/k)/p)&p\mid k .
 \end{cases}
$$

This sign is the tested Legendre symbol for a split with upper squarefree part $k$. A negative sign is a failed row. We impose no passing conditions.

For any distinct $k,l\mid D_F$ put $h=\operatorname{sf}(kl)>1$. For any interval $J$ of primes let $I_n(\chi;J)$ denote the mass of [A5.26](2026-12-11-prime-profile.md) restricted to $J$. Then

$$
\sum_{\substack{p\in J,\ p\mid D_F,\ p\text{ odd}\cr s_p(k)\ne s_p(l)}}
       \frac{\log p}p
 =I_n(\chi_h;J)+I_n(\chi_{-D_F/h};J),                                   \tag{1}
$$

where $\chi_u$ is the primitive quadratic character of the signed squareclass of $u$. Indeed with $g=\gcd(k,l)$, $k=gx$, $l=gy$, $h=xy$, multiplication at an odd $p\mid D_F$ gives

$$
s_p(k)s_p(l)=
 \begin{cases}
 (h/p)&p\nmid h,\\
 (-(D_F/h)/p)&p\mid h .
 \end{cases}
$$

At a prime of neither input the extra square is $g^2$, at a prime of both it is $(D_F/(gh))^2$, and at a prime of $x$ or $y$ alone it is $y^2$ or $x^2$ respectively. Each extra square is invertible in that case. Exactly one character vanishes at each tested prime. The tested primes are exactly the odd primes of odd factorial valuation. This proves (1).

Consequently, if the full weight of discrepancies is below $L\delta_\ast\exp(-C\sqrt{M\log M})$ with $\delta_\ast=\beta_\ast/10^5$ and $C$ sufficiently large in A5.26, the size and support conclusions of A5.27 hold for the odd parts of both $h$ and $D_F/h$. Indeed both characters are nonprincipal, each conductor is at most eight times that odd part and (1) bounds its inert mass. Use the same parameter margins as in §7.2 of the proof of A5.26, applying the implication by contraposition also when the weight is not zero. Thus both distances are large even for noisy data.

In the opposite direction if either conductor $q$ has $T=\log_n q\le P_\ast(n)-C_0$ as in [(L2)](2026-12-11-localized-cores.md), then (1) gives at least the mass in (L2) of disagreements in the prime band (L2a). This includes a single arbitrary assignment compared to $l=1$ when $k\ne1$, since all outputs at 1 are positive. The estimates concern the squarefree labels. They cannot separate different placements of blocks of even exponent having identical labels.
