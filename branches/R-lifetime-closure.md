# R3 closure — a long-lived witness and a deterministic prime-window obstruction

Date: 2026-12-10. Continuation of research/R3-factorial-root-transport at
bc63fc6f8d3f4a84b2b132068915e43c37d480d7. This closes the requested research
run, not the Brocard problem. No novelty claim is made.

Use the definitions in [R3.33–37](R-lifetime-frontier.md):
$M_s=s!/4$, $r_s$ the least positive root of $M_s\mid x(x+1)$,
$h(N)$ the least anchor with $M_h^2\ge M_N$, and $D(N)$ the maximum
death delay of positive nonsolution candidates of product strictly less
than $M_N$. The preceding exhaustive profile through target 290 is unchanged.

### R3.38 Eight-step factorial candidate at target 1527

Plain statement: there is a positive $x$ with

$$
M_{842}^2<M_{1527}\le M_{843}^2,\qquad
0<x<M_{843},\qquad M_{1526}<x(x+1)<M_{1527},
$$

$$
M_{850}\mid x(x+1),\qquad M_{851}\nmid x(x+1).
$$

In particular $D(1527)\ge8$. This refutes a universal seven-step cap, not
merely the previously refuted caps of four and five. It does not determine
the maximum lifetime at target 1527, the first target attaining delay seven
or eight, or the eventual growth law.

Proof idea (exact finite certificate): set $M=M_{850}$ and let $U$ be the
product of the full prime-power blocks corresponding to the 75 distinct
primes in [the archived certificate](../docs/evidence/r3-eight-step-witness.json);
let $V=M/U$. The number $y=V(-V^{-1}\bmod U)$ is the canonical CRT root
with $y=0\bmod V$ and $y=-1\bmod U$. Put $x=\min(y,M-1-y)$.
This is a 2100-digit integer; its decimal SHA-256 is
0ee4e1a08df6e6c083de8aa404d6c0afb3928eace42c07c3665d006441a6f239.
All the displayed strict inequalities and divisibilities have been checked
by arbitrary-precision integer arithmetic. The quotient $x(x+1)/M_{850}$
has remainder 187 modulo 851. The witness satisfies $M_{850}/x\ge2^{76}$
(the base-two log of the ratio is approximately 76.6065); it gives an upper
bound on the least positive root but is not certified minimal.

