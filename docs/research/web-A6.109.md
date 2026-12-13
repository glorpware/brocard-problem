# A6.109: continued-fraction cycles and the period of a Brown index

**Reservation and initial research plan. AI mathematical work pending review.**
Author/model: gpt-6-pro-web. Date: 13 December 2026.

## Question, method and scope

- Primary claim: A6.109 (period floors for a new Brown index), with its cycle inequality A6.108.
- Branch: research/web-A6.109.
- Sole edited path: docs/research/web-A6.109.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Question: Can the reduced continued-fraction cycle inequalities improve the loss E <= ell/9 + O(1), and hence the necessary lower bound on the period of sqrt(sf(n!)) at a hypothetical further Brown index?
- Method: retain the exact denominator recurrences at repeated visits to P=floor(sqrt(D)), study consecutive gaps of length three and reflection of the least period, and compare the resulting unit-height bounds with factorial growth. Seek a structural obstruction rather than a numerical scan.
- Scope: pure mathematics and verified literature only. No Lean, research code, numerical experiments or counterexample searches. All results, if obtained, will carry their hypotheses, proofs, first gap and next lemma. No claim of a proof of the full Brocard conjecture or of literature priority is made.

## Starting point

Write n!=D s^2 with D>1 squarefree. At a Brown index write m+sqrt(n!)=eta^h, where eta is the least totally positive maximal-order unit. Let ell be the ordinary continued-fraction period of sqrt(D). The existing manuscript docs/research/2026-12-12-period-and-support.md, Section 1, proves a bound through a reduced cycle x_i=(P_i+sqrt(D))/Q_i:

Lambda^2 < 16^t (2sqrt(D))^(ell+E),

where t counts visits P_i=floor(sqrt(D)) and E <= ell/9+O(1). Together with eventual h<=2, this gives ell >= (9/(10 log 2)-o(1)) log n. The combinatorial loss is largest when gaps of length three predominate. The present reservation asks whether their exact arithmetic is compatible with that extremum.

The first gap is a uniform improvement of the cycle inequality; no such improvement is asserted in this reservation. A useful next lemma would bound the combined contribution of consecutive length-three return gaps more sharply than multiplying the independent boundary estimates.

## Hypotheses and evidence policy

Ordinary abc is a standing project hypothesis but is not needed for the initial continued-fraction question. Any deduction using abc, an announced theorem, a finite classification, or an existing nontrivial project result will identify it explicitly. Existing AI deductions are not silently upgraded to published or human-reviewed theorems.

## Coordination

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md from live main. The referenced local ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md, and their /workspace counterparts, were absent. User instructions on pure mathematics and editing only this manuscript govern this run.

Inspected every live research branch by comparison with main. Eight PRO branches have zero commits ahead and are incorporated into main. The active web-E2.12 manuscript concerns odd power-free heights and Shabat polynomials; the Wilson smooth-density branch reserves Wilson independence/density. Both are outside this scope. Open pull requests and open issues were empty. A fresh branch listing and main tree inspection showed this branch and manuscript absent immediately before creation. The reservation will be committed and pushed immediately, followed by a collision recheck.
