# How many block assignments can pass the same tests?

**Precise link.** Factor $N>1$ into pairwise coprime blocks $F_i>1$ and choose a positive divisor $Q\mid N$. A binary row $y$ assigns blocks with bit one to $b$ and the rest to $a$. A list fixes either $b-a\bmod Q$ or the following unit residues, one for each $Q_i=\gcd(Q,F_i)>1$.

$$
 \Phi_i(y)=\prod_{j\ne i}F_j^{y_j}(-N/F_i)^{-y_i}\pmod{Q_i}.
$$

With $N=n!/4$, $Q=N$ and full prime power blocks, the all-one residue target is [A4.1](A-arithmetic.md) with one empty assignment to discard. No choice of primitive roots is required. See [the full proofs](../docs/research/2026-12-11-assignment-lists.md).

### A4.3 The equations for two assignments

**Plain statement:** For two assignments in order of increasing $b$, let $A,B,C$ be the products on gains, losses and agreements. Either collision requires $\gcd(C,Q)\mid A-B$ with $A>B$, and for $\Phi$ the one additional necessary and sufficient condition is $\gcd(AB,Q)\mid 1+C(A-B)^2$. The all-one target for $\Phi$ agrees with the difference target one for every $Q$.

**Proof idea:** In a row for a factor of $a$ the residue is $b$, and in a row for a factor of $b$ it is $-1/a$. In agreement coordinates the changing unit has ratio $A/B$ or its inverse. The multiplicative row formula is a homomorphism in the exponents. Evaluating it on the difference of the two assignments in gain and loss coordinates gives $-1/(B^2 C)$ and $-A^2 C$, respectively.

### A4.4 A bound for ordered rows from strict product inequalities

**Plain statement:** Give each column of a finite binary matrix an integer factor greater than one. If for every pair of rows in order the product on columns changing from zero to one exceeds the product on columns where they agree, there are at most five rows.

**Proof idea:** Take logarithms of the positive products. For six ordered rows weight each pair by the coefficients in §2 of the proof. A case check of the 64 possible columns gives a nonpositive contribution for each column. Summing contradicts the strictly positive margins on the pairs with positive coefficients.

Lean: [`Brocard.assignment_card_le_five`](../lean/Brocard/Arithmetic/AssignmentBound.lean).

### A4.5 Five candidates for an arbitrary full residue target

**Plain statement:** At $Q=N$ a list for either map has at most five assignments, without any restriction on the target. The pairwise gain-over-agreement inequalities and ordering alone allow five rows.

**Proof idea:** Order the assignments by $b$, which is injective by coprimality. A4.3 gives $C\le A-B<A$, so A4.4 applies. For the limitation, the ten weighted columns of §2 give heights $12,36,37,54,55$ and all ten margins positive. They satisfy the inequalities alone and give no five-fold arithmetic collision.

### A4.6 A large squarefree part on the common blocks

**Plain statement:** For $N=n!/4$ in full prime power blocks and a full $\Phi$ collision, the odd part $d$ of $\operatorname{sf}(C)$ satisfies $\log_n d\ge P_*(n)-O(1)$ as $n\to\infty$, with $P_*$ as in A5.29.

**Proof idea:** The negative squareclass of $C$ gives a nonprincipal quadratic character. Odd-valuation primes in $C$ ramify, while those in $AB$ split by A4.3. The conductor divides $8d$ and has no inert mass at odd valuations. The conductor bound in A5.29 then forces the stated size.

### A4.7 The half-modulus threshold

**Plain statement:** If $Q\ge N^{1/2+\epsilon}$ for $\epsilon>0$, any list has size $O(\epsilon^{-3/2})$. For $N=n!/4$ in full prime powers, $\log Q\ge(\log N)/2-cn$ with fixed $c\ge0$ gives size $O_c((\log n)^{3/2})$.

**Proof idea:** Give each coordinate weight $\log F_i+2\log Q_i$ and normalize by $\log N$. A4.3 bounds the inner product in terms of the modulus and the difference of the two log heights. In a narrow height interval far from the midpoint, projection forces a larger norm of the mean and thus a shorter list. Summing on dyadic height bands saves a square root. In the factorial case fixing a bounded number of small signs supplies the missing margin.

### A4.8 Lists for small primes below the half threshold

**Plain statement:** For $N=n!/4$ check all full prime power blocks through $n^\alpha$ with fixed $0<\alpha<1/2$. For the maximum list size $H$ one has $\limsup (\log H)(\log n)/n^\rho\le .612 e^{(5\gamma-1)/m}/\rho$, with $\gamma$ Euler's constant and $(\rho,m)=(1-4\alpha,1)$ for $\alpha\le1/5$, $((1-2\alpha)/3,3)$ otherwise.

**Proof idea:** Group the logarithms of $b$ into short intervals and use the weighted inner-product bound of A4.7. Apply the projection and adjacency method W4.19–20. Depending on the cutoff, the checked set lies entirely inside the fixed prefix or contains all the spectral bands, with tripled weight in the latter case. This gives the two exponents and the stated constants. A short list by itself gives no method to find its members.

## Using the cubic condition as well

The [following proof](../docs/research/2026-12-11-full-fibers.md) uses the full modulus. To avoid a conflict with the product of a nested change, write $G$ for the gain product from A4.3.

### A4.9 A cubic bound for incomparable pairs

**Plain statement:** For two assignments with equal full $\Phi$ and $B>1$ one has $G<B^3$. For the full difference map the sharp list bound is two.

**Proof idea:** Write $h=(G-B)/C$. Multiplying $1+CB^2$ by $h$ gives $G\mid h-B^3$. Since $0<h<G$, a larger gain would force $h=B^3$, impossible by coprimality. For the other map use strict increase of $b-N/b$ and its range from $1-N$ to $N-1$. The two choices $b=1,3$ at $N=6$ attain the bound.

