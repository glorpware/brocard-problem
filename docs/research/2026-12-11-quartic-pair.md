# A fourth-root approximation at a pair of Brown indices

The integer Padé construction follows [D3.26, §2](D3-explicit-triple-cutoff.md). We give the changes for a moving center and a pair, including the rank proof. The optimization also relates to D3.17 (`docs/research/D3-near-maximal-rank.md`), whose status is heuristic, so no unreviewed consequence of that manuscript is assumed. The profile consequence uses reviewed A5.27 alone.

## 1. Statements

Let $n-h,n$ be Brown indices with $h\ge2$. Choose any one of the two consecutive factors in $(n-h)!/4$ and any one in $n!/4$, writing them $A,B$ respectively. Put $u=\operatorname{sf}(AB)$, the squarefree part modulo squares. Let $a,b$ be positive integers, and define

$$
E=\max_{0\le j<h}|a-b(n-j)|.
$$

This is at least one, since $h\ge2$. Fix $0<c<1/16$.

**Pair obstruction.** For all sufficiently large $n$, if

$$
(h+2)\log(32E)\le c\log a,                                        \tag{1}
$$

then $(a/b)^h u^2$ cannot be a fourth power in $\mathbb Q$.

Taking $a=n$, $b=1$ gives $E=h-1$. If $4\mid h$ and $(h+2)\log(32(h-1))\le c\log n$, this excludes $\operatorname{sf}(A)=\operatorname{sf}(B)$ for **every** choice of the two neighbors. For $h\equiv2\pmod4$ take instead $a=n-t$, $b=1$ with any integer $t$ satisfying (1) and $n-t>0$. This excludes $u=\operatorname{sf}(n-t)$. Thus it also excludes matching labels whenever this short range about $n$ contains a square. For odd $h$ and $a=n-t=v^2>0$, $b=1$ satisfying (1), the excluded label is $u=\operatorname{sf}(v)$. Each assertion here follows by comparing prime exponents modulo four. In (1) the upper endpoint and the center can both vary, and no numerical onset is asserted.

**Independence for gaps divisible by four.** For each fixed $0<c_0<1/(2\log 2)$, if $4\mid h$ and $h\le c_0\log\log n$, then eventually the four neighboring squareclasses at $n-h,n$, after deleting any squares, are linearly independent in $\mathbb Q_{>0}/\mathbb Q_{>0}^2$. There is at most one square among them. In particular if neither index has a square neighbor then all four classes are independent. This is a restriction on pairs, not an assertion that such a pair exists or a bound on all gaps.

## 2. Denominator and approximation

Suppose (1) and the forbidden fourth power along a sequence $n\to\infty$. Write $L=\log n$, $F=(n-h)!$, $V=\log(n!)$, $R=n!/F$. Since $b(h-1)\le 2E$ and $|a-bn|\le E$, we have $a\asymp bn$, $\log a\asymp L$ and $h=O(L)$. Indeed $E\le a^{1/64}$ and $a\le (2n+1)E$ while $a\ge n-E$, forcing $a\to\infty$ and all the asserted comparisons. In particular $\log R\le hL$, $\log F=V+O(hL)$, $V\sim nL$ and $E/a\to0$ faster than any inverse power of $L$.

The balance and pair bounds of C10.5 imply, for $G=\gcd(A,B)$,

$$
\log G=V/4+O(hL).
$$

Here is the direct argument. At the common anchor $F/4$, every prime's full block is assigned to exactly one side of each split. The single signed totals for either row have absolute value $O(1+\log R)$, by the ratio of consecutive factors on each row and discarding the extra layers. The common agreement product and disagreement product divide respectively one each of $(m_n-m_{n-h})/2$ and $(m_n+m_{n-h})/2$, possibly interchanged, where $m_j=\sqrt{j!+1}$. These integers are nonzero of size $O(\sqrt{n!})$. For the dyadic block the factor of two is allowed because a chosen neighbor is $(m_j\pm1)/2$. The two products multiply to $F/4$, so the signed pair total is also $O(1+\log R)$. Expand both chosen-side indicators to obtain the asserted log of the gcd.

Write

$$
A/G=d_1 q^2,\qquad B/G=d_2 p^2,
$$

with positive squarefree $d_1,d_2$ and positive integers $p,q$. The quotients are coprime, so $u=d_1d_2$. The fourth-power hypothesis implies that every prime of $u$ divides $ab$, hence $\log u=O(L)$. It also implies that

$$
C=(a/b)^{h/4}\sqrt{d_1/d_2}
$$

