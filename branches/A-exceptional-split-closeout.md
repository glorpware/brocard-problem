# Exceptional signed offsets: effective class-number cutoff and split-prime residue sieve

Final continuation, 2026-12-11. Parent 1700bdc90b4e52ae161a7698ce3f7fb41ad279fb. This note completes the current exploration, not the Brocard classification. The elementary deductions are author-checked written proofs, not independently refereed. The effective class-number deduction uses the stated theorem in Watkins's 2021 author preprint; its underlying numerical analytic computations have not been independently audited. No abc, GRH or zero-free-region conjecture is used in the stated deduction.

Throughout use the setup and H of [the preceding note](A-exceptional-upper-strip.md): p>=17 prime, p=5 or 7 mod 8, B=p+2 squarefree with every prime divisor q satisfying (2/q)=1, M=p+1, d=pB=M^2-1, D=4d fundamental, B<=n<2p, g=2M-n. H means there is no odd prime q<=n with both (-p/q)=(-B/q)=-1. Every actual close lower-square configuration at n>=32 satisfies these hypotheses by A10.15, A10.95 and the companion valuation argument. The claims below use the proposed A10.105--111 identifiers, still pending registration. The new identifiers A10.112--117 are likewise proposed.

## A10.112: external analytic input and exact statement

Mark Watkins, *Class number problems for real quadratic fields with small fundamental unit*, author version dated 23 February 2021, [PDF](https://magma.maths.usyd.edu.au/~watkins/papers/ALTMERGE15.pdf). For D the absolute fundamental discriminant, chi the associated primitive quadratic character:

- Theorem 10.3.2, equation (3), stated on printed p. 2 and proved in section 10.3: for D>=4*pi^2*exp(10^7),
  sqrt(D) L(1,chi) >= min(10^1000 log D, (log D)^3/10^13) * product_{r|D prime} (1-floor(2 sqrt(r))/(r+1)).
- Proposition 12.3.1, printed p. 2, section 12.3 (printed p. 51 onward): for 1000<=log D<=10^8, sqrt(D) L(1,chi)>=100 log D.

The floor in the first product is essential to the numerical use here; it was checked in the PDF page image rather than the text extraction, which sometimes renders the brackets as absolute-value bars. Printed pp. 1--2, the text of the two theorem statements and the convention D=|Delta| were inspected. The author's argument uses explicit analytic calculations for elliptic curves and auxiliary Dirichlet L-functions, not a hypothesis of analytic rank five. Only the weakened high-range coefficient 1000, rather than 10^1000, is needed here. We have not located a refereed final version or independently verified the lengthy analytic proof, the elliptic L-function computations, or the auxiliary character tables. Treat the deductions below as relying on these stated preprint estimates, not as a new verified external theorem. In particular do not promote A10.112 to published without the project's source/review gate.

The October 2026 Jaswal preprint on class-number classifications is not used: its cited zero-free hypothesis (H) is distinct from our absence-of-witness H and is conjectural. Lee's 2009 class-number-two theorem from the preceding note remains an abstract-only source inspection. The effective tail below does not need Lee.

## A10.113: effective removal of the small-class-number obstruction above an explicit bound

Claim (using the stated Watkins estimates): in the setup above, if k=omega(B)<=3 and there is no unramified odd split prime ell<=p in K=Q(sqrt(d)), then

  log D < 1000,  p < exp(500)/2 < 2^721.

In particular the semiprime residual h(K)=4 case identified in A10.109 has this explicit upper bound on p. For every p>=2^721 under the full setup and H, regardless of k, both

  g^3 > 8 M^2,   g^3 > 54 (n-M)^2

hold. This is an upper-strip exclusion, not an upper bound on all possible exceptional prime parameters. The cutoff is enormous, and the intervening finite range is not searched.

Proof. The preceding small-norm and ordinary ideal class argument (A10.107) gives h(K)=2^k when there is no split prime <=p. In particular h<=8. Since d=3 mod 4, O_K=Z[sqrt(d)]. A negative norm unit is impossible modulo 4: for y even x^2 would equal 3 mod 4; for y odd it would equal 2. For a positive norm-one unit greater than one the positive y coordinate is at least 1, and y=1 gives x=M. Thus the fundamental unit is exactly U=M+sqrt(d). Its square is strictly below 4M^2=D+4. Dirichlet's ordinary class-number formula is sqrt(D)L(1,chi)=2h log U. If log D>=1000, then

  sqrt(D)L(1,chi) < h log(D+4) < 8 log D + 32/D < 9 log D.

For 1000<=log D<=10^8 this contradicts Proposition 12.3.1 directly. For log D>=10^8 the domain of Theorem 10.3.2 holds and the minimum is at least 1000 log D. There are at most five distinct ramified rational primes: 2,p, and at most three primes dividing B. The factor at 2 in the floor product is exactly 1/3. Each companion prime is 1 or 7 mod 8, so the smallest is at least 7 and at most one is below 17. For r>=7 the factor is >1/3, since (r+1)^2>9r; for r>=17 it is >1/2, since (r+1)^2>16r. Here p>=17. Consequently the whole product is at least 1/(3*3*2^3)=1/72 (strictly larger in the present family). Omitting a factor less than one only improves it when k<3. The lower bound is at least (1000/72)log D>9 log D, again impossible. This covers the two ranges with overlap, not a missing intermediate range.

It follows that D=4p(p+2)<exp(1000), so p<exp(500)/2. The elementary series log 2=2*sum_{j>=0}1/((2j+1)3^(2j+1)), truncated after four positive terms, gives 722 log 2>500, proving the integer cutoff 2^721. The exact rational margins are in the split census.

Now suppose p>=2^721. For k<=3, the contrapositive just proved supplies an odd unramified split prime ell<=p<=n. A10.106 then gives both cubic inequalities. For k>=4, A10.105's least companion divisor bound gives g+2>B^(1/k)+2B^(1-1/k). As all companion primes are >=7, B^(1/k)>=7; hence g>2B^(3/4). Since B>=4096, g^3>8B^(9/4)>=64B^2>54(n-M)^2 and >8M^2. This also handles arbitrarily many companion primes without any analytic estimate. This proves the claimed all-allocation tail. It leaves all configurations outside the cubic strip open.

Consequence for the preceding exception theorem: even if the possible Tatuzawa-exceptional prime exists and lies beyond the unevaluated threshold in A10.102, it cannot occur in this upper strip for p>=2^721, using the stated Watkins estimates. The exceptional parameter itself is not eliminated. Do not combine the numerical cutoff for h<=8 with the unevaluated analytic threshold in A10.99 as if they were a numerical bound for every Brown index.

## A10.114: exact necessary residue classes from split-prime inverses

Let q<p be any odd prime, and assume the full setup and H. Define T_q to be the positive odd integers strictly below q/2. For t,u in T_q, call {t,u} an admissible inverse pair if t*u=1 mod q, t!=u, and (2t/q)=1. The allowed residue set A_q for p is the union of:

1. All r in F_q with r(r+2) a nonsquare (nonzero character -1).
2. The single r=-2 if (2/q)=1.
3. For each admissible inverse pair, r=-(t+u)/2-1 mod q.

Then p mod q belongs to A_q. This is a necessary residue condition, not sufficiency for H, and it is not merely testing the quartic at q: the norm argument uses absence of witnesses at every prime <=n. Its exact cardinality is

  nu(q) = (q-1)/2 + 1_{(2/q)=1} + number of admissible inverse pairs
        <= (5q+1)/8.

Proof. The residue p=0 is impossible since q<p. The remaining zero of d modulo q is p=-2, covered by the companion requirement. If d is a nonzero square, the two nonzero solutions h of h(2M-h)=1 mod q are inverse residues in [1,q-1]. Neither is 1 (would imply p=0). Apply A10.106 with a=q: H implies (-p/q)=1 and both h are even, with (2Mh-h^2-1)/q>n>=M+1. Therefore h>q/2. Taking t=q-h_1, u=q-h_2 gives two distinct odd elements of T_q, inverse to one another. Modulo q, 2M=-(t+u); hence 2t(-p)=(t+1)^2. Since t+1 is nonzero modulo q, the condition (-p/q)=1 is precisely (2t/q)=1. Conversely each such pair determines one split residue, with its two inverse roots and the required parity and character; the stricter numerical quotient bound is intentionally not imposed in this residue-only set. Distinct unordered pairs yield distinct residues since t,u are roots of the same monic quadratic T^2+2(r+1)T+1. Neither self-inverse residue can contribute: -1 is outside T_q and 1 is the ramified case.

The number of inert residues is exactly (q-1)/2: (r+1-x)(r+1+x)=1 over F_q has q-1 pairs (r,x), with two zeros of d and two roots at each nonzero square value. Counting yields (q-3)/2 split residues and (q-1)/2 inert. Finally |T_q|=floor((q+1)/4), and at most (|T_q|-1)/2 distinct inverse pairs are available after deleting 1. This gives the cardinality upper bound, including q=3.

For any finite set of odd primes, CRT gives the exact density product nu(q)/q among integer residue classes, for p exceeding all those primes. This is not a density among actual Brocard configurations or primes. Every set A_q contains inert nonzero classes, so any fixed finite list of these restrictions, even supplemented by p=5 or 7 mod 8, admits infinitely many primes by Dirichlet's theorem. Such primes need not have an admissible companion; this limitation concerns the finite residue sieve alone.

## A10.115: independently implemented split-prime census

For all primes 17<=p<=10^6 satisfying p=5 or 7 mod 8 and squarefree B with every companion prime 1 or 7 mod 8, search odd split q<p up to 1000. At a split q, if (-p/q)=-1, it is directly a simultaneous witness. Otherwise choose each root h (or equivalently the largest representative x<M of each root of d). If h is odd, the norm quotient V(x)/q is below M; if h is even and that quotient is <=B, H is impossible. These decisions exclude H for *every* n>=B in the admissible factorial window. The certificate prime q itself need not be the ultimate raw witness, and no large norm factorization is required for verification of this implication.

Two independent arithmetic implementations agree on every row (SPF/Euler with h-polynomial enumeration versus byte sieve/trial factorization and explicit square-residue tables in the x-coordinate). At the requested range there are 7893 eligible p, including 810 satisfying the residual semiprime pattern p=5 mod 8, B=ab, a=7 mod 8, b=1 mod 8, (a/b)=-1. Every row has a split prime <=67 and every row has a certificate <=67. Counts by first successful certificate: 2585 raw, 5270 odd root, 38 size. Largest least split prime is 67, attained at p=74381; the largest least split prime in the 810 residual rows is 41 (attained at p=269141). Four rows show that testing only the least split prime is insufficient for the certificate scheme: p=397517,515621,631061,868487; a subsequent split prime gives a raw witness in each. The second row is itself residual semiprime-shaped. These are counterexamples to a first-split shortcut, not to the underlying H exclusion and not Brown solutions.

This computation is complementary to the earlier A10.93 raw witness scan through p=10^8, not an extension of that range. The finite split census also independently excludes every no-split residual field in its range, without using Watkins or Lee.

## A10.116: exact residue-set census

For all 167 odd primes q<=1000, reciprocal-pair enumeration and direct enumeration over all 75958 nonzero p residues give identical allowed sets. The total number of allowed split pairs over these q is 1155. The first prime permitting a split residue is q=31 (pair {7,9}, p=22 mod 31). The exact CRT fraction over the 18 odd primes through 67 is

  720135360000 / 307302878474086099 = approximately 2.3434058397885356e-6.

The fraction concerns only the residue constraints of A10.114 and includes neither the companion's actual factorization nor the stronger finite-size quotient inequality.

## A10.117: Lean draft

The small identity 2t(-p)=(t+1)^2 under tu=1 and 2(p+1)=-(t+u) is written in lean/ExceptionalResidueCloseout.lean. This is an algebraic helper, not a formalization of quadratic reciprocity, the class-number formula, Watkins, or the Brocard problem. The pinned Lean environment is unavailable; the source is unbuilt and unregistered.

## Verification and closeout

Commands from the repository root:

    python3 scripts/arithmetic/exceptional_split_closeout.py --limit 1000000 --cap 1000 > /tmp/split-closeout.json
    cmp /tmp/split-closeout.json docs/data/A10-split-closeout.json
    python3 scripts/arithmetic/exceptional_residue_closeout.py --limit 1000 > /tmp/residue-closeout.json
    cmp /tmp/residue-closeout.json docs/data/A10-residue-closeout.json

Both programs executed in the available Python 3.13.5 environment and replayed byte-for-byte, with two internal arithmetic methods. The row digests and complete summary counts are retained. The source theorem statements and their domains were checked, as were the signs, ramified-prime exclusions, strict interval endpoints, ordinary versus narrow class group, regulator normalization and scalar margins. This is a self-audit; no independent hostile referee was available in this session. Earlier independent review evidence for A10.97--104 remains unchanged and is not extended to these new deductions.

The repository workspace instructions outside the repo, pinned Python/Lean and a full authenticated git checkout were unavailable. The connector is used for publication. The staged registration instructions in the handoff avoid editing the canonical claims.sql or generated index without the normal tools. No merge is performed. No proof of the complete Brocard conjecture, evaluated C_epsilon or identification of the last possible Tatuzawa exception is claimed.
