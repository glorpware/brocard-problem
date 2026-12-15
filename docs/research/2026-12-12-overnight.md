# What a fourth factorial square would have to look like

**The Brocard–Ramanujan problem remains open.** The strongest improvement here for actual solutions lowers the exponent of $\log X$ when one of the two neighboring factors is square. For a solution $m=2a+1$, $n\ge4$, put $b=a+1$. Then $n!/4=ab$. For each fixed $\epsilon>0$ the number through $X$ for which either $a$ or $a+1$ is square is

$$
O_\epsilon\big((\log X)^{11/4+\epsilon}\big).
$$

For example, $7!/4=35\cdot36$ has $b=6^2$. The bound also covers a wider family, defined below. It is an independently reviewed written deduction, with no abc or zero-location hypothesis. The unrestricted estimate is still cubic in $\log X$. Neither estimate rules out one more solution.

**The most useful negative result concerns false positives.** Even imposing all congruences $v-u\equiv1$ modulo every integer up to $c\log n\log\log n$ simultaneously, for any fixed $0<c<1/(2\log 2)$, leaves $2^{\pi(n)-o(\pi(n))}$ coprime splits $uv=n!/4$ with $v>u+1$ and very small $\log(v/u)$. A local limit theorem counts them. A separate construction preserves the specified joint restrictions on $\gg(\log X)^3$ hypothetical indices through $X$. These tests cannot by themselves distinguish a gap of one from a very small relative gap.

**Best next question.** A binary matrix built from the primes of $n!$ gave a sufficient exclusion test at every $737\le n\le16384$. Two tempting ways to shorten this test failed in the second half of the sample. Section 3 describes the matrix, and section 6 states the open lemma that would settle the problem.

[Ranked survey of 17 fields](2026-12-11-field-survey.md) · [Proof and experiment guide](2026-12-12-evidence.md) · [Claim index](../../INDEX.md) · [Project summary](../../README.md)

All logarithms are natural unless a base is shown. These are project results from AI research and independent AI challenge reviews. The evidence guide distinguishes formal checks, informal proofs, computations and hypotheses. No priority or human verification is claimed.

## 1. Where the counting improvement comes from

For each solution choose either neighbor and call its squarefree part $d_n$. This is the product of the primes appearing to odd powers. For fixed $B>0$, the same exponent $11/4+\epsilon$ holds whenever

$$
\sum_{\substack{p\mid d_n\cr p>\exp(B(\log n)^{3/4})}}\frac{\log p}{p}
 \le B(\log n)^{3/8}.
$$

This permits even all primes between $n/2$ and $n$ in the label. The condition places a genuine restriction on the other prime ranges. For a square the sum is empty.

Here is the argument in four steps.

1. In a short interval starting at $N$, each solution assigns every full prime power of $N!/4$ to one neighbor. Give it that block's logarithmic weight and a sign. [Joint Padé approximation](2026-12-11-joint-signs.md) shows that the averages of products of any fixed number of distinct sign rows are small. For a pair this follows directly by factoring the difference of the two squares. For larger sets, simultaneous rational approximations to square roots provide the corresponding divisibilities.
2. On the chosen side an odd exponent forces a prime into $d_n$. Thus the hypothesis controls one direction of disagreement with the signs $-(-1)^{v_p(n!)}$. Balance recovers the other direction in aggregate. The [pair estimate](2026-12-11-sharp-gap.md) forces separation of the indices.
3. If two sums of a fixed number of the indices are nearly equal, their moving signs can reinforce each other. [Bounding how many such sums exist](2026-12-11-high-motion.md) controls every fixed even moment of the sum on the moving prime range. This is what permits sparse individual errors after removing a common exceptional set of primes.
4. Keep one orientation of the factor at 2. That single coordinate then contributes a positive square of order $k^2/\log N$ for $k$ indices. Compare it to the pair bound using the **actual factorial weights**. Replacing them by their usual approximations here can spend the entire margin. On a window of length $N/(100\log N)$ the result is $k\ll_{B,\epsilon}(\log N)^{3/4+\epsilon}$. The interval $[e^j,e^{j+1}]$ needs $O(j)$ windows. Summing $O(j^{7/4+\epsilon})$ over $j\le\log X$ gives the claimed exponent. [Proof including the qualitative endpoint](2026-12-11-diffuse-labels.md) · [C10.27, C10.34–36](../../branches/C-moving-valuation-signs.md)

