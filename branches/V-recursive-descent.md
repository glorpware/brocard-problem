# V third investigation — recursive norm descent and small-conductor witnesses

2026-12-10. Continuation of [V-deepening](V-deepening.md) on the same
research branch. This is a new round, not a change to the verification
status of any older theorem. The new written proofs are candidate
deductions pending independent hostile-referee review. Ordinary abc is
used only where stated. No announced explicit abc inequality is used.
The previous local Python sources were available; their Git blob hashes
were checked against the remote. The pinned Python 3.14 environment,
Lean toolchain, workspace rules and independent subagent launcher were
not available. All calculations below were actually run with Python
3.13, and the new scripts uploaded with identical Git blob hashes.
The full project checker, lint, type checker, pinned build and axiom
audit have not been run. No priority claim is made.

## V4.13 — recursive descent through Eisenstein norms

Let \(F=n!=x^3+y^3\), \(x>0\), \(y\ne0\) signed, \(x+y>0\),
\(g=\gcd(x,|y|)\), \(u=x/g,v=y/g\), \(A=u+v>0\),
\(B=u^2-uv+v^2\). Thus \(F=g^3AB\). V4.1 gives the primitive
allocation table and the first character system for \(d=\operatorname{sf}(3B)\).
If \(d=1\), that table forces \(B=3w^2\), \(3\nmid w\), and every prime
of \(w\) split modulo 3.

For any power \(k=2^j\), \(j\ge1\), suppose \(B=3w^k\).
In \(\mathbb Z[\omega]\), \(\omega^2+\omega+1=0\), unique
factorization gives
\[
 u+v\omega=\pm(1-\omega)\gamma^k,\qquad N\gamma=w.
\]
Indeed the norm is Euclidean (round both rational coefficients to
nearest integers; the residual norm is at most \(3/4\)).
Coprimality of \(u,v\) excludes inert primes and simultaneous
conjugate factors above a split prime. The prime over 3 has exponent
one, because \(v_3(B)=1\). Every other prime exponent in the
Eisenstein factorization is a multiple of \(k\). Units are
\(\{\pm1,\pm\omega,\pm\omega^2\}\); since \(k\) is coprime to 3
all cubic-root units can be absorbed in \(\gamma^k\), leaving the sign.

For odd \(p>3\), put \(\chi_p=(-3/p)\) and \(M_p=p-\chi_p\).
If \(p\mid A\), then \(p\nmid B\) and \(\gamma\) is invertible
modulo \(p\). Writing \(\gamma^k=a+b\omega\) modulo \(p\), the
sum of the coefficients of \((1-\omega)\gamma^k\) equals \(3b\).
Thus \(p\mid A\) implies \(\gamma^k\) is scalar and
\[
 r^k=1,\qquad r=\gamma/\overline\gamma.
\]
The norm-one subgroup of the residue ring is cyclic of order \(M_p\):
in the split case the ring is \(\mathbb F_p\times\mathbb F_p\) with
conjugation interchanging the two factors, and in the inert case
it is \(\mathbb F_{p^2}\) with Frobenius conjugation.
For any invertible \(\beta\) in this ring the exact identity is
\[
 (\beta/\bar\beta)^{M_p/2}=(N\beta/p).
\]
In the split case take the ratio of the two components and use
Euler's criterion; in the inert case write a generator of
\(\mathbb F_{p^2}^\times\), so the parity of the exponent gives
both sides. In particular if \(2k\mid M_p\) and \(p\mid A\),
\[
 (w/p)=1.
\]
For \(k=2\) this recovers the V4.5 condition at primes \(p\equiv
\pm1\pmod{12}\), now allowing additional forced split primes.

Let \(e_p=v_p(F)\) and \(t_p=v_p(g)\). For \(p\ne3\), set
\(r_p=e_p-3t_p\). Either \(r_p=0\), or the complete residual
block is in \(A\), or \(p\equiv1\bmod3\) and the residual block
is in \(B\). The latter requires a positive multiple of \(k\).
Use the following columns and rows:
* Columns are split primes \(q\) such that some odd multiple
  \(r\) of \(k\) satisfies \(r\le e_q\) and \(r\equiv e_q\bmod3\).
  These are the possible prime divisors of \(\operatorname{sf}(w)\).
