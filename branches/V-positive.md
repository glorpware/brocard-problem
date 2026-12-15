# V5 · Bundles, honest characters and fixed graphs

**Precise link.** For $n\ge4$, write $G=A_n$ for the alternating group. A Brown root $m>0$ supplies the signs of [V5.2](V-alternating-characters.md) on the nonidentity elements of prime power order. A *lift* is a complex virtual character of that degree with those signs. An *honest* lift has nonnegative multiplicities. Existence of an honest lift at every Brown root is open. The three known roots have one by [V5.1](V-alternating-characters.md).

## Bundles

[Obstruction groups, finite multiplicities and the control at twelve letters](../docs/research/2026-12-11-bundles.md).

### V5.21 Realizing local representations without stabilization

**Plain statement:** Suppose complex representations of a finite group’s prime power subgroups have the same dimension and agree under restriction and conjugation. If every irreducible of every Sylow $p$-subgroup of order $p^e$ occurs there at least $\lceil e/2\rceil$ times, the family determines a unique isomorphism class of vector bundles of that dimension over the group’s classifying space, with the given restrictions.

**Proof idea:** Every smaller subgroup inherits the multiplicity bound. Jackowski, McClure and Oliver bound the degrees where obstructions to existence or uniqueness could occur. In those degrees, adding any representation already induces isomorphisms on the relevant homotopy groups, by the sphere fibers in the inclusions of unitary groups. Thus the vanishing for the stable functor in Jackowski and Oliver applies at the original dimension. Their comparison theorem combines the completed maps at the different primes.

### V5.22 An exact bundle equation at Brown rank

**Plain statement:** A positive Brown root exists precisely when a finite-rank complex vector bundle $E$ on $BA_n$ has endomorphism bundle isomorphic as a vector bundle to one trivial line plus two copies of the regular bundle. One can choose $E$ self-dual with the prescribed local characters, and for $n\ge5$ the solution is unique up to isomorphism.

**Proof idea:** The local characters are a signed trivial character plus enough regular copies to reach the given rank. Factorial growth gives V5.21 for $n\ge20$, and the known small cases meet its bounds directly. Apply uniqueness to duals and again to the endomorphism equation after checking it on each Sylow subgroup. Any other solution differs locally by a linear character by orthogonality. Transfer extends these characters to $A_n$, which has no nontrivial ones for $n\ge5$. Conversely, take ranks.

### V5.23 Bundle equality loses mixed traces

**Plain statement:** At $n=12$ there are arbitrarily large ranks $m$ with an honest representation giving the bundle equation of V5.22 with $t=(m^2-1)/|A_{12}|$ regular copies. No virtual character of that degree has absolute trace one everywhere off the identity.

**Proof idea:** Prescribe a minus at three and plus elsewhere, and add enough regular copies to an integral lift for positivity and V5.21. The bundles then agree by their local restrictions. On an abelian subgroup of order twelve, subtract regular copies to reach degree five. The required squared norm would be three, too small for integer multiplicities summing to five. This example changes $t$ and gives no Brown index.

## The cost of positivity

[General induction bound](../docs/research/2026-12-11-induced.md) and [stronger argument at Brown degree](../docs/research/2026-12-11-quarter.md). Induction here amounts to placing a representation on each coset of a subgroup and letting the group permute these spaces by its action.

### V5.24 A sharp range for monomial positivity

**Plain statement:** Put $a=(|G|/d)^{1/n}$. For sufficiently large $n$, if $a\ge C n^{1/3}$ and a degree $d$ representation is a sum of inductions from dimensions $k$ with $1+\log k\le c\min(a,a^3/n)$, its trace on two disjoint three-cycles is at least $c'd(a/n)^6$ for absolute positive constants. For representations permuting lines the factorial exponent $2/3$ in the degree range is sharp.

**Proof idea:** Count double three-cycles in each inducing subgroup. Separate those whose two individual cycles belong to it. Large alternating blocks force positive traces by the orbit sizes of weights on many disjoint triples. A small-support bound of Kempe, Pyber and Shalev controls the possible exceptions. Cosets of an alternating group acting diagonally on three blocks give trace zero at degree $(n!)^{2/3}\exp(O(n))$.

### V5.25 Excluding inductions from dimensions through the fourth root

**Plain statement:** For sufficiently large $n$, any actual sum of inductions of degree $0<d\le2\sqrt{n!}$ from representations of dimension at most $(n!)^{1/4}$ has trace at least $cd/n^3$ on two disjoint three-cycles. This excludes every such lift at Brown degree even after subtracting an arbitrary actual character of degree $o(m/n^3)$.

