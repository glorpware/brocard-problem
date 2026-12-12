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
