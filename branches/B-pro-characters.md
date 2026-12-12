# Three kinds of higher character tests

**Precise comparisons.** Use [PRO-05](../docs/research/2026-12-12-pro-05-higher-reciprocity.md)
for the proofs and [the replay guide](../docs/research/2026-12-12-pro-sources.md)
for the experiments. These are informal arguments and finite checks by AI.
The real class of the candidate at 40 is divisible by four. A proposed
rejection at that level in an earlier draft would have been incorrect.

For $n\ge4$ put $N=n!/4=DT^2$ with $D$ squarefree and $e_p=v_p(N)$.
Allocate each full block lower or upper. Let $A,B$ be the lower and upper
squarefree parts. A solution has $a=Au^2$, $b=Bv^2=a+1$, $uv=T$.
Write $Q_0$ for rational solubility of $Bv^2-Au^2=1$ or equivalently
triviality of $(-A,B)$ at all places. The test $Q$ uses §1.2's placement
table, including the dyadic row. For the real class tests write
$C=\mathrm{Cl}^+(\mathbb Z[\sqrt D])$, with both real places in the
modulus. Neither the order nor the sign convention can be omitted.

### B6.13 Exact local meaning of a quadratic placement

**Plain statement:** For $n\ge4$ the test $Q$ is equivalent to independent local solutions of $Bv^2-Au^2=1$ with the same prescribed block valuations, both coordinates units outside the support and positive at infinity. It implies rational solubility.

**Proof idea:** At odd primes in the support one variable can have its required valuation exactly if the opposite coefficient $B$ or $-A$ is a unit square. At 2 odd squares are exactly the units congruent to 1 modulo 8, giving the three rows in §1.2. At $p>n$ remove the at most four zero-coordinate points from $p-(D/p)$ affine points and lift. For $p=5$ at $n=4$ the dyadic and odd rows leave $(2,3)$, which has an integral solution. Real solutions are immediate, and the conic principle gives rational points. No common rational pair with the prescribed valuations is inferred.

### B6.14 The elementary quartic rows and a soluble conic at 22

**Plain statement:** After $Q$, primes $p\mid D$ with $p\equiv1\bmod4$ impose affine fourth power tests using only the free blocks with $e_q\equiv2\bmod4$. They exclude $(A,B)=(4199,42)$ at 22, although this conic has a positive integral point.

**Proof idea:** At $p\mid A$ the fourth power symbol of $B$ must equal $(v/p)$, and at $p\mid B$ that of $-A$ must equal $(u/p)$. Expand each symbol of a coordinate over the allocated blocks. Only odd half-exponents contribute from the even blocks. At 22 the free block $11^2$ receives contradictory demands from 13 and 17, whereas $42\cdot10^2-4199=1$. At every $n\ge8$, putting everything lower passes these tests and fails ordering. The larger systems N4.31–32 already use prime-block characters.

### B6.15 Comparison of the selected fourth power rows through fifty

**Plain statement:** For $4\le n\le50$, $Q$ gives 52 pairs and 246 placements. B6.14 retains 46 pairs and 85 placements, including the three solutions.

**Computation:** Compare counts by pair before and after the affine system with an independent allocation search. The six lost pairs occur at $14,19,22,40,47,50$. Both local choices over the upper class 1 at 7 are counted before the refinement, and only the true one afterwards. The fourth power tests here use only ramified odd primes, with no numerical search extension.

### B6.16 Narrow principality and the two possible upper classes

**Plain statement:** For coprime positive squarefree $A,B$ with $D=AB>1$, the positive integral conic is soluble exactly when $\mathfrak b=(B,\sqrt D)$ is narrow principal in $\mathbb Z[\sqrt D]$. At most one $B>1$ works, and $B=1$ always works.

**Proof idea:** The ideal has index $B$ and square $(B)$. A solution generates it by $Bv+u\sqrt D$, and reading such a positive generator gives a solution, using a Pell unit when $B=1$. Consider the positive norm-one subgroup with odd rational and even irrational coefficient. Each solution gives a power of its generator $x+y\sqrt D$ by squaring $v\sqrt B+u\sqrt A$. Even powers give upper class 1. Binomial expansion shows every odd power gives $\operatorname{sf}((x+1)/2)$. These classes can coincide. Compare the maximal-order relation A6.84.

### B6.17 What all quadratic class characters detect

**Plain statement:** For the pair in B6.16, $Q_0$ is equivalent to $[\mathfrak b]\in2C$, hence to triviality under every quadratic character of the narrow group $C$. Passage to the maximal order preserves every degree of divisibility by 2.