**Proof idea:** A large subgroup with few letters supporting single three-cycles must nearly preserve a partition into pairs. Many double three-cycles then act with positive normalized trace. In the other case square the sum of single three-cycles on the alternating blocks. Control intersecting triples by moments of Young diagrams and bound each inducing degree below by a hook product estimate. If the trace is too small, large blocks contain more than half the letters and force an inducing dimension greater than the allowed one. The argument permits induction from different subgroups in different summands.

[First two moments](../docs/research/2026-12-11-moments.md) and [uniform bounds for longer cycles](../docs/research/2026-12-11-profile.md). Sample the irreducibles of an actual representation with probability proportional to dimension times multiplicity. On inducing to $S_n$ these are indexed by Young diagrams. A cell's content is column minus row and its hook length counts itself and the cells directly below or to its right.

### V5.26 A split between large and small constituents

**Plain statement:** At degree $m\asymp\sqrt{n!}$ in an honest lift, all but $O(n^{-1/2})$ of the dimension belongs to irreducibles of dimension at least $\sqrt{n!}\exp(-(1+\log(3/2))n/2-O(n^{3/4}))$. For the largest power $q$ of three with $q\le n-2$, some irreducible has dimension at most $3^n\sqrt{(n-q)!}$.

**Proof idea:** Square the class sums of transpositions and three-cycles after induction. The products have controlled traces, yielding simultaneous second-moment estimates for the first two content averages. Apply the arithmetic-geometric mean inequality to the squared hook lengths. A single $q$-cycle needs a diagram with a long first hook, which forces the opposite size bound by removing its row and column.

### V5.27 Prime power moments and an exponential tail

**Plain statement:** For any actual representation of $G$ of degree at least $\sqrt{n!}/2$ with absolute prime power traces at most one off the identity, the first row and column after induction exceed $t\sqrt n$ in maximum with probability at most $Cn e^{-ct}$. The even moments of content divided by $\sqrt n$, averaged over cells, converge through orders $2,4,6,8,10$ to $1/2,2/3,5/4,14/5,7$ in every fixed finite positive integer mean.

**Proof idea:** Extract a single cycle from the coefficient formula for irreducible characters. For growing cycle lengths the resulting polynomial bounds high moments of the lengths of strings of cells, giving the tail estimate. For fixed lengths bound all mixed class sums by decomposing products according to common supports. Squaring a prime power cycle sum now makes its normalized scalar small in mean square. Insert these restrictions into the content polynomial and solve the first equations.

### V5.28 Most dimension and the long-cycle trace

**Plain statement:** In V5.27 all but $o(1)$ of the dimension belongs to constituents of dimension at least $\sqrt{n!}\exp(-0.36n)$. With the prescribed signs, those contributing at the $q$-cycle of V5.26 are necessary yet occupy in total at most an $\exp(-c\sqrt n)$ fraction of the dimension.

**Proof idea:** Express the first five even hook moments by the content moments. Majorize the logarithm on the squared hook lengths and insert the limiting moments in the dimension formula. Restrict back to $A_n$, losing at most a factor two in each degree. For the long cycle combine the necessary first hook from V5.26 with the tail estimate. Small total weight is consistent with a nonzero trace.

## The centralizer of one cycle

[Ten-letter test, integral and graph consequences](../docs/research/2026-12-11-defect.md). Take an odd prime $q$, a $q$-cycle $\tau$ and a virtual character $\chi$ with one sign at all nonidentity elements of 2-power order and the opposite sign on nonidentity powers of $\tau$. The group $H=(S_L)^r$ acts on disjoint blocks away from the cycle, correcting parity on two spare letters, so $rL+q+2\le n$.

### V5.29 Large opposite contributions on commuting permutations

**Plain statement:** For $10\mid L$ the function $h(g)=\chi(g\tau)$ on $H$ is a virtual character. Its positive and negative degrees separately are at least $D-1$, where $D=\exp(r(\kappa L-C\log(L+1)))$ and $\kappa=-(2/5)\log(2/5)-(3/5)\log(3/5)$.

**Proof idea:** The nontrivial eigenspaces of the cycle have equal characters under $H$. This gives integrality and a congruence with the restriction of $\chi$ modulo $q$. A signed sum on seven types on ten letters annihilates all diagrams with a row or column longer than six. Multiply the tests and use the degree formula to force a large contributor to the sum modulo $q$. Since the two degrees differ by just one, both must be large.