* Rows are primes \(p>3\) with \(2k\mid M_p\), \(e_p\not\equiv0
  \pmod3\), and either inert or having no positive multiple of
  \(k\) at most \(e_p\) congruent to \(e_p\bmod3\).
  Every such \(p\) must divide \(A\), and none is a column.
* Entries are \((1-(q/p))/2\) in \(\mathbb F_2\).

Enumerate the complete kernel, not just the rank. For each
support \(d=\operatorname{sf}(w)\), impose the conditional character
restriction whenever an allocation puts \(p>3\), \(2k\mid M_p\)
in \(A\): if \((d/p)=-1\) that allocation is disallowed.
For a split norm allocation require \(r_p/k\) odd precisely for
\(p\mid d\). At 3 impose \(v_3(B)=1\) and the V4.1 allocation
\(r_3\ge2,\ v_3(A)=r_3-1\).
Every support gives a lower bound for \(a=x+y=gA\) by independently
minimizing each \(v_p(a)\) over the remaining local allocations.
If any is empty reject the support; otherwise reject if the
product of the minimum powers \(a_{\min}\) satisfies
\(a_{\min}^3>4F\), by the cubic norm identity V4.10.
A nonzero support that passes is unresolved, not a solution.
A zero support that passes implies \(w\) is square and allows
descent to \(B=3z^{2k}\).

The process need not continue indefinitely: if \(k>\max_{q\equiv
1(3)} e_q\), then \(w=1\), \(B=3\). Enumerating the finitely
many primitive pairs with norm 3 and \(A>0\) gives \(A=3\),
hence \(F=9g^3\); Bertrand's postulate excludes this for \(n\ge6\)
using an upper-half prime \(p>3\) of valuation one.
The actual computation uses a user-set maximum power and conservatively
leaves any branch passing at that level unresolved.

## V4.14 — asymptotic row surplus at every fixed level

Put \(s_3=\sum_{3\nmid e,\ e\ge1}1/[e(e+1)]>5/6\) as in V4.2.
For fixed \(k=2^j\ge2\), the column count divided by \(n/\log n\)
has limsup at most \(1/(2k)\), since all columns are split primes
with \(e_p\ge k\). The inert rows alone contribute coefficient
\(s_3/(2k)\): the congruence class \(p\equiv2\bmod3\),
\(p\equiv-1\bmod 2k\) has density \(1/(2k)\).
The split rows include every prime in the analogous class
\(p\equiv1\bmod3,\ p\equiv1\bmod 2k\) with \(1\le e_p<k\),
\(3\nmid e_p\). Their limiting coefficient is at least
\((s_3-1/k)/(2k)\). For each fixed valuation \(e\), use the PNT
in the fixed progression on \((n/(e+1),n/e]\); the omitted tail
is bounded by \(\pi(n/(J+1))\) for \(n>(J+1)^2\).
Consequently the liminf of the normalized row-minus-column count
is at least
\[
 (2s_3-1/k-1)/(2k)>1/(12k).
\]
This is a fixed-level result; it is not uniform when \(k\) grows
with \(n\), and it says nothing deterministic about matrix rank.

## V4.15 — affine lift for a nonzero support

If the support \(d=\operatorname{sf}(w)\) is nontrivial, write
\(w=dz^2\). Choose for each prime \(q\mid d\) an Eisenstein prime
\(\pi_q\) of norm \(q\), and let \(\Delta_0=\prod_{q\mid d}\pi_q\).
The primitive factorization gives \(\gamma=\pm\Delta\eta^2\)
with \(N\eta=z\), where \(\Delta\) uses either \(\pi_q\) or
\(\bar\pi_q\) at each \(q\) (absorb the square unit into \(\eta\)).
Denote the orientation choices by \(t_q\in\mathbb F_2\).

At a forced prime \(p\mid A\) with \(4k\mid M_p\), set
\(r_0=\Delta_0/\bar\Delta_0\) and \(s=\eta/\bar\eta\) modulo \(p\).
The equation \(r^ks^{2k}=1\), where \(r=\Delta/\bar\Delta\),
raised to \(M_p/(4k)\) gives \(s^{M_p/2}=r^{-M_p/4}\).
Because the preceding character system already forces \((d/p)=1\),
\(r_0^{M_p/4}=\pm1\). Reversing the orientation at \(q\) multiplies
\(r^{-M_p/4}\) by \((q/p)\). Thus
\[
 (z/p)=r_0^{-M_p/4}\prod_{q\mid d}(q/p)^{t_q}.
\]
This is an affine binary equation jointly in the squarefree support
bits of \(z\) and the orientation bits of \(d\). It provides a way
to continue even when the previous matrix does not have trivial
kernel. The columns for \(q\mid d\) can be combined with the
orientation variables; they cannot be treated as known.
This lift was checked on small finite residue rings, not integrated
into the full factorial search. The rank surplus in V4.14 does not
prove consistency or inconsistency of these affine systems.

