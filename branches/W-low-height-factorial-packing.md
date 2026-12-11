# Low-height factorial-root packing with variable multipliers

2026-12-11. Final continuation of research/side-uniform-sparse-support.
Evidence: author-checked written proof candidates; no independent hostile referee or pinned Lean build in this continuation. Unconditional throughout. No claim of publication priority.

## Scope and relation to previous work

Write F_n=n!, M_n=F_n/4 for n>=4. Let a positive integer m>1 satisfy

    m^2-1=q F_n,       q>=1.

Call the profile exact when gcd(q,F_n)=1. Thus m=2x+1 with x>=1, x(x+1)=q M_n. For a real Q>=1 let L_n(Q) count all these m with q<=Q, and L_n^*(Q) count just the exact ones. For a positive cap U(n), D_U(X) counts DISTINCT positive m>1 that occur at any 4<=n<=X with q<=U(n). E_U(X) counts pairs (n,m) with exact profiles, and P_U(X) counts all pairs. All these counts are finite for each finite X. No m=1 or q=0 is included.

The least-root reformulation and conditional abc scale are already R2.7–R2.10 and R3. The weighted sign method below is the same core packing inequality as C5.20–C5.22 on research/chatgpt-brown-packing-20261210-review2 (head ff6b3e76674c50564dffa4e6025de9e26424a664 at inspection). Compare that branch's weighted sliding windows and symmetric-gap packing. The H5 final gap-packing note at 3d31776c334f21d07691ca136bce9ae674185f59 counts individual coprime splits of the EXACT factorial product. Here the multiplier is unrestricted within a moving cap; multiplicity of the same root at different indices is a separate obstruction. The prime-power packing is also an elementary instance of Gallagher's larger sieve, P. X. Gallagher, Acta Arith. 18 (1971), 77–81, DOI 10.4064/aa-18-1-77-81. Publisher bibliographic page inspected; direct original PDF access failed. The proof below is self-contained apart from classical PNT and Stirling. No priority over the known larger sieve or the sibling sign-packing argument is asserted.

## W4.12 candidate: exact packing lemma, with parity refinement

Let M>1, with pairwise coprime full prime-power blocks b_p=p^e_p. Let Y be any finite set of DISTINCT integers satisfying M | y(y+1) and whose pairwise differences have square <= V, where V>0. Each block divides exactly one of y,y+1, so write s_p(y)=+1 or -1 according as y=0 or -1 mod b_p. Let A be a unitary divisor of M, a product of selected full blocks. Partition Y by signs on the selected blocks. Set W=log M, w=log A, delta=log(V/M), all logs natural. Every group of size t satisfies

    t(w-delta)<= W-delta.                         (1)

If A*M>V, this is an upper bound t<= (W-delta)/(w-delta). For a group of size t>=2, an exact log-free form is

    A^t M^(t-2) <= V^(t-1).                       (2)

Proof: the vector v_y=(sqrt(log b_p)*s_p(y)) has squared norm W. For distinct y,z, the same-sign product B divides the nonzero difference y-z; hence their dot product is 2 log B-W <= log V-W. In a group the selected coordinates all agree, so the squared norm of the sum of the t vectors is at least t^2 w and at most tW+t(t-1)delta. Divide by t for a nonempty group. A singleton satisfies the formula from w<=W. The empty case is trivial when the denominator is positive. No claim is made when w<=delta.

A stronger exact integer certificate uses

    P=t(t-1)/2, c=floor((t-1)^2/4),
    A^(2(P-c)) M^(2c) <= V^P.                     (3)

For each unselected block, splitting t elements into two classes yields at least c same-sign unordered pairs: min_{0<=j<=t} [j(j-1)/2+(t-j)(t-j-1)/2]=c. Each selected block divides every pair difference. Thus A^(P-c) M^c divides the absolute Vandermonde product of all distinct pair differences, which is <=V^(P/2). Squaring proves (3). For even t, (3) is equivalent to (2) after positive powers are taken. For odd t>=3, it retains the extra same-sign pair mass (strict improvement when A<M). No independence of sign vectors is assumed. V may be replaced by the actual squared diameter if available.

