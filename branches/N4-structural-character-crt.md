# N4 final continuation — structural character bounds and two-way CRT

The earlier [hierarchical lifting](N4-character-lifting.md) reduced the
assignment space through successive binary systems. This final continuation
develops two structural constraints on the first matrix, then removes the
residual free-block subset search by a two-way Chinese remainder
reconstruction. All results below are unconditional (ordinary abc is not
used). N4.38's elementary CRT lemma passed an independent AI hostile review
on 2026-12-10; N4.36, N4.37 and N4.39 still await that review. The review
does not certify their analytic inputs or N4.25's full character construction.
N4.40 is reproducible finite evidence. Lean checks the small-side inequality in N4.41.

## N4.36 Reciprocity rank and self-orthogonal kernel projection

As before, let $H=n!/4$, $n\ge4$, $e=v_2(H)$, $a_p=v_p(H)$, and
$B_p=p^{a_p}$ for $p\le n$. A Brown pair has $H=DE$, $D$ odd,
$E$ even, $\gcd(D,E)=1$, and $D-E=s$ with $s\in\lbrace1,-1\rbrace$.
Use the N4.25 first-level signed Legendre equations and optionally the
necessary mod-4/mod-8 equations, as in N4.31.

Put $O=\lbrace p\le n:p\text{ odd},\ a_p\text{ odd}\rbrace$, $o=|O|$,
$R=\lbrace p\in O:p\equiv3\bmod4\rbrace$, $r=|R|$. Let $M$ be the square
matrix of rows and columns indexed by $O$ in the first-level system,
before the projected even-exponent rows and dyadic rows are added.
The diagonal is the one from N4.25 and its precise value is irrelevant
to the following identity. If $i\ne j$ in $O$, then $M_{ij}$ is 1
when $(p_j/p_i)=-1$ and 0 otherwise. Let $c_i$ indicate membership
in $R$. Quadratic reciprocity gives

$$
M+M^{\mathsf T}=cc^{\mathsf T}+\operatorname{diag}(c)
 \qquad\text{over }\mathbb F_2.
$$

Indeed, the off-diagonal entries sum to $c_i c_j$, and the diagonal
vanishes. The only potentially nonzero submatrix of the right-hand
side is $I_r+J_r$, with $J_r$ all ones. Its kernel consists of
vectors $w$ with $w=(\sum_i w_i)\mathbf1$. It is zero-dimensional
for even $r$ (including the empty matrix) and one-dimensional for
odd $r$. Thus

$$
\operatorname{rank}(M+M^{\mathsf T})=2\lfloor r/2\rfloor,
 \qquad \operatorname{rank}M\ge\lfloor r/2\rfloor.
 \tag{1}
$$

The projected matrix of N4.25 contains all the rows of $M$, and
adding dyadic rows only increases rank. Consequently either version
of the projected nullity satisfies

$$
q\le o-\lfloor r/2\rfloor.
$$

If $e\ge2$ and the actual mod-4 sign equation is imposed, the
projection of the homogeneous kernel onto the coordinates $R$ is
self-orthogonal for the ordinary binary dot product. For kernel
vectors $x,y$, $Mx=My=0$ implies
$x^{\mathsf T}(M+M^{\mathsf T})y=0$. The homogeneous dyadic sign
equation gives $c^{\mathsf T}x=c^{\mathsf T}y=0$. Substitution in the
identity above shows $\sum_{i\in R}x_i y_i=0$. The image subspace
$W$ therefore lies in $W^\perp$ in the nondegenerate dot product
on $\mathbb F_2^r$ and has dimension at most $\lfloor r/2\rfloor$.
The same restriction applies to differences of two feasible projected
cores for the same sign. It need not hold for cores themselves in
an inhomogeneous sign system.

For fixed positive integer $k$ the primes in $(n/(k+1),n/k]$
eventually have factorial valuation $k$. The PNT in the fixed reduced
classes modulo four gives asymptotic proportions $1/[k(k+1)]$
for the full band and half that for its class 3. For fixed $K$
the remaining prime count is bounded by $\pi(n/(K+1))$.
Let $n\to\infty$ first and then $K\to\infty$. Since
$\sum_{k\text{ odd}}1/[k(k+1)]=\log2$, this gives

$$
o=(\log2+o(1))\pi(n),\quad
 r=(\tfrac12\log2+o(1))\pi(n),\quad
 q\le(\tfrac34\log2+o(1))\pi(n).
 \tag{2}
