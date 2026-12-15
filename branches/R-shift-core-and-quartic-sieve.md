# R1 continuation — character cores and an auxiliary quartic sieve

R1.29–R1.32 are unconditional written deductions (heuristic in the
registry until independently refereed). R1.33–R1.34 record two-method
finite checks. No new Brown-pair exclusion or proof of the conjecture
is claimed. Ordinary abc is not required. The earlier R1.23–R1.28
notation and proofs are used with their stated evidence status.

## Setup

Fix n≥12, F=n!, Q≥1, N=QF+1, and q=q_n the least prime greater than n/3.
Write L=q−2, I={2,...,L}, and v=L−1. When a positive integer m
satisfies m²=N, set

$$
H_a=a^2+2am+1=D_a z_a^2,\qquad a\in I,
$$

with D_a positive and squarefree, z_a a positive integer. The
uniform local margins and exact gcd result of R1.23 show that
D_a is n-rough (has no prime divisor ≤n), D_a≡1 mod 8, and
(D_a/p)=1 for each odd prime p≤n. These also follow directly by
dividing the local-square H_a by z_a² in Q_p. Let T be the set
of a with D_a>1, t=|T|, and r the rational squareclass rank.

The previous height bound R1.24 gives t≥nu, where
nu=v−#\{sf(a):a∈I\}; asymptotically
nu=((1−6/pi²)/3+o(1))n. We will strengthen the earlier rank
bound ceil(nu/2). Every rough prime dividing two distinct probes
a,b divides ab−1<L²<n², and their rough gcd is either 1 or
one such prime, to exponent one. A rough prime cannot divide
three probes (R1.24). The potential sharing graph Γ(n,Q) on I
has the unique edge label p>n when

$$
ab\equiv1,\quad 4QF\equiv(a-b)^2\pmod p .
\tag{1}
$$

Any actual shared prime gives this edge, but a potential edge
need not be realized by a specified root. No graph argument here
assumes that a root exists.

### R1.29 Pseudosquare size and core restrictions

**Plain statement.** Every nontrivial D_a exceeds n². For every
fixed δ>0, uniformly for all sufficiently large n and every
admissible candidate, either D_a=1 or D_a>n^(4 sqrt(e)−δ),
where e is Euler's number. In particular D_a>n^6 eventually.
Every nonzero relation among the rows indexed by T has support
inside the 2-core of Γ(n,Q). Eventually its support is inside
the 4-core. No numerical threshold is asserted for the latter.

Writing v_k,e_k for the numbers of vertices and edges of the
k-core, for k=2 at all n≥12, or k=4 at all sufficiently large n,

$$
r\ge t-\min\left(
 \left\lfloor {t\over k+1}\right\rfloor,
 \left\lfloor {v_k\over k+1}\right\rfloor,
 \left\lfloor {e_k\over {k+1\choose 2}}\right\rfloor
 \right).
\tag{2}
$$

The graph core is found by repeatedly removing vertices of
degree less than k. In particular, if Γ is a forest then r=t.
Uniformly, r≥ceil(2nu/3) for n≥12; for sufficiently large n,
r≥ceil(4nu/5), hence

$$
r\ge \left({4\over15}(1-6/\pi^2)-o(1)\right)n
       =(0.10455277\ldots-o(1))n .
\tag{3}
$$

This improves the unconditional constant in R1.24 without
any conjecture about factorial residues or graph sparsity.

**Elementary proof of the n² bound.** Let D>1 be one of the
squarefree parts, so D is odd, n-rough and D≡1 mod 8.
The Jacobi character χ(x)=(x/D) is nonprincipal:
a nonresidue at one prime dividing D and residues at all others
give a unit with character −1 by CRT. Quadratic reciprocity and
its supplements give χ(−1)=χ(2)=1 and χ(p)=(D/p)=1
for each odd prime p≤n. Therefore χ(u)=1 whenever
0<|u|≤n. Such u are units because D is n-rough.

