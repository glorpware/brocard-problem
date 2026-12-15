# Partial Pell certificates for factorial indices

For every sufficiently large $n$ for which $n!+1$ is nonsquare, some whole prime-power blocks of $N=n!/4$ already force a factor too large for $a(a+1)=N$. Their product $T$ satisfies $\sqrt N<T\le 2^{2n}\sqrt N=N^{1/2+o(1)}$. One can exhibit an infinite family without testing the factorial successor. The units have short power-product certificates. A polynomial bound in $\log(n!)$ for the expanded integer coordinates remains open.

Write $F=n!=DY^2$ with $D$ squarefree and $n\ge4$. A prime between $n/2$ and $n$, including the upper endpoint, occurs once, so $D>1$. For $p\mid N$ write $b_p=p^{v_p(N)}$, the entire power of $p$ in $N$. For a nonempty set $S$ of these primes use the integer Pell order with radicand

$$
d_S=Dc_S^2,\qquad
 c_S=2^{[2\in S]}\negthinspace\negthinspace\negthinspace\prod_{\substack{p\in S,\ p\text{ odd}\cr p\nmid D}}p.
$$

Here $c_S\mid Y$. Read the sign of a first coordinate $x$ modulo 4 at 2 and modulo $p$ at odd $p$. A square would give a unit $2a+1+(Y/c_S)\sqrt{d_S}$. A plus sign puts the whole block in $a$, a minus in $a+1$. For **any** positive norm-one unit with at least one minus sign, R4.10 gives just two possibilities for a solution on $S$. Its signs are all plus or match the witness. If $U,V$ are the products of the plus and minus blocks, respectively, the assignment requires $U(U+1)\le N$ and $V(V-1)\le N$. [Two-residue theorem and capacity inequalities, R4.10–R4.11](R-pell-block-signs.md#r410-a-single-unit-determines-the-two-possible-residues)

### R4.14 The fundamental unit supplies a minus sign

**Plain statement:** For a positive nonsquare radicand $4h$ with $4\nmid h$, the fundamental scalar differs from one modulo four or equals minus one modulo some odd prime dividing $h$. This applies to $d_P$ for the full set $P$ of primes dividing $N$, since $v_2(d_P)$ is 2 or 3 and every odd prime of $d_P$ belongs to $P$.

**Proof idea:** Let $x+z\sqrt{4h}$ be the least positive norm-one unit greater than one and suppose all signs are plus. The consecutive integers $A=(x-1)/2$ and $B=(x+1)/2$ have product $hz^2$. The signs make $B$ odd and coprime to $h$, so $h\mid A$. Now $(A/h)B=z^2$ is a product of coprime integers, hence $A/h=w^2$ and $B=t^2$. Since $t$ is odd, $hw^2=t^2-1$ is divisible by four, forcing $w=2s$. This gives $t^2-4hs^2=1$ with $1<t<x$, contradicting minimality. The bound on the power of 2 in the radicand matters. At $d=32$, the generator $17+3\sqrt{32}$ has its only sign plus.

**Lean:** `Brocard.PellBlockSigns.fundamental_detected`. [Proof source](../lean/Brocard/Models/PellBlockDescent.lean)

### R4.15 A failed assignment has a partial certificate

**Plain statement:** Fix $1/2<\theta<1$. At every sufficiently large nonsolution, a set $S$ with tested product $T=\prod_{p\in S} b_p\le N^\theta$ has an auxiliary unit that defeats both assignments. For $\theta=3/4$, $n\ge2^{19}$ suffices.

**Proof idea:** Take the fundamental unit of the full order $d_P$. Its nonidentity assignment has $UV=N$, so the two capacity inequalities would force $U+1\le V\le U+1$, giving a solution. At a nonsolution any block product $C\mid N$ with $C>\sqrt N$ exceeds capacity on either side. Indeed $C>N/C$, and $C-1=N/C$ would itself give neighbors. On the failing side, multiply blocks until their product first exceeds $\sqrt N$, so $C\le B_n\sqrt N$ with $B_n=\max b_p$. On the minus side these primes suffice. On the plus side retain one additional minus prime from R4.14 so both assignments put $C$ in the lower factor. The selected order contains the full order because $c_S\mid c_P$, and the retained minus sign makes its projection informative.

Thus $T\le B_n^2\sqrt N$. Legendre's bound $v_p(n!)\le n/(p-1)$ and $p\le2^{p-1}$ give $B_n\le2^n$. Since $N\ge(n/2)^{n/2}/4$, this proves the exponent bound. For the stated cutoff, $\log_2 N\ge9n-2\ge8n$, giving $2^{2n}\sqrt N\le N^{3/4}$. The lower threshold is sharp in its exponent. At every factorial index $n\ge4$, $T\mid N$ and $N$ is nonsquare, so the all-plus pattern fails exactly when $T>N/T$, or $T>\sqrt N$. At a solution a product above $\sqrt N$ can still fit the upper side. For instance, $36$ fits at $n=7$ because $N/36=35$.

The full order proves existence. For discovery, enumerate proper subsets with $T^4\le N^3$ and compute the fundamental unit of each selected order by continued fractions. Any positive witness there is a power of its generator. A nonidentity residue makes that exponent odd, so the generator has the same signs. Test the two assignments using only these primes. Computing $D$ still uses the factorial factorization. The search uses neither a square test on $F+1$ nor signs at omitted primes to verify an individual certificate. Once both assignments fail, $c_Sz\ne Y$ follows from the norm equation. If the coefficient must be kept away from $Y$ before checking any signs, take the odd power $j=2\thinspace\mathrm{bitlength}(F)+1$. Its second coordinate is at least $2^{j-1}>F$, since multiplication by the original positive unit at least doubles that coordinate. All its signs are preserved.

### R4.16 Selecting a member of an infinite family

**Plain statement:** Put $q=4^k$. For every $k\ge2$ the common Pell generator selects one of $q-1,q$ with an assigned side at least $q^{1/4}\sqrt N$. For $k\ge10$ the selected index therefore has a certificate with $T\le N^{3/4}$.

**Proof idea:** The factorials differ by the square $q$, so they share $D$, their prime support, and the full order $d_P$. At $q-1$ let $E$ be the product on the same side as the block at 2 and $O$ the product on the opposite side. At $q$ the products are $qE,O$, with the same signs. Choose $q-1$ if $O\ge2^k E$, and $q$ otherwise. In the first case $O/\sqrt{EO}\ge q^{1/4}$, and in the second $qE/\sqrt{qEO}>q^{1/4}$. This factor is at least two, so even the upper-factor inequality fails, and R4.15 selects the blocks. Distinct $k$ give disjoint pairs.

The earlier H4.3 already proves that at least one of $r^2-1,r^2$ is a nonsolution for every $r\ge2$. R4.15 therefore gives a partial certificate in every sufficiently large such pair. The formula above chooses a particular member from the shared unit and gives its excess factor. A search over partial orders of both indices can return either certified member. [H4.3 in Lean](../lean/Brocard/Variants/AdjacentIndices.lean)

There is also a family whose indices can be written down before computing any unit. Take $n=p-2\ge2^{19}$ for primes $p\equiv3,5\pmod8$. Wilson's theorem gives $(p-2)!\equiv1\bmod p$, and 2 is a quadratic nonresidue. Such primes are infinite. Given a finite list, choose a positive integer $b\equiv3\bmod8$ congruent to 1 modulo every listed prime. The Jacobi symbol $(2/b)=-1$ forces an unlisted prime factor with symbol $-1$. Here Wilson's obstruction supplies the prior guarantee of a nonsolution. The unit and the partial certificate can still be found and checked by the search in R4.15. [Wilson reduction B3](B-modular.md#b3-wilson-reduction-at-a-prime-above-the-index) · [Supplementary law for 2, DLMF §27.9](https://dlmf.nist.gov/27.9)

### R4.17 A short encoding and the remaining coordinate bound

**Plain statement:** Every certifying set above admits a unit given by a power product of length $O((\log F)^2)$ that can be verified in time polynomial in $\log F$. The least possible maximum bit length of the two integer coordinates for a given certifying set is comparable to $1+\log\epsilon_S$, where $\epsilon_S$ is its positive generator.

**Proof idea:** Lenstra's §6 theorem (a) gives the generator as a product of integer powers of elements $a_i+b_i\sqrt{d_S}$, of encoded length $O((\log d_S)^2)$. Since $c_S\mid Y$, $d_S\le F$. The algorithms in §5 check integrality, positivity, norm and residues from this encoding, including when exponents are negative. These checks and the ordinary integer block inequalities suffice to verify a certificate without checking minimality. One can compute a generator representation by §6, or find some short certifying representation by enumeration in increasing encoded length. The time to find one can exceed the time to verify it. [H. W. Lenstra Jr., “Solving the Pell equation,” *Algorithmic Number Theory*, MSRI Publications 44 (2008), §§4–6](https://doi.org/10.1017/9781139049801.002) · [Theorem and verification algorithms](https://library.slmath.org/books/Book44/files/01lenstra.pdf#page=11)

For integer coordinates $x,z>0$ the generator satisfies $\epsilon_S/2<x\le\epsilon_S$ and $z\le x$. Every other positive unit is a power, and whenever a witness certifies, the generator certifies. More concretely, write $\eta^j=x_j+y_j\sqrt D$ in the base integer order, with $\eta$ its positive generator. Then $\log\epsilon_S=h_S\log\eta$, where $h_S$ is the first positive $j$ with $c_S\mid y_j$. Indeed this is exactly membership in the selected order. A bound on the written-out coordinates needs control of both the base regulator and this first-return exponent. The general upper bound $\log\epsilon_S<\sqrt{d_S}\thinspace(\log(4d_S)+2)$ leaves that question open for these factorial radicands. [Lenstra, §4](https://library.slmath.org/books/Book44/files/01lenstra.pdf#page=7)

There is an unconditional upper bound for the expanded coordinates. Put $P_n=\prod_{p\le n}p$. Prime by prime, $d_S\le 2P_n^2$. The primes in $(2^{i-1},2^i]$ divide $\binom{2^i}{2^{i-1}}\le2^{2^i}$, hence $\log P_n=O(n)$ by summing to the next power of two. Lenstra's regulator bound then gives $\exp(O(n))$ bits for the generator, or $\exp(O(L/\log L))$ with $L=\log F$. This leaves a gap to the requested $L^{O(1)}$.

### R4.18 Exact checks at small indices

For $4\le n\le18$, test all nonempty proper subsets with $T^4\le N^3$, using the generator of each selected order with no coordinate cutoff. The numbers of certifying subsets in increasing index order are

$$
0,\ 0,\ 0,\ 0,\ 2,\ 3,\ 2,\ 0,\ 0,\ 0,\ 3,\ 0,\ 4,\ 19,\ 4.
$$

One implementation gets the blocks by Legendre's formula and the generators by continued fractions in the selected orders. The other factors $N$ by division, finds the least scalar in the base order by direct search, and takes its first power in each selected order. It recovers the upper product by a gcd and compares the two products against exact integer factor bounds. The two programs agree on the sets and on every recorded coordinate and product. [Reproduction script](../scripts/arithmetic/pell_partial_families.py)

For the first pair, $D=1430$ and $c_P=42$. The common full-order assignment at 15 has $E=448{,}448{,}000$, $O=729$, so the selector gives 16. In the smaller order for $S=\lbrace2,7,13\rbrace$, $c_S=14$ and

$$
9{,}433{,}916{,}756{,}991+17{,}819{,}519{,}344\sqrt{280{,}280}
  =(13{,}311+352\sqrt{1430})^3 .
$$

Its scalar is $-1$ at all three tested moduli $4,7,13$. In each of the two assignments all three blocks share a side, giving $T=2^{13}7^2\cdot13=5{,}218{,}304$ on one side. Even $T(T-1)>16!/4=5{,}230{,}697{,}472{,}000$, and $T^4\le(16!/4)^3$. At 15 no subset meets both the mass and capacity requirements. Here the base unit first enters the smaller order at exponent 3 and the full order at exponent 6. The latter is the square of the exhibited unit and has all-plus signs on these three primes. This certificate comes directly from the smaller order.

**Open question.** Can one find an explicit infinite subfamily and certifying subsets for which $h_S\log\eta\le(\log F)^C$ for some fixed $C$? This would supply the requested bound for the actual integers $x,z$.

**Evidence.** A fresh AI referee checked the descent, the change of order, the two family quantifiers and the encoding distinction. R4.14 has a Lean proof. R4.15–R4.17 have written proofs, and R4.18 has two exact implementations. The deductions are unconditional. [Project AI disclosure](../README.md#ai-disclosure)
