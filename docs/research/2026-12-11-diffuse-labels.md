# Diffuse squarefree labels and a common exceptional set

This uses [joint-signs](2026-12-11-joint-signs.md), [sharp-gap](2026-12-11-sharp-gap.md), [four-motion](2026-12-11-four-motion.md) and [high-motion](2026-12-11-high-motion.md). An aligned dyadic coordinate can replace the stable bands if one retains the exact factorial measure and works on a sufficiently short window. This permits sparse errors even among the largest prime blocks. A short Fourier truncation also gives a qualitative endpoint.

## Statements

Fix $c=1/100$, let $N$ be a large integer, $L=\log N$, $M=\log L$, and consider Brown indices $i$ in

$$
[N,N+cN/L].
$$

Write $i!/4=u_i(u_i+1)$ and choose $d_i$ to be the squarefree part modulo squares of **either** neighbor, separately at each index. For sets of primes put

$$
W(S)=\sum_{p\in S}\frac{\log p}{p}.
$$

One common exceptional set $\Omega\subseteq\lbrace p\le N\rbrace$ may be chosen arbitrarily on this window. Fix $0<\gamma\le 1/4$ and $B>0$. Suppose

$$
W(\Omega)\le B L^{1-\gamma},\qquad
 W(\lbrace p\le N:p\mid d_i\rbrace\setminus\Omega)\le B L^{(1-\gamma)/2}. \tag{1}
$$

The number satisfying these conditions is

$$
O_{B,\gamma,\epsilon}(L^{1-\gamma+\epsilon})
                 \qquad(\epsilon>0).                               \tag{2}
$$

If the second bound holds with $o(\sqrt L)$ and the first with $o(L)$, uniformly along the counted family as $N\to\infty$, the number is $o(L)$.

For example, without choosing any exceptional sets in the problem statement, take $\gamma=1/4$. The indices with some choice of $d_i$ satisfying

$$
\sum_{\substack{p\mid d_i\cr p>\exp(B(\log i)^{3/4})}}
       \frac{\log p}{p}\le B(\log i)^{3/8}
$$

number $O_{B,\epsilon}((\log X)^{11/4+\epsilon})$ through $X$. This follows by including the small primes in $\Omega$, increasing the constant, using $O(j)$ windows on $[e^j,e^{j+1}]$, and summing. The analogous count with $W(\lbrace p:p\mid d_i\rbrace)=o(\sqrt{\log i})$ is $o((\log X)^3)$. The weighted condition can allow a label with logarithm of order $i$ because all primes in $(i/2,i]$ together have bounded $W$. This is an observation about the condition, without an assertion of such Brown examples. Neither estimate applies automatically to unrestricted labels.

## Common sign and gap bounds

Use $a=L^{-\gamma}$ for (1). For the qualitative claim first take a sufficiently small fixed $a>0$, with $W(\Omega)\le aL$ and the remaining weight at most $\sqrt{aL}$. In both cases write the bounds as $BaL$ and $B\sqrt{aL}$ with $B=1$ for the latter case. Constants below can depend on $B$, and are independent of small fixed $a$, although how large $N$ has to be may depend on $a$. Set $\beta=\sqrt{a/L}$.

Select $1\le k\le L$ indices on which the dyadic block lies uniformly either on the chosen neighbor or on its complement, by pigeonholing. Orient the actual prime signs $s_i$ to be negative on the chosen neighbor and positive on its complement. Define

$$
d\mu(p)=\frac{\log p}{pL},\qquad
 d\nu(p)=\frac{v_p(N!/4)\log p}{NL},\qquad
 Y_i(p)=-(-1)^{v_p(i!)},\qquad
 V=\sum_i s_i,\quad U=\sum_i Y_i
$$

