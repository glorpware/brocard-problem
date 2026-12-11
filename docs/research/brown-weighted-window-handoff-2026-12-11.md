# Handoff: weighted Brown windows and repeated-root counts

Date: 2026-12-11. Continuation of the previously delivered branch
research/chatgpt-brown-packing-20261210-review2.

## Strongest results of this continuation

These are written proof candidates, author-checked in sequential
mathematical passes. No independent AI reviewer was available in
this session. They are unconditional deductions if the written
arguments are accepted; they have not been promoted to the project's
derived or formalized statuses.

1. For the unrestricted Brown count, let \(a=\log2+\frac12\log3\).
   The weighted moving-anchor argument gives
   \[
   B(X)\le\frac{\pi^2}{6a^2}(\log X)^3+O((1+\log X)^2).
   \]
   The new leading coefficient is approximately 1.065585567671005.
   In particular the ratio to r3's two-prime disjoint-window
   coefficient \(8/(3a^2)\) is \(\pi^2/16\). The improvement comes
   from retaining the pair-specific later-index error and integrating
   a nonnegative cosine weight over all anchor positions. The
   preliminary count on two half-windows is needed to absorb the
   uniform approximation error. A fixed-prime grouping optimization
   identifies {2,3} as the best set within this particular coefficient
   formula, not among all methods.

2. For every fixed integral polynomial with a repeated root, degree
   d>=2, and fixed nonzero integer s, the argument using stable
   factorial valuations gives
   \[
   B_{P,s}(X)\ll_{P,s}\frac{(\log X)^3}{(\log\log X)^2}
   \quad(X\ge e^e).
   \]
   The precise asymptotic coefficient depends on the periodic
   multiplicity gain; the no-simple-root case is eventually
   impossible. For the rationally split doubled-Pell quartic
   \(P=4X^2(X-1)(X+1)\), the bound is
   \[
   B_{\rm dbl}(X)\le(16+o(1))
                 \frac{(\log X)^3}{(\log\log X)^2}.
   \]
   This applies to the actual exact-coefficient quartic, not just
   to local or dilated Pell candidates. It supplies no eventual
   exclusion of individual doubled solutions.

Proofs:
[weighted Brown windows](../../branches/C-brown-weighted-sliding-windows.md);
[repeated-root valuation bands](../../branches/C-polynomial-stable-valuation-count.md).

The earlier unrestricted cubic-log order remains unchanged.
Neither theorem proves unconditional finiteness, a last Brown index,
nor nonexistence of an isolated large solution. In particular the
Pell coefficient B=1 remains an unresolved pointwise condition.
No new finite Brown search interval or priority claim is made.

## Live repository coordination

The GitHub integration confirmed the existing dedicated ref at
6519db78269952e8c950922b4236dbd10d629089 and its tree
e60e8b256e2fe7224bc04f4b18448b1192c7af86. The observed default branch
main was 1b9187c444631a7887f18b80a284ffe490832830. The new
continuation is based on the previous reviewed tip, not on a
different parallel branch, and uses a nonforced expected-head update.

The relevant parallel refs and their changed-file lists were inspected:
- unsuffixed Brown branch: 1fced8440d0086a4ac2ab8e83257d02f9815b3c3;
- r2: 2da931ada44a7ba17aa754da9b186cd16b025e64;
- r3: 18e3903f689a990b9e491a6859dbae2c06d938bf;
- r4: 032e399e208e48affb2fa2dcf7a24856374ce21d;
- exact Pell dilation: efdefa4ed31b2f65324732505956802675615c9e.

The r3 refinement manuscript already has a two-prime leading
constant and no-simple-root finiteness. The r4 continuation already
has a nonsplit-polynomial logarithmic count proposal and a
positive-only external-prime sieve. The Pell dilation handoff already
establishes flat internal conductor profiles and leaves B=1
unresolved. These are separately attributed, not imported into the
claim register. The new routes address disjoint-block losses and
exact multiplicities in split polynomials. No competing ref is changed.
No exhaustive priority certification is attempted.

## Verification and reproducibility

Python 3.13.5 was available in an isolated analysis container.
The standard-library replay completed both normally and under
Python -O, with byte-identical JSON outputs. There are no removable
assertions in the replay. The recorded checks are:

| Scope | Result |
| --- | --- |
| Weighted layer integration vs direct pair integration | 540 exact rational cases, including empty sets, four step shapes, point counts 0--8 |
| Stable prime-band membership vs endpoint Legendre valuations | 3,351 windows at anchors 32--512, primes through 1024, 113,009 selected prime occurrences |
| Half-open band endpoints | 26,856 exact integer endpoint pairs |
| Multiplicity-sensitive collisions vs direct pair valuations | 900 cases, primes 3,5,7 and exact valuations 1--4, four split-polynomial shapes; 39 omitted-label cases |
| Periodic multiplicity gains | five rational patterns, including 1/8 for the doubled quartic and zero for the simple-root control |

The sliding comparison uses two exact integration algorithms in
one script, not independently authored or reviewed programs. The
stable-band test likewise compares separate calculations within
one program. These are regression and consistency checks of the
finite arithmetic, not formal proofs of asymptotic estimates.

Reproduce from the repository root:

    python3 -I scripts/analytic/brown_weighted_window_replay.py
    python3 -O -I scripts/analytic/brown_weighted_window_replay.py

Retained [output](../data/brown-weighted-window-replay.json).
The tested script SHA-256 is
ac252be688990f3beb5d2fe847959fa6f6b662619701efe7063dfed6251525eb.
The tested output SHA-256 is
ac5d4cdc41cdd965b266d8331d37da7f10df58f633e2da8974aa4a69520d7193.
The GitHub blob identifiers for these files match the locally
computed Git object hashes, respectively
0c792e9d3603103672997371a846de6e365f9cb8 and
2a15bc27d1ee6ff2ae937010970a19da2e89cb5a.

The PNT error input is Johnston--Yang, Some explicit estimates for
the error term in the prime number theorem, Corollary 1.2 and Table 1,
https://arxiv.org/abs/2204.01980 (primary HTML statement read).
The use here is only the unconditional classical Chebyshev error
with some positive constant, not an unverified claim about primes
in power-short intervals. The manuscript also distinguishes the
earlier multiplicity-capacity literature from the new counting
argument.

## Blockers and status discipline

The current session has writable GitHub Git-data operations but no
authenticated full shell checkout, no owner's workspace/rules files,
no callable independent research agents and no Lean/Lake binaries.
The repository AGENTS.md was read at the base. The project checker
could not run: scripts/check.py is absent in the local analysis
container, and a complete project materialization is unavailable.
The full test suite, linter, workspace checker and pinned Lean
build/axiom audit were not run.

A standalone Lean draft, lean/BrownWeightedWindowDraft.lean,
contains the scalar error absorption and the band endpoint/main-term
identities. It is not in the generated import or audit lists and
does not formalize either counting theorem. No new claim IDs are
reserved and no claim-register, generated index, digest or compact
pack changes are made. The new results remain unregistered written
research notes until the usual independent hostile review and
project gate can be run. The previously reviewed C5.20--C5.25
records and their evidence are left intact.

A particularly useful next mathematical target is to extend the
stable-label surplus to rows with varying valuations using a
joint factorial-valuation estimate across indices. A uniform
positive surplus for all-simple split polynomials would be needed
to improve the cubic-log order for unrestricted Brown indices.
The present multiplicity mechanism cannot give it for X^2-1.
An independent eventual obstruction for a single Pell coefficient
or a genuinely new amplification mechanism is still needed for
finiteness.