is positive rational, since $C^4=(a/b)^h u^2/d_2^4$. Its reduced numerator $C_1$ and denominator $C_2$ have logarithms $O(hL)$ by inspection of their fourth powers.

Define integers $e_j=a-b(n-j)$ and

$$
Q(z)=\prod_{0\le j<h}(1-e_jz),\qquad f(z)=Q(z)^{-1/4},\quad f(0)=1.
$$

The $e_j$ are distinct with at most one zero. At $z=1/a$ the positive real value is $f(1/a)=(a/b)^{h/4}R^{-1/4}=1+o(1)$. Since $A/B=R^{-1/2}(1+O(F^{-1/2}))$, we have

$$
X=C_2p,\quad Y=C_1q,\qquad
 \log X=V/8+O(hL),\qquad
 |X f(1/a)-Y|\ll \exp(-3V/8+O(hL)).                                \tag{2}
$$

In fact $Y/X=(a/b)^{h/4}\sqrt{A/B}$. The factor $V/8$ comes from taking the square root **after** removing the common gcd of logarithm $V/4+O(hL)$. Without this reduction the exponent in the approximation would be insufficient.

## 3. Padé bounds at a moving center

Put $T=32E$, $\tau=\log T/\log a$, $d=\lfloor V/(4\log a)\rfloor$, $\delta=\lceil4\tau d\rceil$, $m=2(d+1)-\delta$, $K=\delta+h$. We have $d\asymp n$, $\tau\gg1/L$, $\tau\le c/(h+2)$ and $m>d$ eventually. There is $H_0\ge1$ with

$$
\log H_0\le(1/4+o(1))d\log a
$$

such that for positive integers $X,Y$

$$
1\le 2H_0\thinspace16^K\thinspace a^{d+Kh}\exp(o(d\log a))
       \left(|X f(1/a)-Y|+X(2T/a)^m\right).                          \tag{3}
$$

All $o$ terms are along the hypothesized sequence and are independent of $X,Y$.

**Construction.** The coefficients of $f(16w)$ are integral. For an individual factor the coefficient at degree $v$ is

$$
e_j^v 4^v\frac{\prod_{l=0}^{v-1}(1+4l)}{v!}.
$$

At each odd prime power the product has at least the required number of multiples by the progression step 4, and the dyadic power suffices at two. Each coefficient of $f(16w)$ has magnitude $\le 2^h T^v$ by comparison to $(1-16Ew)^{-h}$ and the binomial theorem.

Let $C_0=8(d+1)2^h+1$, $A_0=(m(m-1)-2d(d+1))/2$ and $W=1+\lfloor (C_0^m T^{A_0})^{1/\delta}\rfloor$. Consider two integer polynomials $U_0,U_1$ of degree $\le d$ with coefficients of degree $j$ in $[0,W T^j]$. There are more than $W^{2(d+1)}T^{d(d+1)}$ choices. Each Taylor coefficient of $U_0+U_1 f(16w)$ at degree $v$ has absolute value $\le 2(d+1)2^h W T^v$, so there are at most $C_0^m W^m T^{m(m-1)/2}$ possible first $m$ coefficients. Subtract colliding choices, and take $P_i(z)=16^d U_i(z/16)$ for the differences. These are integral with degrees at most $d$. Both are nonzero since their combination

$$
P_0+P_1f
$$

has order at least $m>d$ and $f(0)=1$. All Taylor coefficients of this combination, and of either component separately, are bounded by $H_0 T^v$ at degree $v$, for $H_0=16^d C_0 W$. Since $0<A_0\le(d+1)^2$ eventually, $\log C_0=O(h+\log d)=O(L)$ and $\delta\ge4\tau d$,

$$
\frac{\log H_0}{d\log a}\le o(1)+
 \frac{(d+1)^2\log T}{\delta d\log a}\le 1/4+o(1).
$$

**Nonvanishing of a derivative.** The two components $P_0,P_1 f$ are independent over constants because $Q$ has a simple root. Their Wronskian multiplied by $4Q/f$ is the nonzero integer polynomial

$$
4Q(P_0 P' _ 1-P' _ 0P_1)-Q'P_0P_1.
$$

It has degree at most $2d+h-1$ and vanishes at zero to order at least $m-1$, by summing the columns before taking the determinant. Thus its multiplicity at $1/a$ is at most $2d+h-m=\delta+h-2$, since $Q(1/a)\ne0$. At $1/a$, derivative rows of the two components through order $K$ span dimension two. Otherwise a nontrivial constant combination would have order at least $K+1$ there, forcing multiplicity at least $K$ in the Wronskian.

