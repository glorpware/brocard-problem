# Final Wilson continuation: uniform gap bounds and exact integral rank reduction

13 December 2026. Final continuation of the same branch from 62a6f54c0ae2219ef67d8a9b1fb8b9c260708253. Read together with [the gap-rank manuscript](2026-12-13-wilson-gap-rank.md) (WG1--WG7) and [the logarithmic budget](2026-12-13-wilson-smooth-density.md) (B3.73--80).

**Evidence status:** AI-authored written deductions WF1--WF5, pending independent review and registry integration. No human review, formal verification, or literature-priority claim. All WF results are unconditional, using the prime number theorem and, where indicated, published large-prime-factor results. The abc-dependent results of WG remain explicitly conditional. No new numerical search over Brocard indices or stronger announcement hypothesis is used.

## 1. Outcome

Let W_j=j!(j!+sigma_j) for independent choices of signs sigma_j in {-1,1}. Let V be the integer matrix whose column j records all prime valuations of W_j. Primitive rank means an integer left inverse for V; equivalently, every rational hth-power relation among the W_j has exponents divisible by h, for every integer h>=2.

The previous continuation asked for a uniform bound on gaps with no integer divisible by an old prime p>H in a block [N,N+H]. The following results give a partial positive answer and an exact structural reduction of what is left.

| Label | Result |
| --- | --- |
| WF1 | Uniform upper bound (1+o(1))H/log(N/H) on the length of a bad interval for sqrt(N)<=H<=N^(1-delta). |
| WF2 | Exact bound via the classical maximal smooth-run function F(H): every interval of 2F(H) increments is good if 2H<N. Known results improve the asymptotic order in WF1. |
| WF3 | Unconditional primitive rank at all sufficiently large starts, with H<=N^(18/19)/2 and s>=4 sqrt(N)(log N)^1.39, using Merikoski's theorem. |
| WF4 | The quotient of the old-prime row lattice is exactly the quotient for a smaller matrix on bad gaps, not just bounded in rank. |
| WF5 | A graph from primes exceeding H/2 and sqrt(N+H) determines the free and order-two parts of a partial quotient; in particular a sufficient condition for all-power independence without abc when square independence is known. |

These statements do not exclude individual Brown indices. The advance is in the auxiliary Wilson independence problem.

## 2. A uniform local prime-power budget (WF1)

Fix 0<delta<1/2. Throughout this section N tends to infinity through positive integers and H is an integer with

$$
\sqrt N\le H\le N^{1-\delta}.
$$

Call an interval I of L consecutive integers inside (N,N+H] *bad* if no member is divisible by a prime in (H,N]. Then uniformly in H and I,

$$
\boxed{L\le (1+o_\delta(1))\thinspace\frac{H}{\log(N/H)}.}       \tag{1}
$$

Here and below logs without subscripts are natural. The uniform error tends to zero for each fixed delta. The bound is about the particular near-N regime, and is not a literature-priority claim for smooth runs.

**Proof.** If L<H/(log N)^2 then (1) holds with room to spare. Otherwise L tends to infinity uniformly. Because N+H<2N, a composite integer in I that has a prime factor exceeding H must have such a factor at most (N+H)/2<N; this is impossible in a bad interval. Thus all composite members are H-smooth. The only nonsmooth members can be primes greater than N.

There are o(L) primes in I uniformly. Indeed, for any fixed finite set of primes, all sufficiently large prime integers avoid every divisible residue class for that set. The Chinese remainder theorem bounds their number in I by L times the product of (1-1/p) plus an error bounded in terms of that fixed set alone. Take the large-N limit first, then enlarge the set of primes; the product tends to zero.

Put

$$
S(I,H)=\sum_{n\in I}\sum_{p\le H}v_p(n)\log p.
$$

Smoothness of the composite members gives

$$
S(I,H)\ge (L-o(L))\log N.                                  \tag{2}
$$