### A4.10 Nested coincidences are isolated pairs

**Plain statement:** If two assignments in one full $\Phi$ list have nested sets of blocks assigned to $b$, that list has size exactly two.

**Proof idea:** The larger word of the pair must gain $A=C+1$ without losses. A third word outside the pair's height interval contradicts a changed-row divisibility. Inside that interval, split $A$ into the third word's two parts and track its two types of changes on $C$. Two integer identities and the cubic bound limit these changed products to five pairs. The congruence at the unchanged blocks and a final inequality rule them all out.

### A4.11 At most four for the full multiplicative map

**Plain statement:** Any fixed full $\Phi$ target admits at most four assignments, including for blocks that are themselves composite.

**Proof idea:** If five existed, every pair would be incomparable by A4.10. Weight the gain-over-agreement margins as in the final section of the proof and add three times the log margin from A4.9 for the two extreme rows. This gives a positive sum, but each possible binary column contributes at most zero. The argument leaves lists of size three and four undecided.

### A4.12 Exact classification of full difference collisions

**Plain statement:** For positive integer factor pairs of $N$ with $b_1<b_2$, their differences $b-a$ agree modulo $N$ exactly when $b_1=1$ and $b_2=a_2+1$, or $a_2=1$ and $a_1=b_1+1$. No coprimality assumption is needed.

**Proof idea:** As $b$ increases, $a$ decreases. The gap between the differences is positive and less than $2N$, so divisibility makes it $N$. Now $b_2+a_1>N$, and one of these divisors must exceed $N/2$. Such a divisor equals $N$, which leaves exactly the stated possibilities. Each gives a gap of $N$. They coincide at $N=2$.

Lean: [`Brocard.difference_collision_iff`](../lean/Brocard/Arithmetic/DifferenceCollision.lean).

## What abc would add

In [the conditional proof](../docs/research/2026-12-11-conditional-fibers.md), assume $\mathcal A(s,K)$ when stated. This means $w\le K\operatorname{rad}(uvw)^s$ on positive coprime $u+v=w$, with $1<s\le2$, $K\ge1$. Write $P=\operatorname{rad}(N)$, $P_Q=\operatorname{rad}(Q)$, $\delta=(s-1)/s$. The quantitative hypothesis [E1.43](E-conditional-abc.md) is unproved. It provides explicit constants $K_j=2^{M_j}$ with $M_j=2^{T_j}$ and $T_j=2^{12j+90}$ at $s=1+1/(j+1)$.

### A4.13 Eventual injectivity on any fixed positive power

**Plain statement:** Assuming $\mathcal A(s,K)$, any collision forces $Q\le K^{2/s}P P_Q(2N)^\delta$ for the difference and $Q\le K^{3/s}P^2 P_Q(4N^3)^\delta$ for $\Phi$. Under ordinary abc both maps are eventually injective for every divisor $Q\ge N^\epsilon$, for each fixed $\epsilon>0$, whenever $P=N^{o(1)}$ as for $N=n!/4$.

**Proof idea:** Separate the common factors on each side and the gained and lost blocks. The agreement part of the checked modulus divides the gain minus the loss. For the difference map the other part divides the sum of the two common factors. For $\Phi$ the two remaining parts divide one plus the agreement product times the opposite square. Apply abc to each indicated addition, bounding each leftover quotient's radical by the quotient. Multiply and, for eventual injectivity, take $3\delta<\epsilon$.

### A4.14 A stronger full pair estimate

**Plain statement:** Under $\mathcal A(s,K)$ a full $\Phi$ collision implies $N^{2-s}<(K P^s)^2$.

**Proof idea:** Write $G,B,C$ for the gained, lost and common parts with $G>B$. Use $G\mid1+CB^2$ and $GB\mid1+C(G-B)^2$. Apply abc keeping the additional factor $(G-B)/C$ in the second radical. The inequality $(1+CB^2)(G-B)\le CB^2G$ absorbs it on multiplication. At $s=3/2$ this gives $N<K^4P^6$.

### A4.15 Three words at slope two

**Plain statement:** Under $\mathcal A(2,K)$ put $R=KP^2$. A $\Phi$ collision of three distinct words forces $N^8D^{45}<R^{34}$ for $Q=N$ with $D$ the all-equal block product, and $N^8<2^5 R^{34}(N/Q)^{28}$ in general.

**Proof idea:** For each pair bound $C^2/G$ and $G^2/(CB^2)$ using two additions from A4.13. Count the eight column types to eliminate all gains and agreements from an appropriate product of these ratios. For the full modulus a factor from the extreme pair absorbs the error from adding one. For a partial modulus every omitted block costs at most its 28th power after accounting for the all-equal columns.

### A4.16 Numerical specializations for factorial assignments

**Plain statement:** For $N=n!/4$ with $n\ge4$, E1.43 at $j=1$ implies $n<(4M_1+2)/(T_1-114)$ for any full $\Phi$ pair. At $j=0$ it implies $n<(17M_0/4+2)/(T_0-107)$ for any full $\Phi$ triple. With full blocks checked through $n^\alpha$ for $0<\alpha\le1$, either collision implies $n((\alpha-3/(j+2))\log_2 n-10)\le 3M_j+3$ under E1.43 at that $j$.

**Proof idea:** Insert the stated slopes into A4.13–15 and use $P\le4^n$ and $n!\ge(n/4)^n$. For the partial test partition $n$ into small summands and use a multinomial bound to lower-bound the product of the checked blocks. For the full estimates separate at $4M_j/T_j$ to bound $\log_2 n$ from below. The constants are too large for practical checking, and the pair cutoff does not improve E1.22 for Brown indices.
