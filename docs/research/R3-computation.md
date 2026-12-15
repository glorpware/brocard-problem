# R3 factorial-root transport: finite paths and the first four-step failure

## Findings and scope

The original R3.17 experiment is reproducible after its candidate window is made
explicit. Every nonsolution candidate for targets `4 <= N <= 134` dies within
four factorial transitions. Two exact algorithms agree on all canonical modular
roots and on the death index of every one of **8,629,394 candidate-target pairs**.
The surviving solutions are `(N,m) = (4,5), (5,11), (7,71)`.

The four-step property continues through `N=137` and first fails at **N=138**.
Its anchor is `h=80`. An explicit candidate survives through modulus `84!/4` and
dies at `85!/4`, so its death delay is five. Independent exhaustive enumeration
of all **16,777,216** CRT assignments at moduli `83!/4` and `84!/4` checks the
boundary targets `135,136,137,138`; it agrees with the separate
meet-in-the-middle search in `root_transport_counterexample.py`.

These are finite exact computations. The counterexample disproves an
unrestricted four-step extrapolation; it is not a further Brocard solution.
None of these finite results needs abc.

## Definitions

For each integer `n >= 4`, write `M_n = n!/4`. Given a target `N >= 4`, its anchor
is the least integer `h >= 4` such that

$$
M_h^2\ge M_N.
$$

The candidate set is exactly

$$
\mathcal C_N=\lbrace x\in\mathbb Z:0<x<M_h,\quad
 M_h\mid x(x+1),\quad x(x+1)\le M_N\rbrace.
$$

Every possible solution `x(x+1)=M_N` belongs to this set. Indeed, if `x>=M_h`,
then `x(x+1)>=M_h(M_h+1)>M_N`. This also explains why a nonzero lift
`x+t M_h`, `t>=1`, can never enter the candidate window. Each candidate is one
fixed integer throughout the experiment.

Its **death index** is the first `k` with `h<k<=N` for which
`M_k` does not divide `x(x+1)`. Its death delay is `k-h`. If it survives to `N`,
then positivity and the size bound force `x(x+1)=M_N`. The corresponding
Brocard root is `m=2x+1`.

The size bound is material. Without it, for example, `N=h=4` and `x=3` is a
canonical root of `x(x+1)` modulo `M_4=6`, and there are no transitions to kill
it, although `3*4 != 6`. Thus “candidate” cannot mean every canonical residue
without a target-size test. An additional exploratory scan without size pruning
through `N=110` found the same maximum death delay four, but this does not repair
the spurious surviving endpoints.

## Independent methods for all paths through 134

Both methods enumerate the full residue set in `[0,M_h)`, including zero. Zero
is removed only when defining positive candidates. Complete sorted lists are
compared before any target-size filtering. Every candidate death index is then
compared; agreement is not inferred merely from totals or hashes.

### Method A: global CRT and successive quotient division

The full prime-power blocks `q=p^v_p(h!/4)` are calculated using trial primality
and Legendre's formula. Each block must divide exactly one of `x` or `x+1`, so
the local residues are `0` and `-1`. The script forms their CRT idempotents and
enumerates every subset. There are exactly `2^pi(h)` distinct roots.

For a candidate, start with `j=x(x+1)/M_h`. At transition `k`, test `k|j`; on
success replace `j` by `j/k`. The first failure is its death index. This is the
integer cancellation rule already formalized as R3.5.

### Method B: factorial digit lifts and full-modulus divisibility

This method does not use Method A's factors, prime list, CRT blocks, or roots.
It starts by directly enumerating roots modulo `M_4=6` and transports every
residue one factorial step at a time.

When `k|M_{k-1}`, the old-prime digit is uniquely

$$
t\equiv-j(2x+1)\pmod k,\qquad
j=x(x+1)/M_{k-1}.
$$

Here `(2x+1)^2 = 1+4x(x+1)` is congruent to one modulo `k`, so it is its own
inverse. The lifted root is `x+t M_{k-1}`. At a new prime `k`, the two digits
solve `x+tM=0` or `-1` modulo `k`. The exceptional early composite steps are
checked by directly trying every digit. For later composite steps, the
divisibility required by the single-digit formula is verified at runtime.

Candidate death is checked directly against the full integers `M_k`, not by
using Method A's quotient sequence. These full moduli are built recursively,
while Method A separately checks them against `math.factorial`.

### Aggregate results

Counts refer to pairs `(N,x)`; the same integer can be a candidate at several
targets. A delay-four path survives three transitions and dies on the fourth.
The three genuine solution paths are additional to the death columns.

| Inclusive target range | Candidate-target pairs | Delay 1 | Delay 2 | Delay 3 | Delay 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4–110 | 815,679 | 799,461 | 15,897 | 314 | 4 |
| 4–120 | 2,066,655 | 2,026,199 | 39,710 | 730 | 13 |
| 4–134 | 8,629,394 | 8,493,888 | 133,313 | 2,155 | 35 |

