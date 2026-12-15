# ChatGPT research brief · Counting Brown indices

## 1. Accept the assignment and open the research branch

You are ChatGPT leading a research collaboration in analytic and computational number theory. Let $B(X)=\operatorname{card}\lbrace n\in\mathbb Z_{>0}:n\le X,\ n!+1=m^2\ \text{for some }m\in\mathbb Z\rbrace$. Determine the strongest unconditional upper bound you can defend for $B(X)$. The immediate question is whether the factorial divisibility shared by nearby solutions gives a polylogarithmic bound. Challenge the argument on page 3. If it is already established on the branch you receive, identify the next unresolved implication for an isolated solution and work on that.

**GitHub authorization.** I authorize you to create a dedicated research branch in `glorpware/brocard-problem`, commit the evidence and deliverables to that branch, and push it to that repository. The requested delivery is a verified remote branch tip. Use the GitHub tools, connected coding environment, or authenticated checkout actually available in this chat. A checkout on the original researcher's computer is optional.

**Select the base before writing.** Inspect the repository's default branch, the research refs, and the supplied attachments. The known research checkpoint is `9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495` on `research/factorial-pell-surfaces`. Prefer the latest verified descendant containing the relevant research. Record the full base SHA and how you established ancestry. If the checkpoint is absent from GitHub but available in an authorized checkout, branch from that commit there. If only the default branch is available, branch from its current SHA, identify any missing claims, and use the attached material as attributed research input. A local tracking ref alone does not establish what GitHub currently hosts.

Use a fresh, collision-checked name such as `research/chatgpt-brown-packing-YYYYMMDD`. In a shell-backed session, after setting `branch`, `base_sha` and `workdir` to the chosen name, full SHA and a fresh directory, run `git worktree add -b "$branch" "$workdir" "$base_sha"`. Work inside that directory. With a writable GitHub integration, create the new ref at the selected SHA. Read `AGENTS.md`, `README.md`, `ai/DIGEST.md` and the proof map in `docs/fable/PACK.md` where available. Treat `claims.sql` and the proof files at the selected SHA as authoritative. Record newly observed drafts separately. Dispatch the side agents on page 4 as soon as they have a common baseline.

## 2. Map the evidence already available

**The counting benchmark.** Claim C5.1 records Bui, Pratt and Zaharescu, *Power savings for counting solutions to polynomial-factorial equations*, Theorem 1.1 and Remark 1.4. For fixed integral $P$ of degree at least two and fixed nonzero integral $s$, the cited bounds include $O_{P,s,\varepsilon}(X^{12\sqrt2-16+\varepsilon})$ solution indices for $P(x)=s\thinspace n!$. Specializing $P(x)=x^2-1$ gives the unrestricted Brown benchmark in the checkpoint. Read the precise hypotheses and the literature since that paper before making a priority claim. DOI `10.1016/j.aim.2023.109021`.

**Spacing and the finite search.** C5.6 identifies $(5,7)$ as the only solution pair with gap two and excludes gap four. C5.10 excludes consecutive starts $n\ge10^{15}$ unconditionally. Its proof compares a 7-adic factorial valuation to a two-logarithm bound in a real quadratic field. C5.11 is the Lean proof of its real numerical margin. P2.1 records the published search through $10^9$. P2.2 shows that an archived 2020 routine supplied with the exact preceding factorial residue gives a wrong first-prime decision at $n=562942503673650$. A different prime excludes that index. Coverage between $10^9$ and $10^{15}$ still matters to a complete classification of adjacent pairs. See `branches/C-adjacent-factorial-squares.md` and `branches/P-problem.md`.

