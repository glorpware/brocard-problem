# U3 · Prime tests around the half-factorial

**Precise link.** Write $p=2h+1$ for an odd prime. A witness has $(\frac{1+n!}p)=-1$ and excludes Brown. A mark has $(\frac{n!}p)=-1$. For odd $n$, $n!(2h-n)!\equiv1\bmod p$. If such a pair is marked and $n!\not\equiv-1\bmod p$, exactly one endpoint is witnessed.

## If the larger neighbor is a square

For $p\equiv1\bmod4$, $i^2=-1\bmod p$ and $n=h+s$ with $h>|s|$, put $c_0=1$, $c_m=(2m-1)!!/2^m$, $c_{-m}=(-1)^m/c_m$ for $m>0$. A broad exclusion $B_s$ requires $4T^2(T^2-1)=r$ to be insoluble modulo $p$ for both $r=\pm i c_s$. A strict exclusion $A_s$ also requires $1+r$ to be a nonzero square at both signs. The actual factorial is one of these two residues. [Proofs](../docs/research/2026-12-11-reflected.md).

### U3.11 Densities for fixed shifts

**Plain statement:** Over all primes, $A_s$ has density $1/32$ at $s=0,1$, $1/16$ at $s=-1,\pm2,\pm3$, and $1/64$ at $|s|\ge4$. For each $s\ge4$ the simultaneous event $A_s,A_{-s}$ has density $1/256$ and either individual broad test has density $13/64$.

**Proof idea:** Adjoin the radicals solving both quartics over the Gaussian rationals. A prime between $|s|$ and $2|s|$ and the norm of the radicand certify the first three independent classes in the generic case. Two commutators flip the remaining signs separately. A fourth root records the reflected event. Count conjugacy classes by Chebotarev and calculate the seven exceptional shifts separately.

### U3.12 Moving quartic tests beyond the ordinary square test

**Plain statement:** For $S\to\infty$ with $S\log S=o(\log X)$ count $n\in[X,2X)$ admitting some $p=2(n-s)+1$ with $4\le|s|\le S$. The counts for $A_s$ and $B_s$ are asymptotic to $SX/(16\log X)$ and $13SX/(16\log X)$ respectively, and the count of distinct reflected pairs with both strict is asymptotic to $SX/(128\log X)$. The single strict count persists requiring ordinary squares at all prime powers over $q\le n+H$ or $|q-2n|\le H$, $2S+1\le H=o(\log X)$.

**Proof idea:** Bound repetitions of a norm class by forming sign vectors on common prime powers and projecting to the coordinate at three. Almost every fixed-length sample of shifts then gives independent radicals. An upper Chebotarev bound for nonnegative class functions controls the mean square without ruling out real exceptional zeros. Average over samples and let their length grow. An upper sieve makes coincidences with a second prime negligible.

## Witnesses on odd indices

For a uniform odd $n\in[X,2X)$ write $\mathcal P(n)$ for the list of primes $p>n$ with $|p-2n-1|\le2S$ and $K$ for its size. [Proofs for moving lists](../docs/research/2026-12-11-pairs.md).

### U3.13 Joint cancellation over prime tuples

**Plain statement:** For $S\to\infty$, $S=X^{o(1)}$, fix $k\ge1$ and a nonempty subset of its coordinates. Over distinct ordered prime tuples of length $k$, the sum of absolute values of sums of the product of those coordinates' factorial signs is $o_k(X(S/\log X)^k)$. Each inner sum may use any interval of odd indices whose lists contain the tuple.

**Proof idea:** Split the common intervals into fixed-length blocks and cancel the first factorial sign in each coordinate. Reciprocity turns the relative products into functions of the prime residues modulo a small modulus. A prime of multiplicity one in a single factor makes most correlations small over admissible residues. A sieve applies this control to the positive block squares. Cauchy–Schwarz saves the square root of the block length, which can now grow.

### U3.14 Joint law given the whole prime list

**Plain statement:** For $S=\lfloor c\log X\rfloor$, $c>0$ fixed, the joint law of the absolute prime list and its marks is within $o(1)$ in total variation of the true list law with independent fair marks. This gives no independence assertion for witness signs or for lists of offsets.

**Proof idea:** The exact absolute list still cuts out an interval, using its exterior prime neighbors. Fourier expansion of each mark pattern reduces its discrepancy to U3.13. Bound the mean list length and truncate before summing over patterns.

### U3.15 Witnessed and unwitnessed fractions

