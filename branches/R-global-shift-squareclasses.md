# R1 continuation — global squareclasses and exact-cofactor sharing graphs

R1.23–R1.26 are unconditional written proofs, provisionally heuristic
pending an independent hostile-referee review. R1.27–R1.28 are bounded
two-method computations. No new Brown pair or exclusion of a further
Brown pair is asserted. Ordinary abc remains the standing hypothesis of
the project, but is not used in these deductions.

## Notation and uniform margins

Fix n≥12, F=n!, an integer m≥2 with F | m²−1, and Q=(m²−1)/F≥1.
The exact Brocard equation is the case Q=1. Let q=q_n be the least
prime >n/3, L=q−2, and I={2,...,L}. Write

$$
H_a=a^2+2am+1=(m+a)^2-QF,\quad a\in I.
$$

Bertrand's postulate gives q≤2 floor(n/3)≤n, so 2≤a≤L<n.
The primes up to n will be called small; a positive integer is n-rough
if none divides it. The n-smooth part of a positive integer is the
product of its full prime-power blocks at primes ≤n.

We repeat the necessary arithmetic margin from R1.19 so that the
present proofs are self-contained apart from the standard local square
criterion and Bertrand's postulate. For any integer 1≤w<q, let
e_p=v_p(F), t=v_p(w). Then

$$
e_p\ge2t+1\quad(p\le n,\ p\text{ odd}),\qquad
 e_2\ge2t+4 .
$$

Indeed, an odd-prime failure has t≥1 and n<(2t+1)p.
For t=1 this implies p>n/3 and w≥p≥q, impossible.
For t≥2, p^{t-1}≥2t+1 except for (p,t)=(3,2);
the inequality starts at t=2 for p≥5 and t=3 for p≥3,
then follows by multiplying by p≥3. Hence w≥p^t>n,
again impossible. The exceptional case cannot fail because
v_3(12!)=5. At 2, a failure implies
w≥2^{ceil((e_2−3)/2)}>n. The last strict inequality holds
for n=12,13,14,15, where the bound is 16, and propagates
by n→n+4: the factorial valuation increases by at least 3,
so the bound at least doubles, while 2n≥n+4.

The chosen endpoint root w=a+s, s=±1, always lies in [1,q−1].
The odd-prime and dyadic unit-square criteria are those in
R1.13–R1.16 (L135, Conrad, Example 2.9 and Theorem 4.5).

We also use the elementary height bound

$$
n^8<64n!,\quad m>n^4/8,\quad
 2\sqrt{2m}>n^2 .
\tag{1}
$$

For n=12 the first inequality is direct integer arithmetic.
Its induction step uses ((n+1)/n)^8≤(13/12)^8<2<n+1.
The others follow from m²≥F+1. None of these estimates
uses the equality Q=1.

### R1.23 Exact smooth parts and factor-pair gcd

**Plain statement.** For every n,m,a as above, set

$$
G_a=\gcd(m+a,a^2-1).
$$

Then G_a is exactly the n-smooth part of m+a and

$$
G_a=\gcd(m+a,F),\qquad
 G_a^2=\gcd(H_a,F)=\gcd(H_a,m^2-1).
\tag{2}
$$

The n-smooth part of H_a is exactly G_a², and

$$
R_a=H_a/G_a^2>1
\tag{3}
$$

is n-rough. All H_a are squares in Z_p for p≤n.
In particular the identity

$$
\frac{QF}{G_a^2}+R_a=\left(\frac{m+a}{G_a}\right)^2
\tag{4}
$$

is a positive coprime integer triple: the two summands are coprime.
Both R_a and (m+a)/G_a are n-rough.

If H_a=z² with z>0, then

$$
x=(m+a-z)/2,\quad y=(m+a+z)/2
$$

are positive integers with xy=QF/4 and gcd(x,y)=G_a.
In the Brocard case Q=1, every integer-square probe therefore
corresponds to a coprime factor pair of F/(4G_a²), with difference
z/G_a n-rough and >1. Conversely any positive factor pair of QF/4
with sum m+a gives such an integer square H_a=(y−x)².