Suppose D≤n². Necessarily D>n. Choose a unit x with χ(x)=−1.
The n+1 residues of 0,x,2x,...,nx in [0,D) are distinct.
Partition this interval into at most n intervals of length n.
Two residues belong to one interval. Subtracting them gives
v≡ux mod D with 1≤u≤n and 0<|v|<n (choose the
order by the multiplier indices). Thus χ(v)=χ(u)χ(x)=−1,
contradicting χ(v)=1. This proves D>n². Only ordinary
quadratic reciprocity, its supplements, CRT and pigeonhole
are used. The proof includes composite squarefree D, not just primes.

**Stronger asymptotic size bound.** Lau–Wu, *On the least
quadratic non-residue*, Theorem 1, p. 2, states that the
least character nonresidue (a positive integer whose character
is neither 0 nor 1) for a nonprincipal character of cubefree
modulus D is O_epsilon(D^(1/(4 sqrt(e))+epsilon)), with a
constant uniform over such characters. The present D is squarefree,
so cubefree, and χ is nonprincipal as just proved. Its least
nonresidue is greater than n. Given δ>0 with 4 sqrt(e)−δ>0,
choose epsilon>0 small enough that
(4 sqrt(e)−δ)(1/(4 sqrt(e))+epsilon)<1.
If D≤n^(4 sqrt(e)−δ), the bound contradicts the absence of a
nonresidue through n for sufficiently large n. If the exponent
is nonpositive the assertion is immediate. In particular take
epsilon=1/100 and D≤n^6; the exponent of n is less than 1.
No effective numerical constant is extracted.

**Core argument.** Represent the nonzero squareclasses by
their prime-parity rows. A relation with support S⊆T means
the product of the D_a over S is a square. If a∈S, every
prime dividing D_a must divide exactly one other D_b with
b∈S, because rough primes occur in at most two probes.
No two such primes can give the same neighbor, because the
rough gcd of a pair is at most a single prime. Therefore in
the selected subgraph the degree of a is exactly the number
of prime factors of D_a. Each label is less than n².
D_a>n² implies at least two incident edges; D_a>n^6
implies at least four. Hence the selected subgraph has
minimum degree at least k and survives deletion into the k-core.

For completeness, the dimension bound is not a count of all
subsets S. Form the actual double-support graph on T, with
an edge whenever a parity column has two ones, and mark
a vertex if some column has just one one there. A linear
relation assigns equal bits to vertices joined by an edge,
and zero bits to marked vertices. Thus its space has one
independent binary coefficient per unmarked connected component.
Every such component is a relation support and, by the
previous argument, contains at least k+1 vertices and
k(k+1)/2 distinct edges of the k-core. These components
are disjoint, so their number is bounded by each term of
the minimum in (2). The rank equals t minus this dimension.
Since t≥nu, the stated uniform bounds and (3) follow.
The original matching bound of R1.25 is also still valid;
one can take the maximum of all these lower bounds.

### R1.30 Character-incidence kernel

**Plain statement.** Define for each edge label p>n its
local signature σ_n(p)∈F_2^(pi(n)+1) as follows. The first
two entries encode (-1/p) and (2/p); the remaining entries
encode (p/l) for each odd prime l≤n. A sign +1 is encoded
as 0, a sign −1 as 1. The first two signs together distinguish
all four odd classes modulo 8. Form the linear map

$$
C_\Gamma:\mathbb F_2^{E(\Gamma)}\longrightarrow
 \bigoplus_{a\in I}\mathbb F_2^{\pi(n)+1}
$$

by giving an edge {a,b} with label p the column σ_n(p)
in vertex blocks a and b, and zero in all other blocks.
Then

$$
t-r\le\dim\ker C_\Gamma .
\tag{4}
$$

In particular trivial kernel certifies that all nonsquare
probes are independent, even for a graph with cycles.
One can also repeatedly remove any edge that cannot occur
in any locally admissible subset of incident labels at either
endpoint. An empty residual graph certifies trivial kernel.
This is a finite exact test depending only on (n,Q).

