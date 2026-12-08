# Paper digest protocol

Upload this file with one paper (PDF or Markdown) and say: "Write the digest of this paper
following the protocol", or "Continue the digest from page N" with the unfinished digest attached.
A `JOB.md` uploaded with the paper gives its key, its files and any paper-specific instructions;
where it differs from this protocol, the job wins.

## Goal

A digest is a short rewrite of one paper that keeps its mathematics and its reasoning in as few
words as possible. A reader must be able to check or reuse every argument from the digest alone.
It is not a summary: nothing that carries mathematical content may disappear without a mark.

## Output

One Markdown file, `digest.md`, committed and pushed to the repository (see Delivery below).
Its first line is the progress line:

```
L133 | pp 1-8 of 8 | done
```

the paper's key (given with the upload; write `L???` if none was given), the pages covered so far
and the total, counted in the PDF file (its first page is 1, whatever number is printed on it), and `done` or `partial`. When a paper is too long for one answer, stop at
the end of a section, write `partial`, and continue later from the next page: the continuation
appends to the same file and updates the progress line.

Then, in this order:

```
# Title
## Results      every main theorem, exact
## Notation     symbols used in more than one place
## Proofs       one block per numbered statement, in the paper's order
## Computations what was computed, how, range, time, result
## Remarks      the author's open questions and suggested improvements
## Cites        only references an argument uses: [n] Author year: what is used
```

Leave out authors, affiliations, abstract, acknowledgements and the reference list: credit is
kept in a separate file.

## Delivery

The result must be committed and pushed; a digest that is only in the chat is not delivered.

1. Work on branch `paper-digests` of https://github.com/glorpware/brocard-problem.
2. Write `docs/reference/papers/<folder>/digest.md`, where `<folder>` is the name `JOB.md` gives
   (such as `L007-dabrowski-2012`), and `docs/reference/papers/<folder>/credit.toml` from the
   `credit.toml` attached to the job, with `date` (YYYY-MM-DD), `pages` (the pages covered) and
   `who` (your model name) filled in, and `status` set to `"draft"` when the digest is `done`
   (leave `"in progress"` when it is `partial`). Change no other file.
3. Commit those two files with the message
   `docs(reference): add the digest of <key>` (or `extend` for a continued `partial` digest),
   ending with a line `Model: <your model name>`.
4. Push to `paper-digests`. If the push is rejected because the branch moved, pull with rebase
   and push again: other papers' folders never conflict with yours.
5. Reply with the commit id. If you cannot commit or push, say so and give `digest.md` and
   `credit.toml` in two code blocks instead, so the owner can commit them.

## Rules

1. **Statements are exact.** Every numbered theorem, lemma, proposition, corollary, definition,
   conjecture and remark keeps its label and number (`Lemma 2.3.`), all hypotheses, every
   quantifier and range, and every constant digit for digit. Only wording may shrink.
2. **Numbers stay findable.** A kept equation keeps its number at the start of its line: `(3) ...`.
   Unnumbered facts a proof refers to get a label like `(2.a)`. Never renumber.
3. **Proofs are step lists.** One line per step: `- new fact <= reasons`. Reasons are labels
   (`Lemma 1`, `(7)`) or a few words (`convexity`, `AM-GM`). Keep every explicit inequality,
   constant, case split and threshold ("for B >= 35"). Skip algebra a reader redoes in a minute.
4. **Cuts are marked.** Content left out becomes `[omitted: what, p. N]`. Motivation, history,
   surveys and restated results go without a mark.
5. **Nothing is added or fixed.** No new mathematics, no corrected constants, no renamed
   symbols. If the paper looks wrong or inconsistent, keep its text and add `[note: what was seen]`.
6. **Pages are tracked.** Start each section's first line with its page in the PDF file (first
   page = 1) in brackets: `[p. 5]`. This is how progress and citations are checked.

## Notation: plain text, not LaTeX

Write formulas as plain text. LaTeX costs many characters for the same content. Use it only
where plain text would be ambiguous or unreadable (matrices, integrals with long limits,
stacked conditions), inside `$...$`.

| Write | Not |
| --- | --- |
| `log(B+1)/log 2` | `\frac{\log(B+1)}{\log 2}` |
| `(a+b)/(c+d)`: brackets around any sum in a fraction | `a+b/c+d` |
| `x^2`, `x^(k+1)`, `a_i`, `a_(i+1)` | `x^{k+1}` (braces are fine too) |
| `<=`, `>=`, `!=`, `=>`, `<=>`, `->` | `\le`, `\Rightarrow`, and also `≤`, `⇒`, `→` (more tokens) |
| `sqrt(2)/3`, `n!`, `floor(x)`, `ceil(x)`, `binom(n,k)` | `\sqrt{2}/3`, `\lfloor x\rfloor` |
| `sum_(k>=0) 1/(z+k)^2`, `prod_(i=1..k) (B+i)` | `\sum_{k=0}^{\infty}` |
| `int_0^inf f(t) dt` | `\int_0^\infty` |
| `1^3+2^3+...+n^3` | `\sum_{i=1}^n i^3` when the dots are clearer |
| `a ≡ b (mod p)`, `p | n`, `v_p(n)`, `(a|p)` for Legendre | |
| Greek as letters: `γ`, `Ψ`, `φ_2`; `inf` for infinity | `\gamma` |
| `log` is natural; `loglog x` is log(log x) | |

Precedence is the usual one: `^` before `*` and `/`, then `+` and `-`; function names apply to
the next bracket or the next symbol (`log 2`, `log(B+1)`). When in doubt, add brackets.

---

# For agents and the repository (not needed for uploads)

- **Delivery:** agents follow the same Delivery steps as uploads, with the workspace's commit
  trailers; one commit per paper, touching only that paper's folder.
- **One folder per paper:** `docs/reference/papers/L<nnn>-<author>-<year>/` with `digest.md` and
  `credit.toml`. An agent, or a ChatGPT result filed by the owner, changes only that folder.
  Claim a paper by committing its folder with `credit.toml` saying `status = "in progress"`; never
  edit another paper's folder. No shared file is edited by hand: the overview is computed.
- **`credit.toml`** holds credit and provenance: the citation (authors, title, venue, year,
  DOI or arXiv id), the license of the source, the file the digest was made from and its sha256,
  and one entry per contribution (who: model id or "ChatGPT, uploaded by the owner"; date; pages).
- **Progress** is the progress line of each `digest.md` (pages done / total); the checks below
  add the share of numbered statements and equations covered.
- **Checks** before `status = "checked"`: a script compares the digest with the literal Markdown
  in `data/papers/` (every theorem and equation number is kept or inside an `[omitted]` mark;
  statements keep their constants); then an agent that did not write the digest reads both and
  lists changed statements, lost hypotheses or cases, and additions.
- A digest does not count as reading the paper (`rules/mathematics.md`): a claim relies on the
  statement in the source, which the digest's page marks point to.