on the primes through $N$. The total variation distance of the two measures is $O(1/L)$ by summing the first floor errors and the convergent higher power tails, and $\nu\le 2\mu$. The negative deviation of $s_i-Y_i$ outside $\Omega$ has integral at most $2B\beta$ for $\mu$ and $4B\beta$ for $\nu$, since an odd valuation is required and the block must lie on the chosen side. Removing $4$ preserves parity also at $2$.

By the single and pair bounds of joint-signs with the common base $N$, allowing row sign reversals, we have

$$
\left|\int s_i\thinspace d\nu\right|,\ \left|\int s_i s_j\thinspace d\nu\right|
          \le 2c/L\quad(i\ne j)
$$

eventually, since $\log(8\max_i i!/N!)\le 2cN$. In particular

$$
\int V^2\thinspace d\nu\le k+2ck^2/L,\qquad
                 \nu(2)V(2)^2\ge (\log 2)\thinspace k^2/(2L).                \tag{3}
$$

Here $\nu$ has mass at most one.

Let $y=\exp(AaL)$ with $A$ sufficiently large and absolute. Sharp-gap gives the single $Y_i$ bound $O(1/L)$ against $\mu$ on every upper tail starting at $y$ or larger, trimming from $i$ to $N$. The same holds for $\nu$ by total variation. Since the uncontrolled low range has mass $O(a)$, the bound for the negative deviation and the single estimates give

$$
\int |s_i-Y_i|\thinspace d\mu\ll a.                        \tag{4}
$$

For $i<j$ and $h=j-i$, the pair estimates and (4) imply $\int_{p>y}Y_iY_j\thinspace d\mu=O(a)$. If $h\le i/\exp(C_0(\log i)^{3/4})$ with $C_0$ the sharp-gap constant, (1) of sharp-gap, trimming from $i$ to $N$, gives $\log(i/\max(y,h))\ll aL$. Otherwise the same conclusion is automatic. Taking $a$ small enough and $C$ large enough, both with constants fixed independently of $a$, gives

$$
h\ge N e^{-\alpha L},\qquad \alpha=Ca.
$$

We take $C>A$. Also for every fixed $s\ge2$ and every nonempty subset of at most $2s$ indices,

$$
\left|\int\prod_{i\in J} Y_i\thinspace d\mu\right|\ll_s\alpha. \tag{5}
$$

Indeed joint-signs bounds the actual product by $O_s(L^{-1/2})$ after normalization and total variation, and (4) permits the replacements. The size of $k$ does not enter this fixed-order application.

## Recovery on the moving primes for the power bound

In the rest of this section take $a=L^{-\gamma}$ and fix $s\ge2$. Put

$$
\Delta=\alpha^{1-1/s},\qquad
 \mathcal P=[e^{10\alpha LM},N^{1-2\Delta}]
$$

on the primes. By the gap, (5), and the unchanged first-wave prime estimate, the inputs in §1 of high-motion all hold. Apply §§2–4 there to these inputs directly, with no bound on the size of the squarefree labels. They give

$$
\int_{\mathcal P} U^2\thinspace d\nu\ge k-O_s(k\Delta+k^2/L^2),\qquad
 \int_{\mathcal P} |U|^{2s}\thinspace d\nu\ll_s k^s M^{2s+1}.                  \tag{6}
$$

Multiplying $\Delta$ in that proof by a fixed positive constant leaves its comparisons unchanged. On $\mathcal P$ the weight ratio $\nu/\mu$ equals $1+O_D(L^{-D})$ for every fixed $D$ by the first floor and higher power tails, so the use of $\nu$ in (6) costs negligible error.

Let $R=\mathcal P\setminus\Omega$ and $E=\int_{R^c} V^2\thinspace d\nu$. The complement has mass $O(\Delta)$, contains the dyadic atom, and $\nu(\Omega)=O(\alpha)$. Writing $K=M^{1+1/(2s)}$, Hölder and (6) give