**Proof.** For odd p≤n, choose s_p=±1 such that
v_p(m−s_p)≥e_p. This is possible because the two factors
m−1,m+1 cannot share an odd prime. At 2, m is odd and
the two factors have minimum valuation 1, so choose the sign
with v_2(m−s_2)≥e_2−1; it is the sign of m modulo 4.
Put t=v_p(a+s_p). The margins above give
v_p(m+a)=t and, from

$$
H_a=(a+s_p)^2+2a(m-s_p),
$$

v_p(H_a)=2t. For odd p, after dividing by p^{2t} the
unit remains a square mod p. At 2 the perturbation has
valuation at least e_2≥2t+4, so its normalized unit
is an odd square mod 8. Thus H_a is locally square, not
merely of even valuation, at every p≤n.

Every prime divisor of (a−1)(a+1) is ≤n, and the
valuation of a²−1 is at least t. Consequently
gcd(m+a,a²−1)=prod_{p≤n} p^t, which is the full small-prime
part of m+a; since t<e_p, this equals gcd(m+a,F).
Since 2t<e_p, the full small-prime part of H_a is both G_a²
and gcd(H_a,F). If p>n divided both H_a and m²−1,
then m=±1 mod p and H_a=(a±1)² mod p, impossible since
1≤a±1<p. Thus gcd(H_a,m²−1)=G_a² as well, proving (2).
Because G_a≤a²−1<a², (1) yields

$$
R_a>2am/a^4=2m/a^3>n/4>1.
$$

This proves (3). Dividing the defining identity by G_a²
gives (4), with coprimality from the exact gcd in (2).

If H_a=z², then z and m+a have equal parity because
QF is a multiple of 4; z<m+a by positivity of QF.
Hence the asserted x,y are positive integers and xy=QF/4.
For p≤n, put t=v_p(G_a)=v_p(z). The valuation of xy is
at least e_p for odd p, and at least e_2−2 at 2; in both
cases it is strictly greater than 2t. If v_p(x)=v_p(y)
then v_p(y−x)≥v_p(x)>t, impossible. If they differ, the
valuation of y−x is their minimum, so the minimum is t.
There cannot be a prime >n in gcd(x,y), since it would
divide both m+a=x+y and QF, hence H_a, contradicting (2).
This proves the exact gcd assertion even when Q is not smooth.
The converse follows from the identity for the difference of squares.

### R1.24 Global prime production and squareclass rank

**Plain statement.** Let

$$
v=|I|=L-1,\qquad
 S_I=\operatorname{card}\lbrace\operatorname{sf}(a):a\in I\rbrace,\qquad
 \nu=v-S_I .
$$

Here sf(a) is the positive squarefree part, obtained by
retaining precisely the primes of odd valuation.
Let r be the dimension over F_2 of the span of the rational
squareclasses of the positive integers H_a, a∈I.
Then the following assertions hold uniformly for every m≥2
satisfying the factorial congruence:
- At most S_I of the H_a are integer squares, so at least nu
  are nonsquares.
- For distinct a,b in I, gcd(R_a,R_b) is either 1 or a
  single prime p>n dividing ab−1. Any prime >n divides
  at most two of all the H_a. If two H_a are integer
  squares, they cannot share any prime >n.
- There are at least ceil(v/2) distinct primes >n dividing
  the product of the H_a, and

  $$r\ge\left\lceil \frac{\nu}{2}\right\rceil . \tag{5}$$

  At least r distinct primes >n occur to odd valuation in
  one or more H_a. For offsets in any one squarefree-part
  group, their nontrivial squareclasses are independent.
- As n increases, q_n~n/3 and

  $$r\ge\left(\frac{1-6/\pi^2}{6}-o(1)\right)n. \tag{6}$$

  The largest prime dividing the product of the H_a
  is at least (1/6−o(1)) n log n, and the largest prime
  with odd valuation in at least one H_a is at least
  ((1−6/pi²)/6−o(1)) n log n. These asymptotic
  assertions concern congruence candidates, which exist at
  every n, not an assumed infinite sequence of Brown pairs.

