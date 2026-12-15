# Wilson gaps, primitive valuation rank, and growing-spacing widths

13 December 2026. Continuation of [the logarithmic prime budget](2026-12-13-wilson-smooth-density.md) on research/wilson-smooth-density-2026-12-13, based on its commit b9a17b9a970f73e7d35966ce5de63c6e4b4f7437.

**Status: AI-authored written proofs, pending independent review and registration.** No human referee, kernel check, new finite Brocard search, or claim of literature priority. The local labels WG1--WG7 below are not registry IDs. The main branch advanced to 5cd33a380926705e083a3addbebe7515b05ac389; the other newly active branch concerns E2.12. The old branch is continued without merging or modifying main, and no further shared registry or generated index edits are made before integration.

## 1. Results and hypotheses

Put W_j = j!(j!+sigma_j), where each sigma_j is independently chosen in {-1,1}. We consider finite sets of distinct positive integer indices j >= 2. Write V for their prime-valuation matrix: column j has entries v_p(W_j), with one row for each prime dividing at least one W_j. To say V has an integer left inverse is stronger than independence modulo rational squares: it says that for **every** integer h >= 2, a rational hth power relation with integer exponents has every exponent divisible by h.

Here are the new candidate deductions, proved below.

| Local label | Conclusion | Hypothesis beyond established mathematics |
| --- | --- | --- |
| WG1 | Good gaps give primitive suffix rows; rank defect and modular support are controlled by bad gaps | None |
| WG2 | A uniform local density <= 1/3 + o(1) for unions of bad gaps at growing spacing in the square-root scale | None |
| WG3 | At every sufficiently large N, width floor(c sqrt(sN)) has primitive valuation rank for growing spacing 1 << s <= N if c < sqrt(6) | Ordinary integer abc, exactly Brocard.AbcBound |
| WG4 | At fixed minimum spacing s, primitive valuation rank in the same width for c < sqrt(10000/2211); for s=1 a stronger c < sqrt(40000/8669) | Ordinary integer abc |
| WG5 | Uniform almost-all-starts square independence for wider, even slowly growing width multipliers; explicit exceptional-set rate | None |
| WG6 | Under the same almost-all-starts rate as WG5, primitive valuation rank, uniformly in the modulus | Ordinary integer abc |
| WG7 | A purely unconditional typical-start rank-defect bound and a sufficient condition for primitive rank using only old primes | None |

The unconditional all-starts result B3.54 already allows c < sqrt(3) for growing s. WG3 extends the width by a factor sqrt(2) under ordinary abc and strengthens its conclusion from squareclasses to all powers. The previous continuation B3.76--78 was about fixed-spacing or full blocks; it did not have the conclusion for arbitrary h. The almost-all-starts results below are distinct from the earlier B3.45--46, which considered fixed-width constants on full blocks.

None of these theorems provides an individual Brocard exclusion, an effective first testing prime for a sign pattern, or a uniform prime-distribution theorem for a block moving with the prime. No announced stronger hypothesis or numerical abc constant is used.

## 2. Exact modular reduction (WG1)

Let N,H be positive integers, H < N, H^2 > N+H, and suppose there exists a prime q with (N+H)/2 < q <= N. The last condition follows for all sufficiently large N when H=o(N), by the prime number theorem. Fix a nonempty ordered family

$$
N\le j_1<\cdots<j_k\le N+H.
$$

The increments in gap i are the integers j_i+1,...,j_{i+1}. Call a gap *good* if one of its increments is divisible by a prime p with H < p <= N, and *bad* otherwise. This definition is independent of the signs.

For every prime p <= N, all shifted factors j!+sigma_j are units at p. The row of q is the all-ones row, since q <= j < 2q and q^2 > j. Suppose gap i is good and choose a witnessing prime p. There is at most one multiple of p in the full increment block (N,N+H], because p>H; that multiple has valuation one because p^2>N+H. Consequently, on all k columns,