The largest anchor is `h=78`, with `2^21=2,097,152` canonical roots. The targets
with a delay-four path through 134 are

```
25, 92, 99, 111, 115, 118, 120, 121, 122, 123, 125, 129, 131, 132
```

The certificate contains one row for every target: anchor, complete residue
count, candidate count, death histogram, final solutions, all witnesses for that
target's maximum delay, and SHA-256 digests of the complete root and path lists.
Each residue is hashed as its ascending decimal representation followed by a
newline. Each candidate is hashed as `x:death_index` followed by a newline,
with death index zero denoting a final survivor.

### A small sharp witness

At `N=25`, the anchor is `h=16` and

$$
x=591349760000,\quad M_{16}=5230697472000,\quad
\frac{x(x+1)}{M_{16}}=66854284830.
$$

Successive divisions by `17,18,19` are exact. The resulting quotient is
`11498845`, which has remainder five on division by 20. Thus its death delay
is exactly four. This witness also checks the experiment's step convention.

## The first failure of four-step killing

The separate boundary script uses direct trial division of each actual
factorial modulus to obtain its prime-power blocks. It calculates modular
inverses by extended Euclid, then visits every CRT assignment in Gray-code
order. One bit changes per step, so each new residue requires one modular
addition or subtraction. Only the current residue and least positive residue
are retained; there is no truncation or heuristic search.

Both moduli `83!/4` and `84!/4` have 23 distinct prime divisors and therefore
exactly `2^23=8,388,608` residues. The scan checks all of them. The minimum
positive root of `x(x+1)=0 (mod 83!/4)` is

```
850484753663191765196851574657138975738087332090281780288503918004898039242298700712059281841880752256259918212890624
```

Its product `x(x+1)` exceeds both `135!/4` and `136!/4`. Those targets have
anchor 79, so no candidate survives four transitions. At modulus `84!/4`, the
minimum positive root is

```
8824195153084505919819572064341221899743825966106073977512708946209619265752502587838332831614894079999999999999999999
```

This root's product exceeds `137!/4` but is at most `138!/4`. Both targets have
anchor 80. Direct integer checks establish

$$
M_{79}^2<M_{138}\le M_{80}^2,\quad
0<x<M_{80},\quad x(x+1)\le M_{138},
$$

and

$$
M_{84}\mid x(x+1),\qquad M_{85}\nmid x(x+1).
$$

Dividing `x(x+1)/M_80` successively by `81,82,83,84` gives remainder zero each
time. At the next step, division by 85 gives remainder **34**. Therefore the
candidate's first death is at 85, with delay five. This fixed witness can be
verified directly without trusting either enumeration algorithm.

Together, the two-method complete scan through 134 and the independent
exhaustive boundary enumeration prove the finite claim: **138 is the least
target `N>=4` for which a nonsolution candidate survives four transitions.**

## Reproduction and validation

From the repository root:

```sh
python scripts/models/root_transport.py --through 134 --output docs/evidence/r3-root-transport-134.json
python scripts/models/root_transport_boundary.py --output docs/evidence/r3-root-transport-boundary.json
python scripts/models/root_transport_counterexample.py --output docs/evidence/r3-four-step-boundary.json
```

The first command refuses to scan beyond an anchor with `2^21` residues; the
boundary command refuses more than `2^23`. Neither silently truncates. These
resource caps do not change the recorded ranges.

Six focused tests in `tests/test_root_transport.py` cover exhaustive residues
through `h=9`, the exceptional small digit steps, exact anchor minimality,
the inclusive solution boundary, the delay-four witness, Gray-code minima
against direct enumeration, and the N=138 witness. All six passed under Python
3.12.16 by direct function invocation in this research session. The standard
pytest command was initially unavailable in the system and primary runtime
interpreters; the session's integration report records any later pytest run.
An additional independent `math.isqrt` comparison checked all final solution
decisions through 134. Python bytecode compilation of the main experiment and
its test file also passed.

Evidence file SHA-256:

```
fcd3dd2818927c2740c02f5c5e550abb016ca4e0ed75768334088442489ff384  docs/evidence/r3-root-transport-134.json
```

The detailed path data are finite evidence. They do not supply a bound on all
future path lifetimes, an effective abc constant, or an unrestricted
classification of Brocard indices.

### Integrated validation

The complete project suite subsequently passed all 79 tests under Python 3.14.6 and pytest 9.2.0. Ruff passed for the whole repository, and Mypy passed for all 72 source files. The two added meet-in-the-middle tests cover exhaustive small minima and the exact 135–138 boundary. Full verification scope is recorded in [the research run](R3-research-run.md).