$$
\int_R U^2\thinspace d\nu\ge k-O_s(k\Delta K^2+k^2/L^2),\qquad
 \left|\int_R U\thinspace d\nu\right|\ll_s k/L+\sqrt k K\alpha^{1-1/(2s)}.     \tag{7}
$$

For the latter bound use the single tail estimates at both endpoints of $\mathcal P$ and Hölder on the removed part. The integral of $V$ over $R$ is bounded in absolute value by $O(k/L+\sqrt{\Delta E})$ by (3) and the single bounds. Combining with the one-sided deviation gives

$$
\int_R |V-U|\thinspace d\nu\ll_s \sqrt{\Delta E}+k\beta+
                                      \sqrt k K\alpha^{1-1/(2s)}.     \tag{8}
$$

In this formula $k/L\le k\beta$.

Use $V^2\ge U^2-2D|V-U|-|U|^{2s}/D^{2s-2}$ with $D=\sqrt k K\Delta^{-1/(2s)}$. Integrate on $R$ and add $E$ on its complement. Completing the square while keeping $E/2$ and using $\alpha\le\Delta$ gives

$$
\int V^2\thinspace d\nu\ge k+E/2
       {}- O_s\big(k\Delta^{1-1/s}K^2+k^2/L^2+Dk\beta\big).
$$

Indeed the correction from $\sqrt{\Delta E}$ costs $O_s(\Delta D^2)$ and the last term of (8) times $D$ costs at most $k K^2\Delta^{1-1/s}$. By (3), $E/2$ dominates the upper error $2ck^2/L$ with a fixed positive margin. Absorb $k^2/L^2$ and complete the square once more in $\sqrt k$ after division by $k$, obtaining

$$
k\ll_s L K^2\Delta^{1-1/s}+ L^2K^2\Delta^{-1/s}\beta^2
       \ll_s L M^{2+1/s}\alpha^{(1-1/s)^2}.                          \tag{9}
$$

The last inequality uses $L\beta^2=a\le\Delta$. This is $o(L)$ for fixed $s$, so the cap $\lfloor L\rfloor$ was not needed eventually. Take $s$ sufficiently large in terms of $\epsilon,\gamma$ and restore both dyadic orientations to obtain (2).

## Qualitative endpoint via bounded harmonics

Now $a$ is a small fixed constant, $\alpha=Ca$, $\Delta=\sqrt\alpha$, and use

$$
\mathcal P=[N^{10\alpha},N^{1-2\Delta}],\qquad
 J=\log(2/\alpha).
$$

We prove, with absolute implied constants as $N\to\infty$ for each such $a$, that a real function $W_0$ on this range satisfies

$$
\begin{split}
 \int_{\mathcal P} U^2\thinspace d\nu&\ge k-O(k\Delta+k^2/L^2),\\
 \int_{\mathcal P} |W_0|^4\thinspace d\nu&\ll k^2 J^5,\\
 \int_{\mathcal P} |U-W_0|^2\thinspace d\nu&\ll k\alpha J+k^2/L^2.
 \end{split}
\tag{10}
$$

The proofs of the first-wave estimates in §2 of four-motion apply here. More explicitly, on the present smaller interval use the estimates there with their original power cutoff $\alpha_0=C_0' L^{-1/4}$, which tends to zero. For nonzero first numerators $|A|\ge N^{1-3\alpha}$ through $N^3/2$, the uniform negligible bound in its (7) still holds. Below $2\sqrt N$ this follows from $|A|/(2P)\ge P^{.45}$ for small fixed $\alpha$ on the dyadic pieces. Above it use sharp-gap (6) and $\max(\mathcal P)/|A|\le N^{3\alpha-2\Delta}$. As before $\nu/\mu=1+O_D(L^{-D})$ on the range.

