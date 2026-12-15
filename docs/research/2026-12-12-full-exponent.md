# The full exponent of each ratio

**PRO-11.** Suppose $n,R$ are integers, $n\ge10^9$, $n+1\le R$, $N=n!$, $L=\log n$, and $x^2=N+1$, $y^2=RN+1$ for positive integers $x,y$. Put $K=\mathbb Q(\sqrt R)$ and $\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$ as in the [odd-exponent proof](2026-12-12-odd-exponents.md).

Assume $\log R\le\sqrt n/45$. **Unconditionally, every positive integer $m$ with either $\gamma_\pm=w^m$ for some $w\in K$ divides 12 or 10.** This includes roots of norm $-1$. Under Dirichlet GRH, $m$ must divide 12 if $\log R\le .45n^{3/10}$ by the [explicit fifth-power test](2026-12-12-fifth-power.md).

## Excluding eighth powers of either norm

The [odd-exponent proof](2026-12-12-odd-exponents.md) leaves $8\mid m$ and $20\mid m$ to exclude. For an eighth root in $K$ of norm $+1$ use the [bounded-fields note, §3](2026-12-12-bounded-fields.md) directly. There its size comparisons hold also at the present bound for $\log R$. The argument uses only the norm and local orders once the eighth root is in $K$. For norm $-1$, the same argument applies at odd primes $r$ in the cell $T=D$ or $C$, except that an inert prime gives $w^r\equiv-1/w$ for the eighth root. Since $w^8\equiv-1$ and $w$ has residue order 16, this gives $r\equiv7\pmod{16}$ at inert primes. At split and ramified primes we still have $r\equiv1\pmod{16}$. The dyadic contradiction needs no norm condition and rules out an even $T$. Thus it suffices to show

$$
\sum_{r\equiv1,7\bmod16}v_r(N)\log r
 <\tfrac14\log N-.005n,
$$

which contradicts (4) of the bounded-fields note, since $\frac12\log R+\log4<.005n$.

## The second quarter estimate

Use the notation $B,C,T_\omega,H,S$ of the [quarter note](2026-12-12-quarter.md). In place of its even character take the character $\omega$ modulo 16 whose values on the eight odd residues in increasing order are

$$
1,i,i,1,-1,-i,-i,-1.
$$

This has kernel $\lbrace1,7\rbrace$ and its square $\chi$ is the character of 2. Thus (2) of the quarter note applies to the present classes. We give constants to prove

$$
\Re T_\omega/n<.46,\qquad T_\chi/n<-.27.
$$

These suffice because $v_2(N)\log2>.69n$.

For $\omega$, summing the terms through 127 gives the following intervals for $(\Re B_{127},\Im B_{127},\Re C_{127},\Im C_{127})$,

$$
(1.018,1.019),\quad(.417,.418),\quad(-.014,-.013),\quad(.404,.405).
$$

Use the explicit rational series and remainder in the quarter note for each logarithm. Each coordinate of each tail is a sum of two alternating series with step eight, starting positive. Hence each tail coordinate is positive and at most $2/129$ for $B$ or $2\log(129)/129$ for $C$. Thus

$$
|B|>1.10,\quad \Re B<1.035,\quad \Im B<.434,
 \qquad \Re(C/B)\le\frac{.063\cdot1.035+.481\cdot.434}{1.10^2}<.227.
$$

The partial character sums over any interval have modulus at most $\sqrt8$ since each coordinate varies in an interval of length two. For $H$ we therefore have $|H|\le4$ by $\sqrt8+|B|<4$, and $|H(1)|<.5$. The slopes have modulus below $1.3$. Indeed the real and imaginary parts of the sum of $\omega(m)/m$ are nonnegative and attain their maxima in the first positive block, by pairing each negative term with the following smaller positive term in its residue class modulo eight. The maxima are $1+1/7$ and $1/3+1/5$. The jumps have modulus below $2.13$.

Now use exactly the convolution identity and partial summation of §2 of the quarter note. The initial segment $l\le n/100$ costs $.08n$. The remainder costs at most $.01n(.5+.04+(1.3+2.13)\log100)$, using $|S(t)|\le.01t$ for $t\ge10^7$ as in that proof. The series tail costs at most $3\log n$. Thus $|nC-BT_\omega|<.25 n$, implying the claimed bound since $.227+.25/1.10<.46$.