For all solutions, [C10.3](2026-12-11-signed-kernel.md) gives $B(X)\le .532706(\log X)^3+O((1+\log X)^2)$. The [earlier manuscript](../../branches/C-brown-symmetric-gap-packing.md) proposed about $.532793$ in the general case and a saving of two powers of $\log\log X$ in the doubled case. Those were author-checked manuscript claims. The larger gain here is in the exponent for the restricted case.

## 2. Three approaches to a single index

### Squareclasses from a shifted root

**Target.** At a single solution, find more algebraic relations than a large family of shifted square roots can support. In fact, for any $m\ge2$ with $n!\mid m^2-1$ and $\log m\le C_0 n\log n$, set

$$
H_j=j^2+2jm+1,\qquad 2\le j\le n-1.
$$

The vector space over $\mathbf F_2$ of subsets whose product is a square has dimension

$$
O_{C_0}\negthinspace\left(\frac{\sqrt n\log n}{\log\log n}\right).
$$

Every Brown solution fits this restriction with $C_0=1/2$, since $n!+1\le n^n$ for $n\ge4$. This is unconditional and includes individual squares. Earlier [R1.35](../../branches/R-grh-shift-rank.md) was conditional on the generalized Riemann hypothesis, for nonsquares and without the height cap.

**Proof mechanism.** At $m=\epsilon=\pm1$ the probes specialize to $(j+\epsilon)^2$. On a square-product relation, comparison near this value gives a sign at every prime of $m-\epsilon$. These signs can be made characters on the *whole relation space*. A rational Padé approximation bounds their simultaneous bias. The combined weights at primes through $\log n$ constrain short relations, while the weight at two suffices for the individual square count below. A graph of odd prime exponents then provides disjoint supports for a basis, so a large dimension would give too many short relations. [R1.42–46 and proof](2026-12-11-probe-rank.md)

**What failed.** A solution need not make every probe nonsquare. At $n=4,m=5$ one has $H_2=25$. Even one forced short relation would fit the bound. There is no proof that a factorial root forces enough independent relations to contradict it. For Brown solutions the number of square probes with offsets $2\le j\le H$ is at most $\log_2\log n-\log_2(2\log2)+o(1)$ for $\log H=o(n/(\log n(\log\log n)^2))$. This constrains nearby factor-pair sums, with no known matching lower bound.

### Alternating groups, graphs and bundles

**Target.** Extend the prescribed local signs on the alternating group $A_n$ into a global object of degree $m$. In the range $1<m<\sqrt{2n!+1}$ the existence of a virtual character with the required signs on prime-power orders is equivalent to Brown. The signs encode congruences modulo the full prime parts of $|A_n|$. [Precise construction](2026-12-11-alternating-graphs.md)

**Test and failure.** At $4,5,7$, graph cycle spaces give degrees $5,11,71$ and absolute trace one everywhere off the identity. That stronger identity is impossible at larger indices. The missing implication is decisive. The arithmetic only prescribes prime-power orders. At a sufficiently large solution some mixed order $3q$ would have trace of magnitude at least $3^{n/6-o(n)}$. There is even an exact [vector bundle reformulation](2026-12-11-bundles.md) with endomorphism bundle one trivial line plus two regular bundles. There is no known argument from this bundle identity at Brown rank to the strong character identity.

**What survives.** The [energy bounds](../../branches/V-character-size.md) force the logarithm of the minimum normalized mixed trace energy to have order $\sqrt n$. The [hook tests](2026-12-11-many-hooks.md) force large positive and negative degrees for a translated trace $g\mapsto\chi(g\tau)$ on the remaining letters when the sign at an odd prime cycle $\tau$ differs from that at two and enough letters remain. This does not imply negativity of the original lift. [Induction estimates](2026-12-11-quarter.md) exclude sums of actual inductions from representations of dimension at most $(n!)^{1/4}$, for large $n$. The obstruction still allows general virtual representations. Controlling how a lift is assembled matters more than another bound on an individual trace.

### Quadratic fields and the return of a marked vector