**Proof of the height restriction.** Write distinct offsets in
one group as a=d u², b=d w² with squarefree d>0, 1≤u<w.
If H_a=x² and H_b=y², then

$$
(u y)^2-(w x)^2
 =(w^2-u^2)(ab-1)=D>0 .
\tag{7}
$$

In fact

$$
D<w^2 ab=d^2u^2w^4
 \le uw b^2\le uw L^2
 <2uw\sqrt{2m}\le 2w x .
$$

The middle inequality uses u≤w, and x≥u sqrt(2dm).
This contradicts the integer square gap, which is at
least 2wx+1. Thus at most one square is possible in each
group. This is a global height argument, not a local-square test.

**Proof of the sharing restriction.** The exact identity

$$
bH_a-aH_b=(a-b)(ab-1)
\tag{8}
$$

shows that a prime p>n dividing both values divides ab−1,
since 0<|a−b|<p. It follows that their entire n-rough gcd
divides ab−1: for each such prime its valuation in the gcd
is at most v_p(ab−1). Since ab−1<n², that gcd is either
1 or a single prime >n to exponent 1.
If a shared prime p divided three values H_a,H_b,H_c,
then ab=ac=1 mod p would give b=c mod p, impossible for
distinct offsets in I. If both H_a,H_b are squares, the
valuation in their gcd is even, so no shared rough prime
is possible. Finally, when a=d u²,b=d w²,
ab−1=(duw−1)(duw+1), and duw≤b≤L, so both factors
are positive and ≤L+1<n. Their rough gcd must be 1.

**Proof of the rank and prime-count bounds.** Each R_a>1,
so select one prime >n from it. Each prime can be selected
at most twice; this proves ceil(v/2). Let T⊆I be the set
of nonsquare probes and t=|T|≥nu. Represent their squareclasses
by rows of the binary matrix of prime valuation parities.
The small-prime columns are zero by R1.23. All remaining
columns have support of size at most two, and every row
indexed by T is nonzero. A basis of the column space of size r
must have union of supports containing all t rows (otherwise
a missing row would vanish in every column). Thus t≤2r.
The distinct rough primes with some odd valuation number
at least the column rank r. In one squarefree-part group,
rough supports are disjoint by the last part of the sharing
argument, so all its nonzero rows are independent.

For L≥4, S_I equals the number S(L) of squarefree integers
up to L, including 1 (represented by a=4). By inclusion-exclusion
over square divisors,

$$
S(L)=\sum_{j\le\sqrt L}\mu(j)\lfloor L/j^2\rfloor
     =L/\zeta(2)+O(\sqrt L)=6L/\pi^2+O(\sqrt L).
$$

The error estimate follows by summing the floor errors and
bounding the tail of sum 1/j²; the Euler product gives the
main coefficient. The prime number theorem gives q_n~n/3:
for every fixed delta>0 the interval (n/3,(1+delta)n/3]
eventually contains a prime. Thus (5) proves (6). The
largest-prime estimates follow from the nth-prime asymptotic
p_k~k log k and the stated linear lower bounds on the
numbers of distinct primes. The PNT inputs were checked
in NIST DLMF 27.2.3–4.

### R1.25 Exact-cofactor potential sharing graph

**Plain statement.** For a fixed positive integer Q define an
undirected graph Γ(n,Q) on I. Put an edge {a,b}, a<b, when
there exists a prime p>n satisfying

$$
p\mid ab-1,\qquad 4Qn!\equiv(a-b)^2\pmod p .
\tag{9}
$$

Such p is unique for each edge, since ab−1<n².
Write mu_G for the maximum matching size of this graph.
For every congruence candidate having this exact Q,
the actual sharing graph (edges when gcd(R_a,R_b)>1)
is a subgraph of Γ(n,Q). Then

