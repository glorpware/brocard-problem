# W — Prime overlap and independence of factorial successors

Research closeout, 10 December 2026. ChatGPT-generated mathematics and code.
Let A_n = n!+1 for positive n, and let d_n be its squarefree kernel
(the product of primes whose valuations are odd). Thus A_n = d_n r_n^2.
All logarithms are natural. No claim of publication priority or proof of the
Brocard–Ramanujan conjecture is made.

The principal contribution of this branch is the study of *relations among
different shifted factorials*, not merely the individual prime witness test.
The [original session note](../docs/research/shifted-factorial-primes-2026-12-10/brocard_prime_research.md)
is preserved verbatim as an archive; the present document controls claim
status and resolves the overlap with concurrent research.

## W1 — Gcd and multiplicative independence (unconditional)

### W1.1 Exact gcd and global height bound

**Plain statement:** For 1 <= i < j, write R = j!/i! = (i+1)...j. Then

$$ A_j = R A_i-(R-1),\qquad
\gcd(A_i,A_j)=\gcd(A_i,R-1). $$

**Proof idea:** The second identity follows by replacing A_j by R A_i-A_j in the gcd.
In particular, gcd(A_i,A_{i+1}) = gcd(A_i,i) = 1.
For g = gcd(A_i,A_j), g <= A_i and g+1 <= R. Hence

$$ A_j = (A_i-1)R+1 \ge (g-1)(g+1)+1=g^2. $$

More generally, every common divisor $d$ satisfies $d<R\le j^{j-i}$ and
$d^2\le A_j$. If $d>1$, then $j<d$, since $d\le j$ would make $d$ divide
both $j!$ and $j!+1$. At adjacent indices the upper bound is $d<j$, so
the gcd is one. The restriction to positive indices matters here because
$0!+1=1!+1=2$. Lean checks the identity itself for $0\le i\le j$.
**Lean:** [`Brocard.FactorialSuccessor.gcd_overlap`](../lean/Brocard/Side/FactorialSuccessorGcd.lean)

### W1.2 Overlap budget and local multiplicative independence

For I = {N,...,N+H}, put

$$ V_i=\frac{A_i}{\gcd(A_i,\prod_{j\in I,\ j\ne i}A_j)}. $$

The elementary valuation inequality
min(x,sum y_j) <= sum min(x,y_j) shows that the denominator divides
the product of pairwise gcds. Therefore

$$ \log V_i\ge\log A_i-\sum_{j\ne i}|i-j|\log(N+H)
 \ge \log(N!)-\frac{H(H+1)}2\log(N+H). $$

Take H=floor(c sqrt(N)) with fixed 0<c<sqrt(2). Stirling gives, uniformly
for i in I,

$$ \log V_i \ge (1-c^2/2-o(1))N\log N. $$

In particular V_i>1 eventually. Some prime q_i then has
v_{q_i}(A_i) > sum_{j ne i} v_{q_i}(A_j). These q_i must be distinct:
the same prime cannot have two strictly dominant entries. Form the square
matrix of valuations in rows q_i and columns A_j. It is nonsingular over Q:
if M b=0 for a nonzero vector b, choose i with maximal |b_i| and use the
strict diagonal inequality in that row. Thus the A_i in I are
multiplicatively independent over Z, even though some could be squares.
This is a written asymptotic deduction, with no numerical onset extracted.

Finite analogue: whenever the product of pairwise gcds is strictly smaller
than A_i for every member, the same independence conclusion holds for that
particular interval. This criterion does not require factoring A_i.
The exact regression script tests the gcd identity and height bound at
31,125 pairs with 1<=i<j<=250 and verifies 130 overlap certificates in
seven sample windows. These are diagnostics, not the proof of the limit.

### W1.3 Exact quadratic test at gap two

**Plain statement:** For every $i\ge0$ put $Q=i^2+3i+1$. Then $\gcd(A_i,A_{i+2})=\gcd(A_i,Q)$.
For every odd divisor $d$ of $A_i$, one has $d\mid A_{i+2}$ exactly when
$(2i+3)^2\equiv5\pmod d$.

**Proof idea:** The factorial ratio is $(i+1)(i+2)=Q+1$, so W1.1 gives the gcd and reduces
common divisibility to $d\mid Q$. Completing the square gives
$(2i+3)^2-5=4Q$. For odd $d$, coprimality with 4 allows cancellation,
including for composite $d$. At $i=0$, the even divisor 2 of $A_0$ satisfies
the congruence and fails to divide $A_2=3$.
**Lean:** [`Brocard.FactorialSuccessor.gap_two_overlap`](../lean/Brocard/Side/FactorialSuccessorGapTwo.lean)

