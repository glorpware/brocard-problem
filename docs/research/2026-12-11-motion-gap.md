# Gaps from the positive part and ranks of neighboring squareclasses

The arguments use C10.5, C10.6, C10.19 and C10.20 and the approximation arguments already recorded for A7.12. All links below use paths from the project repository root. See in particular `docs/research/2026-12-11-{joint-signs,sharp-gap,budgeted-digits,four-motion}.md`. No new external input is needed.

## 1. Statements

Put $L=\log N$, $M=\log L$ and $w_p=\log p/p$. Use distinct Brown indices $i_1,\ldots,i_k\in[N,N+H]$ with integers $N,H$ and $1\le H\le N/L^2$. At each solution choose **either** factor of the consecutive split $i_j!/4=u_j(u_j+1)$, $u_j>0$, and put $d_j=\operatorname{sf}(\text{chosen factor})$, with $\operatorname{sf}$ denoting squarefree part modulo squares. Assign sign $s_j(p)=-1$ to the chosen factor's prime powers and $+1$ to the others. Both choices are allowed independently. All assertions concern sufficiently large $N$.

**A weighted gap law.** Fix $k\ge 2$. Take

$$
y\ge \max(\exp(C_k L^{3/4}),\max_j\log d_j),\qquad y\le N,
$$

with $C_k$ sufficiently large. More generally one may replace the condition on $d_j$ by
$\sum_{y<p\le N,\ p\mid d_j}w_p\le B$ for each $j$, with fixed $B$. For real $c_j\ge0$ put $\lambda=\min_{\epsilon_j=\pm1}|\sum_j c_j\epsilon_j|$. Then uniformly in the $c_j$,

$$
2\sum_{j<l}c_j c_l\log\frac N{\max(y,|i_j-i_l|)}
 \le \left(\sum_j c_j^2-\lambda^2\right)\log y+
                  O_{k,B}\big((\max c_j)^2\big).                  \tag{1}
$$

In particular for all coefficients one,

$$
\prod_{j<l}\frac{N}{\max(y,|i_j-i_l|)}\ll_{k,B} y^{\lfloor k/2\rfloor}.
                                                                    \tag{2}
$$

Writing $m=k$ for odd $k$ and $m=k-1$ for even $k$, we get
$\max(y,H)\gg_{k,B} N y^{-1/m}$. For $k=2$ this recovers the form of C10.21. For three indices with a square on either side at each index, (2) forces the product of the three truncated gaps to be $\gg N^3 \exp(-C_3 L^{3/4})$, compared with $N^3 \exp(-3C L^{3/4})$ from using the pair estimate separately with its own constant $C$. The constants in the prime cutoffs can differ, so this is a comparison at common $y$ only. The comparison of powers of $y$ is most transparent for $y=N^a$ with fixed $0<a<1$: if $a<m/(m+1)$ then $H\gg N^{1-a/m}$. For example, three indices with all $\log d_j\le N^{1/3}$ require $H\gg N^{8/9}$.

**Independent products, without assuming any $d_j$ is small.** Put $D=\operatorname{sf}(N!)$. For $r\ge2$ linearly independent vectors $(b_v,a_{v1},\ldots,a_{vk})$ over $\mathbb F_2$, set

$$
q_v=\operatorname{sf}\left(D^{b_v}\prod_j d_j^{a_{vj}}\right),\qquad
 S=\log\operatorname{rad}\left(\prod_{v=1}^r q_v\right).
$$

Here $\operatorname{rad}$ includes each distinct prime once. Then

$$
\max(H,S)\gg_k N^{1-2^{1-r}}.                                      \tag{3}
$$

In fact the constant is absolute and $k,r$ may grow if $H\le N/(L^2M)$, by the last paragraph of §4. In particular any two such products at $H=o(\sqrt N)$ must together carry log support $\gg\sqrt N$. For any fixed $a<1/2$ and $H\le N^a$, at most one nonzero vector has $\log q_v\le N^a$. This also implies rank at least $k$ for the squareclasses $D,d_1,\ldots,d_k$ in that range.

For $k=3$ we have a refinement that depends on the individual gaps. In this refinement require $N=\min_j i_j$ whenever a product involves $D$. Take
$y=\max(\exp(C_3 L^{3/4}),S)$. If $y\le N$ then

$$
y\prod_{j<l}\max(y,|i_j-i_l|)\gg N^{4-2^{3-r}}.                   \tag{4}
$$

It holds for $2\le r\le4$. When $r=2$, $S\le N^{o(1)}$ requires $H\ge N^{2/3-o(1)}$. This applies, for example, if the three $d_j$ are all equal, regardless of their common size. The two vectors can then represent $d_1d_2$ and $d_1d_3$. For $r=3$ the exponent on the right is 3, as in (2), and we can include independent *combinations* instead of the original labels.