## V4.16 — exact cubic extension through 10000

The implementation [v_cubic_tower.py](../scripts/v_cubic_tower.py)
starts with the V4.1 system and uses V4.13 at each subsequent
level. Two independent computations compare sieve/trial primes,
Legendre/incremental valuations, Euler criterion/square residue
sets, row elimination/column dependencies, and local minima by
gcd exponents/direct linear-factor exponents. The kernel cache
stores only previously compared row and column masks. All
compared values agree.

Executed:
\[
 4344\le n\le10000 .
\]
At the first system all 5657 zero supports pass the size bound,
1674 nonzero supports occur (maximum nullity 5), and none of
those is locally feasible. The \(k=2\) level has zero nullity
throughout: 132 indices fail its minimum-factor size test and
5525 pass. At \(k=4\), all 5525 have zero nullity and every one
fails its minimum-factor size test. No \(k=8\) search is needed.

| Interval | Excluded | Unresolved |
| --- | ---: | ---: |
| 4344..5000 (previously 525 unresolved) | 657 | 0 |
| 5001..10000 | 5000 | 0 |
| 4344..10000 | 5657 | 0 |

Together with V4.6 and V4.12 this gives the continuous finite
classification for \(0\le n\le10000\), with unrestricted gcd
of positive bases: only \(2!=1^3+1^3\), and no differences.
This is unconditional, conditional only on correctness of the
written mathematical reductions; those reductions await independent
review. It is not a classification of all indices.

## V1.13 — an explicit support conductor without carry equidistribution

Write \(F=n!=Ds^2\), \(D\) squarefree, \(e_p=v_p(F)\).
For a squarefree divisor \(d\mid s\) supported on even-exponent
primes, let \(C=Dd^2\). Define \(W_C\) as in V1.5, the product
of the full factorial powers over \(p\mid C\).
The support-test implication in V1.5 is
\[
 W_C^2>4F \quad\Longrightarrow\quad
 \text{every Brown unit is fundamental in }\mathbb Z[d\sqrt D],
 \quad n\ge100.
\]

For every \(n\ge2^{16}\) there is an explicitly prescribed \(d\)
for which the inequality holds, with no equidistribution input:
take \(M=\lfloor4\sqrt n\rfloor\) and \(d=\prod_{p\le M,\,2\mid
e_p}p\). Then \(d\mid s\), and \(C\) contains every prime through \(M\).
We prove
\[
 L_M=\sum_{p\le M}e_p\log p>\tfrac12\log F+\log2.
\]
Legendre's digit formula gives
\(e_p\ge n/(p-1)-1-\log_p n\). Also
\(\log(M!)\le M\sum_{p\le M}\log p/(p-1)\) by the upper
Legendre bound, so using \(\log M!\ge M\log M-M\),
\[
 L_M\ge n(\log M-1)-M(\log n+\log M).
\]
Since \(3\sqrt n\le M\le4\sqrt n\), \(\log3>1,\log4<2\),
this is greater than
\(\tfrac12n\log n-4\sqrt n(1.5\log n+2)\).
The quotient \((6\log n+8)/\sqrt n\) is decreasing on
\(n\ge2^{16}\), where it is at most \(104/256=13/32\)
(use \(\log2<1\)). Thus \(L_M>\frac12 n\log n-13n/32\).
The elementary upper integral bound
\(\log F\le n\log n-n+1+\log n\) now gives
\(L_M-\frac12\log F>3n/32-(1+\log n)/2>\log2\)
for all \(n\ge2^{16}\).
This yields the claimed support inequality.
The conductor multiplier is at most \(4^M\) by the elementary
primorial bound, so \(\log d=O(\sqrt n)\).
This is an effective **different order**, not an effective cutoff
for the binomial order V1.7.