$$
\operatorname{card}\lbrace p>n:p\mid\prod_{a\in I}H_a\rbrace
 \ \ge\ \max(\lceil v/2\rceil,v-\mu_G),
\tag{10}
$$

$$
r\ge\max(\lceil\nu/2\rceil,\nu-\mu_G).
\tag{11}
$$

The number of primes occurring to odd valuation is also
at least the bound (11). The same inequalities hold with
the computable upper bound |E(Γ)| in place of mu_G.
In particular Γ(n,1) depends only on n, without constructing
a hypothetical Brown root.

**Proof.** If p>n is shared, (8) gives p|ab−1.
Subtracting H_b−H_a gives 2m=−(a+b) mod p.
Consequently

$$
4QF=4(m^2-1)\equiv(a+b)^2-4
       \equiv(a-b)^2\pmod p ,
$$

which proves (9). Its converse is only a potential edge:
for a specified actual m satisfying m²=QF+1, p is shared
exactly when also 2m=−(a+b) mod p. The other square-root
sign need not give a shared prime. No sufficiency for existence
of a Brown root is claimed.

For (10), select one rough prime from each R_a as above.
Every duplicate selection corresponds to an edge of Γ,
and all duplicated pairs are disjoint because each vertex
made only one selection. Their number is at most mu_G,
giving v−mu_G distinct primes.

For the rank, discard the zero rows of the binary valuation
matrix and let t be the remaining number, so t≥nu.
A singleton column at vertex a forces coefficient lambda_a=0
in any linear relation between the rows. A column supported
on two vertices forces their coefficients equal. Form the
graph of double-support columns, and mark the vertices
having at least one singleton column. The coefficients of a
relation are constant on each connected component; a marked
component has constant zero. Every unmarked component has
at least two vertices (each row is nonzero and has no
singleton). Thus the exact nullity equals the number of
unmarked components. Selecting one edge from each gives
a matching in Γ(n,Q), since the double-support graph is a
subgraph of Γ. Hence r≥t−mu_G≥nu−mu_G, and (5) gives
the other bound. This proves (11), including the exact
component description of the rank for any actual m.

**Exact cofactor and scope.** Equations (2), (4), and (9)
preserve the quotient Q instead of forgetting it. For Q=1
they give a structural constraint on the actual nearby
square gaps (m+a)²−n!. They do not supply a proof that
any prescribed gap is a square or n-smooth, so even an
empty sharing graph does not contradict the Brocard
equation. A bound on matching sizes alone cannot exclude
further Brown pairs. For example, a proof of
|E(Γ(n,1))|=o(n) would improve the conditional rank lower
bound to ((1−6/pi²)/3−o(1))n; no such asymptotic estimate
is established by this work.

### R1.26 Density-one full rank in a fixed root class

**Plain statement.** Fix n≥12 and any residue r_0 satisfying
r_0²=1 mod n!. For lifts m=r_0+t n! with integer t≥0
and m≥2, the proportion among 0≤t<T for which every
H_a, a∈I, has a private prime p>n of valuation exactly
one tends to 1. Here private means that p divides no
other H_b, b∈I. In fact the exceptional proportion is
O_n(1/log log T) as T→infinity. In particular, the rank
of the family of global squareclasses equals L−1 for a
density-one set of these lifts, and arbitrarily large
full-rank lifts exist in every root class. This theorem
does not apply a probabilistic model to Brown roots.

**Proof.** Fix a and put Z=max(n,L²,2). For each prime p>Z,
the affine expression H_a(r_0+tF) has slope 2aF invertible
modulo p². Precisely p−1 classes of t modulo p² make its
valuation exactly one (there are p root lifts mod p², one
of which is a root mod p²). Such a p cannot divide another
H_b, by (8), since p>ab−1. For y>Z, the CRT gives an
exact fraction

$$
\prod_{Z<p\le y}\left(1-\frac{p-1}{p^2}\right)
$$

