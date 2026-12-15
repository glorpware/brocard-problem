# The exact power of two in the polynomial square root

**Precise connection.** For $P_k(a)=a(a+1)\cdots(a+k-1)$ a square $P_k(a)+1=y^2$ would give a small difference $Q_k(a)-|y|$ at large starts, with $Q_k$ the polynomial part of the square root at infinity. Its possible residues can eliminate real tail intervals. At $a=1$ the local roots exist for every $8\mid k$, so this does not exclude the factorial case.

Let $k=2^r h$ with $h$ positive and odd, $m=k/2$, $\lambda=r-2$ and $d=m-3h+s_2(h)$, where $s_2$ counts ones in the binary expansion. Let $v$ be the valuation at two, with $v(0)=\infty$. These are independently reviewed AI proofs, with a separate finite check for H3.48. No Lean declaration for these complete results.

### H3.44 · A coefficient identity

**Plain statement:** Take $r\ge2$ and a list $b$ with $h$ representatives per residue modulo $2^r$. For $Q_b$ the polynomial part of $\sqrt{\prod(X+b_i)}$, the polynomial $2^{-d}Q_b(a+2^\lambda T)$ has integer coefficients and equals $1+T+T^2$ modulo two for every integer $a$.

**Proof idea:** At $r=2$, pair all but one term in each residue. Of the binomial terms from the remaining four factors, only indices $h-1,h$ survive the normalization through degree $2h$. At higher levels reflect consecutive shifts in their midpoint. This gives another complete list at half the modulus, and the change of variable preserves $T$ modulo two. Dividing a polynomial by a monic linear factor with the remainder removed costs at most $\lambda$ valuation units in the scaled coefficients. That estimate absorbs every change of representative by a multiple of $2^r$.

Taking $T=0$ proves the former [H3.37 conjecture](H-higher-order-laurent.md#h337--general-fixed-divisor-formula).

[Details](../docs/research/2026-12-12-dyadic.md).

### H3.45 · How far the next coefficients can drop

**Plain statement:** For $r\ge3$, let $s_{m+q}$ be the coefficient at $X^{-q}$ of the Laurent root. For integers $q\ge1,w\ge0$,

$$
v(s_{m+q})+wq\ge d+\min(r+w,\Delta_r(w)),\quad
 \Delta_r(w)=\min_{u\ge1}\lbrace((1+w)2^{r-1}-3)u+s_2(h+u)-s_2(h)\rbrace.
$$

If the second term is smaller, the first equality occurs at $q=2^{r-1}$ times its least minimizer.

**Proof idea:** At the base a minimizing index is odd, so exactly one binomial term contributes there. Pairing doubles that index and replaces $w$ upstairs by $1+2w$ downstairs. When changing a representative, the two terms that could break the bound cancel by H3.44. The case $h=1$ gives the [H3.36 tail](H-higher-order-laurent.md). At $k=56$ we have $v(s_{28})=10$ and $v(s_{32})=9$, disproving a uniform extension of that stronger tail.

[Details](../docs/research/2026-12-12-dyadic.md).

### H3.46 · An exact local inverse

**Plain statement:** For consecutive shifts with $r\ge3$, let $Y$ be the 2-adic root of $1+P_k$ congruent to 1 modulo four. On a start class modulo $2^{r-1}$ and for fixed $\sigma=\pm1$, the gap $j=Q_k-\sigma Y$ equals $2^d-\sigma$ modulo $2^{d+1}$. Each further bit of the gap determines exactly one further bit of the start.

**Proof idea:** A binomial expansion shows the variation of $Y$ has strictly higher valuation than that of $Q_k$. In H3.44 an even increment of $T$ gives an odd difference quotient. Thus $v(j(a)-j(b))=d-\lambda+v(a-b)$ for distinct starts in the class. Counting the two finite sets gives bijectivity at every precision.

[Details](../docs/research/2026-12-12-dyadic.md).

### H3.47 · The higher multiplier test

**Plain statement:** For $8\mid k$ and $S=(2a+k-1)^2$, take an integral multiplier $M(S)$ and let $H+C$ be the polynomial part of $M(Q_k-\sqrt{1+P_k})$. Its coefficients are divisible by $2^B$ where $B=\min(m-1,d+r+1,d+\Delta_r(1))$.

**Proof idea:** The centered substitution contributes one more bit per negative power, so H3.45 applies with weight one. Adding one under the square root costs only the first entry of the minimum. The residual $M j-H-C$ modulo $2^{\min(B,d+1)}$ therefore ranges exactly over $(2^d-\sigma)M(1+8z)$ for integral $z$, since odd squares give all those arguments locally. At finer precisions split classes until the residual is constant or an odd difference quotient after scaling gives every lift.

[Details](../docs/research/2026-12-12-dyadic.md).

### H3.48 · Length 48

At length 48 the original degree-four multiplier already excludes $a\ge820474$. The previous cutoff was one million.

The multiplier on odd squares is divisible by 128. For $V=M Q_k-H-C$ and $E=V^2-M^2(1+P_k)$ the shifted polynomials $M,V,-E,E+256V$ have 5, 17, 15 and 17 positive coefficients and no others. This puts the real residual strictly between $-128$ and zero, leaving no admissible multiple. Two reconstructions and two translations agree. At 820473 the coefficient test fails, which gives no evidence of a square there.

Run `uv run --no-sync python scripts/variants/dyadic_laurent_check.py` for the finite check. The original prefix verification is unchanged.

[Details](../docs/research/2026-12-12-dyadic.md).