In addition, with V1.4's weighted digit equidistribution on fixed
bands, for any fixed \(0<\delta<1\) select only the even-valuation
primes through \(n^\delta\). They complete the weight of all
primes through \(n^\delta\), and odd valuations above that
contribute half of the remaining weight. The resulting
\(\log W_C/\log F\to(1+\delta)/2>1/2\), by truncating bands
and then sending the small-prime cutoff to zero as in V1.4.
Thus an explicitly chosen conductor, independent of a hypothetical
Brown unit, works eventually with \(\log d=O(n^\delta)\) for
every fixed \(\delta>0\). There is no numerical onset for this
stronger analytic result. V1.11 separately gives existence of a
single prime conductor depending on the hypothetical solution.

## V1.14 — greedy near-optimal choice of conductor

One can find a small such \(d\) at each n by starting with
\(W_D=\prod_{e_p\text{ odd}}p^{e_p}\) and including the even
blocks in increasing order of \(p\) until \(W_C^2>4F\).
This always terminates for \(n\ge100\).
Only the prime support matters; extra powers of primes or primes
already in \(D\) do not help, so a minimum multiplier can be taken
squarefree and supported on even-valuation primes.

The logarithmic optimization is a 0/1 minimum-cost knapsack:
cost \(\log p\), profit \(e_p\log p\), strict target
\(\log(2\sqrt F/W_D)\). Fractional relaxation orders items by
decreasing profit-to-cost ratio \(e_p\), which is nonincreasing
with \(p\) by Legendre's formula. Therefore the greedy whole
prefix has cost at most the fractional optimal cost plus
\(\log p_{\rm last}\); this holds also if a prefix exactly
equals the target and one extra item is required for strictness.
If \(d_*\) is the smallest admissible support multiplier,
\[
 d_{\rm greedy}\le p_{\rm last}d_* .
\]
When no prime is required the optimum is 1. This is an
approximation to optimality within the support-test criterion,
not a minimal quadratic regulator or a necessary condition
for every fundamental Brown unit.

## V1.15 — exact small-conductor scan

Executed [v_pell_conductors.py](../scripts/v_pell_conductors.py)
on \(100\le n\le5000\).
Method one builds \(n!\), computes Legendre valuations directly
and compares \(W_C^2>4F\); method two maintains products of odd
and even full factorial blocks incrementally using trial factors,
moves even blocks between products, and checks \(W_C>4(F/W_C)\).
Both select the same increasing prime prefix at every index.

| Number of added primes | Indices |
| ---: | ---: |
| 0 | 2883 |
| 1 | 1601 |
| 2 | 398 |
| 3 | 17 |
| 4 | 2 |

The maximum selected prime is 7, and maximum multiplier is 210,
first attained at 4128. All 4901 indices pass in the prescribed
order, not necessarily in the squarefree order. No Brown-index
exclusion follows merely from these support inequalities.

## V2.13 — a published divisor-gap theorem applied with exact parity