## 2. Prime estimates for fixed tuples

For $p\le N$ write $Y_j(p)=-(-1)^{v_p(i_j!)}$. For $y\ge\exp(C_k L^{3/4})$, $y\le N$, and distinct indices as above without any solution hypothesis, we have

$$
\sum_{y<p\le N}w_p\prod_{j\in J}Y_j(p)=O_k(1)\quad(|J|\text{ odd}),   \tag{5}
$$

$$
\sum_{y<p\le N}w_pY_j(p)Y_l(p)
     =\log\frac N{\max(y,|i_j-i_l|)}+O(1)\quad(j\ne l).              \tag{6}
$$

The pair cutoff constant in (6) may be absolute. For pairs with $h=|i_j-i_l|\le i_{\min}\exp(-C(\log i_{\min})^{3/4})$, where $i_{\min}$ denotes the smaller of the two, use C10.20 directly. Increase the cutoff constant to allow the change of anchor and trim at $N$, at cost $O(1)$ by Mertens. For the other pairs $h>N^{.9}$ eventually. It suffices to prove (5) and this large-gap case of (6).

**Above $2\sqrt N$.** Only $g(i_j/p)=(-1)^{\lfloor i_j/p\rfloor}$ occurs, with the extra minus sign for each $Y_j$. By (6) of the sharp-gap proof, the prime sum equals the corresponding $dx/x$ integral up to $o_k(1)$. Here is explicit justification of this transfer and its uniformity. On the period-two circle interpolate $g$ linearly through each jump in distance $L^{-10}$ and take the Fejér mean of degree $\lfloor L^{30}\rfloor$. The uniform error to the interpolated function is $O(L^{-20}M)$ by the first moment of the kernel. A piecewise linear majorant of the jump neighborhoods, equal to one there and zero outside twice the width, can be treated by the same uniform approximation and addition of the error. The integral of each majorant is $O(L^{-9})$ after $t=i_j/x$, by summing $1/t$ over consecutive periods since $t\ge1$. The Fourier degrees and coefficient sums of all products are bounded by fixed powers of $L$, and all numerators in (6) of the sharp-gap proof have size $\le N^3$. Its error can save any fixed inverse power of $L$. This proves the transfer for any fixed number of factors.

In the resulting integral let $t=N/x$ and $a_j=(i_j-N)/N$. On each period $[2u,2u+2]$ for $u\ge1$ replace $a_j t$ in $g(t+a_j t)$ by $2u a_j$ and replace $1/t$ by $1/(2u)$. The affected set per sign has length $O(a_j)$ and the total cost is $O_k(\sum_{u\le N}(u^{-2}+H/(uN)))=O_k(1)$. Partial periods have bounded cost. Odd products of the frozen functions have mean zero by translation by one. For a pair the mean is $\Phi(2uh/N)$ with $\Phi(b)=\tfrac12\int_0^2 g(t)g(t+b)\thinspace dt$. Undo the freezing and the weight replacement in this expression at the same cost by Lipschitz continuity. Then $\int_1^U\Phi(ht/N)\thinspace dt/t=\log\min(U,N/h)+O(1)$ for $U\ge1$, since $\Phi(0)=1$ and it is periodic of mean zero. In the large-gap case this gives exactly (6) with $U=N/\max(y,2\sqrt N)$.

**Below $2\sqrt N$.** We prove an $o_k(1)$ bound for the needed products using (3) of the sharp-gap proof. Use dyadic pieces $(P,2P]$ with $P\ge y/2$, set $\ell=\log P$, $Z=\ell^3/L^2$ and $J_0=\lfloor\log(N+H)/\ell\rfloor\le 2L/\ell$. Split a piece at the last active digit boundary for each index so every row has a fixed number $J_j\le J_0$ of active digits $s$ with $p^s\le i_j$. There is at most one boundary per row since $P/2^{J_0}\to\infty$. Write $d\nu=(\log p)/P$ on the primes of one such piece; its mass is $O(1)$.

First replace each first wave by its period-two Fejér mean of degree $Q=\lfloor L^{3/2}\rfloor$. These means are bounded by one and have only odd half-integer harmonics $m/2$ ($m$ odd), of coefficient sum $O(1+M)$. The $L^1(\nu)$ cost per piece is $O(M/Q)$ per row. Indeed a jump neighborhood of width $u\ge Q^{-1}$ has mass $O(u)$ by the same tapered majorant as above with degree $L^{30}$, now using (3) of the sharp-gap proof since $i_j/P\gg\sqrt N$. Its nonconstant terms cost a polynomial in $L$ times $e^{-bZ}$, negligible as $Z\gg L^{1/4}$. Sum the pointwise Fejér error $O(\min(1,1/(Qu)))$ dyadically in distance from the jumps. These costs sum to $o_k(1)$ over $O_k(L)$ pieces.

