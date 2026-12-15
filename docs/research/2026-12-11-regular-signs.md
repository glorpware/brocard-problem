# A regular cubic-logarithmic model passing every joint sign test above

## Precise scope

Use the notation T_i=i!/4, M_i=log T_i and w_p(i)=v_p(T_i)log p. Put

$$
C_I(t)=\sum_{p\le t} w_p(t) \prod_{i\in I}s_i(p)
 \qquad(4\le t\le\min I)
$$

for any nonempty finite set I of selected indices. Sign choices at 2 must always be +1.

There is an absolute constant A>0 such that, on each shell N=100·4^h with h sufficiently large, all indices

$$
i_n=N+n\lceil AN/(\log N)^2\rceil \le1.01N,\qquad n=0,1,2,\ldots
$$

can be selected. They admit signs simultaneously satisfying

$$
|C_{\lbrace i\rbrace}(i)|\le \exp[-(\log i)^2/(1000\log\log i)],
 \qquad
 |C_{\lbrace i,j\rbrace}(i)|\le (M_j-M_i)/2\quad(i<j).
 \tag{M1}
$$

For every k=|I|≥3 in one shell, let d be the difference of the largest and smallest row numbers n in I. Uniformly for N/2≤t≤min I,

$$
|C_I(t)|\ll N\sqrt{kd}. \tag{M2}
$$

The implied constant is independent of A for A≥1. By choosing A sufficiently large the model also satisfies **every instance of the finite inequality (1) in [the joint bounds](2026-12-11-joint-signs.md)**, for all sets I of size at least 3 and all anchors t, whenever the premise L²<Z there holds. The letter L below is reserved for log N. The union of the shells has ≫(log X)³ members through X. Hence these joint sign restrictions, even together with (M1), cannot yield a smaller global logarithmic exponent.

The construction uses the elementary prime estimates and the fine balancing device in the [C10.1 construction](2026-12-11-factorial-signs.md). The proof below also explains the estimates it needs. It replaces the closely spaced clusters in that construction by a regular list. The most heavily weighted primes receive Walsh characters. A binary permutation controls every short product. Gaussian signs on two staggered partitions cancel all near pair correlations. The argument for the Gaussian moments is included.

## Prime estimates and reserves

Write L=log N, a_p=log p/(p−1). Uniformly for N/2≤t≤1.01N and primes p≤t,

$$
0\le t a_p-w_p(t)\ll L,\qquad
 \sum_{p\le y} a_p=\log y+O(1). \tag{M3}
$$

We recall brief elementary proofs. The first estimate follows from the digit sum formula for factorial valuations, including the loss of two factors at 2. Iterating the central binomial estimate on the primes in (⌈m/2⌉,m] gives θ(m)≤2m log 2+O(log m), where θ sums log p over primes up to its argument. Thus π(m)≪m/log m by first discarding primes ≤√m. Applying the digit sum bound at m now gives m∑_{p≤m} a_p=log(m!/4)+O(m), proving the second estimate, also for real y≥2 by rounding down. Conversely, for N divisible by 100, the log of the central binomial coefficient is at least N log 2−log(N+1). The primes up to √N contribute O(√N L) by the floor formula, those in (N/3,N/2] contribute nothing and those below N/3 but above √N contribute at most θ(N/3). The contribution from (N/2,0.51N] is at most log binom(0.51N,0.01N)≤0.01N log(51 exp(1)). The remaining interval (0.51N,N] therefore has ≫N/L primes. This also proves crude lower bounds for π at all large arguments by rounding down to a multiple of 100.

Index primes from j=0, so p₀=2. Put a_j^*=log p_j/(p_j−1). These decrease, satisfy a_j^*≪log(j+2)/(j+1) by p_j≥j+2, and

$$
\sum_{j<H}a_j^\ast\ll\log(2H)
$$

because p_{H−1}≤H² for H sufficiently large by the preceding prime supply bound.

Among primes in (0.51N,N] set aside a reserve of ⌊N/L³⌋ primes for coarse balancing, and a disjoint reserve of O(L² N^{2/5}) primes chosen for fine balancing as described at the end. Every such prime has weight exactly log p throughout [N,1.01N]. Their combined weight is O(N/L²). For earlier t the weight can only decrease.

