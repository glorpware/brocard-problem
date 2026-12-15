# H3 — Higher-order Laurent certificates and dyadic fixed divisors

Original branch finalized 2026-12-10 on research/H3-multistep-even-products.
Proof status updated on 2026-12-12. Continuation of
[H3.28–H3.35](H-centered-gap-extension.md). All conclusions here are
unconditional (no abc or announced theorem is assumed).

**Result:** all positive even lengths through 128 are classified, and
144, 160 and 192 are additionally excluded. This extension has 41 new
excluded lengths relative to H3.35. The finite work is replayable by
two distinct exact arithmetic paths using disjoint prime sets.
The strongest length-46 certificate checks only 32,377 starts and has no
tail candidates. The [coefficient proof](H-dyadic-coefficients.md) now gives H3.36
and H3.37 for all the stated lengths. The independent AI review covers
that proof. H3.39 and H3.40 passed independent proof review at integration.
See also the [count of starts and polynomial-time enumeration](H-counting-starts.md).

### H3.36 — Exact dyadic fixed divisor at powers of two

**Plain statement:** For L=2^r, r>=3, let b_0,...,b_(L-1) be any complete
residue system modulo L. Define the formal series with constant term one

$$
S_L(u)=\sqrt{\prod_{i=0}^{L-1}(1+b_i u)}=\sum_{j\ge0}s_j u^j.
$$

With m=L/2, every coefficient is in Z_2, v_2(s_m)=m-2, and
v_2(s_j)>=m-1 for j>m (v_2(0)=infinity). In particular for the consecutive
product polynomial square-root part Q_L,

$$
v_2(Q_L(a))=L/2-2\qquad(a\in\mathbb Z).
$$

**Proof idea:** The reviewed proof takes $h=1$ in [H3.44–45](H-dyadic-coefficients.md).
Reflection pairs the factors and reduces the number of residues by half.
Changes of representative preserve the scaled congruence. The weighted
tail estimate gives the extra bit because its minimum is positive at $h=1$.

Original proof for comparison. Pairing shifts congruent modulo four gives integral normalized
square-root unit series, as in H3.28, so the entire formal series is
integral. For the canonical residues 0,...,7, put

$$
R(u)=1+6u+7u^2+2u^3+4u^4.
$$

Direct polynomial multiplication gives R^2 congruent to
prod_(i=0)^7 (1+i u) modulo 16. Both R and S_8 are integral and have
constant one. Their squares coincide modulo two, and squaring is injective
in F_2[[u]], so S_8 congruent to R modulo two. Hence (S_8+R)/2 is an
integral unit. From (S_8-R)(S_8+R) divisible by 16, infer S_8 congruent
to R modulo eight.

Perturb any representative b by 8c. The multiplicative factor is

$$
\left(1+\frac{8cu}{1+bu}\right)^{1/2}
 \equiv 1+\frac{4cu}{1+bu}\pmod8.
$$

For binomial indices i>=2 the valuations of the omitted coefficients
are 2i-v_2(i!)>=3. The canonical S_8 modulo two is 1+u^2.
In F_2[[u]], (1+u^2)u/(1+bu) equals u+u^3 when b is even and u+u^2
when b is odd. Consequently perturbing any or all representatives changes
only degrees below four modulo eight (cross products of corrections vanish
modulo eight). Thus the degree-four coefficient is 4 modulo eight and
all higher coefficients are zero modulo eight. This proves the base.

Inductive step: write L=4n, with n>=4. The even b=2c and odd b=2d+1
subsets yield complete residue systems c,d modulo L/2. Their normalized
series have coefficients alpha_i,beta_j; each is integral, has valuation
n-2 at index n and valuation at least n-1 above n by induction. Exactly

$$
S_L(u)=S_c(2u)(1+u)^n S_d(2u/(1+u)).
$$

A contribution to degree q is