$$
v_p(W_{j_\ell})-v_p(N!)v_q(W_{j_\ell})=
\begin{cases}0&\ell\le i,\cr1&\ell>i.\end{cases}                 \tag{1}
$$

The constant v_p(N!) can be greater than one; the subtraction retains it exactly. No good-gap prime can be q, as q has no multiple in the increment block.

Together with the all-ones row, these suffix rows are part of a unimodular basis of Z^k: the full list (all ones, suffix after 1,...,suffix after k-1) is triangular with diagonal one. Thus if b is the number of bad gaps, the valuation rows contain in their integer span a primitive subgroup of rank k-b. Over every field their rank is at least k-b. If b=0, there is an integer left inverse using only primes <=N.

Now let h>=2 and suppose there is a nonzero vector e=(e_1,...,e_k) in (Z/hZ)^k such that V e=0. No primality of h is needed. The common row forces sum e_i=0. Put t_i=sum_{ell>i} e_ell, for 0<=i<=k, so t_0=t_k=0. Equation (1) forces t_i=0 at each good gap. Also

$$
e_i=t_{i-1}-t_i.
$$

Every nonzero entry is adjacent to a nonzero tail, hence to a bad gap. In particular

$$
|\operatorname{supp} e|\le 2b.                                 \tag{2}
$$

This holds for the original family or for the reduced family obtained by deleting zero entries (apply the same construction anew). If the support is taken as the entire reduced family, each of its indices is an endpoint of at least one bad gap with nonzero tail.

A bad increment must either be H-smooth (all prime divisors <=H), or be a prime >N: a prime divisor >H of a composite increment is at most (N+H)/2 <N and would make its gap good. Exceptional prime increments are uniformly o(H) in the full block whenever H -> infinity and H=o(N). Indeed, for a fixed product of small primes, all sufficiently late primes avoid its divisible residues; the proportion remaining is the product of (1-1/p) plus O(1/H) for that fixed product. Let the fixed product grow after taking the limit. This also proves the same upper estimate uniformly in subintervals of length comparable to H.

In particular, unions of bad gaps are almost entirely H-smooth. The finite exact reduction is the principal structural difference from the previous proof, which paired rows of a square relation and therefore only saw modulus two.

## 3. Uniform local density for long unions (WG2)

Assume s=s(N) -> infinity, s<=N^(3/4), and H=floor(c sqrt(sN)) for fixed c>0. Then H=o(N), H^2>N+H eventually, and H/s -> infinity. Let T be the union of the increments of the bad gaps of any family of minimum spacing >=s. Adjacent bad gaps may be merged; the number of runs is at most H/s. All but o(H) members of T are H-smooth by WG1. We prove

$$
|T\cap I|\le(1/3+o(1))|I|                                    \tag{3}
$$

uniformly for all integer subintervals I of (N,N+H] whose length M=|I|>=eta H, for each fixed eta>0. This is a local strengthening of the run-density calculation in [B3.51, section 3](2026-12-12-wilson-spacing.md); the proof below makes explicit that it applies to arbitrary unions of bad gaps, not just paired square-relation increments.

Along any proposed counterexample sequence pass to a subsequence with log s/log H -> d. Here 0<=d<=6/7<1, and log N/log H -> beta=2-d. Set a=1_(T intersect I), extended by zero. For each fixed 0<t<(1+d)/2 let P=H^t and define on integers n near I

$$
T_0(n)=\sum_{p\le H}\frac{v_p(n)\log p}{\log H},\qquad
U(n)=\sum_{\substack{p\le P\cr p\mid n}}\frac{\log p}{\log H}.
$$

These are bounded by log n/log H=O(1), and U<=T_0. Counting multiples of p^e in I with error at most one, the total normalized error for T_0 is O(pi(H)log(N+H)/(M log H))=o(1). The prime-power main terms beyond first powers are O(1/log H), from the convergent sum of log p/[p(p-1)]. The prime number theorem by partial summation gives E_I T_0=1+o(1) and sum_(p<=P) (log p)/(p log H)=t+o(1). Put theta=E_I a. Smoothness outside o(H) exceptions implies E_I(a T_0)=beta theta+o(1).

