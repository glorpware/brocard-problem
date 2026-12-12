# From the support primes to a quartic character

**Precise link.** See [the complete proof](../docs/research/2026-12-12-quartic-placements.md).
Keep [B6.13](B-pro-characters.md)'s $N=DT^2$, squarefree $D=AB$,
and place each prime $p\le n$ lower ($x_p=0$) or upper ($x_p=1$).
Use $n\ge8$ except where otherwise stated. For
$K=\mathbb Q(\sqrt{-D})$ write $C$ for its ordinary class group.
Let $P_2$ be the odd split primes through $n$, $P_3$ those with
$(2/p)=1$ among them and $f_j$ the product over $P_j$.

In the notation of [B5.12](B-order-ranks.md) write $Y_j$ for
$d\in W_{f_j}$ dividing $D$ and square over the dyadic algebra of $K$.
For $Z_j$ allow the full real support in $W_{f_j}$ and require the
dyadic row B5.52. Write $\chi_d$ for the class character from
$K(\sqrt d)/K$ when unramified. The signs in (1) are 1 over 2
and $(2/p)^{x_p+x_2}$ above each odd split or ramified $p\le n$.
The conditional bound B5.66 uses $W_1$ at conductor one.

### B6.23 Exact product at the support and outside it

**Plain statement:** For $n\ge4$, imposing $uv=T$ separately at every support prime does not change $Q$. Imposing it everywhere forces the Brown equation and the true upper class, but can leave a false placement.

**Proof idea:** Take the simple root of $Y(Y-1)=N$ near 1 for lower and near 0 for upper. Lift $Y/B$ or $(Y-1)/A$ as a unit square and divide $T$ by that root. At dyadic exponent one the prescribed parity and the table force $Y=B\bmod8$. At every prime the discriminant would have to be square, forcing even valuations. A false upper class then gives two independent nonsquare alternatives, simultaneously nonsquares at some prime by Dirichlet's theorem. At 7, moving just $3^2$ lower still allows $v^2=-35$ in $\mathbb Q_3$ and the true solution elsewhere.

### B6.24 All locally admissible upper classes in one imaginary group

**Plain statement:** For $n\ge8$ the classes passing $Q$ are exactly $Y_2$, the quadratic characters of $C$ trivial above primes through $n$. Each gives $2^{|P_2|+[D\equiv7\bmod8]}$ placements, and the canonical Rédei symbol $[-A,B,AB]$ vanishes.

**Proof idea:** Inert primes force one bit and split primes permit both when the class passes. Both dyadic choices work exactly if $-D$ is a local square. By genus theory use the positive squareclass in a discriminant factorization. It gives the character of adjoining its square root, which splits at the required places exactly by the local tests. The resulting decomposition is of the second kind. Stevenhagen's Proposition 7.10 gives the symbol for $B>1$, with the other case trivial. In B6.14 the free columns are independent of $B$, so every surviving fiber has the same size after the fourth power rows too.

### B6.25 A prescribed square root of the imaginary character

**Plain statement:** For an actual solution at $n\ge8$ there is a character $\lambda$ on $C$ with $\lambda^2=\chi_B$, trivial above 2 and taking the prescribed signs (1) at all odd ramified or split primes through $n$. The allowed placement vectors form a binary subspace.

**Proof idea:** Over $K(\sqrt B)$ adjoin the square root of $2^{x_2}(1+u\sqrt{-A})$. The norm identity gives a cyclic quartic extension over $K$ when $B>1$. The radical agrees up to squares with $2^{1+x_2}(1+v\sqrt B)$, so the two expressions read the two placements. At 2 the chosen term added to 1 has valuation greater than two. All other primes give units locally after a square adjustment. Reciprocity gives the character, including a quadratic or trivial character at $B=1$. The relations (8)–(9) are a binary test even with varying $B$.

### B6.26 Exact lift counts and the extra column at two

**Plain statement:** Above $B=1$ the lifted triples $(B,x_2,\lambda)$ give exactly $Z_3$. For any $B$ admitting a lift there are $|Z_3|/|Y_2|$ patterns on 2 and $P_2\setminus P_3$, with the $P_3$ bits free.