If $J_j\ge2$, also replace the last wave by its Fejér mean of degree $\lfloor L^{40}\rfloor$. This time ignore jump neighborhoods of width $L^{-10}$, with pointwise error $O(L^{-30})$ elsewhere. When $i_j/P^{J_j}\ge P^{.9}$ the jump count follows as for the first wave, using (3) at that digit instead. Otherwise, on the active part the preimage about each positive integer $r$ has length $O(PL^{-10}/(J_j r))$ by the inverse derivative. The relevant $r$ have sum of reciprocals $O(1+J_j)$ by the ratio of endpoints, and there are $O(P^{.9})$ of them. Counting integers and multiplying by $O(L/P)$ gives a $\nu$-cost $O(L^{-9}+LP^{-.1})$. This too is summable. There is no overlap with the first-wave replacement at $J_j=1$.

It remains to approximate digits $2\le s<J_j$. Use the cumulative polynomial and its nonnegative error majorant $R$ in §§3–4 of A7.12, with $\alpha_s=1/2$ and $T=\lfloor\kappa Z\rfloor$ for sufficiently small $\kappa=\kappa(k)>0$. Include the modulators of modulus one. If this list is empty use the exact constant 1 and error zero. Both polynomial and majorant have Fourier coefficient sum $\le\exp(A(J_0+T))$ for an absolute $A$, and frequencies at most $2^T+1$ in each variable. For the even integer $r=2\lceil k/2\rceil$, we have

$$
\int R^r\thinspace d\nu\ll_k \exp(-c_k Z).                                  \tag{7}
$$