We need the independence of the local run indicator from the smoothed small-prime weight. Choose integers D -> infinity with D=o(s) and P^2 log H/(HD)=o(1); this is possible because P^2 log H/(Hs) ->0. For example take the integer part of sqrt(s(1+P^2 log H/H)). The number of changes in a under a shift by l<=D is at most 2l(H/s+2), including the endpoints of I. Thus, with

$$
\overline U(n)=D^{-1}\sum_{\ell=1}^D U(n+\ell),
$$

the difference E_I(a U)-E_I(a overline U) is o(1); summation may be extended beyond I with a=0, and U stays bounded there.

For clarity, the mean-square estimate for overline U is proved directly. Write w_p=log p/log H, E(x)=exp(2 pi i x), and F(x)=D^{-1} sum_(l=1)^D E(lx). By finite Fourier expansion,

$$
\overline U(n)-\sum_{p\le P}w_p/p
=\sum_{p\le P}\sum_{r=1}^{p-1} b_{r/p}E(nr/p),
\qquad b_{r/p}=(w_p/p)F(r/p).
$$

Orthogonality modulo p shows sum_(r=1)^(p-1)|F(r/p)|^2<=p/D (count pairs of shifts congruent modulo p and remove the zero frequency). Hence sum_x |b_x|^2<=D^(-1)sum_(p<=P) w_p^2/p=O(1/D). Distinct frequencies are separated around the unit circle by at least P^(-2). Geometric sums over I give |E_I E(n(x-y))|<=1/(2M||x-y||) for x!=y. For each x, order the other frequencies on either side of x and use harmonic summation: the sum of these bounds is O(P^2 log H/M). Expanding the square and using 2|b_x b_y|<=|b_x|^2+|b_y|^2 yields

$$
E_I\left|\overline U-\sum_{p\le P}w_p/p\right|^2
\ll (1+P^2\log H/M)/D=o(1).
$$

Cauchy--Schwarz gives E_I(a U)=t theta+o(1) and E_I U=t+o(1).

Using U<=T_0 on the complement of a, we obtain

$$
1+o(1)\ge E_I(aT_0)+E_I((1-a)U)
=\beta\theta+t(1-\theta)+o(1).
$$

It follows that limsup theta <= (1-t)/(beta-t). Letting t increase to (1+d)/2 makes this last ratio 1/3. The subsequence argument proves (3) uniformly, since any violating family and interval would have a subsequence of the type just handled. No independence of smoothness at neighboring integers is assumed.

For fixed positive integer s and H=floor(c sqrt(sN)) with c sqrt(s)>1, the preceding continuation B3.75 gives instead the uniform bound

$$
|T\cap I|\le (\rho_u+o(1))M,\qquad \rho_u=2211/5000,           \tag{4}
$$

because all but o(H) members are smooth. Also, choosing one smooth representative per connected run of T in I gives a nonconsecutive selection, apart from O(1) boundary runs and o(H) runs containing only exceptional primes. B3.74 therefore bounds the number of runs meeting I by (rho_a+o(1))M, rho_a=4247/10000. These two bounds will be useful together at s=1.

## 4. Conditional private-prime lemma and all-power widths (WG3--4)

In this section only, assume ordinary integer abc in the project formulation Brocard.AbcBound in lean/Brocard/Geometry/AbcFiniteness.lean. It asserts that for each gamma>0 there is K_gamma independent of positive pairwise coprime integers a,b,c with a+b=c such that c<K_gamma rad(abc)^(1+gamma). We use neither an effective K_gamma nor a stronger conjecture.

Write f_j=j!+sigma_j and let U_j^* be the product of primes dividing f_j to exponent exactly one. Applying abc to the consecutive positive integers j!,f_j and 1 (interchanging the larger member for the minus sign) gives

