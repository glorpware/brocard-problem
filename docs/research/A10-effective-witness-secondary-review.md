# Secondary review: effective signed witnesses

Reviewer: independent ChatGPT subagent `map_open_questions`.
Date: 2026-12-10.

Reviewed document:
`brocard-side/branches/A-effective-signed-witnesses.md`.
SHA-256 before the requested domain clarification:
`50152449934a0b3a899d58e016e7e07598065e2f356c8741529e1d155e0d7392`.
SHA-256 after inspection of the resolved clarification:
`81e787e943e205ebe3fcb497b323a865ce972937d5a8258a2ab622ca4d37beae`.

## Independence and scope

The reviewer previously audited Pollack and Tatuzawa and contributed the additive-tail and Euler-quotient refinements now used in A10.98. Consequently the review of A10.97–99 below is an **author/source audit**, not an independent hostile review of those analytic sections.

The reviewer did not develop the elementary results A10.100–102. Those sections received a separate **independent hostile proof review**, conditional where necessary on the explicitly named analytic result A10.99 and existing A10.2/A10.15. The latter two statements were checked against their actual Lean sources at base commit `1b9187c444631a7887f18b80a284ffe490832830`; no Lean build was attempted or claimed.

## Verdict

**PASS for the mathematical assertions of A10.100–102.** No counterexample, reversed implication, missing exceptional Pell parity, or incorrect prime/index quantifier was found.

One nonblocking domain clarification was requested and **resolved** in A10.102: if the radius `X=n^(2-lambda)` is below 2, the offset window is empty. Otherwise apply the count formulas, which are stated for `X>=2`. This matters formally because the displayed threshold does not itself assert `X>=2` when lambda is close to 2. The reviewer inspected the added sentence in the final hash above. No unresolved mathematical finding remains in the independently reviewed scope.

The source/author audit of A10.97–99 also passes. It does not substitute for an independent review of those sections.

## A10.100: exact Pell fibres

1. For `|c|>=2`, fixing the positive fundamental discriminant is equivalent to fixing the squarefree `d>1` and requiring `c^2-d*v^2=1`, `v>0`. Positive integer-coordinate norm-one units form the powers of the least such unit. The division argument preserves the ring `Z[sqrt(d)]`, norm one, and positivity, so it does not accidentally replace this unit by the maximal-order fundamental unit.

2. The expression `x_k=cosh(k log epsilon_d)` gives the exact inclusive count `2 floor(arcosh(X)/log(epsilon_d))`. Both signs of c occur and the zero-th power is correctly omitted.

3. The even identities `x_(2j)-1=2d*y_j^2` and `x_(2j)+1=2x_j^2` show that an even-index positive c is special exactly at d=2. The second expression is never an integer square, since `x_j>0`.

4. The odd identities in (16) have the correct signs. The factors `U_j+U_(j-1)` and `U_j-U_(j-1)` are positive for `x_1>=2`; the second assertion follows from the increasing positive Chebyshev recurrence. Hence a positive odd-index offset is special exactly when `x_1-1` or `x_1+1` is a square. Negative offsets are never special under the document's definition. This proves every case of (12), including d=2.

5. The only possible fundamental real coordinates below 4 are x_1=2, giving d=3, and x_1=3, giving d=2. The d=2 nonspecial count is bounded by the d=3 count. Every remaining fundamental unit is at least `4+sqrt(15)`, and d=15 has that unit with neither adjacent integer square. This proves the exact universal maximum (13), rather than merely an upper estimate.

6. Prime injectivity is valid in both directions. For odd p<r with equal kernels, r divides p+2, forcing r=p+2; then p divides p+4, impossible. Removing an odd square preserves the residue 3 modulo 4 of p(p+2), proving the factor 4 in the discriminant formula.

7. If x_k-1 is an odd prime, an even k makes it even and composite. An odd k>=3 introduces a square factor at least `(2*x_1+1)^2`. Thus k=1. This confirms the fundamental-prime assertion independently of the injectivity proof.

8. When p+2 is squarefree, its coprimality with odd p makes d=p(p+2) squarefree, and the displayed coefficient-one unit is fundamental. Neither p nor p+2 is a square, so all signed offsets in that fibre are nonspecial. The added squarefreeness assumption is not silently used in the general prime assertion.

## A10.101: actual weak-exception size

Tatuzawa's universal estimate and the weak exceptional-set definition imply
`(9/10) D^(-1/2) < L(1,chi_D) <= (theta/10) D^(-theta)`.
The bound `2 log(phi)>9/10` follows from the strict inequalities printed in the proof. Thus `D^(1/2-theta)>9/theta`; since D>1 and theta>0, also `sqrt(D)>9/theta`.

The integer-coordinate fundamental unit is strictly larger than `2 sqrt(d)`, which is at least `sqrt(D)` in both discriminant cases. This justifies the strict logarithmic denominator bound, the ordinary floor bound, and the sharper `ceil(t)-1` rounding. No assumption that the exceptional set is nonempty is made.