## A triangular permutation for locality

Let q=2^m lie in (ηL/2,ηL], for a fixed sufficiently small η>0 specified by the covariance estimates below. Identify integers modulo q with m binary digits starting at the least significant digit. We need a permutation φ of these strings with the following property.

For any even k≥2, any offsets 0=b₁<...<b_k=d<q, and any integer start n≥0, put h=⌈100√(kd)⌉. If h≤m then

$$
\bigoplus_{j=1}^k \phi((n+b_j)\bmod q)
 \quad\text{has a nonzero bit of index less than } h. \tag{M4}
$$

Here ⊕ means bitwise addition modulo two.

For bit index j=0,...,m−1 define

$$
\phi_j(n)=n_j+\epsilon_j(n\bmod 2^{\lfloor j/2\rfloor})\pmod 2,
$$

where n_j is bit j of n and every value of every ε_j is a fresh independent fair bit. This triangular map is a permutation for each outcome, by recovering input bits from low to high.

Fix k,d and the offsets with h≤m. Let r=⌈log₂(d+1)⌉ and v=⌊h/2⌋. We have v≥r and 2r<h. For j≥2r, the k arguments of ε_j are distinct modulo 2^{⌊j/2⌋}. Thus for a fixed start, the probabilities of zero output parity in bits 2r through h−1 are independent and each equals 1/2.

To take a union over all starts without a factor q, write n=z+2^v u, 0≤z<2^v. The random parts in all first h bits use only z. The deterministic bit parities below v also use only z. In the high bits the k integers are copies of u or u+1, according to carries from z+b_j. Since k is even, their bitwise sum in these bits is either zero or u⊕(u+1). The latter is a run of low ones, possibly truncated, so the first h bits in total have at most h+1 deterministic patterns for fixed z. The failure probability over all starts for these offsets is at most

$$
2^v(h+1)2^{-(h-2r)}.
$$

There are at most binom(d+1,k)≤(exp(1)(d+1)/k)^k offset sets. The binary logarithm of this bound is at most 4√(kd), since log₂(exp(1)x)≤2√x for x≥1 and d+1≤2d. The displayed elementary log estimate follows by maximizing (1+log x)/√x at x=exp(1). Also 2r≤6√d and log₂(h+1)≤h/8 for h≥100. The combined probability for these k,d is at most 2^{-27√(kd)}. The sum over all k,d is less than 1, for example by grouping ordinals j≤√(kd)<j+1 and bounding the count by (j+1)^4. This proves existence of a single φ for the shell. The construction uses no random assumption about factorials.

## Early primes

Take H=q^{12}. For 0≤j<H, let v(j) consist of the m bits at positions 1,3,...,2m−1 of j and let u(j) consist of all bits at positions 2,4,6,... . For row n put c_n=⌊n/q⌋, r_n=φ(n mod q) and

$$
s_{i_n}(p_j)=(-1)^{j_0+v(j)\cdot r_n+u(j)\cdot c_n}. \tag{M5}
$$

Dots are mod-two scalar products of binary strings with leading zeroes supplied when needed. In particular j=0 gives the required dyadic sign. Call q consecutive rows with the same c_n a block. Allow the last block to be shortened.

Every product of signs in (M5) is a Walsh character in j. If some active bit has index b, then its weighted sum against a_j^* for j<H has absolute value O(1+b). In fact every complete interval of length 2^{b+1} aligned at a multiple of that length has zero unweighted sum. The first such interval costs O(b+1) by the prime estimates. On subsequent full intervals subtract each final weight, so that the sum of errors is bounded by 2^{b+1} times the variation after the first interval. A truncated interval costs at most as much. This is O(b+1) by the pointwise upper bound on a_j^*. If the first interval is longer than H the initial bound suffices.

Write D_n for the early single sum against a_j^*, and E_{nm} for the early pair sum, including E_{nn}=∑_{j<H}a_j^*. Odd products are O(1) from bit zero, so D_n=O(1). All products are O(log q) trivially. Pairs in different blocks have

$$
|E_{nm}|\ll 1+\log(1+|c_n-c_m|) \tag{M6}
$$