For factorial roots, every m>1 has x=(m-1)/2>=1. Orient to y=x if x is even and y=-x-1 otherwise. This is injective in positive m, preserves x(x+1)=y(y+1), and y contains the full 2-block. If all m^2<=V, any pair of oriented y has |y-z|<=sqrt(V): y lies between -(sqrt(V)+1)/2 and (sqrt(V)-1)/2. For a fixed A containing the 2-block, at most 2^(omega(A)-1) sign groups occur. Consequently if A*M>V,

    # distinct m <= 2^(omega(A)-1) *
                    (log M-log(V/M))/(log A-log(V/M)).    (4)

Use (4) only with an M that divides every x(x+1); this includes a common factorial anchor M_N for n>=N. Distinct m is essential.

## W4.13 candidate: same-index counts

Apply (4) at M=M_n and V=4QM_n+1. Then delta=log(4Q+1/M_n). For any prefix y>=2 let

    A_n(y)=product_{p<=min(y,n)} p^(v_p(n!)-2*[p=2]).

Formula (4) is an exact finite bound whenever A_n(y) M_n>4QM_n+1. A fixed finite prefix has

    log A_n(y)/n -> a(y)=sum_{p<=y} log p/(p-1).

This follows from Legendre's formula. The sum a(y) diverges, e.g. by the PNT estimate below. Thus for every fixed C>0, choose a fixed y with a(y)>C. For every Q<=exp(Cn), delta<=Cn+O(1), and (4) gives

    L_n(Q)=O_C(log n), uniformly in Q<=exp(Cn).    (5)

For Q<=n^C choose just the 2-block, since delta=o(n); in particular

    limsup L_n(n^C)/log n <= 1/log 2.              (6)

The following refined large-cap result is also unconditional. For fixed 0<theta<1,

    limsup_{n->infinity} [log(1+L_n(M_n^theta))*log n / n^theta]
        <= (log 2)/theta * exp(gamma-theta).      (7)

Here gamma is Euler's constant. To prove it, first record the precise prime-prefix mass. From classical PNT with error psi(t)=t+O(t/log^2 t), partial summation gives sum_{d<=y} Lambda(d)/d=log y+c+o(1), since the error integral converges. For h>0 Abel summation expresses -zeta'(1+h)/zeta(1+h) as h times the integral of this summatory function against t^(-1-h) dt. The log t term contributes 1/h, the constant c, and the o(1) contributes o(1) as h decreases to zero (split the integral at a fixed large cutoff). The Laurent expansion of zeta at 1 identifies c=-gamma. The terms with prime-power exponent>=2 converge absolutely, so completing them for primes p<=y changes the sum by o(1). Therefore

    sum_{p<=y} log p/(p-1) = log y-gamma+o(1).      (8)

Legendre's formula gives
    |v_p(n!)-n/(p-1)| <= log n/log p+2
for p<=n, by bounding the finite floor errors and the omitted geometric tail. Summing times log p over p<=y<=n yields O(pi(y) log n), plus O(1) from the normalization. For y=(1+eta) exp(gamma-theta) n^theta with fixed eta>0, this is o(n). Hence
    log A_n(y) = n*(theta log n-theta+log(1+eta)+o(1)).
By Stirling log M_n=n(log n-1)+O(log n), so at Q=M_n^theta the denominator in (4) is n*(log(1+eta)+o(1)), positive eventually. The group size is O_eta(log n). PNT pi(y)~y/log y gives (7) with an extra factor 1+eta; take eta decreasing to zero AFTER the limsup. No uniformity as theta approaches 0 or 1 is asserted. The theorem is only an upper bound and gives no existence or sharpness assertion.

## W4.14 candidate: multiplicity across indices