of residue classes modulo M=prod_{Z<p≤y}p² avoiding all
these witnesses. The proportion of t<T avoiding them is
at most this fraction plus M/T, by complete blocks
and the single leftover block. Choose y=sqrt(log T)
for all sufficiently large T, so M≤y^{2y}=T^{o(1)}.
For the product, compare each factor to 1−1/p:
their ratio is 1+1/(p(p−1)), and the product of these
ratios is bounded by exp(sum_{k≥2}1/(k(k−1)))=e.
Also the finite Euler product satisfies

$$
\prod_{p\le y}(1-1/p)^{-1}
 \ge\sum_{k\le y}1/k\ge\log y .
$$

Removing the finitely many primes ≤Z changes the bound
by a constant depending only on n. This yields the
exceptional fraction O_n(1/log log T) for a, and the
union bound over the fixed finite I proves the result.
Each private prime contributes a singleton column, giving
full rank. A direct CRT construction also forces one chosen
distinct prime >Z to occur exactly once in each probe,
providing arbitrary large witnesses.

This density statement explains a possible source of full
rank at large heights without a randomness assumption.
It has the fixed-n quantifier order. The true Brown height
is near sqrt(n!), not a sequence of arbitrarily large lifts
of one fixed root class; no uniform statement at that height
is deduced.

### R1.27 Exact finite rank and smooth-part replay

Two arithmetic methods were run over all n=12,...,30.
For each n they enumerate the complete set of roots r of
r²=1 modulo n! in [1,n!−1]. Method A uses the prime-power
CRT root classes directly. Method B enumerates the unitary
divisors of n!/4 and solves x(x+1)=0 modulo n!/4,
then uses m=2x+1 and the lift by n!/2. The root sets
agree exactly, including the count 2^(pi(n)+1).

The candidates tested are every root m≥2 in that period,
and every lift r+n! (including the lift of r=1). For each
candidate all offsets 2≤a≤q_n−2 are tested. The two
smooth-part calculations use the endpoint signs and direct
prime division. The program also checks (2) by direct gcd
and (3), verifies the gcd of every square-induced factor
pair, and checks (9) with the candidate's actual cofactor.

For the rank, method A identifies shared rough primes
by pairwise gcd, strips them from every rough part, and
collapses the private prime support of a nonsquare remainder
to a singleton column. All residuals are pairwise coprime,
so this collapse preserves the column space. It then uses
binary Gaussian elimination. Method B, without any prime
factorization or linear algebra, enumerates all subsets
of the original H values and counts those with integer-square
product. If there are 2^k such subsets, the rank is v−k.
The positivity of H ensures that rational squareness of an
integer product is equivalent to integer squareness.

The two methods share the parameter grid and prime sieve
but use different root constructions, arithmetic tests,
and rank computations. They agree at every candidate.

| Quantity | Result |
| --- | ---: |
| Root classes, summed over n | 13,376 |
| Tested candidates (including the specified lifts) | 26,733 |
| Probe values | 195,730 |
| Pair checks | 652,609 |
| Shared rough-prime incidences, summed over candidates | 3,996 |
| Full-rank candidates | 26,732 |
| Integer-square probe values | 1 |

The sole exception to full rank is also a square probe:
n=13, m=10119155201, a=3,
H_a=60714931216=246404², with
Q=16444027613. The induced factor pair is
(5059454400,5059700804), with gcd 4=G_a.
This is a congruence candidate, not a Brown pair. It refutes
a possible unrestricted claim that all these probes must
be nonsquares or have full rank for every m.

The canonical record-stream SHA-256 is
f08ed40a57364a9b94214d81c34fad877dde5a220b5deba20f67223ac733d734.
The complete generated JSON is reproducible rather than stored
in full; its SHA-256 (including the final newline) is recorded
with the summary below. No empirical frequency here is interpreted
as a probability about Brocard's equation.

### R1.28 Exact-cofactor graph replay through n=600