**Proof.** Given a relation among the nonzero actual rows,
select each actual double-support edge whose endpoints have
coefficient 1. This is a linear map from the relation space
to potential edge bits. A nonzero selected vertex must have
some odd prime in its squarefree part, and the relation
requires a second endpoint with coefficient 1. Thus the
map is injective (zero edge bits imply zero relation).
At a selected vertex the product of its selected incident
labels is exactly D_a. It is locally square at all primes
≤n, so the sum of those signatures is zero. Unselected
vertices have zero incident bits. Thus the image belongs
to ker C_Γ and (4) follows. The same argument shows that
every removed edge is forced zero: if the bit were 1,
there would be a compatible subset of incident labels
at that endpoint with product congruent to 1 mod 8 and
quadratic-residue unit mod every odd prime l≤n.
Repeat the necessary test after each removal. This local
pruning procedure need not find every linear constraint
when its residual is nonempty; the matrix kernel is exact
for the linear constraints, not a characterization of actual
factorial roots.

Since a single label p is below n², R1.29 shows
σ_n(p)≠0. Thus a kernel-supported nonempty graph has
minimum degree ≥2, and the stronger asymptotic lower bound
on n-rough local-square products gives degree ≥4 eventually
when labels at each vertex are distinct. The graph has one
edge per vertex pair; at a given vertex even if a prime
label occurred on different potential edges, p|ab−1
forces b unique modulo p, and b<p, so the labels there
are distinct. The character-incidence bound (4) is compatible
with, and can strengthen, (2).

### R1.31 Exact cofactor averaging and asymptotic forests

**Plain statement.** For each sufficiently large n, give Q
the uniform distribution on one complete residue period

$$
P_n=\prod_{n<p<L^2,\ p\text{ prime}}p .
$$

Let X_n=|E(Γ(n,Q))|. Then X_n is a sum of independent
Bernoulli variables, one per prime in the product, with

$$
\mathbb E X_n\sim{n\over18\log n},\qquad
 \operatorname{Var} X_n\le\mathbb E X_n.
\tag{5}
$$

The fraction of Q in the period for which Γ(n,Q) contains
a cycle is

$$
O\left(\left({\log\log n\over\log n}\right)^2\right)=o(1).
\tag{6}
$$

In particular the graph is a forest for a proportion tending
to one of all cofactors in that period. This is an arithmetic
averaging theorem, not a random-residue hypothesis. It does
not establish (5) or (6) for the fixed cofactor Q=1.

The same law (5) and forest bound (6) hold for the actual
shared-prime graph of m=r_0+tF as t varies uniformly over
one period P_n, for any fixed admissible r_0 modulo F.
Here Q=(m²−1)/F is not uniform over the cofactor period,
but the actual sharing variables have the same law.
For the potential graph Γ(n,(m²−1)/F) in that progression
the mean in (5) is doubled, with the same forest bound
and variance inequality. Choose positive lifts so the
candidate and its cofactor satisfy the setup.
These assertions about graph distribution do not require
the existence of a Brown pair.

**Proof of independence.** By the PNT, L~n/3, so
2L<n for all sufficiently large n. We work in this range.
For each p>n let M_p be the number of unordered distinct
pairs a,b∈I with ab≡1 mod p. An edge is realized for
the single residue Q≡(a−b)²/(4F) mod p.
Distinct inverse pairs give distinct residues: if the squared
differences agree, the squared sums agree since ab≡1.
The unordered pairs then are equal modulo p or one is the
negative of the other. This follows by comparing the roots
of T²−(a+b)T+1 over F_p, or of T²+(a+b)T+1.
The negative possibility is excluded because both pairs
are in [2,L] and 2L<p. Consequently a prime labels at most
one edge, and contributes a Bernoulli variable with success
probability M_p/p. These variables depend on distinct
prime coordinates of Q, independent by CRT. Thus the exact
generating polynomial for X_n is

$$
\mathbb E z^{X_n}=\prod_{n<p<L^2}
       (1-M_p/p+(M_p/p)z).
