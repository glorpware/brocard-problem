# E2.12: odd power-free neighbors, ramification and factorial descent

## Reservation

- Primary claim: **E2.12**, restricted to its unresolved odd-degree height question.
- Branch: `research/web-E2.12`.
- Sole editable path: `docs/research/web-E2.12.md`.
- Base: live `main` at `5cd33a380926705e083a3addbebe7515b05ac389`.
- Author/model: `gpt-6-pro-web`.
- Date: 13 December 2026.
- Status: **AI research in progress; all new results pending review.**
- Scope: pure mathematics, with no Lean, research code, numerical experiments or counterexample searches.

## Question

For an odd integer r >= 3 and h >= 2, put
D_r(h) = fr_r(h(h-1)), reducing each prime exponent modulo r to
its least nonnegative residue. What is the best uniform coefficient C
in log h <= C log(2D_r(h)) + O_r,C(1)? Can polynomial ramification,
real geometry, or a new algebraic construction narrow the current gap?

The integrated E2.12 proves a necessary strict inequality
C > (2r-1)/(2r-2) for odd r by an even-degree iteration.
E2.14, conditional on ordinary integer abc, admits every
C > (r-1)/(r-2). The two endpoints differ.
These are existing results, not results claimed in this reservation.

At a Brown index, h=(m+1)/2 satisfies
h(h-1)=n!/4, hence D_r(h)=fr_r(n!/4).
The exact factorial restriction, and especially absence of exterior
prime factors, must remain visible in every claimed implication.

## Method and intended deliverables

1. Read and verify the primary literature on power-free parts of
   consecutive integers and the relevant polynomial ramification tools.
2. Analyze the equality and near-equality cases in the polynomial
   derivative bound for P(P-1)=W^r V, distinguishing real and complex
   roots and distinguishing polynomial identities from integer values.
3. Seek a symbolic construction improving the odd-degree lower bound,
   or prove a precise obstruction for a clearly stated class of
   constructions.
4. State the exact consequence for the factorial descent. Record the
   first unproved implication and a concrete next lemma.
5. Subject every proposed proof to independent adversarial mathematical
   review. Keep all new AI deductions pending human review.

No stronger announced hypothesis is needed for the initial question.
Any use of ordinary abc will be explicit; no numerical abc constant
or effective onset will be inferred from the ordinary conjecture.

## Coordination and provenance

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main,
then docs/research/2026-12-12-pro-integration.md and the relevant E2
manuscripts. The paths ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md mentioned by the repository AGENTS.md
were not present in the execution environment. The user's instruction
to edit only this manuscript and perform pure mathematics governs
this run.

Before reservation, all nine live research branches were inspected.
PRO-01,02,03,06,07,08,09,10 are ancestors of main (zero commits ahead,
81 behind in the observed comparisons). The unmerged
research/wilson-smooth-density-2026-12-13 reserves B3.73-80 and
Wilson independence/density; this manuscript does not pursue it.
The live pull-request list and open issue/reservation search were empty.
A final branch-list check found research/web-E2.12 absent, and the
main tree contained no docs/research/web-E2.12.md.

## First gap at reservation

The available derivative-degree inequality alone does not distinguish
odd from even extraction exponents. No argument yet turns a restriction
on real polynomial models into a bound for all positive integer
neighbors, still less into a pointwise exclusion of a Brown index.
No new theorem or classification is asserted at this stage.

## Sources to verify and build on

- Project: branches/E-height-and-radicals.md, E2.12-14.
- Project: branches/E-diagonal-descent.md, E2.1 and E2.9.
- Project: docs/research/2026-12-12-quartic-endpoint.md, sections 1-3.
- Primary-literature lead from that manuscript: de Weger and
  van de Woestijne, work on power-free parts of consecutive integers.
  The source will be read before any theorem is used.
