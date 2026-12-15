# E6 final handoff — research closure and verification scope

Date: 2026-12-10. Branch: research/E6-factorial-elliptic-denominators.
Last exploration commit before this handoff: 1d95cbd8e2dd421bdb4d7da3651a086bb23ada24.

This closes the requested E6 exploration, not the Brocard problem. The four
research rounds are committed in one linear branch history, originally reserved
at 0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d. Nothing is merged into main.
The handoff documents existing evidence, a new finite replay and a targeted
same-author proof/source check. It does not claim an independent hostile
referee pass or promote new claims to derived, computed or formalized.

## Read in this order

| Round | Commit | Research and evidence |
| --- | --- | --- |
| 1 | [8725131](https://github.com/glorpware/brocard-problem/commit/87251313a340492930107f13e89ec7480fbcdcf8) | [E6.1–E6.6](../../branches/E-factorial-elliptic-denominators.md), [audit](../research-e6-audit.md), [math review](../reviews/E6-mathematical-review.md), [computation review](../reviews/E6-computational-review.md) |
| 2 | [8958089](https://github.com/glorpware/brocard-problem/commit/895808947df5ea664c3a73f33f767372d7fb80fa) | [E6.7–E6.11](../../branches/E-factorial-elliptic-refinements.md), [audit](../research-e6-continuation-audit.md), [math review](../reviews/E6-continuation-mathematical-review.md), [computation review](../reviews/E6-continuation-computational-review.md) |
| 3 | [1c92167](https://github.com/glorpware/brocard-problem/commit/1c92167d024aa056102c273b49db5451121cb450) | [Depth-profile draft](E6-depth-profile-draft.md) |
| 4 | [1d95cbd](https://github.com/glorpware/brocard-problem/commit/1d95cbd8e2dd421bdb4d7da3651a086bb23ada24) | [Torsion-layer draft](E6-torsion-layers-draft.md) |

The registry at the last exploration commit contains E6.1–E6.11:
nine derived claims and two computed claims. E6 itself has heuristic status.
The status and evidence of those eleven claims are unchanged. The later drafts
are intentionally not registered yet. In particular, their computational
ranges have been reproduced but the remaining written proofs have not had
the required independent review.

## Registered mathematical result

For the fixed system a^2-6b^2=c^2, a^2+6b^2=d^2, with a,b,c,d positive and
gcd(a,b)=1, write x(rQ)=a_r^2/b_r^2 on E:y^2=x^3-36x with
Q=(25/4,-35/8). The complete parametrization uses the recorded full
Mordell–Weil group (not a new descent or saturation calculation).

The least positive denominator period R_n satisfies n! | b_r iff R_n | r.
It divides n!; for n>=3 it divides 3n!/rad(n!). With the exact canonical
height normalization of E6.7 the minimal height occurs at r=R_n.
The unconditional lower estimate is

$$
\log R_n\ge\frac5{12}\log(n!)+\frac5{12}n\log\log n-O(n).
$$

The upper coefficient is one. Thus the least height H=max(a^2,b^2)
has H>=exp((n!)^(5/6-epsilon)) for every fixed epsilon>0 eventually,
without abc or GRH. There is no numerical onset for this stronger estimate.
The explicit onset in E6.8 applies only to the earlier 2/3-epsilon
height exponent. The correction at 211 persists for n>=422 regardless
of future exceptional primes.

## Later drafts: results, exact dependency boundaries, and review obligations

Use the precise statements and proofs in the two draft reports rather than
turning this summary into new claim statements. All items below remain
unregistered research drafts. The finite computations now also have the
fresh replay described below.

| Candidate group | Main result | Additional dependencies / caveat |
| --- | --- | --- |
| Depth A | Cross-rank correction o(n), log R_n=log(n!)-n-C(n)+o(n), C(n) the exact capped deficit | E6.2, E6.3, E6.9; CM open image, fixed-modulus Chebotarev, PNT. No Koblitz conjecture. |
| Depth B | Weighted sparsity of polynomially large initial depths iff log R_n/log(n!) tends to one; distributional integral formula | Legendre/Mertens, exact lcm; the leading criterion needs only O(n) rank error, not A. It is a criterion, not a proof of sparsity. |
| Depth C | Inert Gaussian annihilator norm rho^2 or rho^2/2, with explicit torsion case | E6.2 and Frobenius conjugation; limits the CM method, not a depth lower bound. |
| Depth D | Simple primitive mass, ordinary abc; eventual nonpowerful b/n! | Ordinary integer abc, E6.1/2/7. Multiplicity-retaining mass now has an unconditional Siegel argument in Torsion D. |
| Depth E | Secondary-scale improvement | Ordinary abc suffices for the unbounded linear correction; the explicit log-log-log term separately assumes the entire announced family E1.43 on main, not merely ordinary abc or j=0. |
| Depth F | Local depths at every prime <=1,000,000, rank 53 at exceptional 211 | Exact finite computation; E6.2/3/9 for the period identity; not a complete rank table at that bound. |
| Torsion A/B | No perfect-power b_r; for n>=4 no perfect-power factorial quotient; uniform power-free lower bound 2^(n^2/2-O(n log n)) | E6.1/2 and Darmon–Merel; not an unconditional nonpowerful result. n=2,3 quotients not classified in full. |
| Torsion C/D | Exact component valuation laws; multiplicity-retaining primitive prime-power mass separately in each of four components | E6.1/2/7; fixed-place Siegel estimate and Mobius inversion. Ineffective onset. |
| Torsion E | Group by Gaussian annihilator ideal to bound total depth mass; large split primitive prime in a_r and factorial quotient | E6.11, Torsion C/D; no abc, numerical onset or universal bound at inert primes. |
| Torsion F | Simple primitive primes exceeding r^(3-epsilon) in each component and a simple quotient prime > (n!)^(5/4-epsilon) eventually | Ordinary integer abc; E6.11 plus Torsion D and CM point-count bounds. No explicit abc constants. |
| Torsion G | Many distinct primes above n, and conditionally many simple primes | E6.2/11 and Torsion C/D; simple-prime part additionally ordinary abc and Torsion F. Retain restrictions on rank lifting. |

At the time of closure, the current main instructions include the separate
announced conjectural hypotheses. The older E6 branch was not rebased or
merged; hence the E1.43 node is not present on its base. The explicit-abc
subsection in Depth E points to the exact statement on main, keeps the
hypothesis explicit and is not registered. Any future integration of it must
carry that dependency. No result of rounds 1, 2 or 4 uses the announcement.

## Targeted same-author mathematical and source check

The following checks were performed for closure. They are not an independent
referee report and do not satisfy the promotion rule for derived claims.

- In the depth-profile argument, the loss from rank interactions is exactly
  the positive part of the difference between the cross-rank exponent and
  the direct exponent. The O(n) comparison follows even without the stronger
  density argument. For the o(n) argument, split the potential rank primes at
  eta*n with eta fixed; above it a group order is a bounded multiple of a
  prime. The finite-set Chebotarev argument takes the limit at fixed auxiliary
  modulus first. It does not require uniform Chebotarev or Koblitz's conjecture.
- Reopened [Zywina, A refinement of Koblitz's conjecture, §2.3,
  Proposition 2.7 and its proof, pp.5–7](https://pi.math.cornell.edu/~zywina/papers/KoblitzConj.pdf).
  Inspected pages 5–7 visually. The printed proposition has an apparent
  typo ("n relatively prime to Mn"). The open-image assertion and proof on
  p.6 supply exactly the full products outside the finite exceptional set
  used in Depth A; the determinant/norm identification is on p.7. The
  application uses this proof, not the contradictory literal wording.
- Rechecked the weak-limit criterion's boundary u(1+t)=1: it has measure
  zero for Lebesgue in u times any probability measure in t, even with atoms.
  Depth zero is assigned t=0 and has zero contribution to the soft cap.
  This is why bounded initial depths alone do not prevent coefficient one.
- Reopened [Darmon–Merel, Winding quotients and some variants of Fermat's Last
  Theorem, Main Theorem part 1, pp.1–2](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf).
  Inspected p.2 visually. The exponent 2k>=4 lies in part 1. Coprimality of
  the four tuple components and 0<c<a<d ensure nontrivial primitiveness.
  The proof never requires the modularity hypothesis in part 3. At odd r,
  the dyadic valuation is one. For factorial quotients n>=4, the high
  dyadic layers have disjoint prime sets of ranks with different 2-adic
  valuations, so division by n! cannot affect their exponents.
- Reopened [Verzobio, Primitive divisors of sequences associated to elliptic
  curves, Proposition 2.1, p.4](https://arxiv.org/pdf/1906.00632);
  inspected p.4 visually. The fixed-place local height estimate applies to
  nQ+T, including fixed torsion translates. The translated rational
  x-coordinate denominators are a_r^2, c_r^2, d_r^2, respectively;
  the coprimality with 6 is essential here. The multiplicity-retaining
  primitive mass does not need abc; simple mass does.
- Rechecked the aggregate ideal grouping: choose one prime ideal of Q(i)
  above each rational split prime, then each distinct place contributes
  lambda_p*log p to the same point's absolute height. The number of
  containing ideals is bounded by tau(m)^2. This does not transfer
  the split estimate to inert primes.
- Reopened [Walsh, A note on the trace of Frobenius for curves of the form
  y^2=x^3+dx, Theorem 2.1 and §2, pp.185–186](https://ami.uni-eszterhazy.hu/uploads/papers/finalpdf/AMI_55_from184to188.pdf)
  and visually inspected those pages. The possible split trace values
  suffice for the counting bound in Torsion F; the inert trace is zero.
  The bound is uniform in rank m because 4mt=O(Y); the divisor estimate
  only uses that upper bound. Under abc the small-prime log mass is then
  o(r^2) at Y=r^(3-delta).
- The distinct-prime lower bounds distinguish simple primitive factors
  from factors whose exponents increase at a multiple of their rank.
  At minimal admissible r=R_n all rank multipliers are n-smooth, so
  a primitive prime >n cannot gain an exponent. For arbitrary admissible
  r, choosing rank >=sqrt(r) gives p>r/rank, with the same conclusion.
  The full count for simple primes retains the restrictions in Torsion G.

The check did not identify a substantive invalid step in these targeted
checks. This does not replace a fresh independent review of the complete
proofs. In particular, the source checks are for the specified theorem
statements, not independent proofs of the source papers or of the earlier
Mordell–Weil data.

## Fresh arithmetic replay, actually executed

The following four existing certificates and generation scripts are retained:

- [Through 1,000](../computations/elliptic-factorial-denominators.json) /
  [script](../../scripts/geometry/elliptic_factorial_denominators.py).
- [Through 100,000](../computations/elliptic-factorial-local-extension.json) /
  [script](../../scripts/geometry/elliptic_factorial_local_extension.py).
- [Depths through 1,000,000](../computations/elliptic-depth-scan-1000000.json) /
  [script](../../scripts/geometry/elliptic_depth_scan.py).
- [Torsion layers](../computations/elliptic-torsion-layers.json) /
  [script](../../scripts/geometry/elliptic_torsion_layers.py).

In this closure a separately written Python program used SymPy primerange,
Cornacchia for the split representation, projective differential addition
and normalized division polynomials in place of the third-round Ward
implementation. It independently enumerated complete cyclic subgroups up
to the 10,000-prime bound instead of using the fourth-round BSGS ranks.
It also used exact Fraction arithmetic for the rational comparisons.
This is a separate implementation, not a new independent AI reviewer.
The original round-three and round-four source files were not rebuilt as
part of the full project.

The exact [executed replay source](../computations/e6-final-replay.py.txt)
is retained as a text research attachment, not a linted project module,
because it uses optional SymPy and was not formatted/typechecked against
the repository's development environment. To reproduce (Python 3.13.5,
SymPy 1.14.0 were used), run from the repository root. The attachment uses
assertions to compare both methods, so the command enables them even when
the shell sets PYTHONOPTIMIZE:

~~~sh
env -u PYTHONOPTIMIZE python docs/computations/e6-final-replay.py.txt
~~~

The file has SHA-256
0753a0e6e212d3047a86df582be1611a261d9faaa2577e751cbc95107ff9cefb
and Git blob SHA
557ace4e96b384d1aa669c1cea8d5765908d5f8a.
The GitHub upload was checked against the locally executed source blob.
The replay completed successfully with this output:

~~~text
DEPTH 78498 [4, 39174, 39320] [[211, 53, 2, 53]] e7cb95415dba8395dabf1e48e537266544c39482b9d10fcaaf0ee68cf4e02be4
TORSION 1227 609 9c20d2b51210375336b6a8136b787dd90b01d3abf283923dac10aa8644c7180d 8bb6b86b893556fdbe32c116a978451e5ee88dd5d3d2780f71d3a3d8048da6bc
RATIONAL (43008, 192, 32)
LAYER ARITHMETIC 99997 indices
~~~

Here the three depth counts are small exact, split >=11, inert >=11.
The first digest is the canonical ordered depth-table hash. The other two
are the compact local and Gaussian orbit-norm table hashes. All three
match the previously published certificates. The rational counts are
component valuation comparisons, torsion translations, and exact doubling
checks, respectively. Layer arithmetic covers every n from 4 to 100,000;
the sum was also expanded directly at every n through 1,000.
No new exceptional prime was found. No conclusion beyond the ranges is
claimed, and no enormous exact period was enumerated at n=1,000,000.

## Repository verification and blockers

The authorized GitHub connector confirmed all four exploration commits
are present. Comparing the original base with the round-four tip gives
four commits ahead, none behind, 33 changed or added files. This includes
the first two rounds' registered claims, their tests and audits, and all
eight draft files from rounds three and four.

The finalization runtime has no local repository clone or external
workspace instruction files, and direct git ls-remote fails to resolve
github.com. The pinned Lean 4.24.0 environment and independent subagents
are unavailable. Python 3.13.5 is available, while the project declares
Python >=3.14; no full repository lint, typecheck, test, build, registry
validation or axiom audit is claimed for this finalization. The reported
90-test pass and the 19 compiled and audited auxiliary theorems belong
to the first two rounds, at their documented commits and scope.

The later [Depth Lean draft](../../lean/FactorialEllipticDepthDraft.lean)
and [Layers Lean draft](../../lean/FactorialEllipticLayersDraft.lean) each
contain six auxiliary proof attempts, unbuilt and not imported. They
are not complete proofs of the stated number-theoretic results.
Their status is draft; they must not be described as kernel-checked.

Because the full checkout and actual registry tooling are unavailable,
claims.sql, the generated INDEX.md and Lean root/audit imports remain
unchanged. README and the E6 node digest link here, while preserving
the existing registered evidence. Before registering or promoting any
new claim: obtain a full checkout, review against the updated workspace
rules and main, use the actual claims tool, retain the dependency graph
above, record computations/reviews, rebuild and audit Lean where applicable,
and run the complete repository checker and test suite. No merger is
authorized by this closure.

## Final mathematical boundary

The leading coefficient in log R_n/log(n!) remains between 5/12 and 1.
The depth-profile reduction identifies the exact weighted target:

$$
\forall\delta>0:\quad
\sum_{\substack{5\le p\le x\cr\lambda_p-1\ge p^\delta}}
\frac{\log p}{p}=o(\log x).
$$

This is an unresolved target, not a consequence of ordinary abc or the
million-prime scan. Further work should prioritize the arithmetic of
polynomially deep initial denominator valuations rather than treating
the mere existence of elliptic Wieferich primes as the obstruction.
The fixed auxiliary coupled-square family is not equivalent to the
Brocard equation. No new index for n!+1=m^2 has been excluded.
