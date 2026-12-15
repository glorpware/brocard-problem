# A larger saving in the integer trajectory estimate

This extends the integer result in [the trajectory note](2026-12-11-trajectory.md). All section and equation numbers refer to that note unless otherwise indicated. No new external estimates are used.

## Result

In §1 of the trajectory note, in exactly the same range and with all the same uniformities, replace (1) by

$$
\left|\sum_{m\in I} \mathrm e(\theta m)(-1)^{\sum_{j\in S}\lfloor n/m^j\rfloor}\right|
 \ll P\exp\left(-c\frac{l}{J^2 M}\right). \tag{A}
$$

In the abstract estimate §3, with $V\ge M$, replace the size assumption by

$$
l\ge C_0 J^2 M V. \tag{B}
$$

In fact the upper bounds on the even periods there can be dropped if one adds $\sum_{s\le d}\log q_s\le c l/8$, where $c$ is the constant in (7). Under the original period bounds this follows from (B) for large $n$.

The changes giving (B) are the use of a different shifted sampling position for each $x$ and averaging the times at which the sampling net is updated. The first change keeps the range of entropy losses for each sampling step to width $O(M)$ in log scale. The second keeps the total effect of the losses small even if they concentrate at a few specific times.

## 1. Good blocks

Retain §§2 and 3.1 through (9), including its entropy decomposition. Take $D>A+B+100$, $\xi=Z^{-D}$ as in the trajectory note. From here on use dyadic sizes

$$
H L^{100}\le T<2H L^{100},\qquad
 H L^{-100}/2<S\le H L^{-100}.
$$

Here $S$ denotes a block size within the proof of (8), unrelated to the subset of digits in (A). Put $R=\lfloor S Z^{-100D}\rfloor$, which need not be dyadic. All three are in $[1,N]$, with $R\to\infty$, since $w\ge KV$, $K\ge10^4D$, $V\ge M$, and $w\le w_\ast=l/(3d)$.

Let $E(w)$ denote the sum of branching entropies from size $T$ to size $S$. For any fixed integer $h$ with $|h|\le H$, except on a set of $\mu$ mass $O(E(w)+L^{-20})$, the size $S$ dyadic block containing $x+h$ lies in the same size $T$ block as $x$ and has $s$-average at least $\xi$. Indeed the proof in §3.1 applies verbatim with small block size $S$, the boundary and low-mass terms being $O((H+S)/T+\xi/\delta)=O(L^{-20})$. Each branching entropy occurs only for $w$ in an interval of length $O(M)$. Thus

$$
\int_{KV}^{w_\ast} E(w)\thinspace dw\ll_A M V. \tag{C}
$$

## 2. Lists at nearby positions

Use the notation of §3.2, including $\rho=Z^{-20D}$, $KV\le u\le \min(w,KdV)$, $\tau=\exp(-u/2)$ and the conditional law $\nu$ in any one cell. Given an ideal new sample position in $[-H,H]$, choose a fixed integer $h\in[-H+3S,H-3S]$ within $4S$ of it, independent of the cell and $x$. Consider all integer positions

$$
b=h+jR,\qquad |j|\le\lfloor S/R\rfloor.
$$

This common list has size $O(Z^{100D})$. All the intervals $[b,b+R)$ lie in $[-H,H]$. Every choice of $b$ perturbs the ideal position by at most $5S$, changing its angle by $O(L^{-50})=o(1/d)$. Thus every such choice is allowed in the net construction of §2. This replaces the perturbation tolerance in the net argument alone. In particular (6) is used only at $|t|\le H$.

Call $x$ good when the block of §1 is available with average at least $\xi$. For any good $x$ at least a constant times $\xi$ of the positions $b$ satisfy

$$
R^{-1}\sum_{i=0}^{R-1}s(x+b+i)\ge\xi/2. \tag{D}
$$

Indeed the intervals $x+[b,b+R)$ wholly in that size $S$ block leave out fewer than $2R$ entries, by the mesh spacing and the fact the block contains $x+h$. Their total sum is at least $\xi S-2R$. Those satisfying (D) must therefore have total length at least $\xi S/2-2R\ge \xi S/3$, as each entry is at most 1.

