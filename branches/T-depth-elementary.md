# Elementary restrictions on the two neighbours

Throughout $n\ge4$, $a,b=a+1$ are positive $n$-smooth integers, meaning every prime divisor is at most $n$. Write $U=v_2(n!)-2$, $V=v_3(n!)$ and require $2^U3^V\mid ab$. A Brown pair from $n!+1=m^2$ has $ab=n!/4$, but these results allow larger valuations and arbitrary product size.

### T1.6 Complete classification when either neighbour is a prime power

**Plain statement:** If either neighbour is a prime power (including a prime), then $n\le8$. The table lists every possible lower neighbour. In particular any pair in this model with $n\ge9$ needs at least two distinct primes in **each** member.

| $n$ | Lower neighbour $a$ |
|---:|---|
| 4 | 2, 3, 8 |
| 5 | 2, 3, 5, 8, 9, 15, 24, 80 |
| 6 | 8, 80 |
| 7 | 8, 27, 63, 80 |
| 8 | 63 |

**Proof idea:** Suppose first that the odd neighbour is $u^k$, with odd $u\ge3$. At any $n\ge7$, smoothness of $u^k\pm1$ implies $k\le n-1$. Indeed the Bang–Zsigmondy theorem gives a prime of multiplicative order $k$ for the minus sign, or $2k$ for the plus sign by applying the theorem to $u^{2k}-1$. This holds outside the exceptional indices, all of which have $k\le6$. For a primitive prime the order divides the prime minus one. The case $k=1$ is immediate. The same argument applies to $u=2$. [Smyth, Theorem 13](https://www.maths.ed.ac.uk/~chris/papers/n_squared6.pdf#page=6)

The elementary valuation formulas give $2^{v_2(u^k\pm1)}\le(u+1)2^{v_2(k)}$. For odd $k$ reduce to $u\pm1$. For even $k$ the plus sign gives valuation one, while the minus sign gives $v_2(u-1)+v_2(u+1)+v_2(k)-1$. Of the first two valuations one equals one. Hence the odd base in **every** representation of the odd neighbour as a power satisfies $u\ge2^U/(n-1)-1$. For a prime power take its prime base $u\le n$, obtaining $2^U\le n^2-1$.

If the even neighbour is a prime power it equals $2^k$. For the sign with $3\mid2^k\pm1$, elementary lifting gives $v_3(2^k\pm1)=1+v_3(k)$. Hence $3^V\le3(n-1)$. Both necessary inequalities fail for all $n\ge12$. For the first check $n=12,13$ and advance by two: $2^U$ at least doubles, while $((n+2)^2-1)/(n^2-1)<2$. For the second check $n=12,13,14$ and advance by three. To finish $4\le n\le11$ enumerate both signs for each prime base $q\le n$ and $1\le k\le\max(6,n-1)$. A separate finite check examines every $a\le9800$, Lehmer's established largest lower neighbour for 11-smooth pairs. [Verifier](../scripts/arithmetic/smooth_depth_obstructions.py) · [Lehmer, Table A](https://doi.org/10.1215/ijm/1256067456)

### T1.7 The squarefree member opposite both prescribed powers

**Plain statement:** If $2^U3^V$ divides the same member $X$ and the other member $Y$ is squarefree, the complete list is $(n,X,Y)=(5,6,5),(7,36,35)$. More generally a same-side pair with $n\ge10000$ forces $Y/\operatorname{rad}(Y)>e^{0.24n}$. Thus $Y$ has a square divisor $t^2$ with $t>e^{0.12n}$, using primes different from 2 and 3. This is unconditional.

**Proof idea:** Let $D_0=2^U3^V$ and $P_n=\prod_{p\le n}p$. Coprimality gives $\operatorname{rad}(Y)\le P_n/6$ and $Y\ge D_0-1$. With $S=\log2+(\log3)/2$ the digit-sum formula gives $\log D_0\ge Sn-2\log n-3\log2-\log3$. Since $D_0-1\ge D_0/2$ and $\log P_n<1.00000075n$, one obtains

$$
\log\frac{Y}{\operatorname{rad}(Y)}
\ge \log\frac{6(D_0-1)}{P_n}
\gt (S-1.00000075)n-2\log n-3\log2.
$$

This is positive at $64$ and stays positive. Dividing by $n$ gives an increasing lower bound above $0.24$ from $10000$. Prime-by-prime, $2\lfloor e/2\rfloor\ge e-1$, giving the square divisor. For $4\le n<64$ exact arithmetic finds $D_0-1\le P_n/6$ only at 5 and 7, with equality in both cases. This forces $X=D_0$, $Y=D_0-1$ and yields the listed pairs. [Global prime estimate, Platt–Trudgian, Corollary 2](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf#page=2) · [Finite comparison](../scripts/arithmetic/smooth_depth_obstructions.py)