\tag{7}
$$

In particular the mean is sum M_p/p and the variance is
sum (M_p/p)(1−M_p/p).

For actual sharing at p in a fixed residue class of m modulo F,
the necessary and sufficient residue is m≡−(a+b)/2 mod p
together with ab≡1. Sufficiency follows by substituting
in H_a and H_b. Distinct pairs give distinct residues of m
by the same sum argument. The slope F of the progression
is a unit modulo p. Hence the probability for p is M_p/p,
and independence follows again by CRT in t.
For the potential graph in that progression, either sign
m≡±(a+b)/2 works. All 2M_p residues are distinct by the
negation argument (the sum is nonzero because 2L<p).
The same independence proof works with 2M_p/p.

**Mean asymptotic.** The interval I has v=L−1 elements,
contains neither 1 nor −1 mod p, and lies inside F_p.
There are no diagonal inverse pairs (a²≡1 would force
a=±1). The incomplete Kloosterman box estimate, equation
(1) on p. 59 of Chan–Shparlinski, *On the concentration
of points on modular hyperbolas and exponential curves*,
gives uniformly for p>n:

$$
M_p={v^2\over2p}+O(\sqrt p\thinspace(\log p)^2).
$$

Apply this only through Y=n(log n)², which is below
L² eventually. The sum of weighted errors is bounded even
by summing over all integers ≤Y:

$$
\sum_{p\le Y}p^{-1/2}(\log p)^2
   =O(\sqrt Y(\log Y)^2)
   =o(n/\log n).
$$

For p>Y, each unordered pair contributes to at most one
such prime, because ab−1<n² and two primes >n have
product >n². Hence the tail of sum M_p/p is at most
binom(v,2)/Y=O(n/(log n)²). The PNT and partial summation
give sum_{p>n} p^(-2)~1/(n log n); the tail above Y is
O(1/Y) even if summed over all integers, so it is negligible
after multiplication by v². Thus

$$
\sum_{p>n}M_p/p\sim {v^2\over2n\log n}
                     \sim {n\over18\log n}.
$$

The variance inequality in (5) was already proved.
In particular Chebyshev's inequality gives relative
concentration X_n/E X_n→1 in probability, as the mean
tends to infinity. The source estimate is used with fixed
residue 1 and the explicit interval, not with factorial
residues. No asymptotic distribution of n! mod p is assumed.

**Forest bound.** Let W=(w_ab) be the symmetric matrix
with zero diagonal and w_ab=1/p if a pair admits a prime
p>n dividing ab−1, else 0. There is at most one such p.
For each fixed vertex and each p>n there is at most one
possible neighbor (the inverse residue). Therefore its row sum
satisfies uniformly

$$
\sum_b w_{ab}
 \le \sum_{n<p\le n\log n}1/p+{v\over n\log n}
 =O(\log\log n/\log n)=:\eta_n .
$$

The last estimate follows by partial summation from
pi(x)=O(x/log x). Also every entry is ≤1/n.
A simple cycle's edges must have distinct labels to
coexist; if they do, their joint probability is the product
of their weights by CRT. If any labels repeat the probability
is zero, so the product is still an upper bound.
The expected number of cycles of length k≥3 is bounded
above by trace(W^k), which counts all ordered closed walks
with their product weights (thus overcounts simple cycles).
For each vertex a,

$$
(W^k) _ {aa}\le {1\over n}\sum_b(W^{k-1}) _ {ab}
              \le{\eta_n^{k-1}\over n}.
$$

Summing over k≥3 and over vertices, the probability of
any cycle is at most

$$
{v\over n}{\eta_n^2\over 1-\eta_n}
 =O((\log\log n/\log n)^2)
$$

for large n. This proves (6). For the actual graph in a
fixed root progression the same weights apply; for its
potential graph replace W by 2W and eta_n by 2eta_n.
All limits here are over uniform finite periods as n grows,
not a claim about one distinguished residue Q=1.

### R1.32 Auxiliary quartic equivalence and completeness of the sieve