Indeed any nonconstant vector of frequencies in $R^r$ has at least one active exponent $s<J_j$ so its phase size in (3) of the sharp-gap proof is at least $P$ and at most $N^3$ for small $\kappa$. Its contribution summed over the Fourier expansion is $\ll\exp(rA(J_0+T)-b Z)$. For the constant coefficient take the torus $L^r$ norm in separate variables. Each $E_u,B_u$ in A7.12 is nonnegative, bounded by an absolute constant and has mean $\ll (u+1)2^{-u}$, hence norm $\ll_r((u+1)2^{-u})^{1/r}$. Each term in the error majorant is a product on distinct coordinates with indices summing to $T$. Factor out $2^{-T/(2r)}$ and sum the convergent series $\sum_{u\ge0}(u+1)^{1/r}2^{-u/(2r)}$ per coordinate. The triangle inequality gives $\Vert R\Vert_r\le 2^{-T/(2r)}\exp(A_r J_0)$, including the sum over possible endpoint digits. This proves (7) by first taking $\kappa$ small and then $C_k$ large, since $Z/J_0\ge \ell^4/(2L^3)$. Hölder on the piece now replaces the product of the middle waves at cost $O_k(e^{-c' _ kZ})$, by telescoping one row at a time, using bounded $L^r(\nu)$ norms for all factors. The first and last waves were replaced first while the other waves were bounded.

In the expanded product the first coefficient is $A_1=\tfrac12\sum_{j\in J} m_j i_j$ with nonzero odd $m_j$ of magnitude $\le Q$. For odd $|J|$ or a nonzero sum of the $m_j$, its magnitude is at least $N/4$ since $kQH=o(N)$. For a pair with opposite harmonics it has magnitude at least $h/2>N^{.9}/2$. Thus the phase size is $\ge P^{.45}$ and $\le N^3$ independently of the higher terms. Equation (3) applies and its saving absorbs $\exp(O_k(J_0+T+M))$ by the same parameter choices. Summing the pieces, whose $\nu$-bounds control the $w_p$ weights by partial summation on subintervals (or directly for absolute errors), proves (5)–(6).

## 3. Increasing tests of the signs

At anchor $N$, changing $v_p(N!/4)\log p/N$ to $w_p$ costs $O(1)$ in total variation by the first-floor error and the convergent higher power tails, as in §4 of the sharp-gap proof. There is total weight $L+O(1)$. For every nonempty $J$,

$$
\left|\sum_{p\le N}w_p\prod_{j\in J}s_j(p)\right|
 \ll 1 + L\sqrt{kH/N}                                                \tag{8}
$$

for $H\ge1$, $kH=o(N)$, by C10.5 for $|J|\ge3$ and its single and pair complements, using $e\ll H L$. Reorienting rows changes at most the sign of each correlation. For fixed $k$ and $H\le N/L^2$ this is $O_k(1)$.

Normalize $\max c_j=1$, the all-zero case being immediate. Write $U=\sum_j c_j Y_j$, $V=\sum_j c_j s_j$. The function

$$
f(t)=(t^2-\lambda^2)\mathbf1_{t>0}
$$

is nonnegative and nondecreasing on the **attainable** signed sums. On this set $f(t)+f(-t)=t^2-\lambda^2$, even at zero since then $\lambda=0$. At $p>y$, each $s_j\ge Y_j$ except possibly when $p\mid d_j$. These exceptions cost $O_{k,B}(1)$ after applying $f$, since $|f|\le k^2$ and $\sum_{p>y,p\mid d_j}w_p\le(\log d_j)/y$ in the size version. Thus

$$
\sum_{y<p\le N}w_p f(U)\le\sum_{p\le N}w_p f(V)+O_{k,B}(1).
$$

Any function on the cube bounded by $k^2$ is a linear combination of the sign products with coefficients of magnitude $\le k^2$, by averaging against those products in the uniform cube. Hence by (8) the right-hand main sum equals $\tfrac12(\sum c_j^2-\lambda^2)L+O_k(1)$ by reflection. On the left the odd part costs $O_k(1)$ by (5), and the even part is $(U^2-\lambda^2)/2$. Use (6) and Mertens. Rearrangement gives (1) and the displayed consequences, since for unit coefficients $\lambda=0$ at even $k$ and $1$ at odd $k$.

## 4. Counting independent combinations on odd blocks

Let $x_j(p)$ be the bit of $s_j(p)$, so $s_j=(-1)^{x_j}$. On primes where $v_p(N!)$ and all $v_p(i_j!)$ are odd, a prime $p>2$ divides $q_v$ exactly when $b_v+\sum_j a_{vj}x_j(p)=1\pmod2$. In particular outside the primes of the support product the sign word solves $r$ affine equations. Their solution set is empty or has uniform mass $2^{-r}$. In the consistent case translation by any solution sends the independent augmented vectors to vectors with zero constant terms, preserving independence. Expanding the affine indicator as $2^{-r}$ times the product of the $r$ two-term sign sums and using (8) bounds its total mass on all primes by

$$
2^{-r}L + O(1+L\sqrt{kH/N}).                                        \tag{9}
$$

The same upper bound plainly holds in the inconsistent case.

For (3) let $z=\max(H,S,\exp(C L^{3/4}))$ with the absolute pair cutoff constant, and suppose $z\le N$ (otherwise the claim is immediate). Use the two endpoints $N$ and $N+H$ in (5)–(6), with $H$ integral after rounding down if needed. At $p>z$ there is at most one multiple of $p$ in $(N,N+H]$. So if both endpoint valuations are odd, every intermediate valuation is odd. The total endpoint-odd mass restricted to $z<p\le N$ is

$$
\tfrac14\left(\log(N/z)+\log(N/\max(z,H))\right)+O(1)
      =\tfrac12\log(N/z)+O(1).
$$

The union of exceptional primes dividing any $q_v$ above $z$ costs at most $S/z\le1$. Comparison with (9) gives

$$
\log z\ge (1-2^{1-r})L-O(1+L\sqrt{kH/N}).
$$

Since $r\ge2$, for bounded error the cutoff $\exp(C L^{3/4})$ is too small to realize this bound eventually. This proves (3). For $H\le N/(L^2M)$ C10.6 gives $k=O(M)$, making the error absolute. Only the two endpoints use (5)–(6) here, so no growing-order prime cancellation is assumed.

For (4) we need the three selected valuations to be odd, but the valuation at the anchor need not then be odd when $p\le H$. **For this assertion take $N=\min_j i_j$ in the definition of $D$ and in $y$.** Equivalently, if $N$ is a separate left endpoint, replace $D$ by $\operatorname{sf}((\min_j i_j)!)$ for this assertion alone. With this choice the all-odd product of indicators is $2^{-3}\prod_j(1+Y_j)$. Use (5)–(6) on $p>y$, subtract at most $S/y$, and compare with (9) to obtain

$$
\log(N/y)+\sum_{j<l}\log(N/\max(y,|i_j-i_l|))\le 2^{3-r}L+O(1).
$$

This gives (4). The anchor condition is unnecessary when the products omit the $D$ coordinate.

## 5. Checks on the scope

The three known indices do not trigger any asymptotic threshold here. The argument gives no strictly positive power in (3) for $r=1$. A single consistent nonconstant affine equation permits exactly half the words, enough to contain all common odd valuations. No such strengthened claim is made. For example, at a square neighbor $d_j=1$ the vector selecting that label alone has empty support. Repeating a single empty label cannot reduce the same mass twice. This is why the vectors must be independent. The pair case of (2) recovers the powers of C10.21. For (4), if $r=4$ the independent augmented vectors span the full four-dimensional space, so in particular they generate the class $D$. In that case one can use the stronger empty-set bound in (9).