The repository's H2.5 had marked the relative gap estimate
as heuristic because its source was unread. Here is a precise
deduction from Berend and Harmse, *Gaps between consecutive
divisors of factorials* (1993), Theorem 2, p. 571
([L43 primary paper](https://www.numdam.org/article/AIF_1993__43_3_569_0.pdf#page=4);
the rendered theorem page was checked).
For \(N\ge2^{16}\), any \(T\in[\sqrt{(N-1)!},\sqrt{N!}]\)
has a divisor \(x\mid N!\) with
\[
 |x/T-1|\le \epsilon_N,\qquad
 \epsilon_N=N^{-\frac12\log_2N+\log_2\log_2N}.
\]
The theorem alone does not ensure the required even factor pair
of \(n!\). Set \(N=n-4\) and
\[
 c=n(n-3)/2,\qquad d=(n-1)(n-2)/2=c+1.
\]
Both are integers, and \(F/4=N!\,cd\).
Take \(T=\sqrt{N!\,c/d}\), which belongs to the theorem's interval
since \(c/d\ge1/2\ge1/N\). Put \(U=dx,V=cN!/x\);
then \(UV=F/4\) and \(m=U+V,\ a=|U-V|>0\)
(the positivity follows from Bertrand's postulate, since \(F\)
is nonsquare). The ratio \(r=x/T=U/\sqrt{F/4}\) gives
\(a/\sqrt F=|r-r^{-1}|/2\le2\epsilon_N\) since
\(\epsilon_N<1/2\).
Thus the least square shift in V2.12 and H2 satisfies
\[
 A_{\min}(n)/\sqrt{n!}\le
 2(n-4)^{-\frac12\log_2(n-4)+\log_2\log_2(n-4)}
 \quad(n\ge2^{16}+4).
\]
This is an unconditional bound with explicit onset. Its proof
uses the published theorem, not a new improvement of that theorem.
In combination with V2.12 it illustrates the large gap between
known upper bounds and conditional lower bounds. It gives no
absolute lower bound excluding shift one.

## V2.14 — coprime divisor pairs via prime pairing

Let \(K^*(n)\) be the least difference of a coprime positive
factor pair \(UV=n!/4\) as in H2. We prove the weaker but
unconditional polynomial relative bound
\[
 K^*(n)/\sqrt{n!}=O(n^{-19/40}).
\]
The source for the prime-gap input is Baker, Harman and Pintz,
*The difference between consecutive primes, II* (2001),
Theorem 1 (the publisher's abstract confirms the exponent 0.525;
[DOI](https://doi.org/10.1112/plms/83.3.532)).
It implies consecutive prime gaps in any fixed subinterval
of \([n/2,n]\) are \(O(n^{21/40})\) for large n.

Write \(H=F/4=\prod p^{f_p}\) (subtract 2 from \(e_2\)).
Coprime pairs are exactly assignments of entire blocks to the
two sides. In logarithms, assign weights \(f_p\log p\)
with signs, seeking a small absolute signed sum \(R\).
For a set of positive weights with total at least the entering
residual, greedily subtracting from the larger side leaves a
residual at most the largest of the weights: before the first
crossing the residual decreases, and after crossing it stays
within that maximum.

Reserve three disjoint sets of upper-half primes, each of
factorial exponent one:
* singles in \((n/2,0.6n]\);
* pairs with one prime in \((0.650n,0.651n]\) and the other
  in \((0.660n,0.661n]\), matched up to the smaller count;
* adjacent-prime pairs in \((0.8n,n]\). Choose the alternating
  pairing of larger total log-ratio, and leave the at most two
  unpaired endpoints unreserved. The two alternating sums together
  telescope to \(\log(p_{\rm last}/p_{\rm first})\), so the chosen
  total is at least half that, tending to at least
  \(\frac12\log(5/4)>0.1\).

First greedily allocate all unreserved blocks except primes
in \((\sqrt n,n/2]\). Their largest weight is at most
\(n\log2\) by Legendre. Then greedily allocate the intermediate
band \((\sqrt n,n/2]\). Its mass is
\(\frac12n\log n+O(n)\) by Mertens' estimate for
\(\sum_{p\le x}\log p/p\) and the bound \(\theta(x)=O(x)\);
its largest block is \(O(\sqrt n\log n)\).
The reserved singles have mass \((0.1+o(1))n\) by PNT, and
so reduce the residual to at most \(\log n\).
Each cross-band pair must put one prime on either side;
orienting it allows a signed adjustment of size
\(\log(q/p)\in(0,0.02)\) bounded away from zero.
There are \(\gg n/\log n\) pairs by PNT, so their total
correction capacity exceeds \(\log n\) and the residual is
reduced to at most 0.02. Finally orient the fine adjacent
pairs. Their total correction capacity exceeds 0.1 and
each weight is \(O(n^{-19/40})\) by the prime-gap theorem.
The final residual is therefore \(O(n^{-19/40})\).
Since \(H\) is nonsquare, it is positive; the gap is
\(\sqrt F\sinh(R/2)\). The construction allocates every block
exactly once and preserves coprimality.

This is progress on H2.6, not a proof of its stronger
faster-than-every-power assertion. Under ordinary abc the
V2.11 lower bound applies to \(K^*\), so also
\(\log K^*(n)/\log F\to1/2\). It shows that relative proximity
alone cannot distinguish Brown gaps from other coprime splits.
No numerical onset or absolute unitary gap lower bound is obtained.

## V2.15 — simultaneous exact square-shift search

Executed [v_square_shift_sieve.py](../scripts/v_square_shift_sieve.py)
for \(4\le n\le100000\), shifts \(a=1,2,12\).
For \(p=n+k\) prime, \(t=(k-1)!\) is invertible mod \(p\),
and Wilson gives \(F\equiv(-1)^k/t\pmod p\).
The nonsquare character of
\(t(a^2t+(-1)^k)\) is a certificate against \(F+a^2\)
being a square (multiply by the square \(t^2\)).
Method one sweeps witness primes with modular tail recurrences
and Euler criterion. Method two sweeps indices, inverts the
integer tail factorial, and uses Jacobi reciprocity on the
actual residue of \(F+a^2\). Both use the complete prime list
and agree on the least witness prime in \(1\le k\le512\)
for every index and shift. Unsieved cases are checked with
both integer square root and Newton iteration.

| Shift \(a^2\) | Unsieved indices (all actual hits) | Largest first-witness offset |
| ---: | --- | ---: |
| 1 | 4,5,7 | 215 |
| 4 | none | 225 |
| 144 | 7, with root 72 | 223 |

This gives the complete classification of the two remaining
square-shift families in V2.6 through 100000, not beyond that
range. It also reproduces the three known Brown indices,
without claiming an improved Brown search frontier.

## V3.14 — tighter entropy–radical threshold bracket

The earlier V3.12 proof works with
\(c=1427045/10000000=0.1427045\) instead of 0.1427.
As in that proof use \(H_c(b)=H(c,c,c,c,c,c,b,1-6c-b)\)
for \(1/8\le b\le c\), and
\(S(b)=\sum_{j=1}^3\max(0,b/j-1/(7j+1))\).
On each linear piece of \(S\) the function
\(H_c(b)/2+S(b)-1\) is concave. The four endpoint values
at \(b=1/8,2/15,3/22,c\) are now certified strictly above
\(10^{-6}\) by rational logarithm enclosures.
The majorization and uniform PNT argument V3.12 consequently
gives \(\frac12\log C-\log\operatorname{rad}(C)\ge N/(2\cdot10^6)\)
for sufficiently large \(N\), uniformly even for unbounded part count.
The same ordinary abc argument gives a uniform positive power gap
for all \(k\ge2\); the unconditional assertion is the radical margin.

Conversely, take \(N=20000r\), parts
\((2855r,2855r,2855r,2855r,2855r,2855r,2668r,202r)\).
The largest fraction is \(0.14275\), already below \(1/7\).
For these fixed limiting proportions the radical functional
of V3.11 satisfies \(\lambda-H/2>10^{-5}\).
The rational certificate [v_entropy_cap.py](../scripts/v_entropy_cap.py)
uses two separate decompositions of the interval above
\(1/65536\), one by \(x\)-breakpoints and the other by \(1/x\)
quotient cells. Each sums lower and upper fixed-point interval
lengths at scale \(2^{64}\), with exact rational rounding.
The resulting enclosures overlap; the remaining interval has
length at most \(1/65536\). The entropy upper bound is the
atanh-series bound of the previous script.
The certified lower bound on \(\lambda-H/2\) is approximately
0.00002126314914 (the actual certificate compares rational
numbers). The counterexample concerns only the scalar radical
criterion; no adjacent square is asserted.

Define \(c_*\) as the supremum of caps for which a uniform
strict positive scalar radical margin proportional to \(N\)
holds for all sufficiently large multinomial compositions.
Monotonicity and the two certificates give
\[
 0.1427045\le c_*\le0.14275.
\]
The width \(0.0000455\) is about 3.45 times smaller than the
preceding interval \([0.1427,1/7]\). Optimality remains open.

## Reproduction and verification

    python scripts/v_cubic_tower.py --first 4344 --last 10000
    python scripts/v_pell_conductors.py --first 100 --last 5000
    python scripts/v_square_shift_sieve.py --limit 100000 --width 512
    python scripts/v_entropy_cap.py
    python -m pytest -q tests/test_v_third.py

All four targeted tests passed. They include exhaustive finite-ring
torus parity tests for odd primes through 61, small affine-lift
checks, independent valuation minima for exponents through 99 and
powers through 32, and short reproduction checks. The full scans
and entropy certificate were executed separately. The scripts use
assertions: run without Python -O. These computations do not
substitute for independent mathematical review.
The standalone [Lean draft](../lean/VThirdDraft.lean) is uncompiled;
it records elementary identities, not any analytic theorem.

Remaining priorities: obtain actual regulator bounds in the small
orders of V1.13, a uniform proof of the cubic kernel or weighted
support obstruction rather than only row surplus, implement the
affine lift V4.15 when nontrivial supports occur, optimize the
multinomial cap over all limiting proportions, and establish
absolute rather than relative bounds for unitary divisor gaps.