**Plain statement.** For n≥12, Q≥1 and a∈I, a positive
integer root m≥2 of m²=QF+1 with H_a an integer square
exists iff a positive integer t satisfies

$$
4t(t+1)(t+a)(t+a+1)=a^2QF.
\tag{8}
$$

For any odd prime p not dividing a, (8) is soluble modulo p
iff the simultaneous equations

$$
m^2=QF+1,\qquad z^2=a^2+2am+1
\tag{9}
$$

are soluble modulo p. Thus a prime p>n for which the
first equation is soluble but the quartic is not proves
that the corresponding probe is nonsquare for every
hypothetical positive integer root with this exact cofactor.
Such a witness is independent of the ordinary Brocard
nonresidue exclusion.

For fixed n,Q,a, the set of these auxiliary witness primes
has the following Dirichlet density:

$$
\begin{cases}
 1/8,&QF+1\text{ is not an integer square},\\
 1/4,&QF+1=m^2,\ m>0,\ H_a(m)\text{ is not an integer square},\\
 0\text{ (empty)},&QF+1=m^2,\ m>0,\ H_a(m)\text{ is an integer square}.
 \end{cases}
\tag{10}
$$

The zero case is empty because an integer simultaneous solution
reduces to one at every prime. This is a qualitative completeness
result for the auxiliary sieve, not an effective uniform bound
on witness size. It also does not make existence of a square
probe necessary for Brocard's equation.

**Algebraic proof.** If z²=H_a(m) with m>1 and z>0,
then z>a+1, and z and a+1 have the same parity.
Put t=(z−a−1)/2≥1 and U=t(t+a+1). We have

$$
(2t+a+1)^2=(a+1)^2+4U,\quad
 2U=a(m-1).
$$

Also (t+1)(t+a)=U+a. Multiplying U(U+a)
by 4 gives a²(m²−1), hence (8).
Conversely for positive integer t satisfying (8), set
m=1+2U/a (a positive rational number). Then
m²=1+4U(U+a)/a²=QF+1 is an integer, which forces
m to be an integer by reducing its rational fraction.
It is greater than 1, and z=2t+a+1 satisfies the probe
equation. For a=2 this recovers the four-consecutive-factor
identity R1.1–R1.2. Over F_p, invert 2 and a and use
the same substitutions; no positivity or nonzero-root
condition is needed. This proves the exact equivalences.

**Density proof.** Write N=QF+1 and
h_+=a²+1+2a sqrt(N), h_-=a²+1−2a sqrt(N).
Here h_+>0 and h_-<0 since sqrt(N)≥sqrt(F)>n^4/8
by the height estimate of R1.23, and a≤L<n.
Suppose N is nonsquare. The real quadratic field
K=Q(sqrt(N)) has two real embeddings interchanging
h_+ and h_-. Each of h_+,h_-,h_+h_- fails to be a square
in K: the first two have a negative real image and the
product is negative in both embeddings. They therefore
give two independent squareclasses in K^*/K^*².
The extension E=K(sqrt(h_+),sqrt(h_-)) has degree 4 over K,
degree 8 over Q, and is Galois over Q (it is the splitting
field of (X²−h_+)(X²−h_-), which has rational coefficients,
and the difference h_+−h_- recovers sqrt(N)).
The unique K-automorphism negating both adjoined roots
is central in Gal(E/Q): conjugation either preserves
the two signs separately or swaps them.

Discard the finitely many ramified primes and primes
dividing 2aN h_+h_- (the last product is a nonzero integer),
and p≤n. At a prime where N is square mod p, the prime
splits in K. At either degree-one prime of K above p the
two h values reduce to the two expressions in (9).
The Frobenius action on their square roots is multiplication
by their quadratic characters. Thus both are nonsquares
iff the Frobenius in E/Q is exactly the central automorphism
that negates both, which itself fixes K. Chebotarev gives
Dirichlet density 1/8. All discarded primes are finite.