If m>1 occurs at indices i<j, then q_i=(j!/i!)*q_j. If the profile at i is exact and j>=i+2, one of i+1,i+2 is even and >2, so 2 divides q_i and F_i, a contradiction. If j=i+1 and i+1 is composite, a prime divisor of i+1 is <=i and divides q_i, again a contradiction. Thus for exact profiles each m occurs at most twice, at consecutive indices with the second prime. Sharp example m=71 occurs at n=6,7 with exact q=7,1. This includes arbitrary positive caps and requires no eventual threshold.

For ordinary q_i<=i^C with fixed C>0, (i+1)^(j-i)<=q_i<=i^C implies j-i<C. Thus each m occurs at at most ceil(C) indices under that cap. For C=0 at most one. By contrast, for an unrestricted exponential cap no bounded multiplicity was proved: the factorial growth argument only gives an O_C(i/log i) permitted span. Do not silently transfer a distinct-root count to a pair or index count without controlling multiplicity.

## W4.15 candidate: global cubic-log counts

For every fixed C>0,

    D_{exp(Cn)}(X) = O_C((1+log X)^3),
    E_{exp(Cn)}(X) = O_C((1+log X)^3),
    P_{n^C}(X)     = O_C((1+log X)^3).              (9)

Proof: take an integer anchor N and h=floor(N/log N). All roots from N<=n<=N+h satisfy M_N|y(y+1). Set V=exp(C(N+h)) (N+h)!+1. Then

    delta=log(V/M_N)
       <= C(N+h)+h log(N+h)+log 5
       <= (C+1+o(1)) N.

The first inequality follows from V/M_N=4 exp(C(N+h)) ((N+h)!/N!)+1/M_N. Choose a fixed finite prime prefix with a(y)>C+2. Legendre gives w/N=a(y)+o(1), so w-delta>=cN>0 eventually, while W<=N log N and delta>=0. Each group then has O_C(log N) distinct m by (4); the number of groups is a fixed constant. Cover each dyadic interval [Y,2Y) by consecutive integer windows of this length (the final window may be truncated). Anchors within the dyadic interval give steps h+1>=Y/(2 log Y) for sufficiently large Y; thus O(log Y) windows. This gives O_C(log^2 Y) distinct roots from a dyadic interval. Summing these upper bounds over dyadic intervals to X gives the first statement, including roots appearing in multiple windows because the sum is an upper bound. W4.14 gives the second statement, and since n^C<=exp(n) eventually, its polynomial multiplicity bound gives the third. Small initial indices contribute a finite constant. No abc or GRH. In particular the result extends R2.10's fixed-cofactor counting scope; the Brown-only count itself is not improved over the C branches.

Consequence: for every fixed C>0, at most O_C(log^3 X) indices <=X have an exact-profile least multiplier <=exp(Cn). Without exactness the analogous conclusion follows for polynomial multipliers. A statement that all sufficiently large n are excluded does not follow.

## W4.16 candidate: growing exponential caps and the critical prefix

For fixed real nu,b and n sufficiently large, put
    B(n)=log log n + nu log log log n + b,
    U(n)=exp(n B(n)).
Define the caps for n>=16 by this formula (smaller indices may be assigned any fixed finite positive caps). They are eventually >=1 and increasing because the derivative of nB(n) is eventually positive.

Then

    limsup_{X->infinity}
      log(1+E_U(X)) / [log X * (log log X)^(nu-1)]
       <= (log 2) exp(gamma+b).                   (10)

The same upper bound holds for D_U, without exactness. It is a statement about the count, not its asymptotic equality. In particular:
- nu<1: both counts are X^{o(1)} in the upper-bound sense.
- nu=1: E_U,D_U <= X^{kappa+o(1)} where kappa=(log 2)exp(gamma+b). If b< -gamma-log(log 2), then kappa<1, and only o(X) indices <=X admit an exact-profile root at this height.

Proof: fix d,eta>0. Use windows N<=n<=N+h, h=floor(d N/log N). Since B(N)=O(log log N) and h/N=O(1/log N), direct differentiation or the mean-value theorem gives
    delta/N <= (N+h) B(N+h)/N + h log(N+h)/N + log 5/N
             <= B(N)+d+o(1).