We bound S from above more sharply than by allowing a separate error log N for every prime. Write it as the sum over prime powers p^a, weighted by log p. For a=1, the count of multiples in I is at most L/p+1, so the prime number theorem, partial summation, and H>=sqrt N give

$$
S_1\le L\sum_{p\le H}\frac{\log p}{p}+\sum_{p\le H}\log p
=L(\log H+o(\log N))+(1+o(1))H.                           \tag{3}
$$

All asymptotics here are uniform as H varies within its stated range.

For a>=2 separate primes at Y=sqrt(N)/(log N)^2. For p<=Y, the main terms of the multiples count contribute at most

$$
L\sum_p\frac{\log p}{p(p-1)}=O(L),
$$

and rounding errors are bounded by pi(Y)log(2N)=O(Y)=o(H). For p>Y one has p^3>2N for sufficiently large N, so only squares can occur. Write each multiple of such a square as n=p^2 m, where 1<=m<=2N/Y^2=2(log N)^4. If the interval has real left endpoint A>=N and right endpoint A+L, for a given m the allowable real p lie in an interval of length

$$
\sqrt{(A+L)/m}-\sqrt{A/m}
\le \frac{L}{2\sqrt{mN}}.
$$

The number of possible integer p is at most one plus this length, irrespective of primality. Summing over m shows that the total number of these square incidences is

$$
O((\log N)^4+ L(\log N)^2/\sqrt N).
$$

Each has weight at most log(2N). Because L<=H and H>=sqrt N, the resulting contribution is o(H). Together with (3) this gives

$$
S(I,H)\le L(\log H+o(\log N))+(1+o(1))H.                  \tag{4}
$$

Combine (2) and (4):

$$
L(\log(N/H)-o(\log N))\le (1+o(1))H.
$$

Since log(N/H)>=delta log N, division proves (1). Endpoints, the prime count, and the square-power estimates have all been handled uniformly, including the shortest lengths that need consideration. QED.

**Rank consequence.** Under the other hypotheses of WG1, notably H^2>N+H and the common prime q, a family of minimum spacing

$$
s\ge(1+\eta)H/\log(N/H),\qquad \eta>0\text{ fixed},
$$

has every gap good for large N. The suffix-row construction in WG1 gives an integer left inverse using only primes <=N. For H~c sqrt(N) with c>1, the spacing condition is of order sqrt(N)/log N, strictly below the exponent 21/40 prime-gap threshold from B3.53. This resolves the explicitly requested weaker milestone at square-root width; it does not cover all families in the wider natural scaling H~sqrt(sN) for arbitrary growing s.

## 3. The precise connection to maximal smooth runs (WF2)