**Target.** Recover a putative split from the field $\mathbb Q(\sqrt D)$, where $n!=Ds^2$ and $D$ is squarefree. Ordinary projective returns can lose a sign. Marking the residue of 1 retains the order of the generating totally positive unit at each odd prime. Its power of two is sufficient.

**Result.** For odd primes $p\le n$, let $(D/p)$ be the Legendre symbol, including zero, and $R_p$ the ray class number modulo $p\mathcal O$ with both real places, where $\mathcal O$ is the maximal order. Among these primes the ones maximizing

$$
v_2\big((p-1)(p-(D/p))\big)-v_2(R_p)
$$

give exactly the odd blocks of the upper neighbor at a solution. This follows from the ray exact sequence and a factorization of successive traces under squaring. [A6.80–91](2026-12-11-ray-profiles.md) · [Worked finite checks](2026-12-11-ray-computation.md)

For the generator $\eta>1$ of the totally positive units in the maximal order, write $m+\sqrt{n!}=\eta^h$. For all sufficiently large solutions, [A6.94](2026-12-11-unit-power.md) forces $h=1$ or $2$, with $h=2$ exactly for a square upper neighbor. The counting improvement in §1 therefore applies to this entire second branch. At 7, $71+\sqrt{7!}=(6+\sqrt{35})^2$.

**What failed and what remains.** The field data can be expensive to compute, and [local copies](2026-12-11-ray-controls.md) with a different outside coefficient defeat an inference based solely on internal residues. [One labeled relation among ambiguous ideals](2026-12-11-ambiguous-order.md) in a suitable order is enough to reconstruct one candidate for either case. The order needs no extra odd conductor beyond $\mathbb Z[\sqrt D]$ outside $O_\epsilon(X^{3/4+\epsilon})$ indices through $X$. This exceptional set could include every unknown solution.

## 3. A test that would suffice, and how nearly it can fail

Factor $n!=Ds^2$ as above. Pick any subset of the primes of $D$, allowing an additional choice of 2 if $D\equiv3\bmod4$, and write $d$ for its product. For every odd $p\mid D$ require the following integer to be a nonzero square modulo $p$.

$$
\begin{cases}
 d & p\nmid d,\\
 -(D/p)(d/p) & p\mid d .
 \end{cases}
$$

Inside the second line both slashes are ordinary integer division. These are linear tests on the bits, since multiplication of squareclasses adds their bits. Call the resulting space $W_1$, with zero vector $d=1$. It always has a nonzero vector.

Now call an odd prime $p\le n$ **eligible** if $p\nmid D$ and $8\mid p-(\tfrac Dp)$, using a Legendre symbol. Reject $d$ if $(\tfrac dp)=-1$ at any such prime. The remaining space $W_{f_3}$ has dimension $1-t_3+r_4(G_{f_3})$, where $f_3$ is the product of the $t_3$ eligible primes. Here $r_4$ counts cyclic factors of order at least four in the 2-primary part of the narrow group of the real quadratic order of conductor $f_3$. The [dual description](2026-12-11-mirrored.md) asks whether particular prime ideals generate an imaginary class group modulo squares. This gives access to the same test from both fields.

**Why it works.** Put $W=\prod_{p\mid D,\thinspace p>2}p^{v_p(n!)}$. If $W^4>n!$, an exponent $h$ divisible by four in §2 would force a positive integer greater than one and below $(n!)^{1/4}$ to be one modulo $W$. If $4\nmid h$ at a solution, the generator $\eta$ supplies $d=\operatorname{sf}(\operatorname{Tr}\eta+2)>1$ passing every test. Thus

$$
W^4>n!\quad\text{and}\quad W_{f_3}=\lbrace1\rbrace
 \quad\Longrightarrow\quad n!+1\text{ is not square}.
$$

[Proof and group formula](2026-12-11-redei.md) · [Lean proof of the elementary descent with a stronger size test](../../branches/B-elementary-descent.md)

**What the computation actually found.** Two procedures compared all the nonidentity vectors and their rejecting primes, using row reduction and column reduction with independently evaluated symbols. For $4\le n\le16384$ the combined test leaves 159 indices, last 736. The [stronger mass and rank test](../../branches/B-order-descent.md) keeps 51, the size of the reconstructed representative leaves $4,5,7,19$, and the necessary power of two eliminates 19. At 7 the genuine vector 14 needs the extra column at two. Omitting it would make the test unsound.