Here V=U(N+h)(N+h)!+1, using eventual monotonicity. Take
    y=exp(gamma+b+d+eta) log N * (log log N)^nu.
For fixed nu this grows and is <N; the Legendre error O(pi(y) log N)=o(N). By (8),
    log A_N(y)/N = B(N)+d+eta+o(1),
so the denominator in (4) is >=eta N/2 eventually. Thus each group has at most O_eta(log N) distinct roots. PNT yields
    pi(y)=(exp(gamma+b+d+eta)+o(1))
           log N*(log log N)^(nu-1).
The logarithm of the number of distinct roots in one window, with 1 added to allow an empty window, is at most
    ((log 2)exp(gamma+b+d+eta)+o(1)) log N*(log log N)^(nu-1).
The number of windows to X is O_d((1+log X)^2), via the same dyadic partition; the growing normalization is eventually increasing and dominates log log X. Multiplying the maximum upper count by the number of windows adds O(log log X) to its logarithm. Finite early windows are harmless. Apply W4.14 to exact pairs and let d and eta tend to zero after the limsup. This proves (10).

This use of a moving prefix is structurally related to H5's final growing-gap packing. The variable multiplier, exact-profile multiplicity lemma and density consequence here are different. The count D_U does not justify a count of all pairs or indices for a general growing cap without exactness.

## W4.17 candidate: exact computation

Run from repository root:

    python3 scripts/arithmetic/low_height_packing.py > /tmp/low-height-packing.json
    cmp /tmp/low-height-packing.json docs/data/low-height-packing.json

Two constructions of all canonical roots (incremental congruence merge and CRT idempotent subset sums using extended Euclid) agree at every n=4..48 on 182932 canonical roots; direct literal enumeration independently agrees through n=9. Legendre and trial factorization agree on all 45 full block lists. For each of 270 index/cap cases, height selection and exact quotient selection agree. Six caps: 1, n^4, 2^n, 2^(2n), 2^(4n), max(1,M_n/2^pi(n) rounded down), all clamped to M_n-1 so every possible x is canonical. Exact-profile gcd and next-digit divisibility agree for 80382 selected roots (counted with repetitions across caps). There are 11221 distinct exact roots across caps, 132 occur at two indices, and none more often; m=71 is the sharpness control. Maximum multiplicity under the clamped n^4 cap is two (the theorem allows four).

For 1038 window/cap cases (widths 0,1,2,4 within the domain) deduplicate roots, orient by the 2-block, and test every eligible prefix. 4771 prefixes, 24416 nonempty groups, 31 multiroot groups. All inequalities (2),(3) hold exactly; a direct Vandermonde product verifies every one of the 31 multiroot groups. Maximal group size two in this factorial census, so an independent synthetic odd-size control uses M=13440=128*3*5*7, A=128, y=0,384,1280. These satisfy the congruence and aligned prefix, with squared diameter <A*M. At the smaller hypothetical diameter 512 the Gram bound (2) would permit three but (3) forbids them. This is a nonfactorial control, not a claim of three Brown roots.

Exact code and report were executed and checked locally. The previous higher-power script was reconstructed byte-for-byte from the remote blob and re-executed; its complete output hash agrees with the earlier remote report. See final handoff for hashes. No floating-point comparisons are used in these certificates. Two arithmetic methods are not independent mathematical review. No new published search frontier is claimed.

## Boundaries and open question

The unconditional results here bound multiplicity and rarity, not the least positive representative at every n. Even Q=1 can leave a single hypothetical root, which a packing bound does not rule out. Under ordinary abc, the existing R2.9/R3.27 arguments already yield eventual stronger height restrictions; the present statements deliberately do not assume that hypothesis. The new contribution is a quantitative density-one result without abc, including growing exact-profile multiplier caps. The outstanding target remains an unconditional lower bound on the least representative that exceeds the Brown height for every n>=8, or a complete obstruction to that one representative. No claimed solution of Brocard.