by using the first bit at which c_n,c_m differ. Its index within these two integers is no larger than log₂|c_n−c_m|. For even k and span d<q, (M4) gives an active bit below 2h in j if h≤m. When h>m, log q≪√(kd) already. When d≥q we have log q≪√d. Thus for **all** k≥3 the early product sum has absolute value O(√(kd)).

We also need a matrix bound. On a complete block each column pattern across rows agrees up to sign with a Walsh column indexed by v(j). These q possible columns have squared norm q and are mutually orthogonal, because φ is a permutation. For a fixed column label v,

$$
\sum_{j<H:\thinspace v(j)=v}a_j^\ast\ll1. \tag{M7}
$$

To see this, in 4^b≤j<4^{b+1} at most O(4^b/2^{min(b,m)}) integers meet the required bit constraints. Each weighs O((b+1)/4^b). Summing up to b=m and then through b≤6m gives O(1)+O(m²/q)=O(1), with j=0 harmless. Hence the early pair matrix restricted to one block has operator norm O(q), also on any subblock by extension by zero. The same holds for two neighboring blocks by the inequality (x+y)²≤2x²+2y² applied to each column. Adjoining one extra constant row 1 preserves O(q), since its own squared norm is O(log q). These bounds are independent of η and A.

## A sign law with prescribed small correlations

The following elementary device will be used in dimensions at most q+1. Suppose T is a real symmetric matrix with zero diagonal, ||T||\_{op}≤1/8 and |T_{ij}|≤δ, where δ≪(log L)/L. Set

$$
G_{ii}=1,\qquad G_{ij}=\sin(\pi T_{ij}/2)\quad(i\ne j).
$$

The operator norm of G−Id is at most (π/2)||T||\_{op}+O(qδ³)<1/2 for large L. Indeed the cubic remainder is entrywise O(δ³). Let g be a centered Gaussian vector of covariance G, obtained by applying the positive square root of G to independent standard normal variables. The signs ξ_j=sign(g_j) have zero means and $\mathbb E\xi_i\xi_j=T_{ij}$ for $i\ne j$. To verify the latter, two coordinates are scalar products with two unit vectors making the angle arccos(G_{ij}); rotational symmetry on their plane makes the probability of opposite signs that angle divided by π. Hence the expected product is 2 arcsin(G_{ij})/π as claimed.

For every set of r≥4 distinct coordinates,

$$
\left|\mathbb E\prod_{j=1}^r\xi_j\right|\ll r/L. \tag{M8}
$$

Here the notation reindexes the selected coordinates. Odd r give zero by symmetry. For r>√L condition on the last r−1 normal variables. The conditional mean μ of the first is its orthogonal linear regression on the rest. The residual is independent by orthogonality of the underlying normal directions. The mean has variance at most twice the sum of squares of the off-diagonal entries in the first row, hence O(rδ²). The residual variance is at least 1/2, since the covariance matrix is bounded below by Id/2 and the residual has first coefficient 1. The absolute conditional sign expectation is O(|μ|) by the bounded normal density. This gives O(√r δ)=O(r/L).

For 4≤r≤√L write the selected covariance matrix as Id+U and f_t for the centered normal density of covariance Id+tU, 0≤t≤1. Its eigenvalues belong to [1/2,3/2]. In eigenbasis coordinates, put v_j=1+tλ_j, where λ_j are the eigenvalues of U. At a fixed input x, write z_j=x_j/√v_j. Direct differentiation gives

$$
(\log f_t)'=\sum_j \lambda_j(z_j^2-1)/(2v_j),
 \qquad
 (\log f_t)''=\sum_j\lambda_j^2(1-2z_j^2)/(2v_j^2).
$$

Under f_t, the z_j are independent standard normals. Their second and fourth moments are 1 and 3 by integration by parts. Thus ∫|f_t''|≪∑λ_j²≪r²δ². At t=0, the integral of the product of the original coordinate signs against f_0 and against f_0' is zero: the derivative is a quadratic polynomial times the independent density, and each monomial misses at least one of the r signs. Taylor's integral remainder now bounds the expectation at t=1 by O(r²δ²)=O(r/L). This proves (M8).

To prescribe single means too, adjoin a separate coordinate ★ and use ζ_j=ξ_★ξ_j. The means become T_{★j}, while pair moments for $i\ne j$ remain $T_{ij}$. A product of k≥3 such signs is a product of an even number r∈{k,k+1} of distinct ξ's and is O(k/L).