Write $Y_i=-g(i/p)H_i$ as in four-motion. For $W_0$ replace each $g$ by its Fejér mean of degree $Q=\lceil 1/\alpha\rceil$. For the diagonal of the last assertion of (10), the squared error per index is $O(\log(2Q)/Q)$ by the jump estimates of four-motion §2, since the functions are bounded by one. In detail the Fejér error is $O(\min(1,1/(Qu)))$ at distance $u$ from the jumps and each neighborhood of width $u\ge1/Q$ has mass $O(u)$, uniformly for large $N$. For off-diagonal products in both second moments first approximate any remaining full wave to degree $\lfloor L^{100}\rfloor$ as there. All coefficients in each first wave or difference are $O(1/|m|)$ at nonzero odd $m$. Terms with $|mi+lj|<N^{1-3\alpha}$ are confined to one rational line by elimination. In a reduced pair the magnitudes are unequal by the gap and both $\gg L$ by $|i-j|\le cN/L$. Their multiples thus have total absolute coefficient $O(L^{-2})$. All other terms are negligible by the first numerator estimate just given. This proves both second moment statements.

For the fourth moment use high-motion §2 with $s=2$ and $\Delta\le\delta\le1/2$. Every ordered pair of distinct indices is good there for its fixed test degree, because a vector with nonzero coefficient sum has dot product of magnitude at least $N/2$ eventually, and otherwise use the gap. Thus (5) here and that section give $E_2(\delta)\ll k^2/\delta$, since $\delta/\alpha\ge1/\sqrt\alpha$ exceeds the needed absolute constant. Repeated entries contribute only $O(k^2)$ further terms by the gap. For each odd $m$ with $|m|\le Q$ the dyadic strip argument in high-motion §4 gives fourth moment $O(k^2)$ per strip for $\sum_i \mathrm e(mi/(2p))H_i$. The large numerators in that argument use the original independent dyadic criterion $|A|/(2P)\ge P^{.45}$ below $2\sqrt N$ and the direct integral above it. There are $O(J)$ strips. The coefficient sum over $m$ is $O(J)$, giving (10) by the triangle inequality in fourth norm. All degree-dependent negligible errors are absorbed for sufficiently large $N$ at each fixed $a$.

Set $R,E$ as before. On $\Omega\cap\mathcal P$ the squared norm of $U$ is $O(k\sqrt\alpha J^{5/2}+k^2/L^2)$ by (10), and the absolute first moment there is $O(\sqrt k\thinspace\alpha^{3/4}J^{5/4}+k/L)$ by Cauchy–Schwarz. This gives

$$
\int_R |V-U|\thinspace d\nu\ll \sqrt{\Delta E}+k\beta+
                                      \sqrt k\thinspace\alpha^{3/4}J^{5/4}.
$$

For $D>0$ clip $W_0$ to $[-D,D]$, obtaining $W_1$. Then

$$
V^2\ge 2W_1 V-W_1^2
 \ge U^2-2D|V-U|-2|U-W_0|^2-2|W_0|^4/D^2.
$$

Take $D=\sqrt k J^{5/4}\Delta^{-1/4}$. Integrate as before, retain $E/2$, and use (3) to obtain

$$
k^2/L\ll k\Delta^{1/2}J^{5/2}+Dk\beta,\qquad
 k\ll L\Delta^{1/2}J^{5/2},
$$

where $L\beta^2=a\le\Delta$. The right side divided by $L$ tends to zero as $a\downarrow0$, with absolute constants. First taking a small enough fixed $a$ removes the cap on $k$ for large $N$. Under the two little-oh hypotheses every small fixed $a$ eventually applies, proving the claim after restoring the two orientations.

## Scope check

The dyadic margin requires the exact measure. Replacing it by $\mu$ at the final comparison would introduce an uncontrolled constant times $k^2/L$. The complement in the charging argument includes the entire discarded small and large ranges, so no regularity or interval structure of $\Omega$ was assumed. The only required sign agreement on $R$ is a bound for one direction of disagreement. A hypothesis on $\log d_i$ is sufficient in some instances and is not required.