### W1.4 No prime occupies three of five consecutive successors

**Plain statement:** For every $0\le i<j<k\le i+4$, the three successors have gcd one. Two occurrences are possible even at positive indices. For example $7!\equiv-1\pmod{71}$ and $8\cdot9\equiv1\pmod{71}$, so 71 divides both $A_7$ and $A_9$.

**Proof idea:** Every common divisor of $A_n,A_{n+2},A_{n+4}$ divides both $Q(n)$ and $Q(n+2)$ for $Q(x)=x^2+3x+1$, by W1.3. The identity
\[
(4n+2)Q(n+2)-(4n+18)Q(n)=4
\]
forces it to divide 4. Every nontrivial divisor of $A_{n+4}$ exceeds $n+4$, a contradiction. Three positive indices of span at most four either contain adjacent indices (W1.1) or have gaps two and two. If the first index is zero, a common divisor divides 2 and the last successor is odd.

**Lean:** [`Brocard.FactorialSuccessor.five_term_overlap`](../lean/Brocard/Side/FactorialSuccessorTriple.lean) covers arbitrary triples in the window. The same module proves `gcd_gap_two_triple` explicitly.

### W1.5 Uniform multiplicity two at every fixed width

**Plain statement:** Fix an integer $H\ge2$ and let $B=(H+1)^{\lfloor H^2/4\rfloor}$. For every prime $p>B$ and every $n\ge0$, each nonzero residue modulo $p$ occurs at most twice among $n!,\ldots,(n+H)!$. For $n\ge B$ every prime divides at most two of $A_n,\ldots,A_{n+H}$. Consequently $\prod_{j=n}^{n+H}A_j$ divides $\operatorname{lcm}(A_n,\ldots,A_{n+H})^2$.

**Proof idea:** Suppose three factorials share a nonzero residue at indices $x,x+a,x+a+b$, where $a,b\ge1$ and $a+b\le H$. Divide successive congruences to obtain $F(x)\equiv G(x)\equiv0\pmod p$, where
\[
 F(X)=\prod_{r=1}^a(X+r)-1,\qquad G(X)=\prod_{t=1}^b(X+a+t)-1 .
\]
Each polynomial is irreducible over $\mathbb Q$. In any nontrivial monic integral factorization $UV$, the two factors take opposite unit values at every integer node of the product. Thus $U+V$ vanishes at all those nodes, although its degree is smaller than the number of nodes and its leading coefficient is positive. Gauss's lemma rules out a rational factorization as well. If the degrees agree, the two monic polynomials still differ: at $X=-a$, $F=-1$ while $G=b!-1$. Hence $R=\operatorname{Res}(F,G)$ is a nonzero integer. The common root modulo $p$ forces $p\mid R$ by reduction of the Sylvester determinant.

For each complex root $\alpha$ of $F$, some $r$ satisfies $|\alpha+r|\le1$, because the product of those distances is one. For every $1\le t\le b$ the triangle inequality gives $|\alpha+a+t|\le1+a+t-r\le H$. Thus $|G(\alpha)|\le H^b+1\le(H+1)^b$. Multiplying over all $a$ roots with multiplicity gives
\[
 0<|R|\le(H+1)^{ab}\le B.
\]
This contradicts $p>B$. For the successor statement, a prime dividing any $A_j$ exceeds $j$, so a triple occurrence in the window starting at $n\ge B$ would give three factorials equal to $-1$ modulo a prime greater than $B$. Each prime then contributes at most two nonzero valuations to the product. Their sum is at most twice the maximum, which proves the lcm divisibility. The case $H=4$ in W1.4 has the stronger unconditional starting index zero. [Resultant product and determinant formulas](https://mathworld.wolfram.com/Resultant.html)

**Verification:** Independently reviewed written proof. The Lean results in W1.1, W1.3 and W1.4 cover the elementary special cases.

## W2 — Independence modulo powers and quadratic-field separation

### W2.1 Private simple primes under ordinary abc

Assume ordinary integer abc in the repository's E1.1/E1.24 sense (no
numerical constant, no announced stronger inequality). Set U_i equal to
the product of primes with valuation exactly one in A_i. E1.24 gives
log U_i = (1-o(1)) log A_i.

Let Q_i be the product of primes occurring exactly once in A_i and not
dividing any other A_j in I. Then U_i/Q_i divides the product of pairwise
gcds. The same calculation as W1.2 yields