### V5.30 Optimal lattice defects and fixed subgraphs

**Plain statement:** For an honest character as in V5.29 with $q>L$, each of the two cyclic Tate cohomology dimensions of any invariant lattice over the integers localized at $q$ is at least the corresponding positive or negative degree, with simultaneous equality achievable on the restricted product group. For a connected graph realizing the character on its cycle space, the fixed graph has at least $D-1$ components and $D-2$ independent cycles, even without $q>L$.

**Proof idea:** The two quotients measure failure of the norm and difference maps for $\tau$ to have their largest possible images. Integral central idempotents separate the $H$-types, and an index calculation computes the difference of the two dimensions in each. Trivial, regular and augmentation lattices achieve both bounds. On graphs, the signed test only uses orders coprime to $q$. The Euler characteristic of fixed vertices and edges therefore gives the same test for the fixed graph.

### V5.31 Many primes with exponentially large defects

**Plain statement:** At every sufficiently large Brown index, for at least a constant times $\sqrt n/(\log n)^2$ odd primes $n^{1/3}\le q\le n/\log n$, the degrees of V5.29 and the dimensions or graph counts in V5.30 when applicable are at least $\exp((\kappa-o(1))n)$.

**Proof idea:** Use the primes with sign opposite two in the proof of V5.17. Discarding primes below $n^{1/3}$ has negligible cost. Choose $L$ a multiple of ten near $n^{1/4}$ and maximize $r$. This uses all but $o(n)$ letters while keeping $q>L$. The result leaves room below Brown degree.

[Twenty-four-letter refinement and a construction at the opposite end](../docs/research/2026-12-11-centralizer-improvement.md). A binomial moment for a list of requested cycle counts is the signed count of ways to select that many cycles of each length. Its weighted degree counts the letters selected.

### V5.32 A signed test on twenty-four letters

**Plain statement:** The 43 weighted cycle types on 24 letters are even, use only powers of two as cycle lengths and have total identity coefficient one. Every binomial moment of weighted degree below ten vanishes, and the moment counting pairs of a two-cycle and an eight-cycle is 65536.

**Proof idea:** List the counts of cycles of length two, four, eight and sixteen. The unused letters are fixed. Check the parity and the identity contribution, then enumerate the possible choices of cycles with total length below ten. The Lean kernel uses falling factorials for the binomial coefficients. Selecting one cycle each of lengths two and eight checks the first excluded degree.

**Lean:** `Brocard.Alternating.cycle_test_certificate`.

### V5.33 A stronger lower bound on both degrees

**Plain statement:** For $24\mid L$ the conclusions of V5.29–31 hold with $\kappa$ replaced by $-(5/12)\log(5/12)-(7/12)\log(7/12)$.

**Proof idea:** Use the test in V5.32 in place of the ten-letter table. Expanding the power sums in one variable bounds its degree by fourteen on each block of 24. The contributing diagrams now have both first row and first column at most $7L/12$. The same dimension estimate stops after $5L/12$ letters have been removed. The coefficient at the identity remains one for every odd modulus.

### V5.34 A ceiling under two sign conditions

**Plain statement:** With just the signs at two and on the powers of $\tau$ as in V5.29, $q>L$ and degree unrestricted, an honest character can have sum of positive and negative degrees of $h$ at most $1+2(q-1)2^{n-q}$. Thus no uniform exponential lower rate above $\log 2$ is possible for these degrees or the restricted lattice minima when $q=o(n)$ and $rL\sim n$.

**Proof idea:** Use the sum of exterior powers of the standard permutation complement. Its trace vanishes whenever an even cycle occurs. An induced alternating sum of exterior powers counts $q$ times the number of $q$-cycles and adjusts the other sign. Add regular copies to achieve positivity without changing the translated character. This construction prescribes neither Brown degree nor a graph.


## Recovering the binary rate

[Power-sum construction](../docs/research/2026-12-11-hook-test.md) and [the family of hook constraints](../docs/research/2026-12-11-many-hooks.md). Retain the setup of V5.29. The dyadic power sums $p_j$ have weight $j=1,2,4,8,\ldots$. A monomial of weight $L$ describes a permutation on $L$ letters with one cycle of size $j$ per factor $p_j$. Write $p_1=x+y+Z_1$ and $p_j=x^j-y^j+Z_j$ for $j>1$ on a row and a column. For two rows or two columns replace the difference by $\pm(x^j+y^j)$. The order of a term in the remaining variables $Z_j$ means its weighted degree there.

### V5.46 Interpolation near two rows, two columns and a hook