The two methods enumerate every graph edge of Γ(n,1) for
all 12≤n≤600 and every 2≤a<b≤q_n−2.
Method A precomputes the largest prime factor of ab−1
and tests 4n! modulo that prime if it exceeds n.
Method B computes gcd(ab−1,4n!−(a−b)²), then repeatedly
divides out its gcd with n! until coprime to n!.
The remaining rough part is 1 or the unique possible
edge-label prime. The methods agree on all 4,009,791
offset pairs and their full labeled edge lists.

There are 1,441 edges summed over all 589 indices; 104
graphs are empty and the maximum edge count is 11,
attained at n=572. At 570 indices the bound (11) using
|E| in place of mu_G is strictly stronger than ceil(nu/2).
No maximum matching computation is claimed.

For n=600, L=209, v=208, nu=80. The seven labeled
edges (a,b,p) are
(10,202,673), (18,45,809), (47,189,4441),
(47,209,1637), (66,159,1499), (73,207,1511),
and (79,138,991).
Thus a hypothetical Q=1 root at that index would have
at least 201 different rough prime factors across these
208 gaps, and at least 73 independent squareclasses.
The repository's P4 already rules out a Brown pair
at n=600. These are conditional structural bounds,
not evidence of the existence of any root.

The SHA-256 of the canonical graph-row JSON without a
trailing newline is
a176139e40d4cbe2cbe9a6394c69f5ef63c05f25a2954a549b39396728135769.
For both finite scans, run from the repository root:

~~~sh
python3 scripts/unit_shift/shift_squareclasses.py > /tmp/r1-shift-squareclasses.json
sha256sum /tmp/r1-shift-squareclasses.json
~~~

The expected complete output hash is
0d22645fd580710edc5fc3d1940f8eec1a7622937acbae2e39fc8a4c156ea4ae.
The [summary certificate](../docs/certificates/r1-shift-squareclasses-summary.json)
records the exact finite domains and digest values.

## Limitations and next questions

The most useful new information is the exact small-prime
part of the shifted gaps, the absence of any shared rough
prime squared, and the way actual sharing is controlled
by the exact cofactor in (9). Rank becomes a finite
graph problem once the shared primes and square status
of private remainders are known. The all-subsets method
is exponential in the number of offsets and is used
only in the small finite replay; the graph method avoids
factoring large private remainders and is polynomial in
the number of offsets and arithmetic input size.

The empirical sparsity of Γ(n,1) suggests studying its
edge count using the inverse pairs ab=1 mod p and the
factorial residue 4n! mod p together. A proof of a stronger
asymptotic bound on this count is open. The rank bounds
alone do not force Q>1. A natural complementary question
is whether some subset of gaps must have a small
squarefree part, or whether independent information
about their global size and factorization can contradict
the roughness/rank requirements.

The exact gcd in (4) permits applying ordinary abc to
the normalized triple when desired, but a direct application
only yields a radical lower bound involving K_epsilon,
rad(QF/G_a²), and the height (m+a)/G_a. It does not
provide a numerical upper bound on K_epsilon or by itself
improve the explicit classification threshold of E1.
No stronger abc assumption is used or claimed.

Sources: standard Bertrand postulate (Mathlib
NumberTheory.Bertrand documentation, theorem on a prime between
a positive integer and its double); prime and nth-prime
asymptotics (NIST DLMF 27.2.3–4,
https://dlmf.nist.gov/27.2); local square criteria L135 as
in R1.13. The new arguments are elementary deductions,
not assertions of novelty. No independent hostile referee or
Lean build is available in this run. See the
[research record](../docs/research-R1-squareclasses-2026-12-09.md).

## Further continuation

[Character cores and auxiliary quartic sieve](R-shift-core-and-quartic-sieve.md), R1.29–R1.34, strengthen the rank bounds via local squarefree character conditions, prove cofactor-averaged graph sparsity, and give finite conditional full rank through n=1800. The fixed Q=1 asymptotic sparsity question remains open. The new written proofs await independent review.