At epsilon=1/8 all four displayed rational parameters and `368640^2=135895449600` were checked exactly. Since `|c|>=sqrt(d+1)>sqrt(D)/2>184320`, integrality gives the claimed minimum 184321. The document correctly restricts these constants to violators of the weak 1/10 inequality; they are not asserted for the stronger 0.655 exceptional definition.

## A10.102: effective windows and one remaining prime

The parameter choices satisfy
`epsilon=lambda/16`, `theta=lambda^2/163840`, and
`(2-lambda)*(1/2+2*epsilon)=1-lambda/4-lambda^2/8`.
The resulting positive rho and the threshold `(2*C)^(1/rho)` make every nonexceptional raw witness at most n/2. This is uniform in n and c. The discriminant exception is fixed once lambda is fixed.

For a special offset, `u^2<=2*n^(2-lambda)` and `n^lambda>=288` imply `12u<=n`. The actual source `lean/Brocard/Arithmetic/SimpleBranchLifts.lean` states `factorial_simple_branch` with exactly the requirements `u>0`, `12u<=n`, p prime, p<=n, and `((u:Z)^2-c)^2=1`; it supplies every prime-power lift. CRT combines each finite list, as claimed. No global factorial solution is inferred from these local lifts.

The actual source `lean/Brocard/Arithmetic/LowerSquareWindow.lean` states `lower_square_window` for natural n,m,w,s with n>=32, the Brown equation, m=w^2+s, and 2<=s<n. Its conclusion includes p prime, s=p+1, n<2p, and p congruent to 5 or 7 modulo 8. This exactly supplies the properties used here.

At epsilon=1/8, `q<=C[p(p+2)]^(3/8)<=2C p^(3/4)`. The chosen integer P is strictly greater than `(2C)^4`. Therefore n>=2P and p>n/2 force q<p for a nonexceptional prime parameter. Prime injectivity allows at most one p across the entire remaining tail. The inequalities s=p+1<n and n<2p give `p+2<=n<=2p-1`.

The document correctly states that one p can permit several n, does not bound the unknown p, and does not identify the exceptional discriminant. Use of A10.95 is explicitly optional and is not part of this implication.

For arbitrary real lambda, choosing a smaller positive rational parameter gives the stated usual existence extension. The draft does not falsely claim an effective uniform procedure from a noncomputable real parameter.

## Independent finite diagnostics

A separate reviewer-written standard-library calculation enumerated every integer c from 2 through 100000. It factored c-1 and c+1 by a smallest-prime-factor table, formed the squarefree kernel of their product, and classified special offsets directly by integer square roots. It did not import the branch's checker or use the unit recurrence to construct the rows.

Results:

- 99,746 nonempty squarefree fibres occurred.
- The piecewise nonspecial count agreed at all 99,999 count updates.
- The universal maximum equalled the maximum of the d=3 and d=15 counts at all 99,999 integer radii.
- At X=100000 the maximum was 13, attained at d=3; d=15 had count 10.
- All 9,591 odd primes through 100000 gave their fibre's first positive coordinate p+1.
- The numerical square in A10.101 agreed exactly.

These are finite diagnostics supporting the independently checked proofs, not a substitute for them and not a newly registered computation claim. No analytic constant, exceptional discriminant, or additional Brocard root was computed.

The exact reviewer implementation and deterministic output are retained in scratch:

- `/workspace/scratch/dd578eda9d89/review_signed_pell_counts.py`, SHA-256 `2298b31b6267c9241d068f56f18e09d7e4010a0f67dbade9bb52cfb28829bd51`.
- `/workspace/scratch/dd578eda9d89/review_signed_pell_counts.json`, SHA-256 `f589b42f145d97dcf45f93f8e314711417faea21444f1e4d80b3bb9a89578593`.

Reproduction from their containing directory:

```sh
python3 review_signed_pell_counts.py --limit 100000 > review_signed_pell_counts.json
sha256sum review_signed_pell_counts.py review_signed_pell_counts.json
```

The standalone file was run after being written and produced the reported PASS result and hashes. It uses no repository modules or data files. The prime parameter range in its machine-readable output is 3 through 99999, which contains every odd prime through 100000 because 100000 is composite.

## Analytic author/source audit

The final A10.97–99 reflects the earlier source audit correctly: Tatuzawa Theorem 1 supplies a single all-conductor exception; the intermediate residue estimate uses the additive Burgess tail; the enlarged group contributes no extra L-values; and the special Euler quotient has support only at primes dividing f under the no-witness assumption. The finite-conductor search does not require an oracle for the exception.

The inequality `64^(1/4+epsilon)<12` for epsilon<1/3 is correct. The explicit divisor constant in (10) is very coarse but valid. The ledger makes clear that its analytic constant A_epsilon is effectively computable but has not been numerically instantiated. No build, axiom audit, practical numerical cutoff, or classification is implied by this review.
