# Final branch handoff: Padé triples and separated factorial power classes

Date: 2026-12-11. Branch: research/side-pade-triple-cutoff.
Base main: 1b9187c444631a7887f18b80a284ffe490832830.
Reservation: 600d7ce39638eaccbcd7298ff8de709f8b3fabd3.
Earlier reviewed milestone: fc56701abc695a8014424282b025f48a627b82dd.
First Runge continuation: 4566f7136ead90cc7a222916bc6df6287914c8ed.
Final mathematical artifacts: c930347548d689afc3a0051440d3efe3524e8a11.

## Results and evidence status

- D3.11, D3.20, D3.26–D3.27: earlier independent AI-reviewed written derivations.
  For even gaps beta1<beta2, B=beta2-1, n>=(16B)^(64B) excludes all three
  indices. See [earlier handoff](D3-triple-cutoff-handoff.md) and
  [review record](D3-triple-cutoff-reviews.md). No human review or full
  analytic Lean proof is asserted.
- D3.28: earlier computed Hasse and scalar certificates.
- D3.29–D3.32: unreviewed general power-product obstruction, joint augmented
  rank and mean rank, four-index pattern from a>=32.
  See [first continuation](D3-power-class-runge.md).
- D3.33: prior computed certificates, fresh numerical replay below.
- D3.34–D3.37: final unconditional written proof candidates, kept heuristic
  because no new independent hostile referee was available.
  See [final proof](D3-separated-power-classes.md). Separated ratios
  improve the exponent k to k/r, with cutoff 6F >= (r^2 L)^(k/r).
  The full factorial-window rank theorem covers any fixed
  c<sqrt(r/(r-1)) times sqrt(N) eventually. The four-index family
  u=Da^2,v=D(a+1)^2 now holds from a>=7 uniformly in D.
  The rank-only implication is sharp even under fixed local
  congruences for synthetic values, and cannot rule out a
  designated isolated square.
- D3.38: finite executed tests, not independent review.

The two mechanisms are complementary: Padé simultaneous approximation
excludes prescribed late same-parity triples; Runge polynomial-part expansion
excludes simultaneous power relations with a dependency among unshifted
factorial classes. Neither implies finiteness or a fourth-solution exclusion.
The prior D3.25 uniform short-module height target remains unproved.
The new results do not improve the stronger parallel cubic-log counting work.

## Reproduction and verification

From the repository root, with ordinary Python 3.13 (assertions enabled):

```sh
python scripts/analysis/verify_separated_power_classes.py > /tmp/separated.json
cmp /tmp/separated.json docs/data/D3-separated-power-class-checks.json
python scripts/analysis/replay_power_class_checks.py > /tmp/prior-replay.txt
cmp /tmp/prior-replay.txt docs/data/D3-power-class-prior-replay.txt
```

All finite checks were run locally in Python 3.13.5. The separated
verifier reproduced its JSON on a second execution. The prior replay
reproduced the 7758/704 counts and the four recorded windows; the new
script also replayed all 54 old family cases. The new tests compared
16860 coefficients in 2145 configurations and checked 358 exact
rational endpoint brackets, four wider rank windows, 84 new family
parameters and 64 abstract subset cases. No shifted factorial was
factored for the rank records. The result at N=100000,H=420 is a
lower bound of 45 on shifted squareclass rank; the older size
condition fails for this window. It is not an exact shifted rank.

SHA-256:
- verifier: ac509a3fad6bcc1b1c460051d127133cc8ece6d5b58d022036960b737aedef7a
- JSON: 53339b1f46adda14e173d1e885441d760c6a8ff0655dd9b41e81e9c2314f939c
- replay script: 1741fdb2bdf47703b871a46c3c9b01a5f9a13bdcc9156208f125deaf929b6afb
- replay output: 8ece23c67934ffcbb4930f16e19e8c98eb7404a48e1839fdd2587480debef89a

The remote read-back blob IDs match the four locally hashed artifacts:
f020df0ed3d6c92e40c17a5022140651ab2457dc,
1050652cf1b7f5aa99f3cef25e358b70f140c651,
6eef536eef81e59b152f6b44d124dc8105a71f72,
b9fd50d64273cc0a84449ccc4bd1ae85f3f990d2.

Two explicit failure controls are retained: distinct but unseparated
divisors (3,4,8,24) give zero first omitted coefficient even with
square leading product; the new four-index sufficient inequality
fails at a=6,D=1,2 (not a counterexample to nonsquareness).
Earlier D3.29 small-F and repeated-root counterexamples remain.

## Integration and limits

Live claim registries of all other remote branches, including main,
were checked before adding D3.34–D3.38; changed heads were rechecked
after refresh. No ID collision was found. Parallel counting branches
already cover stronger global bounds and are not duplicated here.
Exact coordination heads are retained in docs/data/D3-final-registration-heads.json.
The index and digest were updated from the new claim rows; scoped
consistency checks are not a full repository gate or a run of the
workspace index generator. Numeric source/computation IDs across
independent branches may still need reconciliation by the owner at
merge time. Main was not modified; merging is left to the owner.

The external workspace rules and pinned Lean/Lake executable remain
unavailable in this environment. New Lean sources are standalone,
uncompiled drafts: PairedSquareProductDraft.lean and
SeparatedRemainderBudgetDraft.lean. Neither formalizes the full
analytic theorem. No new hostile-referee pass, complete build,
axiom audit or new brute-force Brown search frontier is claimed.
All new mathematical claims retain heuristic status despite
unconditional proof candidates and exact arithmetic support.

## Next mathematical obligation (handoff, not active background work)

To use these facts against a single isolated Brown index, one needs
extra arithmetic data tying actual factorial-successor heights,
gcds or prime valuations together. D3.37 proves that joint rank
and arbitrarily strong fixed local congruences alone cannot do it.
A distinct open problem is the uniform short approximant-module
height bound D3.25, but it no longer offers the strongest known
counting route in the repository. Review D3.29–32 and D3.34–37
independently before promotion. This branch is closed for the
requested research session.