**Proof idea:** A rational conic point is a norm witness for $B$. In the conductor-two case $D\equiv1\bmod4$, find a local unit of norm $B$ by choosing an even coefficient 0 or 2 and lifting the odd square, then approximate by the rational parametrization. The split valuations outside the conductor give $(\alpha)=\mathfrak b I/\bar I$, so $[\mathfrak b]=-2[I]$. Conversely a positive generator of $\mathfrak b I^2$ divided by the norm of $I$ gives the witness. Extension is onto by representatives prime to the conductor. Its kernel is killed by 3 since units modulo 2 in the maximal order have order dividing three, including the split case. Odd kernels do not change the required divisibilities.

### B6.18 A quadratic survivor at forty with no positive integral point

**Plain statement:** At 40 the pair $(805,4756609)$ passes $Q$, yet no positive integers solve its conic. In the narrow order group $0\ne[\mathfrak b]=-2[I]$ with $I=\mathfrak p_3\mathfrak p_{661}$ above roots 1 and 19.

**Proof idea:** The exact identity (16) supplies a positive integral point for the same $D=3829070245$ with upper class 7511. Uniqueness in B6.16 rules out the proposed class. On the other hand $B-805\cdot32^2=1983^2$. The positive element $B+32\sqrt D$ gives $\mathfrak b I^2$ by norm and its two split roots, verifying quadratic invisibility. This conic obstruction uses no full block reconstruction, although both ordering and B6.14 also reject this particular placement.

### B6.19 An octic character evaluated without an octic polynomial

**Plain statement:** At 40 a specified quartic character $\psi'$ in the maximal narrow group has square roots. Every one has order eight and value $-1$ on $[\mathfrak b]$.

**Proof idea:** Over the biquadratic field with roots of $14245$ and $268801$ use the square root of $-2(3221+7\sqrt{14245})$. Its norm data give a cyclic quartic lift over the real quadratic field. Odd ramification is absent by primitivity, and the transformed polynomial in §3.7 has two distinct roots over $\mathbb F_4$. Its faithful character is nontrivial on some ramified ideals. Twisting by the genus character of $-403$ cancels those values on all two-torsion. The result $\psi'$ has square roots by character duality, and $\psi'(-[I])=-1$ by the signs at 3 and 661. This determines all square roots on the class by B6.18, independent of the chosen half or orientation.

### B6.20 Exact depth in the narrow group at forty

**Plain statement:** At 40 the candidate class lies in $4C\setminus8C$ and $C[2^\infty]\simeq C_8\times C_2^6$. In particular every character of order dividing four misses the obstruction.

**Proof idea:** Work first in the maximal order. Put $j=[\mathfrak p_{43}]-[\mathfrak p_{661}]$ with roots 15 and 19. Factoring $((66119+\sqrt D)/2)$ gives $2j=-[I]-[\mathfrak p_{37}]$, hence $4j=[\mathfrak b]$. B6.19 rules out divisibility by eight. The ramified matrix of §3.8 has rank six on eight prime discriminants, giving 2-rank seven and 4-rank one. The unique long cyclic factor must have order eight from the depth of its nonzero element killed by two. B6.17 transfers this to the stated order. No odd-part claim follows.

### B6.21 Automatic dihedral lifting on the rational baseline

**Plain statement:** Under $Q_0$, if $B>1$ then $\mathbb Q(\sqrt{-A},\sqrt B)$ embeds in a dihedral extension of degree eight unramified outside $2AB$ and infinity.

**Proof idea:** Choose a point $x^2+Ay^2=Bz^2$ and set $\gamma=x+y\sqrt{-A}$. At split primes away from $2AB$ its two valuations have the same parity. Multiply by a rational product correcting each odd parity, including at inert primes. Adjoin the square root of the result to the biquadratic field. The nonsquare norm class $B$ makes this genuinely quadratic, and the two involutions in §4.2 have product of order four. With $B=1$ the rank-one unitriangular lift suffices. A further obstruction must prescribe more information than this ramification set or the existence of the rational point.

### B6.22 Choice of defining system and auxiliary slot

**Plain statement:** Under $Q_0$, the alternating absolute triple starting with $[-A]$ has both zero and nonzero values over $\mathbb F_2$. Even at the true index 4 the additive Rédei symbols $[-2,3,73]$ and $[-2,3,97]$ are respectively 1 and 0.

**Proof idea:** The Hilbert conditions give vanishing cup products for the adjacent characters $[-A],[B]$. Harpaz and Wittenberg give zero for some defining system of a defined higher product over a number field. Changing the first auxiliary cochain by $[-1]$ changes the triple value by a class nonzero at infinity. For the symbol examples §4.4 checks admissibility, minimal ramification and the splitting of the explicit lift, with the allowed twists giving the same signs. Neither imposing all-system vanishing nor requiring every auxiliary symbol to vanish is valid.