**Restricted single-index results.** At $n\ge4$, a Brown solution splits $n!/4=a(a+1)$. B8.32 bounds the count of indices with $n!=4t^2(t^2-1)$ by $O_\varepsilon(X^{11/12+\varepsilon})$. B8.33 gets that exponent in $[X,3X/2]$ when either neighbor has squarefree part $\le Q(X)$ and $\log Q=o((\log X)^2/\log\log X)$. N4.67 bounds the number of eligible small quadratic discriminants across this interval. N4.68 gives $\log|\Delta|>0.17\sqrt n$ eventually under Dirichlet GRH. N4.69 formalizes both underlying norm identities. Neither the count nor the field restriction excludes an individual large solution.

**Structural routes.** I3.9–11 give runs of Wilson certificates, with their density-one assertion quantified for fixed run length. R4.19–28 distinguish the four-factor polynomial Pell unit from the six-factor case, where every polynomial unit is constant. On an integer fiber one still needs the exact prescribed coefficient. At $n=10$ the first full-conductor return overshoots by a factor of 4301. E1.1 gives finiteness under ordinary integer $abc$. At the reference commit unconditional finiteness and the exact list of all indices remained open. That commit recorded 1,318 claims, 1,562 dependency edges, 343 audited Lean declarations and 484 passing tests.

## 3. Reconstruct the candidate proof

Two working notes were observed beyond the reference commit, `branches/C-brown-index-count-review2.md` and `branches/C-polynomial-factorial-count-review2.md`. The first proposes an unconditional $B(X)\ll(1+\log X)^3$; the second proposes a fixed-polynomial extension. The notes and associated Lean sources were uncommitted when inspected. On your selected branch, check whether either has since been registered, independently reviewed or built. The following is enough to reconstruct the Brown argument even if those notes are unavailable.

Take integers $N\ge64$ and $0\le H\le N/(10\log(2N))$. Fix $T=N!/4$, $M=\log T$ and $D=H\log(2N)$ for the entire closed interval. For each $p\mid T$, set $q_p=p^{v_p(T)}$ and $w_p=\log q_p$. Each Brown index $i$ gives $a_i(a_i+1)=i!/4$. Choose $x_i$ from $a_i,-(a_i+1)$ so that $q_2\mid x_i$. Both representatives satisfy $x_i(x_i+1)=i!/4$. Each $q_p$ lies entirely on one side, giving a sign $s_i(p)$ according as it divides $x_i$ or $x_i+1$. The dyadic signs agree across the window.

**Decisive arithmetic check.** For $i\ne j$, prove $x_i\ne x_j$. Show that the product of the $q_p$ on which the two signs agree divides $x_i-x_j$. Use an upper bound for $|x_i|$ valid for both signed representatives. Audit the claimed error term

$$
\sum_{p\mid T} w_p s_i(p)s_j(p)
 \le 2\log|x_i-x_j|-M \le D+4\log 2=:E .
$$

For an independent derivation, put $R=j!/i!$ for $i<j$. Given signed representatives $u,v$, verify $\gcd(u,v)^2\mid Ru-v$, prove nonvanishing, and bound the four intersections of the two prime-power partitions.

**Packing and scale.** Expand the squared norm of the sum of the $K$ sign vectors. The aligned dyadic coordinate gives a lower bound, while the diagonal terms each equal $M$. Verify

$$
K^2w_2\le KM+K(K-1)E,\qquad
 w_2=(N-s_2(N)-2)\log 2 ,
$$

where $s_2(N)$ is the binary digit sum. Check the claimed $w_2\ge N/2$, $E\le N/4$, and $K\le4\log N$, including the empty window of solutions. On every dyadic interval, construct the actual integer blocks, bound the last block, then sum. An infinite set can satisfy a polylogarithmic counting bound; identify what would additionally force finiteness.

## 4. Launch independent agents and integrate their results

Use the parallel research or coding agents exposed by this ChatGPT session. Launch them yourself and continue the lead's work while they run. Keep one coordinator slot and use up to three independent workers in the first wave. Give each its own question, the chosen SHA and named sources. Send the first worker its isolated brief below, without the proposed bound or the proof sketch. A fresh reviewer should see the final manuscript and its inputs before seeing the authors' verdicts. If the session lacks independent workers, perform clearly labeled sequential passes and leave independent review pending.

