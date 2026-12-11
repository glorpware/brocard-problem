# T6 final continuation: artificial rank inflation for moving primes

Date: 2026-12-11. Parent: 6230ddb99c0460939e39de381811a6ff504516d2.
Branch: research/side-moving-prime-smooth-support.

Evidence: T6.16–T6.20 are written proof candidates awaiting an independent
hostile referee (registry status heuristic, not a probabilistic assumption).
T6.21 is a finite exact diagnostic (computed). No human review, Lean build,
axiom audit, new Brocard search range or publication priority is asserted.
The previous T6.1–T6.15 statements and evidence levels are unchanged.

## Scope and primary inputs

Let W=prod(q_i^b_i) for distinct rational primes q_i different from p,
integer exponents b_i not all zero, and B=max(2,max_i |b_i|).
The application is W=Y^2 for positive consecutive n-smooth X,Y,
Y>1, with a prescribed prime p|X and E=v_p(n!/4)<=v_p(X).
Put k=omega(Y), L=log n, s=log p and ell=log s. All logs are natural.

The gap at the previous closeout was that applying Stewart's difference-
of-powers theorem to the entire Y gives a factor log Y, rather than the
product of logarithms of the k supporting primes. The correct approach
uses his underlying many-logarithm estimate, preserving those prime bases.

External sources inspected this turn:
- C. L. Stewart, *On divisors of Lucas and Lehmer numbers*, Acta Mathematica
  211 (2013), 291–314, DOI 10.1007/s11511-013-0105-y.
  Author manuscript arXiv:1008.1274v1, https://arxiv.org/pdf/1008.1274 .
  Inspected and rendered manuscript pp.8–9 (Lemma 5 and its proof)
  and pp.11–12 (rank inflation and the rational case). The paper's
  Theorem 2 is the previously applied rank-one input, not the theorem
  being directly generalized here. No reconstruction of Yu's underlying
  long proof or journal typesetting comparison is claimed.
- J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions
  of prime numbers*, Illinois J. Math. 6 (1962), 64–94,
  DOI 10.1215/ijm/1255631807. Printed p.69, equation (3.13), visually
  checked in the original scan at https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf .
  For j>=6, the j-th prime P_j satisfies
  P_j<j(log j+loglog j). This gives an explicit auxiliary-prime bound,
  independent of any original primes. No GRH, abc or announced hypothesis
  enters this continuation. T6.2–T6.3 are inherited reviewed inputs.

### T6.16 Finite rank-padding inequality with the original heights retained

Plain statement: let p>=5 be prime and q_1,...,q_k be distinct primes
different from p, k>=1. For nonzero exponent vector b in Z^k,
put W=prod q_i^b_i, B=max(2,max_i |b_i|), s=log p.
For any integer R>=k, put a=R-k, M=log P_(R+1), and

    H=(prod_i log q_i) * (1+a M/log 2) * M^a,
    A=376 sqrt(R+1) (7e (p-1)/(p-2))^R (4+log(R+1)),
    J=max(p*(R/s)^R, exp(R)*s),
    F=max(log B, (27/5)*R*(R+1)).

Then v_p(W-1)<A*H*J*F. The bound is uniform in all q_i and b_i.
All quantities can be evaluated with the actual integer R and prime
P_(R+1); no asymptotic is needed in this finite statement.

Proof idea: reorder the original bases so b_1!=0. Choose the a smallest
primes t_j outside {p,q_1,...,q_k}. They exist and each is <=P_(R+1):
among the first R+1 primes at most k+1 are forbidden. Let T=prod t_j
(the empty product is 1), and set

    alpha_1=q_1/T, alpha_i=q_i (2<=i<=k),
    alpha_(k+j)=t_j, coefficient of t_j=b_1.

This leaves W exactly unchanged because the extra t_j factors cancel
the denominator T raised to b_1. All new rational bases are p-adic units.
Their multiplicative independence follows by taking valuations at q_i
in an alleged product relation, forcing the original coefficients zero,
then at t_j forcing the others zero. More strongly the integer valuation
matrix on the original and auxiliary primes is triangular by blocks,
with identity diagonal blocks and lower left first column -1. It has
determinant 1. The full-rank identity has no zero-denominator or
root-of-unity problem; W!=1 by original prime independence.