## Two staggered partitions

Put Y=N/L⁵. Split the primes p_j≤Y with j≥H into two sets of total a_p weights W₁,W₂ each asymptotic to L/2. This is possible by (M3), the O(log q) early mass and greedy allocation to the lighter set. For primes in each set, independently choose a sign vector across all rows by the following rule.

1. For the first set, use independent vectors on the original q-row blocks. On each block use the augmented law above with T_{★n}=−D_n/W₁ and T_{nm}=−E_{nm}/W₁ off the diagonal. Set the diagonal to zero.
2. For the second set, shift the partition by q/2 rows. Each shifted block consists of two half blocks from neighboring original blocks, allowing truncation at the endpoints. Use independent unaugmented sign vectors on these shifted blocks. Inside such a block put T_{nm}=−E_{nm}/W₂ for rows coming from different original blocks and zero for all other entries.

In the first case (M7) and the augmented norm bound show that ||T||\_{op}≪q/L, since removing the diagonal costs O(log q)/W₁. In the second case the unscaled matrix is the difference of the early pair matrix on the combined block and its block-diagonal restriction to each half, again giving ||T||\_{op}≪q/L. Choose η a fixed positive number so small that these bounds are ≤1/8 for all large N. All entries are O((log L)/L), as required.

In weights a_p on p≤Y, the expected single sums including early primes are zero. Within one original block the pair expectations also cancel exactly. For pairs from different original blocks, the first-set contribution is D_nD_m/W₁=O(1/L) by independence. For pairs in the same shifted block the early sum cancels with the second contribution. Every remaining pair crossing an original boundary has row distance d≥q/2. In that case (M6) is O(1+d/q)=O_η(d/L). Altogether the expected pair correlation is O_η(d/L) at every row distance d≥1.

For products with k≥3, within one block each set contributes O(k) after multiplication by W₁ or W₂, by (M8). For a product spanning multiple blocks of the relevant partition, multiply the expectations. If any block contains at least three selected rows, use (M8) there and bound the others by one. Otherwise two nonempty blocks already give O((log L/L)²) from the single and pair formulas. Thus the total beyond the early primes is O(k). Since k≤d+1, this and the early estimate prove a bound O(√(kd)) for the expected weighted sum.

## Simultaneous realization and actual weights

The elementary concentration bound we need for independent random variables |X_j|≤1 and real weights a_j is

$$
\Pr\left(\left|\sum_j a_j(X_j-\mathbb E X_j)\right|>t\right)
 \le2\exp\left(-t^2/(8\sum_j a_j^2)\right).
$$