$$
\log\operatorname{rad}(f_j)\ge
\frac{\log j!-\log K_\gamma}{1+\gamma}
-\sum_{p\le j}\log p.
$$

The last sum is O(j) and log j!~j log j. Let gamma tend to zero after the large-j limit; since log rad(f_j)<=log f_j~j log j, we have log rad(f_j)~j log j. The elementary inequality f_j/U_j^* <= (f_j/rad(f_j))^2 follows prime by prime, so log U_j^*~j log j. This is uniform in the two signs and for j in [N,N+H] with H=o(N).

For i!=j, gcd(f_i,f_j) divides the ratio of the larger factorial to the smaller, plus or minus one, by reducing the identity i! = (i!/j!)j! when i>j (and reversing when i<j). Thus

$$
\log\gcd(f_i,f_j)\le |i-j|\log(N+H)+\log 2.                   \tag{5}
$$

Every prime of f_j exceeds j. Removing primes at most N+H from U_j^* costs at most H log(N+H), and removing primes shared with other f_i costs at most the sum of (5). Consequently, for any nonempty support S inside the block and any j in S for which

$$
\sum_{i\in S}|i-j|\le(1-\xi)N                                \tag{6}
$$

for fixed xi>0, there is a prime p>N+H with v_p(W_j)=1 and v_p(W_i)=0 for all other i in S, for all sufficiently large N. Indeed |S|<=H+1 and the O(H) added log 2 terms and H log(N+H) cost are o(N log N); the fixed positive margin in (6) remains. This is a private simple prime relative to S, not a prime claimed private for every row of the entire family. It immediately excludes a modular relation with support S for any h>=2, because the p-row would force e_j=0 modulo h.

### The median estimate for arbitrary moduli

Suppose V e=0 modulo h with nonempty support S. Delete zero entries and apply WG1 to S. Every support index is incident to a bad gap in this reduced family. For any row subinterval J, at most two bad gaps cross its boundary. For the contained gaps, each has length >=s, so their number is at most |T intersect J|/s, with T now the union of bad gaps for S. The endpoints of the boundary gaps contribute at most four further indices. Thus (3) gives for all fixed eta>0, uniformly for |J|>=eta H,

$$
|S\cap J|\le (2/3+o(1))|J|/s+4.
$$

For smaller J use the trivial spacing bound |S intersect J|<=|J|/s+1. Because H/s -> infinity, these estimates together show that for each epsilon>0, all sufficiently large N satisfy, simultaneously for all J,

$$
|S\cap J|\le\frac{2}{3s}|J|+\epsilon H/s.                     \tag{7}
$$

In fact apply (3) with eta small in terms of epsilon and then absorb the constant boundary cost; for |J|<eta H the trivial bound suffices. For fixed s the same reasoning with (4) replaces 1/3 by rho_u.

Let j be a median of S. It minimizes the sum of distances to S over real centers (choose either middle point if |S| is even). Compare with the midpoint x=N+H/2, and integrate the counts in the two outer subintervals outside [x-t,x+t], 0<=t<=H/2. From (7) and the O(1) rounding in their lengths,

$$
\sum_{i\in S}|i-j|
\le (1/6+o(1))H^2/s                                         \tag{8}
$$

in the growing-spacing case. More generally a bound (2 rho/s)|J|+epsilon H/s gives (rho/2+o(1))H^2/s. To see the constant, integrate (2rho/s)(H-2t) from 0 to H/2. The two epsilon terms cost at most epsilon H^2/s, and epsilon is arbitrary.

Since H^2/(sN) -> c^2, (8) implies (6) with positive fixed xi if c<sqrt(6). This contradicts a relation modulo any h. For fixed s the same conclusion follows if c<sqrt(2/rho_u)=sqrt(10000/2211). If c sqrt(s)<=1 for fixed s, enlarge c to some c' below the asserted threshold with c' sqrt(s)>1 and restrict the resulting theorem to the smaller block.