Apply Stewart Lemma 5 with number of logarithms R, field Q (degree,
ramification index and residue degree all 1). In the lemma's definition
of delta, either delta=1 or delta is a positive integer subgroup index;
in either case delta>=1. Thus p/delta<=p. The field-height factor
d^(R+2) log* d is 1 and the second term of the source maximum is
exp(R)*s. The lemma explicitly permits integer coefficients not all zero.
The shear additionally keeps all newly introduced coefficients nonzero.
No extra Kummer independence premise is imposed; we only discard the
possible improvement from delta>1. Substituting d=f=1 gives A,J,F
exactly as above, except replacing p/delta by p is a weakening.

The logarithmic height of a reduced rational x/y is log max(|x|,|y|).
Since gcd(q_1,T)=1, the height of alpha_1 is log max(q_1,T), at most
log q_1+aM. All other original heights are log q_i; each added height
is at most M. Therefore the full product of R heights is at most H.
This proves the bound, with the empty-padding case included.

Failure control: appending primes with nonzero exponents without
compensating the original base changes the integer and may change
its valuation (at p=5, 2^2-1 has valuation 0, but (2*3)^2-1 has
valuation 1). Applying Stewart Theorem 2 directly to the composite
base Y does not retain the product of small heights. Neither shortcut
is used here.

### T6.17 Explicit subexponential saving for slowly growing rank

Plain statement: put lambda=1/(7e^2), s=log p, ell=log s and
R=floor(lambda s/ell). For every prime p with ell>=10 and every
1<=k<=R, in the notation of T6.16,

    v_p(W-1) < 40000 s^5 p exp(-lambda s/ell)
                    (prod_i log q_i) log B.                     (A)

In particular for any fixed 0<c<lambda, the polynomial prefactor
can be absorbed, uniformly in all bases and exponents: for sufficiently
large p (effectively in c alone), the right side can be replaced by

    p exp(-c s/ell) (prod_i log q_i) log B.

The allowed k grows at least on the scale log p/loglog p. The onset
ell>=10 is explicit but enormous; no practical finite cutoff is claimed.

Proof idea: 1/52<lambda<1/50 (e between 2.7 and 2.72).
At ell>=10, exp(ell)/ell increases and the anchor e^10>6*52*10
ensures R>=5 and R>=lambda s/(2ell). We also have
R+1<=2lambda s/ell<=s. Rosser–Schoenfeld (3.13) gives

    P_(R+1)<(R+1)(log(R+1)+loglog(R+1))
           <=4lambda s < s.

Hence M<ell. The maximum J in T6.16 is its first term:
log(s/R)<=log(2ell/lambda)<ell, because 104ell<exp(ell)
at ell>=10 (ratio exp(ell)/ell increasing). Thus

    log(p*(R/s)^R) = s-R log(s/R) > (1-lambda)s,
    log(exp(R)*s) = R+ell <= lambda*s/ell+ell < (1-lambda)s,

using ell/s<=10/e^10<1/100. No hidden dependence on k or the bases
appears in choosing the larger term.

The padded height factor (1+(R-k)M/log 2) is <s, since
log 2>2/3, R M<=lambda s and s>=e^10.
Also M^(R-k)<=ell^R; 4+log(R+1)<s; sqrt(R+1)<=sqrt(s).
Since log B>=log 2>2/3 and R(R+1)<=s^2,

    max(log B,(27/5) R(R+1)) <= 10s^2 log B.

Multiplying these bounds in T6.16 yields

    v_p(W-1) < 3760 s^(9/2) p (prod_i log q_i) log B
       * [7e ((p-1)/(p-2)) R ell/s]^R.

By R ell/s<=lambda and 7e lambda=1/e, the last power is bounded
by exp(-R+R/(p-2))<=exp(1-R). Here R<=s<p-2 for p>=5.
Since R>=lambda s/ell-1, the last power is <=exp(2-lambda s/ell).
Now 3760e^2<40000 and s^(9/2)<=s^5 prove (A).
The polynomial factor is asymptotically negligible on scale s/ell.
For an explicit absorption threshold let ell>=max(10,43/(lambda-c)).
Then log 40000+5ell<7ell and
(lambda-c) exp(ell)/ell >=(lambda-c) ell^2/6 >7ell,
using exp(ell)>=ell^3/6. This verifies the stated effectiveness.

The choice lambda is motivated by maximizing -u log(7e u)
over 0<u<1/(7e), whose maximum occurs at u=1/(7e^2).
This is not an optimality claim for Stewart's method or the true
valuation bound. The proof only needs the particular chosen R.