$$ \log Q_i\ge(1-c^2/2-o(1))N\log N,\qquad c<\sqrt2. $$

Each member has a distinct private simple prime. The valuations on
these primes give an identity matrix: for every integer k>=2 and all
integer exponents b_i, the rational product of A_i^b_i is a rational k-th
power if and only if k divides every b_i. In particular the square classes
are independent over F_2 and the multiquadratic compositum has degree
2^(H+1). The claim depends explicitly on E1.24; it is not unconditional.

### W2.2 The median improves the window to c<2 under ordinary abc

Take H=floor(c sqrt(N)), fixed c<2. Suppose a product of A_i^b_i is a
rational k-th power, k>=2, and let S consist of indices whose exponents
are nonzero modulo k. Reduce all exponents modulo k without changing
the power condition. If S is nonempty, choose a median i of S. In any
subset of H+1 consecutive integers the sum of distances from a median
is at most floor((H+1)^2/4): for s selected points the paired outer
distances are at most H,H-2,..., giving floor(s/2)(H-floor(s/2)+1)
<= floor((H+1)^2/4). Consequently the total log of the pairwise gcds
with other selected terms is at most (H^2/4+O(H))log(N+H).
By E1.24 the median has simple prime mass (1-o(1))N log N. A positive
amount remains outside all other terms in S when c<2. At such a prime
the valuation of the product modulo k is b_i, nonzero, a contradiction.

Thus every sufficiently large such interval has independent square
classes and in fact independence modulo every k simultaneously. Unlike
W2.1, the proof does not promise a prime private to each member of the
entire window; it finds a private simple prime within each nonempty S.

### W2.3 Eventual nonrepetition of shifted quadratic fields under abc

Since U_n divides d_n, E1.24 gives log d_n/log A_n -> 1. Eventually
d_n>sqrt(A_n)>1. If any earlier d_i equals d_n, it divides
gcd(A_i,A_n), contrary to W1.1. Thus under ordinary abc the squarefree
kernels, and hence the real quadratic fields, eventually never repeat,
even against all earlier indices. No numerical onset is provided.

### W2.4 Unconditional and GRH lower bounds for nontrivial kernels

For n>=4 and d_n>1, all prime factors of d_n exceed n and d_n=1 mod 8.
The latter follows because A_n=1 mod 8 and r_n is odd. For each odd prime
p<=n, d_n r_n^2=1 mod p, so (d_n/p)=1. The quadratic character modulo
d_n, defined by (./d_n), is nonprincipal (d_n is odd squarefree and
greater than one); quadratic reciprocity and the supplement at 2 show
that it takes value 1 at every prime <=n. It follows that its least
nonresidue is greater than n.

Pollack's paper *Bounds for the first several prime character
nonresidues*, Theorem 1.1, supplies, for every fixed eps>0 and sufficiently
large modulus d, a prime nonresidue <=d^(1/(4 sqrt(e))+eps). The hypothesis
d large holds here because d_n>n. The theorem generalizes the
Burgess–Norton estimate to arbitrary nonprincipal characters. Therefore,
uniformly along nonsquare indices,

$$ d_n\ge n^{4\sqrt e-o(1)}. $$

Under Dirichlet GRH, apply Lamzouri–Li–Soundararajan Theorem 1.1(2)
(corrected arXiv v3, 2016). If n>=3000 and d_n>1 but
(log d_n)^2<=n, then d_n>=3000 and has no prime divisor below
(log d_n)^2; the proper subgroup ker(chi) must omit some prime
<= (log d_n)^2, a contradiction. Thus

$$ d_n=1\quad\text{or}\quad d_n>\exp(\sqrt n)\qquad(n\ge3000) $$

under GRH. This sharpens the constant in B3.11's squarefree-kernel
corollary. It does NOT prove nonsquareness because the character
becomes principal at d_n=1. The cited GRH remains an explicit
hypothesis (B3.15); no announced proof is assumed in this argument.