**Plain statement:** For every sufficiently large $L$ there is a homogeneous signed test of weight $L$ on even permutations with dyadic cycle lengths, identity coefficient one, total coefficient zero and denominators powers of two. It has the three bounds of §1 of the construction with the arbitrary-length parameters of §8, including $Z$-order at least $M\ge L/64$ for two rows or two columns and both mixed exponents at most $L-N+3e$ at $Z$-order $e<M$, where $N=L/2-O(\log L)$.

**Proof idea:** Normalize the power sums by $p_1$ and put $z=p_2/p_1^2$. Products of three explicit polynomial families fill consecutive degrees of the restriction to one row and one column, preserving the other order bounds. Start with $(1-z^2)^N$ there. Introduce coordinates vanishing on this restriction, with invertible triangular leading terms. Correct the coefficients successively in these coordinates by interpolation at the two endpoints. The required leading coefficients are units over the integers with two inverted, so averaging over the two signs finishes the test.

### V5.47 Character degrees at the binary exponential rate

**Plain statement:** For the test of V5.46 every contributing irreducible of $S_L$ has degree at least $2^L/(L+1)^C$ for some absolute $C$.

**Proof idea:** In the character determinant remove a longest row, then a longest row or column of what remains. Twist the remaining variables by the sign if the second removal is a column. The extra elementary or complete symmetric polynomial from the first determinant cannot increase the remaining weight in the original test. If the residual size $c$ is below $M$, the first length is at most $L-N+3c$. Otherwise the first length and the sum of the first two are capped. The factorial formula and the entropy of the normalized lengths give $\log 2$ as the lower exponential rate in both cases.

### V5.48 Matching the exponential ceiling

**Plain statement:** In V5.29–31 use arbitrary sufficiently large $L$ and $D=(2^L/(L+1)^C)^r$. This gives $\exp((\log 2-o(1))n)$ as the simultaneous lower bound at the primes of V5.31, including both lattice dimensions and both graph counts under the respective hypotheses.

**Proof idea:** Clear the denominators of the test with a power of two and take products over the $r$ blocks. For every odd $q$ its value on the translated character is nonzero modulo $q$, so V5.47 supplies the degree bound on every block. The lattice argument still uses $q>L$, which the block choice of V5.31 ensures. V5.34 matches this rate for the signed degrees and restricted lattice minima under the two trace conditions if the ambient degree is unrestricted. It supplies no graph or representation of the required Brown degree.

### V5.49 A family of tests isolates central hooks

**Plain statement:** For sufficiently large odd $L=2d+1$ one may take $N=d-r$ for every $r_0\le r\le\lfloor\sqrt L\rfloor$ with $r_0=O(\log L)$ as in the hook family proof. Each contributing non-hook has degree $\gg \sqrt L\thinspace2^L$, and the tested traces on the hooks $(L-j,1^j)$ have generating polynomial $4^{d-r}t^{d-r}(1+t)^{2r}$ in the index $j$.

**Proof idea:** Decreasing $N$ leaves the corrections in V5.46 strong enough. For residual size at least $\sqrt L$ there is enough entropy gain to absorb the polynomial factors of the dimension estimate. For smaller positive residual size, retain the two exact row-removal products and bound their losses separately. The resulting binomial coefficient for choosing the residual cells pays at least a factor of order $L$. Expand the determinant for a hook down to its exterior character and substitute the hook restriction of the test.

### V5.50 Both degrees without the polynomial loss

**Plain statement:** For one odd block of size $L$ as in V5.49, let $\alpha$ be the sign at two, $\beta=-\alpha$ that at $\tau$, and $u=(\beta-\alpha)2^{1-L}\bmod q$. Each signed degree is $\gg 2^L\min(|4u| _ q,\sqrt L/\log L)$ where $|x| _ q$ is the least absolute residue. Taking the largest allowed odd block gives $\gg2^{n-q}$ for both degrees and both fixed graph counts when $n-q$ is sufficiently large, and for the Tate dimensions if $q>L$.

**Proof idea:** A contributing non-hook with multiplicity nonzero modulo $q$ already suffices. Otherwise V5.49 forces all the binomial averages of the central hook multiplicities to equal $u$ modulo $q$. Symmetry gives a finite difference equation of order $O(\log L)$ after removing an alternating sign. For small $q$ a suitable power of $q$ gives a two-term relation with nonzero constant. For large $q$ a polynomial root bound or the adjacent-pair relation forces a large sum of least absolute residues. Multiply by the central hook degrees and use the fixed difference between positive and negative degrees.