Normalize the row of order $l$ by $Q^l/l!$ and divide the second column by $f$ at the evaluation point. Let its entries be $A_{0,l},A_{1,l}$, viewed also as functions of $z$. Then $16^l A_{i,l}$ are integral polynomials of degree at most $d+l(h-1)$. For the second column take the coefficient of $v^l$ in

$$
Q(z)^l P_1(z+v)\prod_j\left(1-\frac{e_jv}{1-e_j z}\right)^{-1/4}.
$$

After taking $v^s$ from $P_1$, the remaining denominators have total degree $l-s$ in the linear factors (zero $e_j$ require no denominator). The degree is at most $d-s+hl-(l-s)$, and the earlier integrality argument applies. The first column is immediate. Thus at $1/a$ the row entries have common denominator dividing $16^K a^{d+K(h-1)}$. Some row has nonzero dot product with $(X,Y)$ by the rank statement, giving a nonzero integer after multiplication by this denominator.

On $|z-1/a|\le1/a$ the analytic Taylor bounds give respective suprema $2H_0$ for the components and $2H_0(2T/a)^m$ for their sum, since $2T/a=o(1)$. Cauchy's estimate for the normalized derivatives costs at most $a^K$. The factors $|Q(1/a)|^l$ and $|f(1/a)|^{-1}$ are bounded by $\exp(O((K+1)hE/a))=\exp(o(d\log a))$ because $K=O(d)$. Decompose the dot product into $X(A_{0,l}+A_{1,l}f)+(Y-Xf)A_{1,l}$. Bounding the nonzero integer gives (3).

## 4. Contradiction and independence

Insert (2) in (3). Divide the logarithm of each of the two terms by $d\log a$. The common prefactor costs at most

$$
5/4+4h\tau+o(1)
$$

since $Kh/d=4h\tau+o(1)$ and $16^K$ is harmless. The approximation error gives a total exponent at most $-1/4+4h\tau+o(1)$. The other term gives at most

$$
5/4+4h\tau+1/2-(2-4\tau)(1-\tau)+o(1)
 \le -1/4+(4h+6)\tau+o(1).
$$

Both are strictly negative with fixed margin by (1), contradicting (3). This proves the pair obstruction.

Now take $4\mid h$ and $h\le c_0\log\log n$ as in §1. The preceding proof excludes every two-label relation across the two indices, including simultaneous square singletons. Write $D_i=\operatorname{sf}(i!)$. Each $D_i>1$ because consecutive positive squares cannot differ by one, so the product of the two labels at the same index is nonsquare (their product is $D_i$). The product of all four labels cannot be square. Indeed that would make $R=t^2$ an integer square. For positive roots $m_i^2=i!+1$,

$$
(t m_{n-h}-m_n)(t m_{n-h}+m_n)=t^2-1>0,
$$

but the second factor exceeds $t^2$ since $m_{n-h}>t$ eventually by $\log R=O(hL)=o(V)$.

Suppose three labels multiply to a square. The product at one index is then $D_i$ and equals the single label at the other index $j$. Thus $D_i\mid D_j$ and the other label there equals $D_j/D_i=\operatorname{sf}(R)>1$. It is at most $n^h\le j^{c'\log\log j}$ for any fixed $c_0<c'<1/(2\log2)$ eventually. Apply A5.27 at $j$, using any fixed allowed small $t>0$ in its top-prime count, so $j^{1-t}>\sqrt n$ eventually. This label has at least

$$
(1/(4\log2)+o(1))\log\log n
$$

distinct prime factors above $\sqrt n$.

Every such prime divides exactly one position $x\in(n-h,n]$, once only. Put $x=pv$. Then $v_p(n!)=v$, $v_p((n-h)!)=v-1$, since $p^2>n$ and $p>h$. The label $D_j/D_i$ requires $v_p(j!)$ odd and $v_p(i!)$ even. Hence all these $v$ are odd when $j=n$, and all even when $j=n-h$. The positions have exactly the same parities as the $v$, and no position can support two such primes. There are only $h/2$ positions of the required parity. This contradicts $c_0<1/(2\log2)$ and proves the independence statement.

For a consistency check the known gap-two pair $5,7$ has the label 5 at the first index and 35 at the second, giving $u=7$ and $a=n=7$ in the $h\equiv2\pmod4$ obstruction. Indeed $a^h u^2$ is a fourth power, while (1) fails. The moving-center hypothesis is essential to this approximation proof, and no conclusion is claimed for arbitrary labels at even gaps.