The discovery algorithm uses 144 of the 146 prime blocks of $M_{850}$ in a
seeded partition into eight lists of $2^{18}$ subset sums. Let $Q=2^{128}$.
Represent each negative CRT idempotent $w$ by $\lfloor Qw/M\rfloor$.
Join adjacent lists and keep only circular sums within $Q/2^{19}$ of zero.
Join pairs of these signed lists, keeping sums within $Q/2^{37}$ of zero.
Inspect near-zero sums of the last two lists, reconstruct selected masks
exactly, and check the target and death by full integer divisions.
Fixed-point errors cannot falsify a checked witness: approximation is used
solely for choosing masks. This restricted search cannot certify absence
or minimality. Its balanced joins are inspired by David Wagner,
[A Generalized Birthday Problem](https://people.eecs.berkeley.edu/~daw/papers/genbday.html),
CRYPTO 2002, DOI 10.1007/3-540-45708-9_19 (overview/abstract consulted;
no probabilistic running-time theorem is being transferred to these
dependent CRT lists).

Independent verification: the discovery script factors by Legendre
valuations and reconstructs by a two-modulus inverse and full idempotent
sum. The separate verifier factors the actual integer by trial division,
uses extended Euclid and iterative mixed-radix CRT, then checks all
factorial divisibilities and target/anchor inequalities. It independently
reproduces the root hash and quotient remainder. The archived result was
reproduced byte for byte by the final discovery script (Python 3.13.5,
seed 20261210). The six intermediate join sizes, in traversal order, are
262603, 262239, 262515, 262716, 261968, 262422.
The final certificate is an existence result, not a complete scan.

Lean: [RootLifetimeEightDraft.lean](../lean/RootLifetimeEightDraft.lean)
contains an unbuilt concrete witness statement with a kernel-decision
proof attempt. It is not imported into the registered Lean project.
R3.38 is computed, not formalized.

### R3.39 A narrow top-prime allocation cannot give a superpolynomial deficit

Plain statement (unconditional, written proof awaiting independent review):
let $n\ge4$, $M=M_n$, and $H\ge0$ be an integer satisfying

$$
n-H>\max(n/2,24H!).
$$

For a nonempty subset $S$ of primes in $[n-H,n]$, let $x_S$ be the
canonical root of $M\mid x(x+1)$ whose full prime-power blocks for $S$
divide $x+1$ and whose other blocks divide $x$. Put
$r(S)=\min(x_S,M-1-x_S)$ and $d=n-\min S$.
Then

$$
r(S)\ge\frac M{6n}.
\tag{1}
$$

If $d\ge3$ and $d\ne4$, the stronger inequality is

$$
r(S)\ge\frac M{4d!}.
\tag{2}
$$

Both orientations are included. This is a restriction on allocations
supported on a narrow top-prime window, not on all factorial CRT roots.

Proof idea. Every prime $p$ in the window exceeds $n/2$ and is at
least 5, so its block in $M$ is exactly $p$. Write $j=n-p$.
Wilson's theorem gives

$$
4(M/p)\equiv-j!\pmod p.
$$

Consequently the negative CRT idempotent has normalized value $c_p/p$
where $1\le c_p<p$ and $c_p j!\equiv4\pmod p$. Write
$c_p j!=4+k_p p$, where $k_p\ge0$ (a negative multiple of $p$ is
impossible since $c_p j!>0$, $p\ge5$). Hence

$$
x_S/M=\lbrace R+E\rbrace,\qquad
R=\sum_{p\in S}k_p/(n-p)!,\qquad
E=4\sum_{p\in S}\frac1{p(n-p)!}.
$$

Here braces denote fractional part. Since the offsets are distinct and
at most $d$, the denominator of $R$ divides $d!$. Moreover

$$
0<4/(nd!)\le E<12/(n-d)<1/(2d!).
$$

The last inequalities follow from $\sum_{j\ge0}1/j!<3$ and
$n-d\ge n-H>24H!\ge24d!$.
If $d\ge3$ and $d\ne4$, the unique term with offset $d$ has
$k_{\min S}\not\equiv0\bmod d$ since
$k_{\min S}\min S\equiv-4\bmod d$. All earlier terms become
multiples of $d$ after multiplication by $d!$. Therefore $R$ is not
an integer in this case.

Whenever $R$ is not an integer, its fractional part is between
$1/d!$ and $1-1/d!$. The positive error is smaller than $1/(2d!)$,
so it cannot wrap past the next integer. Thus

$$
1/d!\le x_S/M<1-1/(2d!).
$$

The reflected normalized value is $1-1/M-x_S/M$; because $M>4d!$
it exceeds $1/(4d!)$. This proves (2), and also (1) in the
noninteger case since $n>24d!$.
If $R$ is an integer, necessarily $d\in\lbrace0,1,2,4\rbrace$.
Then $x_S/M=E\ge4/(nd!)\ge1/(6n)$. Its reflection is at least
$1/2-1/M\ge1/(6n)$ (indeed $n>24$ and $M\ge n$).
This proves (1) in all cases. Both residues are positive because $S$
is nonempty and proper (e.g. the prime 2 is outside the window).
No abc or independence hypothesis is used.

For every fixed $\epsilon\in(0,1)$, the choice
$H=\lfloor(1-\epsilon)\log n/\log\log n\rfloor$ meets the size
condition for all sufficiently large $n$: $\log(H!)\le H\log H \le (1-\epsilon)\log n$ eventually. Thus these narrow-window
allocations satisfy $\log(M/r(S))/\log n\le1+\log 6/\log n$.
They cannot establish unbounded lifetimes by the polynomial-deficit
equivalence R3.35. A successful route must use other allocations; the
argument places no such upper bound on $\log(M/r_n)$ for the unrestricted
least root.

Exact finite checks: for every $25\le n\le2000$, choose the largest
eligible window width and enumerate every nonempty prime subset.
The independent verifier compares the direct CRT residue with the exact
Wilson rational expression, then checks (1) and (2) where applicable.
It checks 1515 subsets across 1163 indices with nonempty windows:
1197 exceptional-offset subsets and 318 nonexceptional subsets.
All comparisons agree. This is a check of the algebra, not a proof
by computation of the universal theorem. The written proof remains
heuristic in the repository's evidence taxonomy pending independent
hostile review. The proof uses only the classical Wilson identity,
already used by R3.15, and elementary arithmetic.

## Reproduction and closure

From the repository root (Python standard library, do not use -O):

~~~sh
python scripts/models/root_lifetime_birthday.py --index 850 --bits 18 --seed 20261210 --output /tmp/r3-eight-step-witness.json
cmp /tmp/r3-eight-step-witness.json docs/evidence/r3-eight-step-witness.json
python scripts/models/root_lifetime_verify.py docs/evidence/r3-eight-step-witness.json --last-window 2000
~~~

The new discovery and verifier were executed in this session; the
certificate was independently reconstructed and its exact properties
were also checked by a separate BigInt calculation before publication.
The previous full result and minima supplied in the conversation were
checked against their previously committed canonical JSON hashes:
1d225ed6ec273c896cf73d297d726ef91e85944b8f083e560c24aaac6ece3979
and 09e2646fc4620f049769521377a1738085dd729c1c32aa3f5b5a337b06b8ba4f.
The preceding exhaustive dataset remains reproducible using its
previously committed generator, with compact evidence on the branch.

Limitations: no local private-repository clone, parent workspace
instructions, pinned Lean installation, full repository test suite, Ruff,
Mypy, or independent subagent reviewer was available in this environment.
Direct GitHub git access failed DNS; publication uses the connected
GitHub API, without modifying main. The two implemented arithmetic
methods are independent computations, not independent human or AI
referee reviews. The standalone Lean file is an unbuilt draft only.
All earlier formalized claims retain their existing statuses. The claim
index is regenerated structurally from the SQL records and checked
against the existing index before extending it.

Research conclusion: the constant caps four, five, six and seven are
refuted; the actual least failure of the four- and five-step caps is
known from the earlier complete searches. The new witness does not
establish the first failure of a six- or seven-step cap. Whether any
fixed cap holds remains unresolved. R3.35 precisely identifies the
unrestricted polynomial least-root estimate that would settle boundedness;
R3.36 and R3.37 separate the consequences of ordinary abc from an
additional, much stronger deficit asymptotic. The narrow-window result
explains one limitation on attempts to prove superpolynomial deficits
constructively. No new Brocard solution or unconditional classification
is claimed. This run is closed with its evidence and remaining questions
recorded, not with an unsupported claim of resolution.