$$
2^{i+j}\alpha_i\beta_j
 [u^{q-i-j}\rbrack(1+u)^{n-j}.
$$

If j<=n, it can be nonzero only for i>=q-n (and i+j<=q).
For q=2n, the term i=n,j=0 has exact valuation 2n-2; all remaining
terms with j<=n have valuation at least 2n-1 by induction on alpha.
If j>n, the factor 2^j beta_j alone has valuation at least 2n,
and the coefficients of the negative binomial exponent are integers.
This proves exact valuation at q=2n. For q>2n the same argument gives
i>n whenever j<=n and the term is nonzero; every term has valuation at
least 2n-1. Thus the tail bound also propagates.

For b_i=a+i, coefficient s_m equals Q_L(a): replace X by X+a in the
Laurent expansion at infinity, whose negative powers cannot contribute
to the polynomial part. The added 1 in F does not affect that part.
The gcd over all starts therefore has valuation m-2, exactly; moreover
Q_L(a) congruent to 2^(m-2) modulo 2^(m-1) for every integer start.
The earlier gap compression can now use a uniform modulus 2^(m-2)
at every power of two, rather than computing the gcd. This does not
exclude all such lengths uniformly.

Lean: written induction, no formalized claim.

### H3.37 — General fixed-divisor formula

**Plain statement:** For a positive multiple k of eight, write k=2^r h with h odd and let
s_2(h) be its binary digit sum. For every integer start the valuation is

$$
v_2(Q_k(a))=k/2-3h+s_2(h)\quad\text{for all integers }a.
$$

**Proof idea:** Take the consecutive shifts in [H3.44](H-dyadic-coefficients.md).
Their residues occur exactly h times each. The scaled polynomial at
zero is odd by the coefficientwise congruence, giving the equality.
At r=3 this gives h+s_2(h), and at h=1 it recovers the midpoint in
H3.36. The proof does not assume that later coefficients all have
larger valuation. At k=56 one of them has smaller valuation.

[Reviewed written proof](../docs/research/2026-12-12-dyadic.md), no Lean declaration.

## H3.38 — Exact finite-difference verification of H3.37

For each k=8,16,...,1024 the centered computation verifies
Q_k(a)=2^e modulo 2^(e+1) for a=0,...,k/2, with
e=k/2-3h+s_2(h). Newton differences then give the congruence for every
integer a (including negative a, because integer binomial coefficients
are integral). The computation is exact, not sampling an unbounded
range of a. A second uncentered coefficient construction verifies the
same property for every k=8,16,...,1024. The common expectation is not
used in constructing coefficients, only to set the modulus and compare
the final value. Both algorithms guard the precision lost on each
division by two: at step j retain precision at least e+1+n-j with n
the polynomial-part degree in the chosen coordinate.

From the repository root run `python3 scripts/variants/fixed_divisor_check.py --stop 1024`. From `scripts/variants` run `python3 -c 'from fixed_divisor_uncentered import check; assert all(check(k) for k in range(8,1025,8))'`. Both passed for all 128 lengths in the integration review.

### H3.39 — Higher-order rational finite certificate

Plain statement: With S=(2a+k-1)^2, e=(k/2) mod 2, W=T^e Z and Y2=D^2 T^(2e) F, any integral multiplier M and integral nonconstant part H give r=M T^e(Z-D|y|)-H integer at a square. Let C be the constant Laurent part, V=MW-H-C, E=V^2-M^2Y2. On the tail require M and V positive, E nonzero, and deg E < deg V. Then the exact error r-C=E/(V+M sqrt(Y2)) admits rigorous leading-term or shifted-coefficient bounds and modular projection onto a finite interval.

Proof idea: Let k=2m>=6, e=m mod 2, n=(m+e)/2, T=2a+k-1 and S=T^2.
Define F=P_k+1, D the denominator of Q, Z=DQ,
W(S)=T^e Z(a), and Y_2(S)=D^2 T^(2e) F(a). Reflection makes W and Y_2
rational polynomials in S, of degrees n and 2n. For positive real starts
write Y=sqrt(Y_2)>0 and R(S)=W(S)-Y(S). Its expansion at infinity is
R(S)=sum_(j>=0) lambda_j S^(-j), with lambda_0=0 if e=0. At an integer
square R(S) is an integer; it equals T^e (Z-D|y|). No sign assumption
on R itself is needed.

Choose a nonzero integer polynomial q(S) of degree d, with positive
leading coefficient. Write the nonnegative-degree part of qR as
H_0(S)+C_0, with H_0(0)=0. Multiply q,H_0,C_0 by a positive integer c
so that M=cq and H=cH_0 are integral polynomials. C=cC_0 may remain
rational. Put

$$
V=MW-H-C,\qquad E=V^2-M^2Y_2.
$$

V is the polynomial part of M Y at infinity. Thus deg E<deg V.
Check the full polynomial identity, nonzero E, and M,V positive for
S>=S_0=(2A+k-1)^2. For every square at a>=A, the integer

$$
r=M(S)T^e(Z(a)-D|y|)-H(S)
$$

satisfies

$$
r-C=V-MY=\frac{E}{V+MY}.
$$

Two exact bounds are implemented.

A: for a polynomial p of degree N with positive leading coefficient,
let L(p)=p_N S_0^N-sum_(i<N)|p_i| S_0^i. If L(p)>0, p(S)>=
L(p)(S/S_0)^N>0 for S>=S_0. Check this for M,V. The strict degree
drop gives

$$
|r-C|< \frac{\sum_i|E_i|S_0^i}{L(V)}.
$$

Strictness comes from MY>0 (E nonzero as a polynomial, so the right
side is positive). A similar leading-term domination determines a
strict sign of E if available. Use a one-sided interval then; otherwise
use the two-sided interval. Both finite endpoints are converted using
exact floor and ceiling, excluding strict endpoints.

B: shift every polynomial by S_0, requiring strictly positive
coefficients of the shifted M and V. Write l=min(E_i/V_i),
h=max(E_i/V_i) for shifted coefficient ratios, padding E by zeros.
The ratio E/V is a weighted average of these ratios on S>=S_0;
l<=0<=h by the degree drop. Since V/(V+MY) is strictly between zero
and one, l<=r-C<=h, strictly when the corresponding endpoint is
nonzero. At a zero endpoint, require a strict sign via all E
coefficients weakly of that sign and a strictly signed constant;
otherwise keep the endpoint. This handles E having a root at S_0.

Every integer r in the certified tail interval must project modulo
each prime p into the image of

$$
M((2u+k-1)^2)(2u+k-1)^e(Z(u)-Dv)-H((2u+k-1)^2)
$$

over all u,v modulo p satisfying v^2=F(u) modulo p. This is simply
reduction of the actual pair (a,|y|); both roots must be included.
The interval may contain negative or extremely large integers;
Python phases the masks using exact offsets. If every tail position
is removed and every square surviving the start sieve is checked,
the union of the two domains covers all positive integer starts.
The algorithm refuses a complete verdict if a tail survivor remains.

Candidate discovery uses a weighted integer lattice with rows indexed
by multiplier coefficients. Its first coordinates are denominator-
cleared linear forms sum_i q_i lambda_(i+l), multiplied by powers of
S_0 to reflect their contribution to the error at the cutoff. The
remaining coordinates regularize individual q_i. Approximate
Gram–Schmidt/LLL is a heuristic only, not a proof oracle. All selected
multipliers are retained and independently verified; no LLL or
floating-point arithmetic is required at replay. The discovery
sources are archived in docs/research/h3-laurent-discovery.

### H3.40 — Arbitrary-order approximation and quadratic prefix plus roots

Plain statement: For each even k>=6 a weighted pigeonhole construction gives an effectively computable nonzero polynomial E_k with rational coefficients and degree O(k log k) such that every square solution at a>=32k^2 is a root of E_k((2a+k-1)^2). This is an existence and finite-candidate result, not a polynomial-time algorithm, not an exclusion of all tail roots, and not used by the numerical certificates.

Proof idea: For any even k>=6 there is an
explicitly computable nonzero rational polynomial E_k and a degree
parameter d=O(k log k) such that every integer-square solution with
a>=32 k^2 satisfies E_k((2a+k-1)^2)=0. In particular a finite prefix
of quadratic size plus O(k log k) real polynomial roots suffices
in principle. The coefficient search below is an existence/effective
construction; it is NOT a polynomial-time algorithm, not a
uniform exclusion, and not used for the finite results of H3.41.

Proof. In S, put

$$
p(u)=\prod_{i=1}^{m}(1-(2i-1)^2u)+4^m u^m,\quad
\sqrt{p(u)}=\sum_{j\ge0}s_j u^j.
$$

Then Y=(D/2^m) S^n sqrt(p(1/S)) for large positive S. Set R_0=4k^2.
On |u|<=1/R_0 the product has modulus at least (3/4)^m, while
the additive term is at most (4/R_0)^m<(3/4)^m. Thus p is nonzero
on that disk and the analytic square root normalized at zero exists
on a neighborhood of it. Its modulus is at most 2^m there, by
|p|<=(5/4)^m+(4/R_0)^m<=4^m. Cauchy's estimate gives
|s_j|<=2^m R_0^j. Hence for j>=0,
|lambda_j|<=L R_0^j with L=D R_0^n; the special zero coefficient
lambda_0 for e=0 satisfies the same bound.

The rational denominator of s_j divides 2^(2j) by expanding
sqrt(1+(p-1)) in binomial coefficients (each term's index at most j;
v_2(binomial(1/2,i))=-i-v_2(i!)). Consequently
c=2^(m+2(n+d)) clears all lambda_0,...,lambda_d. This factor clears
both the nonconstant and constant parts, so C,H,M are integral for
the following existence argument.

Fix an integer B>=2 and d>=1. Consider vectors of nonnegative integers
0<=q_i<=B^d R_0^(d-i), i=0,...,d. The number of vectors strictly
exceeds B^(d(d+1)) R_0^(d(d+1)/2). For each l=1,...,d partition
the range of the linear form L_l(q)=sum_i q_i lambda_(i+l) into
N_l=B^(2(d+1-l)) R_0^(d+1-l) equally sized intervals (assign boundary
points consistently). The range length is at most
(d+1)L B^d R_0^(d+l). The product of N_l equals the lower bound on
the vector count. Two distinct vectors occupy the same cell.
Subtract them to obtain a nonzero integer vector q with
|q_i|<=B^d R_0^(d-i) and

$$
|L_l(q)|\le(d+1)L B^{-d-2+2l}R_0^{2l-1},\quad 1\le l\le d.
$$

For l>d the trivial bound is (d+1)L B^d R_0^(d+l).
For S>=B^2 R_0^2, summing the first d terms and the geometric tail
proves

$$
|qR-H_0-C_0|
 \le (d+1)(d+2)L B^{-d-2}/R_0.
$$

In particular for fixed k and d the unweighted variant with
R_0 absorbed in constants gives O_(k,d)(B^(-d-2)) at S>=B^2
as B grows (increase the threshold by a fixed factor if needed).
For the uniform-in-k prefix choose B=16, choose d large enough that

$$
2^{m+2(n+d)}(d+1)(d+2)L16^{-d-2}/R_0<1.
$$

This explicit inequality terminates since 4/16<1. The denominator
bound D<=2^k and n<=k/2 imply one may take d=O(k log k).
At a>=32k^2, T>=16R_0, hence S>=B^2R_0^2. The integer r-C in H3.39
now has absolute value less than one, forcing r=C. This entails
E=V^2-M^2Y_2=0 without any sign assumption on M; even M(S)=0 is
covered by the equality. The polynomial E is not identically zero:
if it were, F would be a rational-function square after composing
S=(2a+k-1)^2 and dividing by D^2 T^(2e). A polynomial square in
Q(a) is a polynomial square in Q[a]. If F were Q_1^2 in Q[a], its
monic square root Q_1 would have degree m and (Q_1-1)(Q_1+1)=P_k.
The factors are monic with disjoint subsets of the simple roots
0,-1,...,-(k-1). At a=0 one factor vanishes, and the other has
absolute value 2. But the nonvanishing factor is a product of m
distinct positive integers, at least m!>=6, a contradiction.
Finally the Laurent remainder gives deg E<deg V<=n+d, hence at most
n+d-1 distinct roots. The map a -> S is injective on positive
starts. All roots and candidate starts can in principle be isolated
exactly, but their coefficient heights and the cost of constructing
the multiplier may be enormous.

Theoretical bound and proof are separate from the much smaller
heuristic multipliers in the finite certificates. No computational
complexity improvement beyond the stated candidate-domain theorem
is assumed. No result here rules out a=1 for unbounded k.

## H3.41 — New complete classifications

Two complete implementations exclude every positive start for
k=46,48,50,...,128 and k=144,160,192. The 42 even lengths from 46
through 128 include four rechecks (48,52,56,64); together with the
three higher lengths there are 41 new exclusions. Controls k=6,8,22
also completed, with only (a,|y|)=(2,71) at k=6.

Combining H3.7–H3.35 and these computations yields every positive
even length through 128. For k=2, a(a+1)+1 lies strictly between
a^2 and (a+1)^2 for a>=1; for k=4 the square identity holds for
all starts, y=+/- (a^2+3a+1). For k=6 only the stated solution.
Every other even k through 128 is excluded. Additional k=144,160,192
are excluded; the smallest unclassified even length here is 130.
This is not a classification of odd lengths or a solution of Brocard.

## H3.42 — Small exact certificate for length 46

A degree-24 integer multiplier at A=32378, retained in
docs/data/h3-laurent-length46-zero.json, yields zero candidate
integers in the tail interval by both exact coefficient bound methods.
Thus the entire infinite tail is excluded without any modular
tail scan. The two independent modular prefix checks have no
survivors among the 32377 starts. At closure a third direct check
also evaluated prod(range(a,a+46))+1 and its integer square root
at every one of these starts and found no squares.

The first higher-order certificate used A=1000000, degree 10,
with tail counts 4193 and 349 respectively. The old H3.31 cutoff
would have required about 2.1722e14 positions. The tighter certificate
reduces this to 32377, about 6.7 billion-fold fewer positions (not
a runtime claim).

## H3.43 — Reproduction and audit

The original 48 input rows and the extra length-46 row are preserved
in the nine JSON input files. Both arithmetic implementations
completed every row. At closure both entire methods were replayed
again against the retained canonical report SHA-256 digests, all
98 hashes matching. The common algebra digest also agrees between
the two constructions. Across the 49 inputs (including controls
and repeated k=46), there are 15,553,034,329 prefix positions per
method and 188,450,460 (A) or 20,288,959 (B) tail positions.
Totals are 15,741,484,789 and 15,573,323,288, respectively.
These count modular sieve positions, not individual factorials.
All final tail survivor lists are empty. The only genuine solution
among all prefix survivors is the length-six positive control.

A reconstructs centered normalized series and verifies their
original-coordinate integrality, then bounds with leading terms.
B reconstructs the original product and its rational polynomial
root independently, then constructs the polynomial part of the
multiplied square root and uses shifted coefficient bounds. A
enumerates square roots directly and products by multiplication;
B uses a recurrence for squared residues and Horner evaluation.
The base 72 primes for each method are disjoint at each input:
A starts above 2k, B above 1000+2k; if needed the respective
extra 72 primes start above 5000+2k and 8000+2k. A uses the earlier
64-bit word engine; B uses the independently implemented byte
engine. All phases and endpoints are computed exactly.

From the repository root, with Python and a C++17 compiler:

    g++ -O3 -march=native -std=c++17 -fopenmp scripts/variants/h3_centered_words.cpp -o /tmp/h3-words
    g++ -O3 -march=native -std=c++17 -fopenmp scripts/variants/h3_centered_bytes.cpp -o /tmp/h3-bytes
    OMP_NUM_THREADS=1 python scripts/variants/h3_laurent_replay.py --words /tmp/h3-words --bytes /tmp/h3-bytes --workers 4
    python scripts/variants/fixed_divisor_check.py --stop 1024
    python scripts/variants/fixed_divisor_uncentered.py

Individual batches may also be reproduced using h3_laurent_certificates.py
with the input filename, --method A or B, --engine and --output (fresh
path). Compare each JSON row's SHA-256 of UTF-8 bytes from
json.dumps(row,sort_keys=True,separators=(',',':')) with
docs/data/h3-laurent-verification-summary.json. The committed summary
contains exact A, multiplier degree, both tail counts, solutions, shared
algebra digest, and both full-report digests. The replay wrapper
reconstructs and verifies all full report fields through these digests.
Full raw reports are reproducible; scratch search logs, binaries,
intermediate trial multipliers and cache files are not tracked.

The following account records the original 10 December session. Its proof
writeups had no independent review then, and no new Lean theorem was built. A standalone
scalar Lean proof draft is included outside the generated project.
The Python/GCC runs used Python 3.13.5 and GCC 14.2.0. Pinned Lean,
parent workspace files, full checkout, Ruff and mypy were unavailable;
full repository CI was not executed. Exact sources and inputs are
preserved by verified Git blob identities. At that point H3.37 was still conjectural. The reviewed general proof
and status change are dated 12 December. The arithmetic work remains finite.
No world-priority claim is made. Literature attribution is inherited
from H3.22–H3.35 (Abe, Wada, Tengely–Ulas and related Runge methods).
No PR or merge to main is requested.

## Remaining research questions

* Use the exact gap image in H3.46–47 to reduce the remaining prefix.
* Obtain a practical uniformly small multiplier and exact tail-root
  isolation algorithm from H3.40, or prove a stronger no-root criterion.
* Formalize the rational certificates, dyadic induction and coverage
  in the pinned Lean environment; commission independent review.
* Transfer the method to genuinely varying length or small start,
  particularly a=1. The quadratic-prefix theorem leaves that case
  completely untouched, and extending fixed-length computations
  alone does not advance the global factorial search frontier.