For a positive integer y>=2, let F(y) be the least integer L such that every L consecutive integers, all greater than y, contain an integer having a prime divisor greater than y. (Existence follows, for instance, from Sylvester--Schur.) This is the classical maximal smooth-run problem, now catalogued as [Erdos problem 961](https://www.erdosproblems.com/961). The maximal possible length of an all-y-smooth run above y is F(y)-1.

Here is an exact transfer avoiding a possible false inference from a prime >N.

**Claim.** For 2H<N, every subinterval of 2F(H) consecutive integers in (N,N+H] contains a composite integer with a prime divisor in (H,N]. Hence a bad interval in this block has length at most 2F(H)-1.

**Proof.** The subinterval contains exactly F(H) even integers. Their halves are consecutive integers greater than N/2>H. By the definition of F(H), one half m has a prime divisor p>H. Since m< N, p<=m<N, and 2m belongs to the original subinterval. Thus 2m supplies the required composite. QED.

The published survey A. Hildebrand and G. Tenenbaum, *Integers without large prime factors*, JTNB 5 (1993), 411--484, section 7, p. 466, [PDF](https://www.numdam.org/article/JTNB_1993__5_2_411_0.pdf#page=57), records the classical estimate due to Shorey (with related work of Ramachandra--Shorey and Jutila)

$$
F(y)\ll \frac{y\log\log\log y}{\log y\thinspace\log\log y}.
$$

The possible one-unit difference between maximal run length and F(y) is immaterial. The survey page was read, including the formula in the original scan. The original Shorey proof was not independently reconstructed here; this is an explicitly attributed published input through the survey. The original Ramachandra and Shorey journal pages were located, but the full texts were not successfully retrieved via their publisher download links. The estimate is also recorded by the Erdos Problems catalogue; no claim that this is an exhaustive current literature review is made.

Combining the published estimate with the exact transfer gives

$$
G_N(H)\ll \frac{H\log\log\log H}{\log H\thinspace\log\log H}
\quad(2H<N),                                                \tag{5}
$$

where G_N(H) is the maximum length of a bad subinterval (zero if none). This improves the order of (1) when H is in its polynomial regime; (1) remains a direct proof with an explicit asymptotic coefficient using only the prime number theorem. Under WG1, any s>G_N(H) suffices for primitive rank. For example s divided by the right-hand order in (5) tending to infinity suffices with no numerical value for the implied constant.

The transfer also identifies a precise obstruction to claiming a stronger result based on maximal smooth runs. A conjectural polylogarithmic bound on F(H) would imply primitive rank for families with polylogarithmic spacing in sublinear blocks (assuming H^2>N+H). But that is an open number-theoretic problem, not a deduction from mean smoothness. We do not assume it.

## 4. Wider blocks from a published short-interval theorem (WF3)

**Published input.** J. Merikoski, *Large prime factors on short intervals*, Math. Proc. Cambridge Philos. Soc. 170 (2021), 1--50, [DOI 10.1017/S0305004119000306](https://doi.org/10.1017/S0305004119000306), [arXiv:1805.05123v1, Theorem 1, p. 2](https://arxiv.org/pdf/1805.05123#page=2), proves that for all sufficiently large real x, some integer in

$$
[x,x+\sqrt x(\log x)^{1.39}]
$$

has a prime divisor exceeding x^(18/19). The arXiv theorem uses exponent beta+epsilon, beta=1.388..., which yields the displayed 1.39; the abstract and the published journal abstract give this specialization. Both primary pages of the preprint were read, together with the published abstract. No conjectural improvement of this theorem is needed. In particular this is not a claim about the existence of a prime in the same interval.

**Theorem (WF3).** For all sufficiently large integer N, for every integer H and s satisfying

$$
0\le H\le \tfrac12 N^{18/19},\qquad
s\ge4\sqrt N(\log N)^{1.39},
$$

and every set of indices in [N,N+H] with minimum spacing >=s, the signed rows W_j have primitive valuation rank, using primes <=N alone. Uniform in the signs, modulus, width, and family; no abc, GRH, or other unproved hypothesis.

**Proof.** For one row a prime q between (N+H)/2 and N has valuation one by the prime number theorem (H=o(N)); the empty family is trivial. If there are at least two rows then H>=s, and therefore H^2>N+H for large N. Thus WG1 applies.

Let consecutive selected indices be a<b. Set x=a/2+1. By Merikoski choose m in the indicated short interval and p|m with p>x^(18/19). Then a<2m, and

$$
2m\le a+2+2\sqrt x(\log x)^{1.39}<a+4\sqrt N(\log N)^{1.39}\le b
$$

for all sufficiently large N. The strict inequality follows uniformly from x<=N+1 and N->infinity. Moreover

$$
p>x^{18/19}>(N/2)^{18/19}>\tfrac12N^{18/19}\ge H,
\quad p\le m\le b/2\le(N+H)/2<N.
$$

Thus 2m is a good increment and the gap is good. Every gap has such a witness, so WG1 supplies the integer left inverse. No assumption on the distribution of the witnesses across different gaps is required: p>H makes it impossible for the same prime to divide two distinct increments. QED.

**Comparison and example.** The earlier B3.53 primitive-rank theorem using prime gaps works for spacing >=4N^(21/40) in a fixed multiplicative block [N,bN] with 1<b<2. The new spacing 4 sqrt(N)(log N)^1.39 is o(N^(21/40)); the trade-off is a sublinear width cap. For instance take s=ceil(4 sqrt(N)(log N)^1.39) and H=floor(N^(18/19)/2). Then H/s is asymptotic to N^(17/38)/(8(log N)^1.39), and H/sqrt(sN) tends to infinity with order N^(15/76)/(log N)^0.695. Both conclusions are uniform in starts, unlike WG5. These exponents are algebraic consequences of the stated scales, not asymptotics for the number of relations. The theorem does not settle s=N^alpha with alpha<1/2 at H~sqrt(sN).

## 5. Exact compression of old-prime rows (WF4)

We return to the finite hypotheses of WG1: H<N, H^2>N+H, and a prime q with (N+H)/2<q<=N; take N+H>4. Let N<=j_1<...<j_k<=N+H and define

$$
P_i=\prod_{j_i<n\le j_{i+1}} n,\quad 1\le i<k.
$$

Let L_old be the subgroup of Z^k generated by valuation rows for p<=N. Write B for the bad gaps (as in WG1), b=|B|, and define the integer matrix M with columns i in B and rows p<=H prime, by M_{p,i}=v_p(P_i). Write L(M) for its row subgroup in Z^b. Then there is an integral isomorphism

$$
\boxed{\mathbb Z^k/L_{\rm old}\ \simeq\ \mathbb Z^b/L(M).}   \tag{6}
$$

**Proof.** Apply the unimodular column transformation which preserves the first column and replaces subsequent columns by original consecutive differences, i.e. transforms a row (r_1,...,r_k) into (r_1,r_2-r_1,...,r_k-r_{k-1}). For p<=N the signed shifted factor is a p-adic unit, so the transformed row is

$$
(v_p(j_1!),v_p(P_1),\ldots,v_p(P_{k-1})).
$$

The q-row is (1,0,...,0). Subtract multiples of it to clear the first coordinate in all other rows. For each good gap, a witnessing p>H has exactly one multiple in the whole increment interval and that multiple has valuation one. Its transformed row after clearing the first coordinate is precisely a unit coordinate in that gap. All rows with H<p<=N are either zero or such a unit coordinate: they have at most one multiple in the block. Clear every good coordinate by these unit rows. The remaining rows on bad coordinates are exactly M. The operations split off k-b independent unit coordinates and establish (6). For k=1 the quotient is zero; the same argument has no gap columns. QED.

**Consequences.** Over any field K the exact rank is k-b+rank_K(M). Over Z/hZ the modular kernel of the old-prime matrix is isomorphic to the kernel of M on the bad gap coordinates. One can see the coordinates without the column transform: the all-ones row forces sum e_j=0, and the bad coordinates are the tails t_i=sum_{l>i}e_l; the old-prime equations are sum_i v_p(P_i)t_i=0. The inverse is e_i=t_{i-1}-t_i with t_0=t_k=0 and good tails zero. Thus (6) retains every old-prime restriction, not only the suffix rows. In particular the nonunit Smith factors of L_old (and its free quotient rank) are exactly those of L(M). Large primes p>N in the full matrix can reduce the quotient further, but (6) alone does not tell us by how much.

## 6. The two-multiple graph and its integral quotient (WF5)

The next reduction uses some of the rows of M; it is deliberately an upper bound on the obstruction from all old primes, not an equality with the full quotient in (6).

Take primes in the band

$$
\max(H/2,\sqrt{N+H})<p\le H.
$$

It can be empty. Because p>H/2 and p^2>N+H, at most two distinct increments in the whole block are divisible by p, each to exponent one. After dropping the good gap coordinates as in WF4, such a row of M is zero, a unit vector e_i, a sum e_i+e_j for distinct bad gaps, or 2e_i. Build a finite undirected graph with vertex set B:
- a row e_i marks vertex i as anchored;
- a row e_i+e_j inserts an edge between i and j;
- a row 2e_i inserts a loop at i.

Ignore zero rows and duplicate edges or marks. Include isolated vertices. Let u be the number of connected components which have no anchor and are bipartite (no loops); let v be the number which have no anchor and are nonbipartite (including loops). Let L_graph be the span of these band rows in Z^b. Then

$$
\boxed{\mathbb Z^b/L_{\rm graph}\ \simeq\space
       \mathbb Z^u\oplus(\mathbb Z/2\mathbb Z)^v.}          \tag{7}
$$

**Proof.** The rows are supported on their components, so work one component at a time. In its quotient, an edge gives e_j=-e_i. Along any path all generators equal plus or minus the class of a chosen root. Thus the quotient is cyclic. An anchor kills the class of the root and hence the whole component. In an unanchored bipartite component, give the root and its side sign +1 and the other side sign -1. The homomorphism to Z sending each e_i to its sign kills every relation row and takes the root to 1. It proves that the cyclic quotient is Z, including an isolated unanchored vertex. In an unanchored nonbipartite component an odd closed walk (or loop) forces e_root=-e_root, so the class is killed by 2. The map sending every e_i to 1 modulo 2 kills every edge and loop, proving it is nonzero and that the quotient is exactly Z/2. Sum the quotients to obtain (7). QED.

There is a corresponding exact modular description for these rows. For h>=2, the system on bad tails has h^u gcd(2,h)^v solutions: on an anchored component all tails vanish; on an unanchored bipartite component the root tail is arbitrary and signs alternate; on a nonbipartite unanchored component it may be any element killed by 2. This follows either directly from the path relations or by identifying modular solutions with homomorphisms from (7) to Z/hZ.

Because L_graph is contained in L(M), (6) and (7) show that the full old-prime quotient is a quotient of Z^u plus v order-two cyclic groups. In particular:
1. The rank defect of the old-prime matrix over every odd prime field and over Q is at most u; over F_2 it is at most u+v.
2. If u=0, all odd-power relations among W_j are trivial without any use of abc or of shifted-factor primes. This follows because homomorphisms from a group killed by 2 to Z/hZ are zero for odd h.
3. If u=0 and square independence is established separately for the given family (e.g. the range of B3.76 or B3.54), the full matrix has an integer left inverse. Indeed there is no kernel modulo 2 by square independence and none modulo any odd prime by (7). The maximal-minor Bezout argument in WG3 then gives an integral inverse. This is an unconditional criterion, not an assertion that u=0 holds uniformly.
4. If u=v=0, the old-prime rows alone give an integer left inverse. A sufficient graph condition is that every component contains an anchor.

The factor 2 and the distinction between bipartite and nonbipartite are indispensable. A single unanchored edge with relation e_1+e_2 has a free quotient, while a triangle has quotient of order 2, not 1. A loop on an otherwise isolated vertex gives the same order-two quotient. These are algebraic examples, not claims that specified factorial gaps realize the graphs. Omitting a loop or replacing a row 2e_i by e_i would falsely infer primitive rank.

## 7. Final audit and boundaries

The previous WG1--WG7 note was reread and its dependencies checked as follows. This is a same-author proof audit, not an independent review.

- WG1: the prime q has valuation one in every column; its square exceeds N+H when N+H>4. The new note explicitly adds this harmless finite condition for the exact quotient. A good prime p>H contributes only one occurrence of exponent one. The endpoint-support bound and the minor argument are correct over arbitrary modulus. WF4 sharpens the old-prime part.
- WG2: on a violating subsequence d=lim log(s)/log(H)<=6/7 for s<=N^(3/4); beta=2-d. The cutoff t<(1+d)/2 makes the selected shift average possible because H^(2t) log H=o(Hs). The count of changed positions is O(D(H/s+1)); M>=eta H and D=o(s) make its normalized contribution o(1). The ratio (1-t)/(beta-t) tends to 1/3 at the stated endpoint. The dependence on eta and the need to take the subsequence before t approaches the endpoint are retained.
- WG3--4: simple prime mass from ordinary abc is asymptotic to j log j for the shifted factors, and the gcd argument removes at most the summed distance budget times log(N+H) plus lower-order terms. The median bound uses support endpoints of bad gaps rather than all indices. The conditional c<sqrt(6) threshold is for growing spacing; the fixed-spacing c<sqrt(10000/2211) and s=1 c<sqrt(40000/8669) thresholds are for primitive rank, not improvements over every previous square-only constant. The two large-s ranges invoke the existing B3.53 integer inverse, not the sublinear averaging proof at H~N. No numerical abc constant is assumed.
- WG5--7: re-opened Matomaki--Radziwill, *Multiplicative functions in short intervals*, Annals 183 (2016), [Theorem 1, pp. 1015--1016](https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p06-p.pdf#page=1). Verified the stated exceptional-set exponents, absolute constants, and uniformity in the multiplicative function on both scanned pages. The proof uses a larger fixed-at-X smoothness threshold y, and a composite nonsmooth witness is necessary. The disjoint one-sided interval selection counts starts uniformly over widths without a union bound over widths. The O(X R_X L_X) bound is informative only when R_X L_X tends to zero. The claimed log-power example uses kappa<1/100 for exactly this reason.
- WF1: the factor-of-two loss from naively charging every high prime-power rounding error is avoided by counting squares with small cofactor m. Terms a>=3 vanish for p>Y. No prime short-interval theorem is needed.
- WF2--3: the even dilation is necessary to guarantee a prime <=N rather than a bare prime in the increment interval. The published theorem is invoked in its stated all-x form at x=a/2+1, not with x=N or a varying exponent. The source's asymptotic threshold is not explicit here.
- WF4--5: column differences use the original columns simultaneously (a unimodular operation), and clearing uses only unit rows. Exact graph classification is for L_graph, not all of M. The lower band can only reduce the quotient further; the shifted-factor primes can reduce it further still. No statistical assertion about u or v follows.

The remaining problem is now sharply delimited: characterize or bound the quotient in (6) on the scale H~sqrt(sN) for s much smaller than sqrt(N), or prove that the relevant graph has no unanchored bipartite components and use independent square tests. Neither maximal smooth-run bounds nor Merikoski's theorem currently invoked cover that regime in full. The global polylogarithmic smooth-run question is itself open in the cited catalogue. Finally, even an all-power independence theorem for every such fixed family would not give a pointwise Brocard exclusion: the prime-character distribution statement fixes a family before the prime limit and needs a first-prime or a moving-index theorem to address prescribed indices.

## 8. Branch closeout

The research line is complete for this delivery: the first branch commit contains B3.73--80 and independently reviewed proof/finite evidence as recorded there; the second contains seven locally labelled WG proof candidates; this final continuation contains the five WF results. The latter twelve labels are local and remain pending independent review. Shared claims.sql and generated index files were not edited in the last two commits, because main advanced and other web research branches exist. The integrator should allocate IDs and review the full deductions rather than silently promoting their status.

At this pass main was 5cd33a380926705e083a3addbebe7515b05ac389. The two separate unmerged branches concern A6.109 (period/support) and E2.12 (arithmetic geometry); neither touches the Wilson manuscripts. No merge or force-push is requested. The previous commit's shared registry changes remain part of this branch history; any conflicts with live main should be resolved by the integrator.

The pinned Lean 4.24.0 / Mathlib environment and parent workspace instructions are still absent. The accompanying [standalone algebraic draft](../../lean/drafts/WilsonGapGraph.lean) is uncompiled and outside the registered import tree. It checks no analytic result; no Lean build, axiom audit, independent referee, or full repository test suite was run in this final pass. No new finite search or experiments were undertaken. The mathematical proofs are written for review, not asserted as machine-verified.

**Final status:** substantial progress on the selected Wilson-independence research line, including a uniform all-power regime with smaller spacings than the earlier prime-gap route, explicit limits and exact quotient structure. The Brocard--Ramanujan conjecture remains open.
