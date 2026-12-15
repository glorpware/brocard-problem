# How many block assignments can pass the same tests?

**Current bound.** For the full unit map, [A4.28](#a428-three-is-an-unconditional-upper-bound) gives at most three assignments. The earlier bounds apply to weaker data or record intermediate steps.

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

**Plain statement:** For $N=n!/4$ in full prime power blocks and a full $\Phi$ collision, the odd part $d$ of $\operatorname{sf}(C)$ satisfies $\log_n d\ge P_\ast(n)-O(1)$ as $n\to\infty$, with $P_\ast$ as in A5.29.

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

### A4.17 A subpolynomial number of checked blocks under explicit abc

**Plain statement:** Assume E1.43 simultaneously for all integers $j\ge0$. For any fixed $\eta>0$ the difference map on factorial blocks is eventually injective when checking all full blocks through $n^{(12+\eta)/\log_2\log_2 n}$, and the same holds for $\Phi$ with 36 in place of 12. The all-ones $\Phi$ target needs only the smaller cutoff to leave just the empty word.

**Proof idea:** In [A4.13](../docs/research/2026-12-11-moving-parameter.md) choose the greatest $j$ with $12j+90\le\log_2\log_2 n$. Then $\log_2 K_j\le n$, and the exponent $\delta$ is asymptotic to $12/\log_2\log_2 n$. The factorial partition estimate of A4.16 gives a larger checked modulus than a collision permits. The target one agrees for both maps. Ordinary abc alone supplies no such rate by this argument.

## Geometry of any larger full list

Use [the triple proof](../docs/research/2026-12-11-structure.md) and [the four-word proof](../docs/research/2026-12-11-four-rows.md). In a list of words with the same full $\Phi$, put them in increasing order of $b$. Write $D$ for the product of blocks on which all agree and $T_i$ for the product where only word $i$ differs. In a pair let $G,B,C$ be the gain, loss and agreement products, $h=(G-B)/C$ and $M=G/C$, $H=C^2/G$, with subscripts for the pair when needed.

### A4.18 Triple spacing and two integral cyclic sums

**Plain statement:** Three distinct words require $D^{21}<N^2$ and $b_3/b_1>\max(4,D^3)$. For $x=b_1/b_2$, $y=b_2/b_3$, the numbers $D(x+y+1/(xy)+1/N)$ and $D(1/x+1/y+xy+1/N)$ are integers differing by $D^4 h_{12}h_{23}h_{13}$.

**Proof idea:** Count gains and agreements separately in each of the eight column types. The adjacent comparisons force $C_{13}>D^3B_{13}$, and A4.9–10 give the bound on $D$. The product of the three differences of ratios forces $x+y<1$. Reduce the two cyclic sums after clearing denominators at each nonconstant block. Exactly one cyclic rise contributes minus one, giving integrality.

### A4.19 The parity split of any even subset

**Plain statement:** From an even number of words take $X$ to be the product on blocks with an odd number of ones, $Y=N/X$. Then $-Y$ is a square modulo $X$ and $X$ is a square modulo $Y$. At factorial inputs this gives a split passing the tests of A5.27.

**Proof idea:** Subtract one half of the words from the other half. The multiplicative extension of $\Phi$ sends the resulting vector to one. In each coordinate drop the even exponents, which are squares of units. Combine the local roots on each side by the Chinese remainder theorem.

### A4.20 Triple restrictions at two

**Plain statement:** If $4\mid N$, every odd $T_i$ for a triple is one modulo four and $D>1$. If the even block varies, $D$ is three modulo four. Thus for prime power blocks of $n!/4$, $n\ge8$, the extreme ratio $b_3/b_1$ exceeds $(n/2)^3$.

**Proof idea:** A4.19 gives square conditions on every pair. Compare any two odd isolated products modulo four, then apply quadratic reciprocity including the supplementary sign at two. They cannot both be three modulo four. Every factorial block exceeds $n/2$, so the bound for $D$ gives the ratio assertion by A4.18.

The [three-word theorem](../docs/research/2026-12-11-unique-middle.md) now rules out four words unconditionally. The four-word estimates below describe intermediate steps under an impossible hypothesis.

### A4.21 Four-word cubic identity

**Plain statement:** For four words, let $U_{ij}$ be the product of blocks split two against two with $i,j$ together. Then $U_{13}^3h_{13}h_{24}=U_{12}^3h_{12}h_{34}+U_{14}^3h_{14}h_{23}$. If $4\mid N$ the odd products among the four $T_i$ and three different $U_{ij}$ share a residue modulo four, equal to $-D$ if $D$ is odd.

**Proof idea:** Factor each difference $b_j-b_i$ into its common factor, agreement product and $h_{ij}$. Complementary pairs of differences have a common multiplier apart from the displayed cubic and two quotients. Substitute into the elementary four-point identity for the differences. Apply A4.20 to each of the four triples to compare residues.

### A4.22 Two exact product bounds for four words

**Plain statement:** Four words force $N>D^{84}(256/27)^7$, $\min M_{ij}<(N/D^{84})^{1/62}$ and $(\max H_{ij})^{168}>N^{61}D^{660}$. At factorial inputs $8\le n\le2^{84}$ they cannot all agree at two.

**Proof idea:** Complement and reverse if needed to ensure $b_1b_4>b_2b_3$, with equality excluded by disjoint changes. Subtract the middle two words from the extremes to get a new kernel vector. At its zero coordinates the positive and negative products must be congruent. Two identities checked on the 16 column types combine this inequality with A4.9–10. Minimizing $v^4/(v-1)$ for $v=b_2/b_1$ gives the constant. Compare the result with the full dyadic factorial valuation.

### A4.23 A conditional obstruction to a fourth word

**Plain statement:** Under $\mathcal A(2,K)$ four words in a full $\Phi$ fiber require $N^{61}D^{660}<(K P^2)^{168}$. This applies conditionally to E1.43 at $j=0$.

**Proof idea:** The addition $B+Ch=G$ has radical at most $Ph$. The stated hypothesis and $h<G/C$ imply $H<KP^2$ for every pair. Use the maximum bound in A4.22.

## At most three assignments for every full unit target

The [triple restrictions](../docs/research/2026-12-11-triple-restrictions.md) and [uniqueness proof](../docs/research/2026-12-11-unique-middle.md) improve A4.11 unconditionally. These results concern $Q=N$. Keep the notation of A4.18, use $G,B,C,h$ for the extreme pair and put $r=(B^3-h)/G$.

### A4.24 The congruence for a middle assignment

**Plain statement:** For every triple, $r$ and $s=DB(x+y+1/N)$ are positive integers with $\gcd(r,h)=\gcd(s,D)=1$, $s\le DB$ and $hs\equiv Dr^2\bmod B^2$. The integer $m=(hs-Dr^2)/B^2$ satisfies $h\mid Dr+m$.

**Proof idea:** A4.3 gives $G\mid1+CB^2$, so multiplying by $h$ gives the divisibility defining $r$. Use A4.9–10 for strict positivity. The two cyclic integers in A4.18 give $s$ and $(Gs+Dr)/B^2$, so the congruence follows from $rG+h=B^3$. All-equal columns give $sGC/D\equiv1\bmod D$. Finally reduce modulo $h$, where $r\equiv B^2$.

### A4.25 The gain of any triple

**Plain statement:** Always $m\le0$ and $G<B^{8/3}$. If $m<0$ then $G<B^2\sqrt D$ and $D<B^{2/5}$. If $m=0$ then $h=D$, $s=r^2$, $r^3>4h^2$ and $B\mid r^3-h^2$.

**Proof idea:** A positive $m$ would force $D^2<B$, $m/h<1/2$ and $Dr/h<1/2$ by the adjacent margins and the maximum of $t^2(1-t)$ on the unit interval. This contradicts A4.24. If $m<0$ use $Dr^2>B^2$ and $G>D^3B$. Equality forces $h=D$ by coprimality. Compare $x+y$ to the geometric mean and use the remaining changed-block congruence modulo $B$.

### A4.26 At least five oriented column types

**Plain statement:** Every triple has columns of types $011,010,101,001$ and at least one of $100,110$, in increasing order of $b$.

**Proof idea:** The gain bounds on the first two pairs involving the lowest word force a column of type $011$. Reverse and complement for the opposite extreme, and apply A4.10 to the extreme loss. If $101$ is absent, reduce signed sums of the three products modulo the blocks on which just one word is one. The resulting size inequalities put the triple into the $h=D$ case of A4.25. Its extreme gain then contradicts the adjacent margins. Reverse and complement once more.

### A4.27 Extreme products determine the middle ratios

**Plain statement:** Any triple has $D^2<B$. For fixed $G,B,C$ the integer $D$ and the unordered pair $\lbrace x,y\rbrace$ are unique across all triples, even with varying targets and block systems.

**Proof idea:** If $D^2\ge B$ then $G>C>D^3B$ and $G<B^3$ imply $h,r<B/D$. Both terms in the congruence of A4.24 are then smaller than $B^2$ and positive. Equality forces $D\mid h$, impossible. For two triples, eliminate $r^2$ from their congruences. The determinant $sD'-s'D$ has size less than $B^2$, so the reduced fractions $s/D$ agree. This fixes both the sum and the product of $x,y$.

### A4.28 Three is an unconditional upper bound

**Plain statement:** Any prescribed full target of $\Phi$ has at most three preimages for every system of pairwise coprime blocks greater than one.

**Proof idea:** Apply A4.27 to triples $124$ and $134$ in four ordered words. Swapping the two ratios is necessary, giving $b_1b_4=b_2b_3$. Thus the sets of blocks changed from word one to words two and three are disjoint. Each gain must exceed the corresponding agreement, which contains the other gain. A [second proof](../docs/research/2026-12-11-three-bound.md) uses two exact identities on 16 column types to force the same equality.

### A4.29 Deciding a triple extension with fixed extremes

**Plain statement:** Given the blocks and the extreme gain, loss and agreement products, one can decide existence of a triple in polynomial time in $\log N$, either with specified extreme words or with the target free. Up to reversing and complementing, the nonconstant columns are forced.

**Proof idea:** Check the necessary extreme conditions first. With $A=r^2/h\bmod B^2$ the reduced fraction $(AD-s)/(B^2D)$ is within $1/B$ on the left of $A/B^2$. Its denominator is less than $\sqrt B$, so there is at most one candidate. Find it by accelerated mediants, solve a rational quadratic and read the changed blocks off the two ratios. Test both orders directly. This algorithm still needs the extreme data.

### A4.30 Uniqueness from a single scalar congruence

**Plain statement:** Fix positive integers $B,h,r$ with $B$ and $h$ coprime. Among positive coprime pairs $D,s$ satisfying $s\le DB$, $hD^3<B^2$, $rD^3<B^2$ and $hs\equiv Dr^2\bmod B^2$, there is at most one pair, and it has $D^2<B$.

**Proof idea:** If $D^2\ge B$ then $hD,rD<B$, hence both sides of the congruence are below the modulus. Equality forces $D\mid h$, contradicting $hD<B$. For two candidates cancel $h$ after cross multiplication. Both cross products are smaller than the modulus, and the fractions are reduced. In A4.27 the hypotheses follow from $D^3B<C<G$, $hC<G<B^3$, $rG<B^3$ and A4.24. Those hypotheses about assignments are separate written results.

Lean: [`Brocard.middle_certificate_unique`](../lean/Brocard/Arithmetic/MiddleCertificate.lean).

## How large would a triple have to be?

Keep the notation of A4.24–25. The case $m<0$ already has $G<B^{11/5}$. In the exceptional case $m=0$ put $q=(r^3-D^2)/B$. See the [second descent](../docs/research/2026-12-11-exceptional.md) and [parity argument](../docs/research/2026-12-11-descent.md).

### A4.31 A second integral constraint in the exceptional case

**Plain statement:** When $m=0$, the number $K=(r^5-q^2-Drq-2D^2r^2)/D^5$ is a positive integer. One has $r>D$, $r^7>D^5B$ and $r\mid q^3+D^5$.

**Proof idea:** Substitute the exceptional values into the difference of the two cyclic integers. After clearing denominators the resulting identity gives $rq^2h_{12}h_{23}=1+(Dr-q)K$. Coprimality at $D$ proves integrality, and $q<Dr$ gives positivity. Reduce modulo $r$ and exclude $q=K=1$ by comparing fifth powers. Cube $qB\equiv-D^2$ modulo $r$ for the last divisibility.

### A4.32 Parity excludes the first termination of the descent

**Plain statement:** With $D=1$ and $m=0$, the integer $f=(q^3+1)/r$ is at least two and $C\equiv1\bmod4$. In all cases with $D=1$ we have $G<B^{55/21}$.

**Proof idea:** The two odd isolated products must each be one modulo four by reciprocity. Since $4\nmid N$, the relation $G=B+C$ then requires $BG$ even. If $f=1$, an even $q$ forces $4\mid B$. For odd $q$, expand $q^3G$ directly to show $G$ is odd while $B$ is odd too. Finally $q\mid f^3-1$ gives $r^3<q^8$ in the exceptional case, which bounds $G$.

### A4.33 A uniform lower bound for the extreme loss

**Plain statement:** Every triple in a full target requires $B>N^{4/25}$.

**Proof idea:** At $m=0$ set $w=(q^3+D^5)/r$. A4.31 supplies a congruence modulo $D^5$ in $q,w$. If $r>D^4q^3$ and $D\ge2$ then $wq^3<D$, and the congruence is too small to hold for $q\ge2$. For $q=1$ a factorization gives a contradiction. At $D=1$ use A4.32 instead. The resulting bound on $r$ gives $Dr^2>B^{3/4}$, and the other case of A4.25 is stronger.

### A4.34 A uniform gap at the opposite end

**Plain statement:** When $m=0$ we have $(Dr-q)^3\ge D^5+rq$.

**Proof idea:** Put $\delta=Dr-q$. The difference $\delta^3-D^5$ is divisible by $rq$, and equality to zero is excluded by coprimality or the parity argument at $D=1$. If it is negative then $q\ge Dr/2$. Apply A4.31 to lower-bound $\delta(D^5-\delta^3)$, contradicting the maximum of $z(1-z^3)$ on $[0,1]$ for $D\ge3$. At $D=2$ only $\delta=1,3$ remain and both fail divisibility.

### A4.35 A shorter range when no block is constant

**Plain statement:** If $D=1$ then $G<2^{7/34}B^{89/34}$.

**Proof idea:** In the exceptional case put $e=q$, $t=f$ and $g=(t^3-1)/e$. If $t\ge4g^2$, approximate the smaller of the integers $Nx,Ny$ by a truncated expansion of a quadratic root. Reduce the surviving positive powers modulo $e^6$ using $t^3=eg+1$ and $g^3\equiv1\bmod t$. The [explicit error bound](../docs/research/2026-12-11-gain-bound.md) places the integer in a gap between consecutive integers. Thus $t<4g^2$, which propagates back to $B,G$.

### A4.36 Search for a three-word target

**Plain statement:** For $2\le B\le8192$ there is no triple in any full target, for arbitrary pairwise coprime blocks.

**Proof idea:** Refine to prime powers. Independently enumerate the extreme data by a quotient and by the residue of the gain. Compare both sets, then test the middle word using the rational quadratic and separately by exhaustive assignment of every prime power after normalizing constant columns. All 25,744 extreme data fail, including 24,046,228 direct middle tests. Run `.venv/bin/python -O -I scripts/arithmetic/triple_search.py`. See [the full calculation](../docs/research/2026-12-11-triple-search.md).