- **Arithmetic worker.** “For Brown indices in a short interval about $N$, encode both roots of each coprime split of $i!/4$ against $N!/4$. Derive the strongest uniform restriction you can on two rows' common prime-power assignments. Include all signs, the power of two, distinctness and boundary cases. Return a proof or an explicit obstruction.”
- **Packing worker.** “Given sign vectors of coordinate weights totaling $M$, one aligned coordinate of weight $w_2$, and pairwise inner products at most $E<w_2$, derive the sharp inequality this information gives for the number of rows. Test it on synthetic data independently of factorials. Work out the global count assuming the proposed window estimates.”
- **Literature and scope worker.** “Check the published counting benchmark against the primary paper. Compare the candidate with larger-sieve and Vandermonde determinant bounds. Stress-test the generalization $P(x)=s\thinspace n!$ for repeated roots, a pure power, denominators, a nonmonic leading coefficient and a prime dividing a resultant. Report the earliest unsupported step and the exact scope of each cited theorem.”

The lead reconciles conflicting reports by reproducing the calculation on which they disagree. Give an available worker the integrated proof for hostile review. Assign formalization only after inspecting the current versions of `FactorialPairGcd.lean`, `WeightedSignPackingEnergy.lean`, `BrownWindowData.lean` and `DivisorPacking.lean` in `lean/Brocard/Analytic/`. Give each editor one owned file or module. Keep the shared register and generated indexes with one integrator. If the Brown estimate survives, pursue the fixed-polynomial determinant argument separately by testing the valuation gained by grouping roots above one good prime against the archimedean Vandermonde bound. If it fails, retain verified lemmas and redirect a worker to the isolated Pell coefficient or the missing finite interval.

## 5. Verify, commit and push to GitHub

Produce a research note stating the theorem with quantified hypotheses, the proof, the strongest objection tested and the remaining obstruction. Record each claim according to its evidence. A written deduction requires independent mathematical review for the project's `derived` status. A finite computation needs a range and an independent replay. A `formalized` claim names the exact Lean declaration that passed the pinned build and standard-axiom audit. An unresolved step earns a reproducible obstruction or counterexample in the note. Such a finding is a legitimate branch deliverable.

Update applicable claim records through the project tooling. Refresh the affected digests, index, Lean imports and compact pack where the registered changes require them. Run `python3 -I scripts/check.py` from the project, the relevant tests, and the workspace checker when working in the owner's full workspace. For changed Lean claims use the pinned project build and declaration audit. Report actual results, including unavailable checks, beside the scope they verify.

**Deliver the branch.** Inspect the staged diff and commit only the files produced for this investigation. Use the repository's commit convention, record what the change establishes, and include its verification evidence. In a shell-backed session, after setting `branch` to the new branch's actual name and staging the reviewed files, run these commands.

```sh
git diff --cached --check
git diff --cached --stat
git commit -F "$message_file"
git push -u origin "HEAD:refs/heads/$branch"
git rev-parse HEAD
git ls-remote --exit-code origin "refs/heads/$branch"
```

Prepare `message_file` with the actual commit message first. Verify that both SHA values match and that `origin` is the intended GitHub repository. In an API-backed session, commit the reviewed file set to the dedicated ref, then read the branch ref again and compare its returned commit SHA to the created commit. Use a fresh suffix for a name collision. The delivery scope ends at the pushed research branch; merging, rewriting another contributor's history and publishing a paper require separate instructions.

Return the clickable GitHub branch and commit URLs, the full SHA, the base SHA, the strongest result with its evidence status, and a short test report. If the session has read-only repository access, complete the analysis, supply the patch or changed files, and identify the missing write capability. Report a successful push only after GitHub confirms the intended commit.