There is a small extra improvement for s=1. The support indices incident to the bad gaps fully inside J number at most (number of such gaps)+(number of their consecutive components): a chain of l adjacent gaps has l+1 endpoints. A boundary adds at most four endpoints. The first summand is <=(rho_u+o(1))|J| and the second <=(rho_a+o(1))|J| by the representative bound after (4). Thus the local coefficient is rho_u+rho_a=8669/10000, rather than 2rho_u. The median distance is at most ((rho_u+rho_a)/4+o(1))H^2; (6) applies if c<sqrt(40000/8669). Here too enlarge c if necessary to exceed 1.

### Extending the growing-spacing result to all s<=N

The proof so far covers growing s<=N^(3/4). For N^(3/4)<s<N^(9/10), the block with H=floor(c sqrt(sN)) has H=o(N) and is contained in [N,3N/2] for large N. Also s>=4N^(21/40). The already established integer-left-inverse result B3.53, [Wilson jumps, section 3](2026-12-12-wilson-jumps.md), applies unconditionally. For N^(9/10)<=s<=N and c<sqrt(6), all indices are <=(1+c)N<4N, and both the least index and the minimum spacing exceed (4N)^(80/99+3/100) for large N. Apply B3.53, section 2, with U=4N and epsilon=3/100. This is the same division into ranges as B3.54, with the upper bound 4N instead of 3N. These two ranges need no abc hypothesis. Together they prove WG3 for every integer sequence s(N)->infinity with s<=N.

### Why absence of modular relations gives an integer left inverse

The valuation matrix is finite because each W_j has finitely many prime divisors. If there is no nonzero kernel modulo any prime h, it has full column rank over each finite prime field. The greatest common divisor of all its maximal square minors must then be 1 (if all were zero, every prime would have a kernel; if their gcd exceeded 1, a divisor prime would have a kernel). By Bezout, an integer linear combination of these signed determinants equals 1. For each minor obtained by selecting k rows, multiply that row-selection matrix on the left by the adjugate of the minor; the product with V equals its determinant times I_k. Taking the same integer linear combination produces an integer left inverse. This also proves the all-h assertion without an assumption that h is fixed in advance. The proofs of (6)--(8) were uniform in h and the chosen support.

## 5. A common exceptional set for all widths and families (WG5--7)

We now use the published short-interval theorem of Matomaki--Radziwill, rather than the previous covariance method. The gain is that a *long run* of smooth integers consumes many exceptional short intervals, not merely a positive density of positions in the block.

### Parameters

Fix 0<epsilon<1/2. Let X tend to infinity through integers, and let s_0=s_0(X) be any positive integer lower spacing bound tending to infinity with s_0<=X^(1-epsilon). Set

$$
h=\lfloor\sqrt{s_0}\rfloor,\quad
y=X^{1-\epsilon/2},\quad
\ell_\epsilon=\log(1/(1-\epsilon/2)),\quad
\delta_\epsilon=\ell_\epsilon/8,
$$

and define the rate (with natural logarithms)

$$
R_X=(\log h)^{1/3}h^{-\delta_\epsilon/25}
       +(\log X)^{-1/50}.                                  \tag{9}
$$

For large X, h>=2, h=o(s_0), y^2>4X and R_X ->0. We consider every N in [X,2X], and allow *simultaneously* all integer widths and spacings satisfying

$$
2\sqrt X\le H\le X^{1-\epsilon},\qquad s_0\le s\le H.          \tag{10}
$$

For any such N,H the assumptions H<N, H^2>N+H and q as in WG1 hold for large X uniformly, since H=o(X). The lower width bound is convenient, not essential: a smaller width can be embedded in a larger one satisfying (10), provided the spacing and width-ratio condition are retained.

### Short intervals which must have a good increment

Let F(n) be the indicator that n is y-smooth. This is a real-valued multiplicative function in [0,1], allowed to depend on X. On [X,2X] and [2X,4X], the long mean of F is <=1-ell_epsilon+o(1). Indeed for primes y<p<=X, at most one divides any n<=4X since y^2>4X. Counting their multiples, the complementary mean is at least sum_(y<p<=X) 1/p + O(pi(X)/X)=ell_epsilon+o(1) by the prime number theorem and partial summation. The integer endpoints do not affect the limit.