For an independent copy X_j', Jensen gives E exp(u(X_j−E X_j))≤E exp(u(X_j−X_j')). The last expectation equals E cosh(u(X_j−X_j'))≤exp(2u²). Multiply over j and optimize the exponential Markov bound in each direction.

For the two random sets the sum of squares of the weights a_p is O((log H)²/H) by summing the earlier pointwise estimate. Thus every product sum with these weights is within L^{-3} of its expectation simultaneously with positive probability. The failure bound per product is exp(−Ω_η(L⁶/(log L)²)), while there are only exp(O(L²)) subsets of rows.

For p>Y through 1.01N outside the reserves choose independent fair signs across primes and rows, ignoring the signs at p>i_n when assigning the actual row. At any earlier anchor t∈[N/2,1.01N], the sum of squares of the weights w_p(t) for these primes is O(NL⁷), since each is O(L⁶) and their total is O(NL). The same concentration bound gives simultaneous absolute errors at most N/L³ at every integer anchor t≤min I and every nonempty product, since the failure probability per test is at most 2exp(−Ω(N/L^{13})) and the union has exp(O(L²)) tests.

Fix a successful realization. For t≥N/2, the total cost of changing the weights t a_p on p≤Y to w_p(t) is O(Y L)=O(N/L⁴) by (M3). Thus before using either reserve, actual single sums are O(N/L³) in magnitude, actual pair sums O_η(Nd/L) and every larger product is O_η(N√(kd)). The reserves change any sum by at most O(N/L²). After fine balancing this proves (M2). For i=i_n<j=i_m, the factorial mass difference M_j−M_i is at least AN(m−n)/L. Choosing A sufficiently large gives the pair part of (M1).

## Fine balancing and the infinite set

On the coarse reserve, which has total weight ≍N/L², choose signs on each row greedily against the current single sum. Its initial magnitude O(N/L³) is smaller than the available weight, so the final magnitude is at most L. Different rows may use the same reserve primes independently.

For clarity, the following is the parent C10.1 fine balancing argument. Set J=⌊L/(100 log L)⌋. For α=1/4,2/4,...,J choose ⌈N^{2/5}⌉ disjoint groups of unused reserve primes from (0.51N,N], each admitting a signed sum of logs of either sign with magnitude between N^{-α} and N^{-α+1/16}. They are chosen before the random construction. To see the supply, take u=⌊α⌋+1. Even after all earlier choices, ≫N/L primes remain. There are at least (c₀N/(uL))^u≥N^{u−1/32} distinct products of u such primes with c₀>0 absolute, uniformly for u≤J+1 and N large. The logarithms lie in an interval of length at most uL. By partitioning it into intervals of width N^{-α+1/16}, some interval contains at least N^{u−α+1/32}/(2uL)≥1+N^{u−α} products. Its extreme products differ by at least N^{u−α} as integers and are at most N^u, so their logarithms differ by at least N^{-α}. Cancel common factors and take the remaining at most 2u primes as the next group. This consumes O(L²N^{2/5}) primes in all. Unused primes stay in the ordinary random pool.

For each row use the groups greedily in order of increasing α. At the first stage the available movement N^{2/5−1/4} exceeds L. At later stages N^{2/5−α} exceeds the preceding error N^{-α+1/4+1/16}. This proves the final single error is at most N^{-J+1/16}, smaller than the bound in (M1). All previous pair and higher-product estimates allowed arbitrary reserve signs.

Across shells M_j≥3M_i for i<j, so the trivial |C_{i,j}(i)|≤M_i gives the remaining pair cases. Each complete shell has ≫L² rows, yielding ≫(log X)³ in total through X.

## Comparing the full finite restrictions, including other anchors

Use t as the anchor in [the joint bounds](2026-12-11-joint-signs.md), V=M_t and e=log X there, with X≥8 max_{i∈I}(i!/t!). Suppose its coefficient guard holds for k≥3. Write L_aux for its quantity called L. Its formulas imply

$$
\log L_{\rm aux}\ge(E/s+d_{\rm aux})e\ge l^2 e/s,
$$

where d_aux=l+s+1 denotes the degree parameter, not row distance. Hence e<V and l<√(sV/(2e)). If the selected indices span more than one shell, or if t<N/2 in the shell of the last index, then e≥M_{max I}−M_t≥V for large N, a contradiction. Indeed the factors between ⌊N/2⌋+1 and N already have product at least ⌊N/2⌋!, and division by 4 in T_t only lowers V. Thus (M2) applies, with V≥NL/4 and e≥ANd/L.

The right side of the main two-sided discrepancy bound in (1) is at least

$$
\frac{(2s-1)V}{2l+3}\ge\frac{2sV}{7l}
 \gt\frac{2}{7}\sqrt{2sVe}
 \ge\frac{2}{7}\sqrt{kVe/2}.
$$

Here l≥2s≥2 and s≥k/4 for k≥3. Choosing A sufficiently large compared with the fixed constant in (M2) makes this lower bound larger than |C_I(t)|. This simultaneously gives the two D_± inequalities, since they are equivalent by D_+D_-=T_t. For k=1,2 an earlier anchor can change the sum by at most M_{min I}−M_t. Thus (M1) also implies the simpler bounds for those sizes from [the joint bounds](2026-12-11-joint-signs.md). In particular every Parseval or Cauchy–Schwarz consequence using only these inequalities is compatible with the cubic-logarithmic order.

As a failure control, using φ(n)=n instead of (M4) makes the first four rows in a block have zero exclusive-or. Their complete early product is then constant, of mass ≍log q. The subsequent expected corrections have size O(1), so on the high-probability concentration event this version fails (M2) for k=4 and d=3. The locality condition serves a purpose beyond pair orthogonality.