If N is square, K=Q and h_+,h_- are integers. When h_+
is nonsquare, positivity of h_+ and negativity of h_-
make h_+, h_-, h_+h_- all nonsquares in Q, so E is a
biquadratic extension of degree 4. The identical Frobenius
criterion and Chebotarev give density 1/4. When h_+ is
square the simultaneous positive integer solution excludes
all auxiliary witnesses, as already noted. This proves (10).
We use Chebotarev in its Dirichlet-density form, as in
Sutherland, MIT 18.785, Lecture 28, Theorem 28.9.
For nonsquare N, conditional on splitting in K the fraction
of auxiliary witnesses in Dirichlet density is 1/4; this
fixed-N statement gives no rate or uniformity as N grows.

### R1.33 Exact finite graph, core and kernel replay through 1800

Two exact constructions of Γ(n,1) agree for every integer
12≤n≤1800. Method A enumerates all offset pairs in the largest
interval, factors ab−1 by a largest-prime-factor sieve,
groups by that prime, and uses the difference congruence
in (1). At an eligible n, any prime >n dividing ab−1
is unique and is its largest prime factor. Method B
does not factor offset products: for each relevant prime,
construct inverse residues a^(-1) mod p by the recurrence,
enumerate unordered inverse pairs in the interval, and
test 4(F+1)≡(a+b)² mod p. Both methods use the prime
sieve and factorial modular multiplication, but distinct
pair constructions and congruences. The prime bound B²
for B=L_1800 covers every possible label (L is nondecreasing).
All arithmetic products stay within exact integer range
of the JavaScript number type, as checked by the script.

The complete sorted labeled edge lists agree, including
every list through 600 from the previous independent
Python replay R1.28. Two core algorithms (global iterative
pruning and an adjacency/queue algorithm) agree for k=2
and 4. All cores are empty. The character matrix kernel
is computed by binary elimination using arbitrary-size
integer bitsets; an independent method tests subsets of
incident labels by modular products and Jacobi characters,
then removes forced-zero edges. Both certify trivial
kernel for every graph. Synthetic triangle controls with
labels 103,223,367 (identical nonzero signatures at n=12)
give nullity one and survive local pruning; replacing 367
by 13 gives nullity zero and empty pruning residual.
The synthetic graphs test the algorithms, not claims about
admissible factorial labels.

| Quantity | Result |
| --- | ---: |
| Indices | 1,789 |
| Edges summed over all indices | 11,276 |
| Empty graphs | 106 |
| Maximum edge count | 22 (n=1723) |
| Maximum vertex degree | 3 |
| Graphs with nonempty 2-core | 0 |
| Graphs with nonempty 4-core | 0 |
| Graphs with nonzero character kernel | 0 |

The exact canonical graph rows have SHA-256
accd619e83b05a8923fbf2f4eef3053743d882b96e7a30e33cb7e51689471889.
The result is bounded evidence, not proof of forests for all
n or even a conjecture that every exact-cofactor graph is
a forest. R1.31 addresses a different quantifier (averaged
Q, not Q=1).

### R1.34 Exact auxiliary square-probe certificates through 1800

For Q=1, every offset 2≤a≤q_n−2 at every integer
12≤n≤1800 was checked. For each n scan primes
n<p≤n+1536 in order, deliberately discarding any prime
at which the original congruence m²≡F+1 mod p is insoluble.
At an eligible prime the root(s) are obtained by direct
square-residue tables; Euler's criterion tests both probe
values. An offset is certified when both are nonzero
nonsquares (when the root is zero there is one value).

For each recorded witness (n,a,p), a second exact arithmetic
method verifies eligibility by the Jacobi symbol and
exhaustively enumerates all t mod p to confirm that the
quartic in (8) has no solution. This method verifies the
entire covering witness list, not the minimality of the
witness primes. It does not import the first method's
root or probe-residue table. The two approaches share
the same prime list and factorial values.
All 541,918 offsets have certificates and all certificates
are verified. Maximum witness offset p−n is 887, so
the width 1536 was more than sufficient; no minimal
uniform width is claimed. 37,670 eligible prime/index
visits were made during the first scan (not distinct primes).