Primary sources checked at closeout:
[Pollack, Theorem 1.1, pp. 1–2](https://www.pollack-math.net/hudson.pdf);
[Lamzouri–Li–Soundararajan, Theorem 1.1(2), corrected v3 p. 2](https://arxiv.org/pdf/1309.3595v3).
The theorem statements were inspected against rendered pages; their
proofs were not independently reproved.

### W2.5 Kernel separation and independence of nonsquares in short windows

If d_n=d_{n+h}>1 then it divides gcd(A_n,A_{n+h}) and hence
d_n<(n+h)^h. W2.4 implies that, for sufficiently large n, no repetition
at h=1,...,6 is possible unconditionally. Under GRH it implies
h >= (1-o(1))sqrt(n)/log n: if h>=n the conclusion is immediate;
otherwise h log(n+h)>sqrt(n) and log(n+h)<=log n+log 2.

More generally if a nonempty subset S of nonsquare A_i has square
product, d_i divides the product of gcd(A_i,A_j) over j in S, j ne i,
because each odd prime valuation in A_i must be matched by an odd
valuation in some other member. For a median of S the same distance
bound as W2.2 applies. When H=4 the maximal sum of distances is six
(exactly floor((H+1)^2/4)); the unconditional bound of W2.4 is larger
than (N+4)^6 for sufficiently large N. Thus the nonsquare members of
five consecutive factorial successors are square-class independent
eventually, unconditionally.

New direct GRH transfer: when H=floor(c N^(1/4)/sqrt(log N)), 0<c<2,
the median overlap log is at most (c^2/4+o(1))sqrt(N), while log d_i>
sqrt(N) for any selected nonsquare. Thus under GRH the nonsquare members
of this longer window are also independent modulo squares eventually.
Neither result excludes an individual square; those members are
explicitly omitted. The abc result W2.2 includes every member because
abc already implies eventual nonsquareness.

## W3 — Higher Wilson digits and finite valuation records

### W3.1 Exact quotient and reflection (overlap with concurrent U1)

Let p>n be an odd prime, k=p-1-n, W=((p-1)!+1)/p, and
H_k=sum_{j=1}^k j^(-1) mod p. Then p|A_n iff (-1)^k k! = 1 mod p.
Under this condition C=((-1)^k k!-1)/p is an integer. The product
of complementary factors is

$$ T=\prod_{j=1}^k(p-j)\equiv (-1)^k k!(1-pH_k)
 \equiv 1+p(C-H_k)\pmod{p^2}. $$

Use n! T=(p-1)!=pW-1, and write n!=p(A_n/p)-1. Comparing the digit
at p proves

$$ A_n/p\equiv W+C-H_k\pmod p. $$

When n and k are odd, C=-A_k/p; hence
A_n/p+A_k/p = W-H_k mod p, and double divisibility of both forces
W=H_k mod p. The identity includes k=0 with empty harmonic sum and
recovers the Wilson-prime condition. A nonzero quotient modulo p
proves valuation one. A zero quotient alone does not prove a square.

This is preserved as the session's derivation. Other agents have
developed the same topic further in
[U1](https://github.com/glorpware/brocard-problem/blob/main/branches/U-external-prime-depth.md).
No separate priority claim is made; their more extensive treatment
should be preferred during integration.

### W3.2 Finite prime-divisibility scan (reproduced)

For all odd primes p<=50000 and all 1<=n<p, two modular calculations
classify the valuation as 0,1,or >=2. Forward multiplication computes
n! mod p^2; backward multiplication computes T mod p^2 and checks
(p-1)!+T, using the same sieve and Wilson endpoint. They agree on all
121,008,174 entries, with 11,504 incidences p|A_n and seven p^2|A_n.
For the 1,252 distinct reflected odd pairs with a common prime, 1,250
have both valuations one, two have one repeated valuation, and none
has two repeated valuations. Repeated pairs (n,p) are
(4,5),(5,11),(12,13),(23,47),(7,71),(562,563),(229,613).
Each has valuation exactly two by direct exact-integer factorial
division. The independent small-range test uses trial-division
primality and exact factorials rather than the shared sieve, and
checks 369 quotient identities and 40 reflected identities for odd
primes below 1000. This computation is not an unrestricted factorization
of any A_n; large primes and indices outside the triangular range are
untested.

The original program, exact output, and a further exact regression
script are in the [research archive](../docs/research/shifted-factorial-primes-2026-12-10/).
The U1.14 scan on the concurrent branch covers a larger prime range;
these smaller counts remain as a reproducible cross-check, not a
claim that this branch advances their range.

## W4 — Sparse new-prime factorizations

### W4.1 p-adic logarithm size/support tradeoff

Write A_n=prod_{i=1}^r q_i^{f_i} with q_i>n, and P=max q_i.
Since A_n<=n^n for n>=2 (strict for n>=3 and equality not needed),
f_i<=n. The binary digit formula gives v_2(A_n-1)=n-s_2(n).
Use Yu's non-Archimedean logarithm estimate in the rational degree-one
case, as summarized by Bugeaud, *Estimates for linear forms in
logarithms*, Theorem G (statement retrieved in web text at closeout;
the PDF itself was inaccessible, so the exact printed statement and
all constants should be rechecked before promotion). In the notation
of that theorem, choose p=2, D=1, log A_i=log q_i, and
B=max(3,f_1,...,f_r). It yields the proposed inequality

$$ n-s_2(n) < C_r (\log P)^r \log(\max(3,n)), $$

with C_r effectively dependent on r. For fixed r this implies
P>=exp(c_r(n/log n)^(1/r)) eventually for a positive c_r.
If the displayed explicit dependence C_r=O((16e)^(2r+2)
r^(5/2)(log(2r))^2) from the cited estimate is correct, then
log C_r=O(r+log(r+1)); when P<=n^C for a fixed C>1, taking logs gives
r >= (1-o(1)) log n/log log n. This variable-r consequence is left
heuristic pending review of the original estimate. The fixed-r
estimate also requires that theorem; it does not exclude arbitrary r.

Source: [Bugeaud, Theorem G, p. 6](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf).
The estimate is a literature lead and written deduction, not an
independently reviewed analytic claim.

Elementary special case: if A_n=q^f with prime q>n, then for odd f
the lifting-the-exponent lemma gives v_2(q^f-1)=v_2(q-1).
For even f it equals v_2(q-1)+v_2(q+1)+v_2(f)-1. Exactly one
of v_2(q-1),v_2(q+1) is one. Since f<=n, in either case
q>=2^(n-O(log n)), and f<=log n/log 2+O(1) from Stirling.
This does not exclude f=2, which is the prime-root case.

## W5 — Synthesis, literature and next proof obligation

Classical results address the sizes of the new primes, not necessarily
the parity of their exponents. Erdős–Stewart (1976), recalled in
Stewart (2004), prove P^-(A_n)>n+eps(n)sqrt(n) for almost all n
when eps(n)>0 decreases to zero. Luca–Shparlinski (2005) and
Li Lai (Theorem 1.1, online 2025, journal issue 2026) address large
prime factors; Lai gives limsup P^+(A_n)/n>=1+9 log 2, and positive
lower density above 1+9 log 2-eps for every eps>0. The Murty–Wong
abc bound is of order n log n, consistent with E1.27. None of these
largest-prime statements alone forces an odd valuation.

References:
- [Erdős–Stewart (1976)](https://doi.org/10.1112/jlms/s2-13.3.513).
- [Stewart (2004), p. 462](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/10_5486_pmd_2004_3190.pdf).
- [Li Lai, Theorem 1.1](https://doi.org/10.1017/S0004972725100543).
  The publisher's theorem statement was checked during closeout.
- Luca–Shparlinski, *Prime divisors of shifted factorials*, Bull. Lond.
  Math. Soc. 37 (2005), 809–817; Murty–Wong (2002): literature
  references for size bounds, not inputs to any new theorem here.

The first-session support capacity, local squareness, fractional
2/3-depth frontier, Pell and conductor discussion and smooth-twin
heuristic are retained in the original note. Existing main claims
E1.25, E1.24, A6.37–A6.39, B3, E3.1 and R3.19–R3.24 cover much
of the background. The active branch
[local-square-capacity](https://github.com/glorpware/brocard-problem/tree/99919736c00eb42c28435f0703c220134e3522e5)
already records R4.6–R4.9 and B1.2, including stronger allocation
bounds and all smooth local moduli. Avoid merging duplicated
claims from the historical archive. The fractional-depth argument is a
direct corollary of E1.25, conditional on ordinary abc, and does not
require the announced E1.43 constant. The smooth-twin prediction
in the archive uses a stated heuristic, not a proved upper bound.

The most direct remaining problem is to transfer the unconditional
valuation dominance in W1.2 to odd valuation (or simple prime
divisibility) at every index above a practical cutoff. Merely proving
multiplicative independence over Z is insufficient: 4 and 9 are
multiplicatively independent squares. Nor can a theorem about the
least nonresidue of a nonprincipal quadratic character be used to
prove that the character is nonprincipal. A usable uniform
parity-sensitive overlap or prime-mass bound, together with a certified
finite range, would be a meaningful advance.

Lean checks the gcd, gap-two and five-term results W1.1, W1.3 and W1.4. W1.5 gives a reviewed bound at arbitrary fixed width. The asymptotic
deduction W1.2 retains its heuristic status. The registry records the
finite scan separately from the written results.
See the [original closeout and reproduction record](../docs/research/shifted-factorial-primes-2026-12-10/README.md).
