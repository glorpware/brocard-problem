# Research prompts

Reusable prompts for the four kinds of task in the workspace rule `mathematics.md`.
They come from the saved ChatGPT conversation (response 1, section 0.2) and are adapted
to the workspace rules: no novelty claims, scores are judgment, statuses are the rule's.
Each task starts from `ai/DIGEST.md` and the claim it works on, and ends by updating that
claim and its digests.

## Explore one subproblem

> Investigate one precise subproblem of claim `<ID>`. Search the literature and Mathlib
> first. Return the definitions, the strongest known results with theorem numbers, a
> candidate lemma, a proof attempt, counterexamples tried, the obstruction, and the next
> action. Label every unproved assertion with a status. Don't repeat background.

## Hostile referee

> Act as a hostile mathematical referee of claim `<ID>`. Find the first invalid inference.
> Test boundary cases, hidden assumptions, quantifiers and equivalent reformulations.
> Give a counterexample if you can. Edit nothing; report `passed` or `failed` with the
> reasons.

## Formalize in Lean

> Formalize the stated claim `<ID>` in Lean 4 with Mathlib. Search existing declarations
> and the Formal Conjectures statement before defining anything. Prefer reusable lemmas.
> No `sorry` and no new axioms. Say whether the code compiled, and distinguish compiled
> proofs from untested code. Write one theorem per file under `lean/Brocard/`.

## Rank branches

> Rank the open branches of the claim tree by mathematical leverage, feasibility,
> potential for a partial result and formalizability. These are your judgment, not
> probabilities. Keep failed approaches and side observations: list them in the branch
> file or `parking-lot.md`. Do not call anything new.
