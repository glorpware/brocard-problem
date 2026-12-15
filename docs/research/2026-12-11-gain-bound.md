# A gain estimate past the elementary descent

Use the [extreme-pair dichotomy](2026-12-11-triple-restrictions.md) and [the parity descent](2026-12-11-descent.md) through
$f\ge2$. For $D=1$ the gain satisfies

$$
G<2^{7/34}B^{89/34}.
$$

The letters $t,q$ below are local to this proof. In particular $t$ now denotes the integer $f$, and $q$ is a rational correction term. The branch $G<B^2$ suffices, so assume the exceptional branch
$D=h=1$, $s=r^2$. Set $t=f\ge2$, $g=(t^3-1)/e\ge1$. Since $eg=t^3-1$
and $e^3\equiv-1\pmod t$, $j=(g^3-1)/t$ is an integer. We claim
$t<4g^2$, so assume the opposite. Now

$$
e=(t^3-1)/g,\quad r=(e^3+1)/t,\quad
 B=(r^3-1)/e,\quad G=(B^3-1)/r,\quad C=G-B.
$$

Since $g\le\sqrt{t}/2$ and $t\ge4$, we have $e\ge63$, $r>e$ and
$t^2\le r$.
Write $U=r^2GC$. The two integers $Nx,Ny$ from the successive
ratios have sum $U-1$ and product $B^3GC^2$, by $s=r^2$ and $xy=B/G$.
Thus the smaller root $L$ of

$$
F(X)=X(U-1-X)-B^3GC^2=0
$$

must be integral.

We approximate this root to accuracy $220/e^3$. Since $0<C<G<r^8/e^3$, set

$$
a=r^{-3},\quad p=a+a^2+2a^3+5a^4+14a^5,\quad
 q=(1+2a)C/r^2,\quad V=Up+q .
$$

We first show $|L-V|<180/e^3$. In fact $B^3GC^2=U^2a+UC/r^2$,
so

$$
F(V)/U=U(p-p^2-a)+(C/r^2)(2a-2p-4ap)-p-(q^2+q)/U .
$$

The polynomial $p-p^2-a$ begins in degree six and its sum of
absolute coefficients is at most $23^2$. Also $p<2a$ and
$|2a-2p-4ap|\le52a^2$. Hence

$$
|F(V)|/U\le529/e^6+52/e^3+2/r^3+4/r^6+2/r^4<60/e^3 .
$$

Both $L,V<U/4$, since $F(U/4)>0$ and $V/U<2a+2/r^4$.
Now use $|F(V)|=|V-L|(U-1-V-L)$, whose last factor exceeds $U/3$.

Let $w=rt=1+e^3$, $y_0=r^3$, and set

$$
P=y_0^5-5y_0^4+11y_0^3-2w y_0^2-10y_0^2+4w y_0+5y_0-4w,
 \qquad H=y_0^3-3y_0^2+4y_0-w.
$$

We next approximate $V$ by

$$
X=P/e^6-rH/e^4+(y_0^2-y_0)/e^3-r/e .
$$

Indeed, put $S=e^3G=r^8-3r^5+3r^2-t$, $R=eB=r^3-1$.
In the following table the middle column collects all strictly
positive powers of $r$ in each product, treating $t$ as fixed.
The last column bounds the absolute value of the remaining terms.

| Product | Positive powers | Error at most |
| --- | --- | --- |
| $S^2 r^2p$ | $P$ | $8^2\cdot23$ |
| $RS r^2p$ | $rH$ | $2\cdot8\cdot23$ |
| $S(1+2a)/r^2$ | $y_0^2-y_0$ | $8\cdot3$ |
| $R(1+2a)/r^2$ | $r$ | $6/r^2$ |

For the first three errors sum the absolute coefficients of the
unexpanded factors multiplicatively. All omitted monomials have
size at most one since $t^2\le r$ and those with $t$ or $t^2$
have a strictly negative power of $r$. Therefore

$$
|V-X|\le1472/e^6+368/e^4+24/e^3+6/(er^2)<40/e^3 .
$$

Set $w=1+e^3$ as before. In modular arithmetic all denominators
$1+eg=t^3$ are units modulo powers of $e$. We have

$$
y_0=\frac{w^3}{1+eg},\qquad r=\frac{t^2 w}{1+eg}.
$$

Expansion as geometric series through the indicated powers gives

$$
P+e^3(y_0^2-y_0)\equiv-3ge+4g^2e^2+(7-6g^3)e^3
 +(9g^4-16g)e^4+(30g^2-14g^5)e^5\pmod{e^6},
$$

$$
\frac{w}{1+eg}(H+e^3)\equiv
 1-2ge+3g^2e^2+(4-5g^3)e^3\pmod{e^4}.
$$

Since $t^3=eg+1$ and $g^3=tj+1$, reduction of the last terms gives

$$
t^2(5g^3-4)=t^2+5j+5egj,\qquad
 -3t^2g^2=-3je-3(t^2+j)/g.
$$

Therefore for some integer $k$,

$$
X-k=\frac{A_1}e+\frac{A_2}{e^2}
 +\frac{7-6g^3+2t^2g}{e^3}+\frac{4g^2-t^2}{e^4}-\frac{3g}{e^5},
$$

where

$$
A_1=t^2+2j+30g^2-14g^5,\qquad
 A_2=9g^4-16g-3(t^2+j)/g.
$$

For $g=1$ we have $j=0$ and $A_1=t^2+16$. The exact expression
for $X-k$ and $|L-X|<220/e^3$ give

$$
|e(L-k)-A_1|<220/e^2+4(t^2+16)/e<5(t^2+16)/e.
$$

Since $5/e<1/10$ and $(t^2+16)/e\le32/63$, this gives $0<L-k<1$,
a contradiction.

For $g>1$, $g^3-1\ge t\ge4g^2$, so $g\ge5$, $t\ge100$ and $j<g/4$.
Here $t^2\equiv-j\pmod g$, so $A_1\equiv j\pmod g$, nonzero
since $tj\equiv-1\pmod g$. Using $e>t^3/(2g)$ gives

$$
|A_1|/e\le 2g/t+g^2/t^3+60g^3/t^3+28g^6/t^3<3/4,
$$

$$
|A_2|/e\le18g^5/t^3+32g^2/t^3+6/t+6j/t^3<1/4.
$$

The remaining terms, multiplied by $e$ and including the approximation
error, have absolute sum at most

$$
(7+6g^3+2t^2g+4g^2+t^2+3g+220)/e^2
 \le10t^2g/e^2<40g^3/t^4<1/4 .
$$

Thus $|e(L-k)-A_1|<1/2$. This gives $0<|L-k|<1$, impossible.

We have proved $t<4g^2$, hence $e<t^3/g<2t^{5/2}$.
Consequently $r<2^{7/5} e^{13/5}$,
$B<2^{7/13}r^{34/13}$ and

$$
G<2^{7/34}B^{89/34}.
$$
