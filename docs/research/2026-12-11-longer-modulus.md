# More simultaneous tests, many false splits, and prescribed small sides

We strengthen [the long-modulus proof](2026-12-11-long-modulus.md). Keep $L=\log n$, $M=\log L$, $e_p=v_p(n!/4)$. Fix any $0<c<1/(2\log 2)$ and set

$$
x=cLM,\qquad B=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor).
$$

The following hold for all sufficiently large $n$, depending on $c$.

1. For **any** unit $t\bmod B$, there are at least

$$
2^{\thinspace\pi(n)-O_c(n/L^2)}
$$

coprime splits $ab=n!/4$ satisfying $b-a\equiv t\bmod B$, $b-a>1$, both squarefree parts of logarithm $\gg n$, and $0<\log b-\log a\le\exp(-L^2/(1000M))$. In fact we may prescribe the side of every prime through $n^\alpha$ arbitrarily for some fixed $\alpha=\alpha(c)>0$. This includes the prime two. Equivalently, if the side at 2 must be $a$, just include it in the prescription. For any fixed prescription the same count holds for any single target in the $\Phi$ system of [the assignment proof](2026-12-11-assignment-lists.md) at $Q=B$.
2. On the regular selection of C10.7 the simultaneous assertion of C10.47 holds for this larger $B$, including independent unit targets and all the existing joint bounds. For this part retain the original signs at 2 and do not prescribe the other small sides. We assert existence in this part, with no count of choices needed.

## 1. Cancellation with variable sieve depth

We explain how to choose parameters in long-modulus §1. If all the nonconstant character powers in a fixed Fejér test of length $k$ have conductor $\le \exp(\tau LM)$ and

$$
0<\sigma<1/2,\qquad 2\tau\log 2<1-2\sigma,                         \tag{5}
$$

then the very same sieve square of level $z=n^\sigma$ gives

$$
\sum_{.6n<m\le.9n}\left(\sum_{d\mid m}\lambda_d\right)^2
    \left(1+2\sum_{j=1}^{k-1}(1-j/k)\Re\chi^j(m)\right)
 \le (.3/\sigma+o(1))n/L,                                        \tag{6}
$$

provided $\chi$ is modulo $B$ of order at least $k$. The error is uniform with these fixed constants. Indeed choose $2\tau\log2<b<1-2\sigma$ and $\tau\log2/b<\theta<1/2$. Group into factors of size at most $n^b$, obtaining $d=2^s\le L^\theta$ eventually. Use primes above $L^a$ in $q_0$, with $2\theta<a<1$, giving the per-prime bound $d/\sqrt p+d^2/p\le p^{-\epsilon}$ for small fixed $\epsilon>0$. Choose $h>0$ with $b+6h<1-2\sigma$. For conductors at most $n^{3h}$ use full periods, otherwise take $n^h\le q_0\le n^{2h}$ and $H=\lfloor n^{3h}\rfloor$. The discarded small prime powers have logarithm $o(L)$, so this is possible. The proof of (3) there now works down to $X\ge n^{1-2\sigma-h}$. This includes all the needed intervals after the imprimitive truncation, since those extra factors are $n^{o(1)}$. All remaining estimates there apply verbatim.

Choose $c<\tau<1/(2\log 2)$, so $\log B\le \tau LM$. Choose a small $\sigma>0$ satisfying (5), and then a fixed $k>1/\sigma$. For every character of order at least $k$, (6) gives $\gg_c n/L$ primes in $(.6n,.9n]$ with $|1-\chi(p)|\ge c_0(c)>0$. Indeed the trigonometric factor exceeds $1/\sigma$ by a fixed margin sufficiently near 1.

For every fixed prime order $5\le\ell<k$, the nonprincipal powers have log conductors bounded by $(c/(\ell-1)+o(1))LM$ by the fixed progression argument of long-modulus. Now take test length 5, $\tau=.19$ and $\sigma=.22$ in (6). Again $5>1/\sigma$, so for each such character there are $\gg_c n/L$ primes in $(.6n,.9n]$ at which its value differs from one. There are only boundedly many orders here.

## 2. The cubic case using semiprimes in a fixed relative interval

For order 3 take length 3, $\tau=.365$ and $\sigma=.24$. Indeed $c/2<.361$ and $2(.365)\log 2<.52$. We claim that even after deleting any $O(n/L^3)$ primes from $(n/2,n]$, more than $n^{.2}$ primes $p$ in

$$
[n^{.25},n^{.8}]\ \cup\ (.6n,.9n]
$$

satisfy $\chi(p)^{e_p}\ne 1$. Suppose the contrary along a sequence. At all but $o(n/L)$ top primes $\chi(p)=1$, so those primes alone contribute $(3+o(1))(.3n/L)$ to (6).

In $[n^{.25},n^{.8}]$ call a prime good if $3\nmid e_p$ and $\chi(p)^{e_p}=1$, thus $\chi(p)=1$. On every subinterval of this range we have

$$
\sum_{p\ \mathrm{good}}\frac{\log p}{p}
  =\frac23\sum_p\frac{\log p}{p}+O_A(L^{-A})
$$