**Proof idea:** Over the trivial class and lower dyadic bit we obtain $Y_3$ by the split conditions. An upper dyadic bit here needs $D\equiv7\bmod8$. For a quadratic character labelled by $t\mid D$, splitting at 2 says $t\equiv1\bmod8$, and the prescribed odd signs then say exactly that $2t$ passes. This recovers the extra column of PRO-01. Lifts over each successful class form a coset of this kernel, and those giving identical signs differ by $Y_2$. At an actual upper square the explicit character gives the word $\operatorname{sf}(2(1+v))$, which can be trivial if the associated unit is a square.

### B6.27 Translating the imaginary lift into a real norm test

**Plain statement:** The imaginary character restriction is equivalent to (14) from one adapted rational conic point. Its odd rows are exactly B5.36 at level zero, and it imposes a further dyadic condition on the correcting word.

**Proof idea:** Use rational approximation on the conic to make $X$ a unit at the support and choose the dyadic side. A cyclic lift exists by the discriminant decomposition and all others differ by genus twists. After choosing positive representatives the possible corrections use just the real ramified primes. At split primes compute a squareclass by either rational radical, and at 2 require splitting. In the real norm torus the square root $\rho$ of the ratio has quadratic sign given by the norm of $1+\rho$, exactly (13). This proves the equivalence including the placement signs.

### B6.28 An ordered allocation passing every local fourth power test

**Plain statement:** At 48 the ordered placement with upper blocks $2,3,5,19$ has $b-a$ a fourth power locally at every support prime but fails B6.25. At 40 the lift passes while the elementary fourth power rows and real principal test fail.

**Proof idea:** At 48 the six odd fourth roots in §6 and $b-a\equiv1\bmod16$ check the delicate cases. In the required word $2t$ with $t\equiv1\bmod8$ the rows at 29, 31 and 17 multiply to $(-2/t)=-1$, impossible. At 40 the certificate (12) with correction 37 satisfies the lift. The real obstruction is B6.20. At 22 the smaller point $(43,1,12)$ leaves four corrections before 2. None represents an admissible dyadic class, even though the real conic is integrally soluble.

### B6.29 The correcting word at 2 through 736

**Plain statement:** At $8\le n\le736$ there are 20 nontrivial $Q$ classes. The odd lift leaves eleven, and the dyadic correction leaves eight at $14,19,40,57,58,59,65,123$.

**Computation:** A rotated point and the real norm method agree exactly with a raw point and the imaginary local squareclasses. The dyadic condition deletes both patterns at each of 22 and 62 and the only pattern at 94. There are also 70 indices with multiple remaining patterns over the trivial class. The $P_3$ bits are still free. These counts have no implication beyond the range.

### B6.30 Alternating triple and fourfold products with restricted ramification

**Plain statement:** Under $Q_0$, the alternating triples on $[-A],[B]$ contain zero on the Galois group unramified outside $2AB$ and infinity. Both alternating fourfold products are defined there.

**Proof idea:** Use the upper right entry $c$ of the restricted lift and denote the two characters by $x,y$. The cochain $d=c+xy$ has the reversed cup product as coboundary. Expanding the coboundaries of $(1+x)c$ and $(1+y)d$ gives simultaneous defining systems with vanishing triple values. Perturbation by $[-1]$ is still allowed, so the first triple can also be nonzero. This gives definedness, with no restricted fourfold vanishing claim.

### B5.66 A smaller conditional height for an eligible rejecting prime

**Plain statement:** Assume Dirichlet GRH (B3.15). For $D>1$ and $d\in W_1$ other than 1 and 2, there is an eligible rejecting prime at most $(16\log(16D_o)+25)^2$, where $D_o$ is the odd part of $D$.

**Proof idea:** The three classes $2,-D,d$ generate a multiquadratic field of degree eight. Each odd prime of $D$ appears in four character conductors. At 2 the four even radicands cost three powers each and at most two odd ones cost two each. Thus the discriminant is at most $2^{16}D_o^4$. Apply A10.51 to the pattern $(+,+,-)$. This improves PRO-01 (7.2) but still does not force the prime below $n$.