**Plain statement:** For $S=\lfloor c\log X\rfloor$ the fraction of these odd indices having some marked witness has lower limit at least $\max(c-8c^2,(1-\sqrt{1-1/(4+1/(2c))})/2)$ and upper limit at most $1-2^{-4c}$. For $c<3/8$ a positive fraction have no witness at all in the list. For $1\ll S=o(\log X)$ tending to infinity the distinct odd marked-witness count is asymptotic to $SX/(2\log X)$.

**Proof idea:** Reflection converts half the marked incidences to witnesses up to a small exceptional residue count. The first two mark moments follow from U3.13 and an upper sieve on prime pairs with Bombieri–Vinogradov. Use both a pair correction and a covariance bound. The events of all or no primes marked have probability $\mathbb E 2^{-K}+o(1)$ by U3.14, limiting the possible coverage.

## How many indices a given prime witnesses

Let $W_p(S)$ count odd $4\le n<p$ with $0<|n-h|\le S$ for which $p$ is both a mark and a witness. [Rigidity and the three ranges](../docs/research/2026-12-11-positive-prime.md).

### U3.16 Rigidity on a single progression

**Plain statement:** Fix $\ell=1$ or $3$, with $r_1=5,r_3=3$. For completely multiplicative signs $f=f_x$ with $f(2)=f(r_\ell)=1$, if $f(t)=f(t+2)$ except for $o(x)$ of the positive $t\equiv\ell\bmod4$ through $x$, then $\sum_{q\le x,\ f(q)=-1}1/q=o(1)$ over primes $q$.

**Proof idea:** Extract limiting progression means and pointwise signs. Teräväinen's correlation theorem prevents all means vanishing. Orthogonality identifies a unique primitive character and the agreements eliminate every odd conductor factor. The normalization removes the remaining twist. A second correlation argument and continuity of absolute means force a constant sign almost everywhere across power scales, leaving vanishing reciprocal mass of negative primes.

### U3.17 Many witnesses at each sufficiently large prime

**Plain statement:** For every fixed $\epsilon>0$, $W_p(S)\gg_\epsilon S$ uniformly for all large primes and $p^{1/(4\sqrt e)+\epsilon}\le S\le p/4$.

**Proof idea:** Few witnesses would give few negative factorial signs by reflection, since the singular shifts number $O(S^{2/3})$. Compare shifts two apart and twist the Legendre symbol by a character modulo eight for U3.16. Burgess gives near balance on the odd integers just beyond the fourth power root of $p$. Larger prime factors alone cannot supply the necessary negative half by their reciprocal mass.

### U3.18 Exceptions for logarithmic powers

**Plain statement:** Given $A>1,\xi>0$, some $c>0$ gives $W_p(S)\ge cS$ at $S=(\log X)^A$ for all but $O_{A,\xi}(X^{1/A+\xi})$ primes $p\in[X,2X)$.

**Proof idea:** U3.16 forces exceptional primes to have a strong bias on some dyadic band after twisting. The elementary symmetric function recurrence amplifies the bias on squarefree products up to $X$. Apply the quadratic large sieve and sum over bands and twists.

### U3.19 Exceptions for subpower radii

**Plain statement:** Given $a,\xi>0$, put $R=\sqrt{\log X\log\log X}$ and $S=\exp(aR)$. Some $c>0$ gives $W_p(S)\ge cS$ for all but at most $\exp((1/(4a)+\xi)R)$ primes in $[X,2X)$ for large $X$.

**Proof idea:** Use the same bias with reciprocal weights near $S$. Take powers with repetitions to reach a product length just over $\sqrt X$. Select a dyadic slice and bound the corresponding character Gram matrix by Burgess on pairs. Optimize the power and the lower endpoint of the prime band.

### U3.20 Replay of reflection and twisted products

**Plain statement:** For the 424 primes from 17 through 3000, two methods agree on 147,384 prefix counts at integer widths from three to $\lfloor p/4\rfloor$, with $\sum_p W_p(\lfloor p/4\rfloor)=36,791$. Among 8,160 odd-index lists at $X=64,128,256,512$ and $0\le S\le16$ including the center, 573 were empty and 4,803 contained a marked witness.

**Replay.** Run `python3 -I scripts/modular/wilson_pairs.py`. Direct factorial and residue calculations agree with reflection, double-factorial products and gap counting. Controls include 26,249 normalized products, 299,440 recurrence steps and 204 exact expansions. The cutoffs are finite controls for identities only.
