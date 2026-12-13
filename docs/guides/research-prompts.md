# Research prompts

Reusable prompts for the four kinds of task in the workspace rule `mathematics.md`.
Use the project’s evidence standards. Treat scores as judgments and avoid priority claims.
Local tasks start from `ai/DIGEST.md` and the relevant claim. The integrator updates
the registry and digests after reviewing each web manuscript.

## Independent web research

Start each conversation after the preceding chat has pushed its reservation.
Use the same prompt in each chat with a GitHub connection that can create branches and commits.

```text
Prove or narrow the conjecture that n! + 1 = m² has positive solutions only at n = 4, 5, 7. Work autonomously in https://github.com/glorpware/brocard-problem. Pure mathematics only. Seek structural explanations and unexpected connections. No Lean, research code, experiments or counterexample searches.

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md. Inspect live research branches, reservations and open PRs. Choose an unclaimed question yourself. Use its primary claim ID as <key>, or a descriptive slug for a new direction.

I authorize creating and pushing one new branch per conversation from live main, research/web-<key>. Immediately commit and push your question, method and scope in docs/research/web-<key>.md. Create only if absent. If taken, choose another topic. Recheck reservations after pushing and each turn. If topics overlap, the later chat must change direction and update its reservation on its own branch.

Edit only your manuscript. Give precise statements, rigorous proofs, verified citations, explicit hypotheses, the first gap and the next lemma. Challenge your reasoning. Mark AI results pending review.

Before ending every reply, including the first, commit your work, push only your branch, verify its tip and link the commit. Never merge, force-push or delete. If blocked, report it honestly and deliver the text here.

For <ID> use gpt-6-pro-web for GPT-6 Pro or gpt-6.2-sol-web for GPT-6.2 Sol at extra-high. End each commit with

AI-Co-Author: <ID>
Model: <ID>
```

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