### T6.18 Explicit height-free obstruction with inflated rank

Plain statement: retain the one-depth smooth-neighbour hypotheses
with n>=8, p|X, E=v_p(n!/4)<=v_p(X), k=omega(Y), L=log n,
s=log p. If log s>=10 and 1<=k<=floor(lambda s/log s), then

    n < 400000 p^2 L^(k+6) exp(-lambda s/log s),                (B)

and in particular

    k log L > L-2s+lambda s/log s-6log L-13.                   (C)

Proof idea: apply T6.17 to W=Y^2, b_i=2 v_qi(Y). Since
gcd(X,Y)=1, p is excluded from the bases, and v_p(X)<=v_p(W-1).
We know p<=n, hence s<=L and, by monotonicity of t/log t for t>e,
k<=lambda L/log L. The reviewed T6.2 height bound gives

    log B <= log(8 log Y)
           < 2log(32 C_k n^2 L^k)
           < 2(log 32+23k+2L+k log L) < 5L.

Here B=max(2,2max_i v_qi(Y)), log B<=log(8 log Y) because
log Y>=log 2 and 2/log 2<3. In the last bound, log L>=10,
23k<=0.046L, k log L<=0.02L, and log 32<0.01L.
The factor s^5 in (A) is at most L^5; product(log q_i)<=L^k.
Combining E>=n/(2p) (T6.2) with (A) proves (B).
Taking logs and using log 400000<13 gives (C).
All estimates are one-sided and retain arbitrary support of X.
No numerical bound on an abc constant is used.

### T6.19 Uniform support growth in the square-root transition window

Plain statement: along every unbounded eligible one-depth sequence,
for fixed real beta<lambda/4, if

    p <= sqrt(n) exp(beta log n/loglog n),

then

    liminf k (loglog n)^2 / log n >= lambda/2-2beta.            (D)

In particular, every fixed upper bound on k is eventually excluded
throughout this window; the same is true if k=o(log n/(loglog n)^2).
Equivalently, for each fixed K and c<1/(28e^2), eventually all eligible
configurations with k<=K have p>sqrt(n) exp(c log n/loglog n).
The same eventual assertion holds for a sequence of supports
k=o(log n/(loglog n)^2) along its unbounded indices. At p<=sqrt n
the support lower coefficient is lambda/2=1/(14e^2).

Proof idea: write L=log n, l=log L, s=log p. To prove the liminf,
it is enough to consider any subsequence on which k l^2/L is bounded.
Otherwise the assertion is immediate. On that subsequence k=O(L/l^2).
The previously reviewed T6.3 gives

    2s > L-k(l+23)-l-6 = L-O(L/l).

The assumed upper bound gives s<=L/2+beta L/l. Together these show
s/L->1/2 (and thus p tends to infinity). Consequently
R=floor(lambda s/log s)~lambda L/(2l), so k<=R eventually and
log s>=10. The hypotheses of (C) are then satisfied. Moreover

    s/log s = (1/2+o(1)) L/l,
    L-2s >= -2beta L/l.

Insert both estimates in (C), divide by L/l, and note that
(6l+13)/(L/l)->0. This proves (D), uniformly for all eligible
sequences at fixed beta. A sequence violating (D) would contain
the required bounded-ratio subsequence, so the proof does not
silently assume k is fixed. This also covers small prescribed
primes: a violating sequence would force p to grow by T6.3.
The conclusion does not apply to unrestricted p<=n, nor assert
sharpness at beta=lambda/4.

### T6.20 An explicit weaker support bound for p<=sqrt(n)

Plain statement: for every eligible configuration with loglog n>=14
and p<=sqrt(n),

    k > (lambda/4) log n/(loglog n)^2.

This is a fully specified (but impractically large) onset for a weaker
coefficient than T6.19. The statement is independent of any
uncomputed asymptotic threshold.

Proof idea: suppose k<=lambda L/(4 l^2), l=log L>=14.
Then k(l+23)<=lambda L (1+23/l)/(4l)<L/6,
and l+6<L/6 because exp(14)>6(14+6) and
exp(l)/(l+6) increases. By T6.3, s>L/3.
Since L>=exp(14) and exp(4)>3, this forces s>exp(10).
Also R>=lambda L/(3l)-1>=lambda L/(4l)>=k. The middle comparison
follows from lambda L/(12l)>6l+13>1, which at l=14 is verified by
exp(14)>52*12*14*(6*14+13) and lambda>1/52, and propagates since
exp(l)/(l(6l+13)) is increasing for l>=14. Thus (C) applies.
Because L-2s>=0 and s/log s>L/(3l),

    k l > lambda L/(3l)-6l-13 > lambda L/(4l),