$$

This is a deterministic linear rank bound, not the small-nullity
theorem needed for a subexponential core enumeration. In particular
the upper bound $(3/4)\log2\approx0.51986$ on the exponent in $\pi(n)$
does not by itself beat the generic meet-in-the-middle exponent 1/2.
No claim that $q=0$ eventually follows.

## N4.37 Terminal rows obstruct small squarefree conductors

There is an absolute $\delta>0$ such that, for all sufficiently large
$n$, every nonzero vector $x$ of the projected homogeneous kernel
satisfies

$$
d(x):=\prod_{p\in O:x_p=1}p > \frac{\lfloor n^\delta\rfloor}{4}.
 \tag{3}
$$

The same bound holds for the product over the symmetric difference of
the odd-exponent support of any two distinct cores of a given sign.
This conclusion uses no GRH or random Legendre model.

Analytic input: Gallagher's prime number theorem in the form of
O. Ramaré, *Local models and pseudo-caracters*, Chennai lectures
(2010), Theorems 11.1–11.2, printed pp. 59–60 (PDF indices 60–61).
[Notes](https://ramare-olivier.github.io/Maths/ChennaiLectures2010.pdf).
The statement and exceptional-term convention were read, including
the page images and the following equation (11.4) on printed p. 61.
The last case in the displayed definition of the adjusted prime sum
has an apparent extra word "not"; the exceptional case is the one
with a real zero and the added term $x^\rho/\rho$, consistently with
(11.4). We use the theorem itself, not the algebra of the subsequent
least-prime proof. The original reference is P. X. Gallagher,
*A large sieve density estimate near sigma=1*, Invent. Math. 11
(1970), 329–339, DOI 10.1007/BF01403187; bibliographic record located,
original full text not used.

Here are the precise consequences needed. For $Q$ sufficiently large,
the theorem bounds the sum over primitive characters of conductor at
most $Q$ of the absolute increments over $(x-h,x]$ of the adjusted
von Mangoldt sums by

$$
C_1\Delta h\exp(-C_2\log x/\log Q),
 \qquad Q^{A_0}\le x/Q\le h\le x,\quad
 \exp(\sqrt{\log x})\le Q.
$$

The factor $\Delta$ is 1 in the ordinary case and
$(1-\rho)\log Q$ if there is an exceptional zero $\rho$ in the
Landau–Page region; in particular it is bounded by an absolute
constant. For a nonprincipal real primitive character the adjusted
sum is the original $\psi(x,\chi)=\sum_{m\le x}\Lambda(m)\chi(m)$,
except that for the exceptional character it is
$\psi(x,\chi)+x^\rho/\rho$. The exceptional term has positive
increment, so removing it can only decrease the real increment of
$\psi$. The estimate therefore bounds $\psi(x,\chi)-\psi(x-h,\chi)$
**from above**, uniformly over all these real nonprincipal primitive
characters, including the exceptional one.

Choose a sufficiently small fixed $0<\delta<1/2$ so that
$\delta(A_0+1)<1$ and $C_1\sup\Delta\exp(-C_2/\delta)<1/8$.
Take $x=n$, $h=n/2$, $Q=\lfloor n^\delta\rfloor$. The theorem's
range conditions hold for all sufficiently large $n$, and the
exponential bound is at most $h/8$. Hence each such character has
$\psi(n,\chi)-\psi(n/2,\chi)\le h/8$. Proper prime powers contribute
$O(\sqrt n(\log n)^2)=o(h)$ uniformly, by counting their bases and
possible exponents. The ordinary PNT gives
$\sum_{n/2<p\le n}\log p\sim h$.

In particular, for every odd squarefree $1<d\le Q/4$ the real
quadratic character $\chi_d$ of the quadratic field $\mathbb Q(\sqrt d)$
has conductor $d$ if $d\equiv1\bmod4$ and $4d$ otherwise. It is primitive
nonprincipal, and equals $(d/p)$ at every odd prime not dividing $d$.
All terminal primes $p\in(n/2,n]$ are coprime to $d$ for large $n$.
Combining the two estimates gives

$$
\sum_{n/2<p\le n,\ (d/p)=-1}\log p
 =\tfrac12\left(\sum_{n/2<p\le n}\log p
                  -\sum_{n/2<p\le n}\chi_d(p)\log p\right)
 \ge h/4
$$

for sufficiently large $n$ (indeed the limiting lower margin from
the estimates is larger). One may ensure the count is at least
one quarter of the number of terminal primes by keeping the
strict margin: the ordinary sum is at least $7h/8$ and the
signed sum at most $h/4$ eventually, giving $5h/16$ in weight;
divide by $\log n$ and use $\pi(n)-\pi(n/2)\sim h/\log n$.
This is uniform for the stated $d$ range. No numerical $\delta$ or
effective cutoff is specified.

To prove (3), suppose the support product of a nonzero homogeneous
kernel word were in that range. Every terminal prime is an odd-exponent
prime of valuation one, and no such prime lies in the support.
Its coordinate is zero, so its retained Legendre row requires
$\lambda_p(d(x))=0$, equivalently $(d(x)/p)=1$. The nonresidue
estimate gives a contradiction. Differences of cores obey the
homogeneous projected equations, hence the same bound. The assertion
is about the squarefree product, not unweighted Hamming distance:
a single large prime already has a large product.

For a finite column set $P$ of odd primes at most $n/2$ whose product
is at most $Q/4$, the code sending a subset of $P$ to its vector of
binary quadratic symbols at the terminal primes is injective, and
each nonzero word has weight at least one quarter of the terminal
row count, eventually. This holds also without the factorial parity
restriction on $P$, so the restricted odd-exponent columns are
independent. For example $P$ may consist of all odd primes up to
$(\delta/2)\log n$ for large $n$, using $\theta(y)\sim y$.
These yield column-independence certificates on small prefixes, not
a bound on the rank of the entire moving-prime matrix. A fixed-modulus
PNT alone would not justify the moving-conductor conclusion.
The exceptional zero cannot be dropped by assuming it does not exist;
its term has the favorable sign in this one-sided argument.

### N4.38 Exact two-way CRT from a first-level core

Plain statement: Under the pairwise coprimality and strict modulus-size
hypotheses below, both canonical residues together reconstruct exactly the
unitary free-block assignments satisfying the signed gap congruence, with
at most two distinct completions. The exact gap remains a separate test.

Independent review: [CRT and factor-assignment referee report](../docs/reviews/N4-factor-assignment-referee.md).

Let $F$ be the independently free even-exponent odd prime blocks
of N4.25. The extra mod-4/mod-8 sign rows depend only on odd-exponent
coordinates, so they do not change $F$. Write $V=\prod_{p\in F}B_p$.
For a given signed quadratic-character core, let $A$ be the fixed
odd blocks assigned to $D$, and $B$ the fixed blocks assigned to $E$
(including $2^e$). Thus $ABV=H$, and $A,B,V$ are pairwise coprime.
Every assignment within this core has the form

$$
D=A u,\quad E=B v,\quad u v=V,\quad \gcd(u,v)=1.
$$

The choices of $u$ are exactly the unitary divisors of $V$.

Choose a positive integer $m$ formed from fixed blocks (a divisor
of $AB$, coprime to $V$). Write $m_A=\gcd(A,m)$,
$m_B=m/m_A$, so $m_A\mid A$, $m_B\mid B$, and they are coprime.
Assume

$$
m^2>V. \tag{4}
$$

Proof idea: A signed gap congruence determines both cofactor residues.
The strict threshold makes at least one actual cofactor its canonical
residue; the unitary-divisor test proves the converse as well.

For a candidate $D-E=s$, or merely $D-E\equiv s\pmod m$, the
following two residues are uniquely determined:

$$
\begin{array}{c|cc}
 & \bmod m_A & \bmod m_B\cr \hline
 u & -s B V & s A^{-1}\\
 v & -s B^{-1} & s A V .
\end{array} \tag{5}
$$

At a divisor of $A$, the original congruence reads $-Bv=s$;
multiply by $u$ and use $uv=V$. At a divisor of $B$ it reads
$Au=s$, and multiplying by $v$ gives the other residue.
All inverses used are of units; a modulus 1 row is vacuous.
Conversely, for a factor pair $uv=V$, these congruences are
equivalent to the required gap congruence modulo $m$. The two
CRT residues $r_u,r_v$ in $[0,m)$ are units and satisfy
$r_u r_v\equiv V\pmod m$.

Condition (4) gives $\min(u,v)\le\sqrt V<m$. Therefore either
$u=r_u$ or $v=r_v$. Test the two canonical residues individually:
keep each $r$ only if $r>0$, $r^2\le V$, $r\mid V$, and
$\gcd(r,V/r)=1$. A successful $r_u$ supplies $u=r_u$,
and a successful $r_v$ supplies $u=V/r_v$. Deduplicate them.
Every retained assignment satisfies the gap congruence (5), and
every satisfying unitary assignment occurs. Thus **at most two**
complete free-block assignments survive per signed core, without
enumerating any subset of $F$. Finally evaluate the exact
integer equality $Au-BV/u=s$; congruence alone is not enough.

This is a two-sided reconstruction. One-sided CRT would require
$m>V$ to reconstruct an arbitrary $u$ from its own residue.
For example $A=2,B=5,V=3,m=2,s=1$ gives both residues equal to 1
and the two valid unitary assignments $u=1,3$; using only the
first residue misses the second. If (4) fails, the method is not
complete: $A=2,B=7,V=15,m=2,s=1$ admits $u=1,3,5,15$ modulo
2, whereas the two canonical residues give only 1 and 15.
The script deliberately falls back to subset enumeration when
the fixed-block product cannot satisfy (4). In the factorial
scan below that fallback is never needed.

The strict threshold also forces the total modulus to exceed one. Under
coprimality, equality $m^2=V$ can occur only at $m=V=1$, where the canonical
residues are zero and the positive-residue filter loses the sole assignment.
There is an actual factorial two-completion control: at $n=6$ the positive
empty core has $A=1,B=20,V=9,m=4$, and both residues are 1. Their oriented
completions are $u=1$ and $u=9$, giving $(D,E)=(1,180),(9,20)$; neither has
gap one. Deduplication must therefore apply to the completed assignments,
not to the two raw residues before their orientations are applied.

This extends the signed modulus ideas of B8.19–B8.28, which
concern a square larger factor and particular reconstructed
cofactors. Here the proof applies to either sign, every projected
quadratic-character core, and the product of both unresolved
cofactors. It needs only the first lifting stage, and uses the
weaker square-root modulus threshold.

## N4.39 Eventual modulus dominance and parameterized algorithm

Let $L=\log H$, and put
$V_{\rm ev}=\prod_{p\le n,\ p\ {\rm odd},\ a_p\ {\rm even}}B_p$.
Then $1\le V\le V_{\rm ev}$. Apply the already derived B8.23
fixed-band valuation-mass theorem (h=2, d=1; discard prime 2 at
cost $O(n)$, negligible against $L\sim n\log n$):

$$
\log V_{\rm ev}=(\tfrac12+o(1))L.
$$

Consequently $M=AB=H/V$ satisfies

$$
\log(M^2/V)=2L-3\log V\ge(\tfrac12+o(1))L>0
$$

for all sufficiently large $n$, uniformly over cores and signs.
This suffices for (4) with $m=M$. More economically, take the
product of fixed blocks of primes at most $n^\alpha$ for any
fixed $1/2<\alpha\le1$. It contains all odd-exponent blocks
in that range, which by B8.23 have mass
$(\alpha/2+o(1))L$. Thus

$$
\log(m^2/V)\ge(\alpha-\tfrac12+o(1))L>0.
$$

The least prime prefix of fixed blocks reaching (4) has cutoff
at most $n^\alpha$ eventually for each such fixed $\alpha$.
This inherits B8.23's fixed-band hypotheses and does not assert
uniformity for varying $\alpha$ or a numerical threshold. The
finite prefix can in practice be far smaller than this upper bound.

With (4) satisfied, solve the projected quadratic-character system
with the mod-4 and mod-8 rows of N4.31 when available. Its nullity
$q$ bounds the number of cores per sign by $2^q$. A and B for a
core are determined by the projection and forced even coordinates.
For each core use (5) and check the at most two residual assignments.
Polynomial-time arithmetic in the bit size of $H$ suffices for
each core (including modular inverses and gcds). Thus there is a
complete Brocard decision algorithm taking

$$
O^\ast(2^q)
$$

time for all sufficiently large indices, without the cumulative
higher lifting nullities or the factor $2^{|F|/2}$.
$O^\ast$ suppresses factors polynomial in $n$ and bit lengths.
This remains an exponential parameterized algorithm in general;
one may switch to the earlier methods if the first projection
has large nullity. A square-root test is much simpler for deciding
a specified $n$; the mathematical purpose of this algorithm is
to separate the moving rank obstruction from the free-block
arithmetic. Full first-level rank alone does not prove nonexistence
in the inhomogeneous negative-sign family.

## N4.40 Exact computational evidence through 3000

The [script](../scripts/side/character_core_crt.py) has two
computational paths. A uses a prime sieve, Legendre exponents,
Euler symbols, projected high-pivot elimination, and two-modulus
CRT. B checks trial primes and accumulates factorial exponents by
trial factorization, computes symbols with Jacobi reciprocity,
constructs the diagonal from the actual $p$-free complement
$-H/B_p$, solves the full system after removal of zero free columns
with low pivots, and reconstructs the residue by reverse-order
primewise CRT, deriving the other residue by $V/u\bmod m$.
It compares full core assignments and both CRT residues for every
core. The terminal unitary and equality checks are shared.
Brute subset enumeration on every core through n=50 and 1000
deterministic synthetic factorizations test the residual
candidate rule separately.

The same scan checks (1) and the kernel projection identity for e>=2.
For an additional finite terminal-code experiment choose the
longest prefix of all odd primes at most $n/2$ whose product
does not exceed $n^2$. This is a deliberately exploratory finite
cutoff, **not** the much smaller unspecified analytic conductor
range of N4.37. Compute all word weights via a Walsh–Hadamard
transform of the histogram of row patterns; independently
enumerate the binary column XORs. The transform at a word $w$
is the sum over rows of $(-1)^{w\cdot r}$, so its weight is half
the difference between the row count and that sum. Agreement is
checked for every word including zero. Empty prefixes have
distance sentinel -1. Nonempty prefix words with zero weight
are counted as a failure of injectivity, not discarded.

| Range or check | Result |
| --- | --- |
| All 2997 indices n=4..3000 | Two core and CRT constructions agree |
| Odd-exponent principal ranks | 462913 column occurrences; every rank obeys (1) |
| Projected nullity with available mod-4/mod-8 rows | q=0 at 2987 indices; q=1 at 10, last 474 |
| Full fixed modulus $M^2>V$ | All 2997 |
| Stronger sufficient envelope $V_{\rm ev}^3<H^2$ | All 2997 |
| Least fixed prefix | At 1792 indices the block at 2 suffices; largest cutoff 61 at n=1920 |
| Prefix modulus strictly below V | 2766 indices |
| Signed cores across the complete range | 3378 (including the homogeneous empty core) |
| Small CRT residue tests passing the size cutoff | 3024, counted before divisor/gcd and deduplication |
| Unitary-factor assignments surviving the prefix congruence | 3003 |
| Exact gap-one pairs | (4,5), (5,11), (7,71) only |
| Brute free-subset assignments through 50 | 252, including empty subsets and both signs |
| Synthetic cases | 1866 sign/core tests satisfying (4); 1210 with $m\le V$; 13 with two distinct candidates |
| Terminal-code nonzero subset checks | 221621; Walsh and XOR methods agree |

For every $8\le n\le3000$ the one retained assignment is the
trivial positive-sign $D=1,E=H$, since it always survives these
necessary congruences, and the data give exactly one. It fails
the actual gap-one equality. At $n=6$ there is another
congruence survivor but no equality. Through n=3000 the
exploratory terminal code's distance is positive from 41 onward,
and at least one quarter of its row count from 197 onward.
The early failure at 40, where four prefix columns have only
four terminal rows and the minimum weight is zero, shows why
the finite prefix should not be declared uniformly independent.
These observations about the $n^2$ cutoff are not a proof at
all larger $n$. No comparison improves the existing ordinary
square-search limit in P4.

The [subsequent predicate audit, N4.45](N4-factor-assignment-obstruction.md)
reproduces this scan and separates the terminal tests: of 6756 canonical
residues, 3732 fail size, eight fail ordinary divisibility, none fail the
unitary gcd test, and 3016 pass before 13 duplicate completions are removed.
Of the 378 nontrivial cores at indices at least 8, 377 fail both size
cutoffs; only the negative core at 1440 reaches and fails both divisibility
tests. Six other nondivisor residues are second-completion attempts in the
trivial positive core. Thus ordinary divisibility is not the common reason
all nontrivial cores disappear. The later uniform results concern explicitly
restricted assignment classes, not the full original cores.

Data: [character-core-crt.csv](../docs/computations/character-core-crt.csv),
SHA-256 ab80dc17eb6a02e87b969d6d604b3ac6792901460f2d92e62d00c31aed17cd7e.
The data contain one header and 2997 consecutive rows. The complete scan
was executed in the preceding research continuation; in this finalization
the dataset was rechecked for contiguous indices, its summary statistics
recomputed, its Git blob hash matched, and a fresh run through 100
reproduced the first 97 data rows byte for byte. The synthetic check
was rerun and the [five focused regression tests](../tests/test_character_core_crt.py)
passed under Python 3.13.5. The tests include the explicit two-candidate
example, a counterexample without (4), the terminal code at 10, and
a fresh complete scan through 50. The script and tests committed here
match the executed source by Git blob hash.

Reproduce from the repository root:
~~~sh
python3 scripts/side/character_core_crt.py --through 3000 \
  --brute-through 50 --output /tmp/character-core-crt.csv
cmp /tmp/character-core-crt.csv docs/computations/character-core-crt.csv
python3 -m pytest -q tests/test_character_core_crt.py
~~~

### N4.41 Small-side inequality in Lean

Plain statement: [CharacterCoreCRT.lean](../lean/Brocard/Side/CharacterCoreCRT.lean)
states the natural-number inequality used in (4):
$uv<m^2$ implies $u<m$ or $v<m$.
If both factors were at least $m$, their product would be at least
$m^2$. The relevant multiplication monotonicity is documented in
[Init.Data.Nat.Basic](https://leanprover-community.github.io/mathlib4_docs/Init/Data/Nat/Basic.html).
The declaration passed the pinned project build and axiom audit.
The CRT, character matrices and analytic theorems have separate arguments.

Proof idea: If both factors were at least m, their product would be at least m² by monotonicity.

Lean: `Brocard.CharacterCoreCRT.small_side`.

## Scope and final disposition

This continuation resumed 162ac4e81b5cfda908a844864237a7c14edf1338.
The live branch list, B5, B6, B8, A9, E and earlier N4 material
were checked. B8.23 is an inherited independently reviewed result;
B8.19–B8.28 cover a related square-root/omitted-cofactor CRT
mechanism, not the two-way reconstruction for arbitrary signed
cores. The relevant prime number theorem sources are NIST DLMF
27.2.3 and K. Kedlaya, *Notes on analytic number theory*, §5.4,
Theorem 5.10 (fixed coprime residue classes). The moving-conductor
input and its range are recorded explicitly in N4.37.

Self-audit (not independent review): checked parity of the reciprocity
matrix rank, the distinction between homogeneous kernel and affine
negative sign, the zero-coordinate condition at terminal primes,
primitive quadratic conductor, exceptional main-term sign and
Gallagher's range, and the limitation of the product-based conductor
bound. For CRT checked sign at both fixed sides, invertibility,
the modulus-1 convention, the strict square-root threshold,
both orientations of the smaller residual cofactor, unitary divisor
condition and deduplication. For asymptotics checked the mass versus
count distinction and the fixed-band hypotheses. The bound (2)
alone does not establish a better asymptotic exponent than generic
MITM. At this original closeout all new written arguments retained heuristic
status pending an independent referee. The later review promotes only the
elementary N4.38 lemma to derived; the other mathematical and Lean statuses
are unchanged. The finite evidence is separately computed.

No independent subagent interface, previous full local checkout,
workspace-level AGENTS/rules, or pinned Lean toolchain was available
in this finalization. Repository AGENTS was followed. The full
project suite, pinned lint/type checks, and Lean audit were not
rerun. The remote branch is updated via the Git data API with an
expected-head guard; no merge or force update of main is requested.
Scratch files are not research artifacts. All durable new source,
manuscript, evidence and claim records are included in the final
commit.

The principal open obstruction is uniform control of the full projected
kernel or its weighted affine supports, beyond the small-conductor
restriction (3). The new CRT method eliminates the unresolved
free-block search whenever the fixed-block modulus dominates, but
does not prove that no core produces a consecutive factor pair for
every sufficiently large n. No numerical abc constant is assumed.
N4.5–N4.7 (sums of two squares) remain outside this series.
The research series is concluded here at the user's request; the
[closing record](../docs/research-N4-final-2026-12-10.md) collects
its deliverables and outstanding verification obligations.

## Subsequent analytic supplement

[N4.42–N4.44](N4-terminal-signature-supplement.md) record stronger
uniform terminal character signatures, conductor separation across signs
and at later lifts, and the fixed-depth prefix threshold. The closing
record above is retained as a snapshot of the earlier research state.
The supplement is independently unreviewed and adds no new scan.