| Measurement | 737–8,192 | 8,193–16,384 |
|---|---:|---:|
| Nonidentity vectors tested | 14,810 | 16,380 |
| Smallest fraction rejecting one vector | $1/9$ at 876 | $25/81$ at 8,606 |
| Latest first rejection in the eligible list | 14th at 6,508 | 16th at 12,957 |
| Largest prime needed for a first rejection | 857 at 4,194 | 863 at 14,248 |

The second interval was a fresh test. The one-ninth margin held. **Both proposed shortcuts failed.** Stopping after fourteen tests would miss a vector at 12,957. Stopping at 857 would miss the only nonidentity vector at 14,248. This is a stress test of the method inside the previously certified range.

[Complete finite results and commands](2026-12-11-order-replay.md). A fixed finite list of primes cannot work universally. There are arbitrarily large indices at which every prime on it divides $D$. The [short-interval proof](2026-12-11-short-fibers.md) rules out even a sufficiently small constant times $\sqrt{\log n\log\log n}$ as a universal cutoff. For almost all indices the number of eligible primes is asymptotic to $(1-\log 2)\pi(n)/4$. Counting them leaves the harder question of their action on each vector.

**An unconditional size restriction.** The odd prime parts of $d$ and $\operatorname{sf}(Dd)$ for every nonidentity $d\in W_1$ must each exceed $n^{c\log\log n}$ for any fixed $c<\sqrt e/(2\log 2)$, outside $O_c(X^{1-\kappa})$ integers in $[X,2X)$ for some $\kappa>0$. The [proof](2026-12-11-dense-inert.md) first forces many inert primes by a character sum over integers with no small prime factor. A list bound makes it possible to use a factorial parity estimate simultaneously for every candidate. A [weaker pointwise bound](2026-12-11-prime-profile.md) with leading constant $1/(4\log 2)$ applies at all sufficiently large indices to the size of $\operatorname{sf}(a)$ and to $\operatorname{sf}(b)$ when $b$ is nonsquare. In particular lower squares eventually disappear. Neither result forces a rejecting prime for a large surviving vector.

There is also a result for [labels of unrestricted size](2026-12-11-rigidity.md). In most windows of length a small constant times $\log X$, compare any two surviving ramified vectors on the odd primes that remain ramified and divide none of the increments in that window. Either the positive labels $d$ agree, their signed complements $-\operatorname{sf}(Dd)$ agree, or the product of those stable primes where the assignments differ exceeds $X^{c\log\log X}$ for the same range of $c$ as in the typical size bound. The theorem quantifies the exceptional starts and the cost of repeating a label. It still permits one isolated vector.

## 4. Why balance and local congruences miss the target

Let $L=\log n$, $M=\log L$. Assign each full prime power of $n!/4$ independently to $u$ or $v$ with equal probability. Fix $0<c<1/(2\log 2)$ and $a,b_0>0$ with $a+b_0<1/4$. For **any** modulus $B$ supported on primes at most $cLM$ with $\log B\le b_0 L^2/M$, take $h=\exp(-aL^2/M)$. Then

$$
\Pr\big(v-u\equiv1\bmod B,\quad 0<\log(v/u)\le nh\big)
     =\frac{h}{\varphi(B)}\big(f(0)+o(1)\big),
$$

where $f(0)>0$ is the limiting density of $\log(v/u)/n$ at zero. Apply the formula at center and radius $h/2$, increasing $a$ slightly within its allowed range for the radius floor. This uses the [joint local law](2026-12-11-joint-local.md) and its [extension to large prime powers](2026-12-11-powerful-units.md). The proof counts products of distinct primes in short logarithmic intervals and residue classes. Integer spacing forces cancellation even at very high frequencies. At low frequencies the order of the character determines how to get cancellation.

Multiply the probability by $2^{\pi(n)}$. At most one split has $v-u=1$, so almost every one of these near misses is false. Despite the small log ratio, adjacency would require a ratio error of order $1/\sqrt{n!}$. This leaves a large gap.