a contradiction. Rank zero cannot occur here by T6.2.
The finite rational anchor checks for these scalar comparisons
are retained separately; the monotonicity arguments are the proof
of the tails.

### T6.21 Exact rank-padding algebra and scalar anchor audit (computed)

Plain statement: in a bounded diagnostic, two exact evaluation paths
agree on 55,584 valuation records across 1,476 padding structures.
There are 5,800 positive valuations, maximum 4; nine grouped rational
scalar anchors pass. The full row digest (compact JSON, SHA-256) is
d6672ac6630aea77b3d0f7b0c74f9f9ddd9d1d4fd9ffe211124748e42fadfe2a.

Proof idea: scripts/arithmetic/rank_padding_audit.py enumerates primes
5<=p<=31, k=1,2,3 subsets of the first six allowed primes up to 19,
0<=a<=3 extra primes, and every b_i in {-3,-1,1,3}.
The first path constructs rational numbers exactly via Fraction,
computes the full integer valuation matrix and its determinant via
rational elimination, checks height and auxiliary-prime bounds in
integer form, checks original and padded products are equal, and
counts the exact valuation of the reduced numerator of W-1.
The second path selects primes by trial division, uses modular inverses
and direct modular exponentiation (including negative exponents)
at successive p powers until W!=1, and checks padding before each
valuation decision. They agree on the full ordered row list; they
share the enumeration domain and are two methods in one author-written
script, not independent referees. The no-padding and naive-padding
failure controls are explicit. Rational bounds for e use nine terms
of the Taylor series and a geometric upper tail. These certify
the numerical anchors in T6.17 and T6.20, not the underlying theorem
or its asymptotic implications.

Executed under Python 3.13.5 (standard library only). Two completed
runs, compared byte for byte with cmp. Reproduce at repo root:

    python3 scripts/arithmetic/rank_padding_audit.py

The complete report is docs/data/moving-prime-support/rank_padding_audit.json.
SHA-256 script:
a4bca6de722c2b887bb74cbc189357ae5bf86a7b703c1691178fa5c7288e57cf
SHA-256 report:
24bf2c2dbf7b4f4ae17dac30f61657095638aabed293e2142ec4eba80c56adfb

## Author hostile self-check and remaining scope

- Original coefficient maximum: in the printed lemma both
  p^f/delta*(R/(f log p))^R and e^R f log p occur; neither is
  discarded before proving which is larger at the chosen rank.
  The factor (R+1)(5.4R+log d) is retained in the other maximum.
- Rank, p-adic units, rational degree and nonzero form checked by
  prime valuations. Multiplicative independence does not require the
  q_i to be small. The height change is confined to one original
  prime base, not to the entire product Y. The number of forbidden
  primes grows with k but is absorbed by R+1, not by a fixed-support
  prime-counting assertion.
- R, s, L and l are distinct variables. In particular the local
  exponent saving lambda s/log s becomes lambda/4, not lambda/2,
  in the exponent of the lower bound for p/sqrt(n); the second
  factor 1/2 comes from the p^2 comparison.
- The finite diagnostic does not prove the logarithmic-form estimate
  and its small p values do not satisfy the asymptotic threshold.
  The explicit inequality comes from the published lemma and
  written analysis, not extrapolation from those tests.
- No independent reviewer tool is available in this continuation.
  The Lean source RankPaddingCancellationDraft.lean proves only the
  elementary cancellation in a commutative group as an unbuilt
  draft; no Lean or Lake executable was found. It is not integrated
  into the generated Lean audit.
- The external workspace rules are not materialized here. The
  remote claim database and generated index projection are edited
  with the GitHub connector, preserving all existing rows.
  No full repository checker or full test suite is claimed.

The one-depth transition at sqrt(n) now has a positive support-growth
lower bound rather than merely a fixed-rank obstruction. It still does
not rule out p much closer to n. The Fermat counterfamily T6.7 proves
that unrestricted p cannot be covered by support growth. The gap
between the strengthened subpolynomial multiplier and a fixed power
n^epsilon is not closed. Nor does the bound improve R4.7 under its
much stronger exact-factorial-product hypothesis. The original
Brocard conjecture and a new direct exclusion interval remain open.