The modular equivalence was independently checked at every
odd prime p≤43 and every 1≤a<p and 0≤f<p (f standing
for QF mod p), by enumerating the joint system and
quartic image, in 7,974 cases. The four integer controls
are the three Brown pairs with a=2 and the R1.27 square
probe at (n,m,a,Q)=(13,10119155201,3,16444027613);
each passes the quartic identity, including the parity and
cofactor conditions.

**Combined conditional consequence.** For any hypothetical
positive root of n!+1=m² at 12≤n≤1800, all v=L−1 probes
are nonsquares by these auxiliary witnesses. By R1.33 the
potential sharing graph is a forest. Thus R1.29 gives
full squareclass rank r=v. The finite evidence does not
need ordinary Brocard nonresidue witnesses at all.
P4 already excludes Brown pairs in this entire interval;
this is a structural conditional result, not a new exclusion
range. Nothing here requires that a hypothetical Brown root
has an integer-square shifted probe, nor bounds rank above
by less than v.

The canonical witness-list SHA-256 is
3e3aa4aa5ecf527e791a0f9781073f2ea2ac4361e1e90b3838a89dbce5d6cdbf.
Reproduction, from the repository root (Node.js 20 or later):
~~~sh
node scripts/unit_shift/shift_core_scan.mjs
node scripts/unit_shift/shift_core_scan.mjs --records > /tmp/r1-core-records.json
~~~
The first output must agree byte-for-byte with
[the summary certificate](../docs/certificates/r1-shift-core-scan.json),
whose SHA-256 including its final newline is
cd025989c904e7a2ead6432b406c3a7ac0a80bc80c0cf91b2683ad46558a48d2.
The second command emits both complete record arrays; hash
their individual compact JSON serializations, with no newline,
to reproduce the record digests above. Large records are
reproducible rather than committed. The script was replayed
in both modes and the old graph lists were compared directly.

## Next questions and precise limits

The strongest new deterministic conclusion is the core
condition and the improved rank constant in (3).
The original open question |E(Γ(n,1))|=o(n) is not solved.
The average cofactor theorem (5)–(6) supplies a benchmark
without assuming that the distinguished residue Q=1 behaves
typically. A proof about that residue would require new
information about the joint distribution of factorial residues
and modular inverses, not merely an average over Q.
The local-character matrix might prove independence even if
the fixed-Q graph were not sparse.

The auxiliary quartic identities connect the square-probe
question to a product of four shifted factors. There is no
known implication that an additional Brown pair must give a
square probe or another rank defect. This is the next global
obstruction: derive such a necessity or an independent
upper bound on rank, rather than merely finding more necessary
local conditions. Chebotarev completeness alone cannot
supply a uniform numerical witness bound, and the finite
sieve is not a solution of the original conjecture.

Sources actually inspected in this run:
- Lau–Wu, *On the least quadratic non-residue*, Theorem 1,
  p. 2, author-hosted [preprint](https://hkumath.hku.hk/~imr/IMRPreprintSeries/2007/IMR2007-4.pdf).
  Used only for the composite cubefree modulus nonresidue estimate.
- Chan–Shparlinski, Acta Arith. 142.1 (2010), equation (1),
  p. 59, [publisher text](https://www.impan.pl/shop/en/publication/transaction/download/product/83339).
  Used only for the incomplete Kloosterman box estimate.
- Andrew V. Sutherland, MIT 18.785, Lecture 28 (2021),
  Theorem 28.9, p. 6, [lecture notes](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf).
  Used only for the Dirichlet-density form of Chebotarev.
- PNT and local square criteria from the previous R1 runs
  (L132, L135), ordinary quadratic reciprocity and its supplements.

These sources do not assert the new R1 conclusions, which are
the deductions above. No novelty claim is made. There is no
independent hostile-referee or pinned Lean build in this run.
The auxiliary algebraic Lean source is draft, not a
formalization of the core, rank, averaging or density statements.