For $\chi$, the truncation at 32 in the quarter note gives $.622<B_{32}<.623$ and $-.397<C_{32}<-.396$. For $f(x)=1/x$ or $\log(x)/x$ the corresponding tail is the alternating sum of $f(33+4k)-f(35+4k)$ over $k\ge0$, beginning positive. Its terms decrease to zero by convexity and monotonicity on that range. The first differences at 33 are below $.002$ and $.005$ respectively. Hence $0<B<.625$ and $C<-.39$. Since the partial sums from 1 have modulus at most one, interval sums at most two, and $|B|<1$, the convolution estimate of §3 of the odd-power note for modulus 9 applies unchanged. In particular $|nC-BT_\chi|<.22n$, so $T_\chi/n<(-.39+.22)/.625<-.27$ as required.

## Excluding exponent 20

Suppose $\gamma=w^{20}$ with $w\in K$. Choose $w>0$. Then $w>2$ and $N_{K/\mathbb Q}w=\eta\in\lbrace1,-1\rbrace$. Put $u=w^2$ of norm one, $c/b=u+u^{-1}$ in lowest terms with $b>0$. The reciprocal polynomial $\Phi_{20}(Z)=Z^8-Z^6+Z^4-Z^2+1$ gives the integer

$$
M=b^4u^{-4}\Phi_{20}(u)>w^8/2,
$$

prime to $b$ by the trace recurrence. Hence $\log M>\tfrac15\log N-\log2$.

At any prime $r\mid M$, $u,w$ are local units. At 2, the polynomial reduces to $\Phi_5(Z)^2$, impossible because the residue field has at most four elements. At 5 it reduces to $\Phi_4(Z)^4$, so $w$ would have order eight. This is impossible in a split or ramified residue field, and at an inert prime $w^{6}=\eta$ in the residue field, also impossible. At all other primes, $u$ has exact order 20 and $w$ exact order 40. Thus $r\equiv1\pmod{40}$ at a split or ramified prime. At an inert prime $w^r=\eta/w$ in the residue field, so $r\equiv-1\pmod{40}$ if $\eta=1$, and $r\equiv19\pmod{40}$ otherwise.

Since $\Phi_{20}(u)$ divides $u^{20}-1=\gamma^2-1$ locally, the argument of (2)–(4) in the odd-exponent note gives $\log M\le\frac12\log R+W$, with $W$ the factorial log weight of the two indicated classes. For either pair of classes Ramaré and Rumely give total $\theta(t)\le.128t+2\sqrt t$ since $2(1+.023269)/16<.128$. Up to 40 only 19 is possible. As in (5),

$$
W/n\le .195+\frac{41}{40}\bigl(.129+.128(L-3.68)+4/\sqrt{40}\bigr)
 <\tfrac15(L-1)-.01.
$$

This contradicts the preceding lower bound.

## Consequence for the regulator

Whenever one ratio is a unit (in particular when $k=1$ or $\ell=1$, by the rational trace identities in the Dirichlet-gap note), it is a power of the least unit $\varepsilon>1$ of either norm. By the preceding exclusions the largest possible exponent is 12. Since $\gamma_\pm>\sqrt N$ this gives

$$
\log\varepsilon>\tfrac1{24}\log N.
$$

This is unconditional. The class number bound of the regulator-gap note gives $\operatorname{sf}(R)\gg_j n^2 h_K^2$ for such a pair at every fixed gap $j$, without GRH. For example $R-1$ prime forces one ratio to be a unit. The explicit test for a single pair is the corresponding direct inequality

$$
\sqrt{\operatorname{sf}(R)}\left(\tfrac14\log\operatorname{sf}(R)+\log2\right)>
 \tfrac1{24}h_K\log N.
$$

Sources are the quarter, bounded-fields, odd-exponent and regulator-gap notes, with their cited inputs. In particular the prime estimate is from Ramaré and Rumely, Theorems 1 and 2, as in the original quarter proof.