Theorem 1 of K. Matomaki and M. Radziwill, *Multiplicative functions in short intervals*, Annals of Mathematics 183 (2016), pp. 1015--1016, [DOI](https://doi.org/10.4007/annals.2016.183.3.6), [paper](https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p06-p.pdf), states a short-versus-long mean bound delta+C' loglog h/log h for real-valued multiplicative functions bounded by one, uniformly in the function, 2<=h<=scale and delta>0. The number of exceptional integer starts is at most

$$
C\thinspace(\text{scale})\left(
\frac{(\log h)^{1/3}}{\delta^2 h^{\delta/25}}
+\frac1{\delta^2(\log\text{scale})^{1/50}}\right).
$$

The theorem uses the interval [x,x+h] with normalization 1/h; the extra endpoint costs at most 1/h. Apply it at scales X and 2X, with F as above and delta=delta_epsilon. Its uniformity in F is crucial. Both h<=X and h<=2X hold. Outside a set E of O_epsilon(X R_X) exceptional integer starts in [X,4X], the interval [x,x+h] has at least (ell_epsilon/2)h nonsmooth integers for all large X. The constants and h onset can depend on epsilon but not on N,H,s or the signs.

For every interval of h+1 integers in this region, the number of primes is o(h), uniformly as h->infinity: use a fixed small-prime sieve and then increase its fixed level. Therefore a start outside E has a *composite* non-y-smooth integer in [x,x+h]. If the entire short interval is inside (N,N+H], that composite integer has a prime divisor p>y>=H and p<=(N+H)/2<N. It is a good increment in the sense of WG1.

For each N,H write E_N(H)=|E intersect (N,N+H]|. In a bad gap of length L_g>=s, every short-interval start x from its first increment to its last minus h must be in E. These are L_g-h distinct starts, and different gaps have disjoint sets of them. For the number b of bad gaps of any such family this proves

$$
E_N(H)\ge \sum_{\text{bad }g}(L_g-h)\ge (s-h)b.               \tag{11}
$$

In particular the total length of bad gaps is <= E_N(H)/(1-h/s). This uses the absence of a single qualifying composite, not an assumption of statistically independent neighboring smooth integers.

### One-sided maximal counting, with no union bound over H

For any theta>0, the number of N in [X,2X] for which some integer H allowed in (10) has E_N(H)>=theta H is at most |E|/theta. Proof: among the bad starts choose the least N and one witnessing H. Discard that start and every other bad start N' in [N,N+H), then repeat at the next remaining least start. The increment intervals (N,N+H] thus chosen are disjoint. Each discards at most H integer starts and contains at least theta H members of E. Summing proves the claim (if theta>1 there are no such starts). This simple packing argument makes the exceptional set uniform over every allowed width, even one selected after seeing N.

### Unconditional square independence (WG5)

Let L_X>=1 be arbitrary. Except at

$$
O_\epsilon(X R_X L_X)                                      \tag{12}
$$

integer starts N in [X,2X], the following statement holds simultaneously for every H,s satisfying (10) and H^2<=L_X s X, every family of indices of minimum spacing >=s inside [N,N+H], and every sign choice: the rows W_j are independent modulo rational squares.

To prove this, take a square relation and delete zero entries, so that every chosen exponent is one modulo two. The common prime q forces an even number 2m of chosen rows. Apply B3.43, the [signed expansion](2026-12-12-wilson-independence.md#2-a-signed-expansion-with-a-common-squarefree-part), with base the smallest selected factorial and successive factorial ratios exceeding 32 for large X. It gives

$$
\log N!<m(\log4+H\log(N+H)).
$$

As H=o(X) and X<=N<=2X, this implies mH>=X/2 for all large X uniformly. In the reduced family, the tail at each of the m odd-numbered gaps is one modulo two; hence each is bad by WG1. By (11) and h=o(s_0), E_N(H)>=(s-h)m>=sX/(4H). The width condition implies E_N(H)/H>=1/(4L_X). Apply the maximal counting lemma to this threshold and |E|=O_epsilon(X R_X). This proves (12), without abc. In particular if R_X L_X=o(1), the exceptional starts have relative density zero.

### All powers under abc (WG6)

Assume ordinary abc as in section 4. Under exactly the parameters and exceptional-set bound (12), V has an integer left inverse, simultaneously for every allowed family and sign choice (enlarge the exceptional set by an absolute constant factor if necessary).

Indeed, suppose there is a modular relation with support S, r=|S|>=1. By (6), if rH<=X/4 then every j in S has a private simple prime for sufficiently large X, since sum of distances <=rH<=N/4. Thus a relation needs rH>X/4. By WG1 at least r/2 bad gaps occur in its reduced family. Now (11) gives E_N(H)>= (s-h)r/2 > sX/(16H). As before this forces E_N(H)/H >1/(16 L_X). The maximal counting lemma bounds all such starts at once. This argument is independent of h, including composite moduli and moduli growing with X; the integer-left-inverse conclusion follows from the minor argument in section 4. The use of abc is confined to the private-simple-prime lemma.

### Unconditional primitive rank from good gaps alone (WG7)

For every N,H and family in (10), WG1 and (11) bound the number of missing primitive suffix coordinates by

$$
b\le E_N(H)/(s-h).                                          \tag{13}
$$

In particular the span of the old-prime rows contains a primitive subgroup of rank at least k-b, where k is the family size. (This is a lower bound; other prime rows may fill the defect.) For each theta>0, outside O_epsilon(X R_X/theta) starts, this defect is at most theta H/(s-h) simultaneously for every H,s and family. Taking theta=sqrt(R_X) gives an o(H/s) upper bound outside o(X) starts. This is a bound on an absolute rank defect; it is not a relative bound for an arbitrarily tiny family.

There is an unconditional all-power corollary for sparser families: if H/s<=M_X with M_X>=1, outside O_epsilon(X R_X M_X) starts **every gap is good**. For if one gap is bad then (11) gives E_N(H)>=s-h>=s/2>=H/(2M_X), so apply the same maximal counting lemma. This yields an integer left inverse made solely from primes <=N. The conclusion is meaningful when R_X M_X=o(1); it uses neither abc nor a real square-root expansion.

## 6. Explicit scales and comparison with the previous results

For arbitrary s_0(X)->infinity in (10), take L_X=R_X^(-1/2). This tends to infinity and makes the exceptional bound O_epsilon(X sqrt(R_X))=o(X). Thus WG5--6 permit widths of order sqrt(sX) times a diverging factor R_X^(-1/4), subject to the upper width cap. This is not an assertion for every sufficiently large N. The exceptional set is shared by all signs, families, allowed widths and spacings.

For a concrete asymptotic example, fix 0<alpha<1 and 0<kappa<1/100. Take s_0=floor(X^alpha), h as above, and choose epsilon<(1-alpha)/2. Then R_X=O_alpha,epsilon((log X)^(-1/50)); the first term of (9) decays as a fixed power of X times a logarithm. For N in [X,2X], set s=ceil(N^alpha) and

$$
H=\left\lfloor \sqrt{sN}\thinspace(\log N)^\kappa\right\rfloor.
$$

These parameters satisfy (10) for large X and H^2/(sX)<=O_kappa((log X)^(2kappa)). Apply (12) with this fixed multiple as L_X. Except for O_alpha,kappa(X (log X)^(2kappa-1/50)) starting integers N in [X,2X], every such family is square-independent unconditionally and has primitive valuation rank assuming ordinary abc. The implied constant can use a fixed epsilon chosen in terms of alpha. For kappa=1/200 the exceptional upper bound is O(X/(log X)^(1/100)). The divergence of the multiplier is a rate, not an explicit computational cutoff. No numerical search over these indices was performed.

If desired the same dyadic result implies a density-zero global exceptional set for each fixed alpha,kappa: sum the dyadic estimates for X in [sqrt(Y),Y], and bound all smaller starts by sqrt(Y). For fixed c and arbitrary growing s, (12) also removes any fixed upper limit on c for typical sublinear-width blocks in the domain (10), in contrast to the uniform all-N bound sqrt(3) of B3.54. The larger spacing ranges where B3.53 supplies primitive rank remain independent results.

## 7. Self-audit, blockers, and next question

This is a self-audit by the author, not an independent hostile referee.

* The same old-prime rows work for all signs. The p^2>N+H condition is necessary for a suffix difference with coefficient exactly one; it was checked explicitly in both regimes. The common q cannot be reused as a gap witness.
* The endpoint support argument uses zero tails at both outer boundaries. Merely having a zero sum modulo h is not enough without the suffix rows. Good gaps are always recomputed on the reduced support, and two adjacent bad gaps need not be separated.
* The local estimate (3) does not require each run to be all smooth: prime increments above N are an o(H) exception. For the typical-start bound the MR input is on a single larger cutoff y, and a composite failing that test has a divisor <=N. A bare prime >N would not be a valid witness.
* In the conditional proof the median need not be a private prime for the whole original family; only the support matters. Composite h requires an exponent-one prime, not just an odd valuation. The abc simple-prime mass supplies exactly that. The argument keeps the hypothesis explicit and never uses an announced stronger version.
* The exceptional-set estimate counts starts, not choices of rows; the one-sided disjoint-interval proof is why the quantifier over widths is simultaneous. A union bound over H would not give the claimed rate.
* The all-N growing-spacing proof uses the same published prime-gap input as B3.53 in the upper spacing ranges, not an extrapolation of the averaging bound to H comparable with N. The fixed-s coefficient for s=1 uses components, not a false assumption that all bad gaps are nonconsecutive.
* No effective first prime or numerical onset is established. The rate in (12) depends on the published absolute constant and the unspecified onset of prime asymptotics; WG6 additionally depends on ordinary abc. An inequality holding for almost all starts cannot exclude a prescribed index.

Sources opened: the earlier repository notes B3.43, B3.46, B3.48--54, and this branch's B3.73--80 manuscript; Matomaki--Radziwill (2016), Theorem 1, printed pp. 1015--1016, including both PDF pages and the explicit exceptional-set formula; ordinary abc as defined in the project Lean file. Prime number theorem and fixed-sieve arguments are the same standard inputs as in the earlier notes. The large sieve estimate required in section 3 is proved directly here.

The pinned Lean/Lake toolchain and parent workspace instructions are still unavailable in this execution environment. A [standalone algebraic Lean draft](../../lean/drafts/WilsonGapRank.lean) records a supporting tail lemma; it is not compiled and does not formalize the analytic arguments. No external theorem from the December 2026 announcement is invoked. No new registry entry or status promotion is made pending independent review. A preliminary exploration of alternative scalar filters was abandoned in favor of the gap argument; no numerical optimization or index enumeration enters these proofs.

**First remaining gap:** can one bound the maximal length of a bad gap for *every* start N, rather than only controlling total bad length or exceptional starting indices? The needed statement is that every interval of s increments in the block contains a composite with a prime divisor in (H,N]. Even proving this for some s=o(N^(21/40)) uniformly at H~sqrt(N) would give unconditional primitive valuation rank for all such sparse families without abc. An almost-all-starts result, even with an explicit rate, does not imply this. For full blocks s=1 the gap method alone is not sufficient: smooth singleton increments can occur, and their endpoints can support nonzero tails. A further route is to derive restrictions on consecutive bad components from exact prime valuation relations, or to obtain effective bounds on the first prime producing each prescribed sign pattern. The latter remains separate from fixed-family independence.

The Brocard--Ramanujan conjecture remains open.