for each fixed $A>0$. Use [A7.8](2026-12-11-growing-digits.md) at the two nonconstant frequencies $j/3$, replacing $e_p\log p/n$ by $(\log p)/p$ at total cost $O(L n^{-.2}+L n^{-.25})$ and removing at most $n^{.2}$ failures. By partial summation and the prime number theorem the number of good primes $q$ with $.6n/p<q\le.9n/p$ for each $n^{.25}<p\le n^{.49}$ is uniformly

$$
(2/3+o(1))\thinspace\frac{.3n}{p\log(n/p)} .
$$

Here the interval lies wholly inside the good-prime range, and the conversion from log weights costs at most $O(n/(pL))$ times the uniform error. By the same formula for the smaller primes and partial summation,

$$
\sum_{\substack{n^{.25}<p\le n^{.49}\cr p\ \mathrm{good}}}
      \frac1{p\log(n/p)}
 =\frac{2/3+o(1)}{L}\int_{.25}^{.49}\frac{dt}{t(1-t)} .
$$

Each product of good primes so counted occurs exactly once since $p<q$. Both primes exceed $z$, so the sieve square is one there and the trigonometric factor is three. The integral is $\log(49/17)>1$. Thus primes and these semiprimes contribute at least

$$
(.3n/L)(3+4/3+o(1))
$$

to the nonnegative sum in (6), contradicting $1/.24=25/6$. This proves the claim without requiring cancellation for a sieve of depth greater than $1/3$.

## 3. Coverage away from both ends

For order two use the **fixed** $\beta$ case of (L1) in [the proof of A5.29](2026-12-11-localized-cores.md). Take the conductor parameter there strictly between $c$ and $1/(2\log 2)$, fix an admissible $\eta$, and choose $0<\beta<\min(\beta^\dagger,\eta/100)$. The second conductor prime is at most $x$, so (H1) fails already at $k=0$. Hence $\gg_c L$ inert weight on odd valuations lies in $[n^{a_0},n^{1-\delta}]$ for fixed $a_0,\delta>0$. Eventually that interval misses all primes of $B$ and is below $n/2$. There are $\gg_c n^{a_0}$ such primes by the largest individual weight.

Choose $0<\alpha<\min(.05,a_0/3)$. As in §2 of long-modulus allow any fixed forbidden set of $O(n/L^3)$ primes in $(n/2,n]$. For each prime $\ell<k$ greedily choose $\lceil L^3\rceil$ pairwise disjoint sets of indices $p>n^\alpha$ generating $G/G^\ell$ by the columns $p^{e_p}$ for $G=(\mathbb Z/B)^\times$. The stages can avoid each other as well. The onset may depend on the implied bound for the size of the forbidden set, uniformly in the choice of its elements. This is possible since every nontrivial order $\ell$ character detects at least $n^{2\alpha}$ such columns outside the forbidden set, and only $O_c(L^4 M)$ are used overall. Each character of order $2\le d<k$ has an order $\ell$ power with $\ell\mid d$, so it differs from one by a fixed amount somewhere in each corresponding set. For orders at least $k$ use the same common random prime sample as in §2 of long-modulus, avoiding all earlier choices. The estimate in §1 here permits the identical Fourier argument. Thus every unit is reached by subset products of $O_c(L^5)$ blocks of total log weight $O_c(L^6 n^{1-\alpha})$.

The proof of §3 in long-modulus now applies to the regular selection with this last bound in place of (4). Both are negligible against the first-stage capacity, and $\log_N B=O(M)$ still holds on each shell. This proves part 2.

## 4. Many assignments with fixed small sides

For a single arbitrary $n$ use a coarse reserve of $\lfloor n/L^3\rfloor$ primes in $(.51n,n]$, the supply in §3 excluding this reserve, and then the extra groups of long-modulus §3 excluding both. Remove these reserved indices from all choices for now. Together they use $O_c(n/L^3)$ primes. Prescribe the requested sides through $n^\alpha$. On all remaining primes $p>n/L$ choose sides freely, requiring only that on $(.51n,n]$ the number assigned to $b$ equal the floor of half the available count. This costs a factor at most $n+1$ by the largest binomial coefficient, and ensures both squarefree sizes. Since $\pi(n/L)=O(n/L^2)$ this gives the stated multiplicity. Distinct choices stay distinct.

Complete each selection separately. By (M3) of C10.7 and the total factorial mass, all prescribed signs through $n^\alpha$ contribute at most $\alpha nL+O(n)$ in absolute value, and all free choices above $n/L$ cost $O(n M)$. The unreserved blocks $n^\alpha<p\le n/L^5$ have total weight $(1-\alpha)nL-O(nM)$, more than the starting imbalance, and maximum weight $O(n)$. Greedily assign them to leave $O(n)$. The unreserved blocks $n/L^5<p\le n/L$ have weight $\gg n M$ and maximum $O(L^6)$, so a second greedy step leaves $O(L^6)$. The omitted weight of the §3 supply is $o(n)$ and all other reserves are above $n/L$. Now provisionally place the §3 supply on side $a$ and use the original coarse reserve to reduce to error $O(L)$. The unit correction and remaining balancing work exactly as in long-modulus §3. Since all sides at primes of $B$ were prescribed, to target $\Phi$ at those rows one can equally well target the same residues in $b-a$ when $p\mid a$ and the inverse residues when $p\mid b$. This proves part 1.

The proof concerns the indicated logarithmic tests on genuine splits. It cannot provide a Brown solution since $b-a>1$ is built in.