A separate [construction](../../branches/C-residue-models.md) even permits arbitrary choices on primes through a small fixed power of $n$ for the least common multiple through $cLM$. For this same modulus, C10.50 extends C10.47 to retain the specified joint bounds between rows on $\gg(\log X)^3$ indices through $X$. The joint construction does not allow an arbitrary prescribed prefix. These constructions do not impose all the tests of §3. They identify a missing arithmetic condition in possible counting attacks.

**What changes if every prime power is checked?** For arbitrary pairwise coprime integer blocks greater than one with product $N$, write $N=uv$. At a block in $u$ report $v$ and at a block in $v$ report $-1/u$, in both cases modulo that entire block. Any prescribed list of answers has [at most three preimages](2026-12-11-unique-middle.md). The extreme assignments determine the middle ratios up to swapping. In the [finite search](2026-12-11-triple-search.md), none of 24,046,228 normalized middle assignments passed when the product of blocks lost between the extremes was at most 8,192. Whether three can occur at all is open. The all-one target relevant to Brocard always has an empty assignment $v=1$. The [nested-pair result](2026-12-11-full-fibers.md) permits at most one other, with $v=u+1$. Even a universal bound of two would still allow this pair.

## 5. An unexpected result about digits

An attempt to imitate polynomial differentiation asks how cheaply one can move primes as integer polynomials in $t$, preserving the gap between the products through degree $k$ for fixed $k\ge2$. When only 2 and 3 move, on the same side, there is a small motion if $v_2(n!/4)=2v_3(n!/4)$. Replace them by

$$
2(1+t+\cdots+t^k),\qquad 3(1-t)^2.
$$

The products themselves stay fixed through degree $k$. For large $n$, if motion must begin by degree $k/2$, the minimum coefficient bound is exactly six in this case and at least a constant times $n/\log n$ otherwise. [Proof and the control at 20](2026-12-11-cheap-jets.md)

The valuation condition is $s_3(n)-s_2(n)=2$, where $s_b$ is digit sum in base $b$. We obtain the following [exact growth exponent](2026-12-11-sliced-digits.md) for **every** integer shift $h=o(\log X)$.

$$
\operatorname{card}\lbrace X\le n<2X:s_3(n)-s_2(n)=h\rbrace=X^{\sigma+o(1)},\qquad
 \sigma=\min_t\big[\log_2(1+e^t)+\log_3(1+e^{-t}+e^{-2t})-1\big].
$$

Two rational calculations put $\sigma$ strictly between $0.981512763473977611$ and $0.981512763473977612$. The proof weights binary and ternary strings to make collisions typical, estimates projections of the resulting measures, then uses [explicit binary carries](2026-12-11-exact-carries.md) to hit the exact shift. The weight change alone only gives a window of shifts. This result is about general integers. It gives no reason for the corresponding splits to be adjacent.

## 6. Next session, in priority order

1. **Try to break the class-group criterion first.** Test the following lemma, still open. **For every $n\ge737$, one has $W^4>n!$ and each $d>1$ in $W_1$ is a nonsquare at some eligible prime.** Together with [the Lean classification P4](../../branches/P-problem.md) through 736 this would prove the conjecture. The size inequality holds eventually by A7.9. Its effective onset and any exceptions need explicit treatment. Test the next disjoint range, $16385\le n\le32768$, storing each first rejecting prime and every surviving nonidentity vector. Compare all vectors and failure lists by two methods. Stress-test the stronger prediction of at least one ninth of eligible primes rejecting each vector, especially when $W_1$ has unusually large dimension. An exception to the stronger prediction alone leaves the proposed lemma intact.
2. **If a vector passes, recover more than the signs.** Use the [second conic test](2026-12-11-conic-tower.md) and the [representative bound](2026-12-11-mass-ladder.md) before pursuing it. Aim for a proof that a surviving generator must either violate the size bound or give a short squareclass relation among the shifted probes of §2. Neither implication is known. The appeal of this route is that it links data from the same index, with no density assumption.
3. **Attack the remaining count exponent.** Derive a sub-square-root logarithmic weight bound as in §1 for one neighbor of every solution, or find a new obstruction to labels with large weights on both sides. A proof that merely constrains the number of such labels must explain why a single isolated solution is impossible. The false assignments of §4 are a test for any proposed replacement.

The main research priority is a theorem for a specified factorial. Strong evidence about a typical index remains useful for finding the right theorem, but the exceptional cases decide the problem.