Fix $b$ and call a pair exceptional if the difference polynomial $Q=P_x-P_{x'}$ is nonzero and has a complex root within $100d R$ of $b$. Each pair is exceptional for a fraction $O(d^2R/S)\ll Z^{-90D}$ of the positions $b$, by counting roots. For the other pairs with $|Q(b)|\ge\tau$, use (10) with $h=b$ and initial offset $r=0$. Its proof carries over since $R\gg H Z^{-100D} L^{-100}$ and $R\tau\gg \exp(w/2)Z^{-100D}L^{-100}$. All entries remain in the allowed range of (5) and (6) where they are nonzero.

Use bins of length $\tau$ as in §3.2. At each $b$ make a list of the $K_1=\lceil Z^{20D}\rceil$ bins of $P_x(b)$ of greatest $\nu$ mass among $x$ satisfying (D), or all bins reached when fewer. Write $a_b$ for the mass satisfying (D) at $b$ and missed by this list, and $B_b$ for the $\nu\times\nu$ mass of exceptional pairs. By the same Cauchy–Schwarz argument as in §3.2,

$$
(\xi a_b/2)^2\le 3/K_1+B_b+Z^{-10D}.
$$

Averaging over the mesh and taking a square root gives $\operatorname{avg} _ b a_b\ll Z^{-4D}$. Consequently the mass of good $x$ having no listed bin at any $b$ satisfying (D) is $O(Z^{-3D})$, by the lower bound on the fraction in (D).

For every $x$ with at least one such listed pair, record one position $b$ and one listed bin at that position, costing $O_D(V)$ in log cardinality. For the other $x$ use $b=h$ and record the ordinary bin, costing $O(1+u)$ since $\Vert Q\Vert_H\le2\rho$ in the cell. Include a flag to specify the case. Average across cells, using the bound on bad $x$ in §1. For $m$ new ideal samples common to all cells the resulting entropy cost is

$$
O_D\big(mV+m u(E(w)+L^{-20})\big). \tag{E}
$$

Within a refined cell both the positions and the bins of all recorded samples coincide. Although the positions can differ **between** cells, the ideal added samples in later steps can be shared by all cells. At each enlargement the old angular net covers the full old interval to the same tolerance, by §2. The missing angular intervals depend only on the two scales. Choose ideal angular meshes there as in §2. No dependence of the initial $h$ on the cell is needed, which is essential in applying §1.

## 3. Updating the net

Choose $w_0$ uniformly on $[KV,2KV]$. By (B),
$w_\ast/(2KV)\ge C_0 J^2 M/(6Kd)\to\infty$.
The initial partition as in §3.3 costs at most

$$
\sum_{s\le d}\log q_s+O_D(Kd^2V)
$$

by counting bins separately in each $[0,q_s)$. Make stages with $W=2^j w_0<w_\ast$ and endpoint $W'=\min(2W,w_\ast)$. Keep $u=\min(W,KdV)$ fixed in this stage. Set

$$
\gamma=c_2\min((W/d)^2,W/d,KV)
$$

as in §3.3. Take a step at $W$ with a fresh net. Also take a step at every point

$$
W+(r+U)\gamma<W',\qquad r=0,1,2,\ldots,
$$

where $U$ is uniform on $(0,1)$ for this stage. A step goes to the next listed point, or to $W'$ at the end. Take the random variables independent. All gaps are at most $\gamma$. At every step inside the stage complete the preceding net using (E), with $O(1+\min(W,d))$ new samples. This applies also at the first interior step if it is less than $\gamma$ from $W$.

Within each resulting cell the differences at all current-stage samples are at most $\tau$, including samples inherited from earlier in the stage, by the fixed representatives and the recorded bins. Equations (2) and (3) give diameter at most $4d\tau\exp(u/4)\le \rho$ at the enlarged scale, as in §3.3. Thus the construction can proceed for every realization of the grid.

There are $O(1+\log l)=O(M)$ stages, so the deterministic sample count of §3.3 becomes

$$
O(d^2 M+d w_\ast/(K V)).
$$

In detail the interior steps in a stage cost $O((1+W)(1+d^2/W))=O(d^2)$ samples for $W\le d$, $O(d(1+d))$ samples for $d\le W\le KdV$, and $O(d(1+W/(KV)))$ samples thereafter. The final terms sum geometrically. The constant here is independent of $K$.

To bound the other term in (E) put $F(w)=E(w)+L^{-20}$. For fixed $W$, expectation over $U$ of the sum of $F(w)$ over interior step points is exactly $\gamma^{-1}\int_W^{W'} F(w)\thinspace dw$. By the three ranges just used,

$$
(1+\min(W,d))u/\gamma\ll d^2.
$$

This bounds the expected interior cost $\sum m u F(w)$ by $O(d^2\int_{KV}^{w_\ast}F(w)\thinspace dw)$. At stage starts $m\ll d$, $u\le W$, and $2^j w_0$ has density $1/(2^j KV)$ on $[2^j KV,2^{j+1}KV]$. These intervals have disjoint interiors and the density is $\le2/W$ there. Thus the expected stage-start cost is $O(d\int_{KV}^{w_\ast}F(w)\thinspace dw)$.

By (C) a choice of grid gives total entropy at the final scale at most

$$
\sum_{s\le d}\log q_s+O_{A,B,D}\left(Kd^2V+d^2 M V+l/K\right). \tag{F}
$$

Only the numerical upper bounds on costs are averaged. There is no need to specify a random grid as part of the partition. Choose $K$ sufficiently large, then $C_0$ sufficiently large in (B), to make (F) less than $c l/2$. The final-cell contradiction in §3.3 is unchanged, since (7) and (9) give information at least $c l-O_A(V)$ in every cell of positive mass. This proves (8) under (B).

## 4. Floors and range

All estimates of §4 of the trajectory note use $J\le L\le Z$, $J=o(l)$, $d\log d=o(l)$ for $d\le J+1$, and $V=o(l)$, still valid here by (B). Thus the same proof gives $O(PZ^{-1})$ in (A). Set

$$
V=\frac{l}{C_0 J^2 M}.
$$

This is $\ge M$ if $l\ge C L^{2/3}M^{2/3}$ for large enough fixed $C$, by $J\le L/l$. This proves (A). The same replacements apply to the exponents in §5 of that note. These are integer sums. The argument for prime arguments with large fixed multipliers in §5 remains unavailable.
