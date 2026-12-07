# Protocol for paper digests

A digest is a short rewrite of one cited paper, made to save tokens in AI sessions. It keeps
the paper's mathematics and the chain of reasoning, in fewer words. It is not a summary: an AI
session should be able to check or reuse an argument from the digest alone, and go to the paper
only for details the digest marks as omitted.

A digest is not the source. `rules/mathematics.md` asks for the statement to be read in the
source before a claim relies on it. A digest points to that statement (its number and page);
it does not replace reading it.

## Input and output

- Input: the paper's literal Markdown in `data/papers/` (made from the LaTeX source, or from the
  PDF by the owner), never memory or a summary found elsewhere.
- Output: `docs/reference/papers/L<nnn>-<first author>-<year>.md`, the same name as the literal file.
- Length: about a quarter of the literal file's words. A paper that is mostly statements and
  computations can stay longer; a survey or an introduction-heavy paper should come out shorter.

## Layout

```
# L133 Habsieger 2019 — Explicit bounds for A!B! = C!
Source: arXiv:1903.08370v1 (= Fibonacci Quart. 57 (2019)); numbering as in the arXiv version.
Used by: R1.12.
Digest: <model id>, <date>, from data/papers/L133-habsieger-2019.md (sha256 first 12 hex).

## Results            the paper's main statements, each with its own number
## Notation           only symbols used in more than one place
## Proofs             one section per proof, numbered as in the paper
## Computations       what was computed, by what method, the range, how long, and the result
## Open / remarks     the author's own open questions and suggested improvements
## Cites              only the references the arguments use: [n] author year, what is used
```

## Rules

1. **Statements are exact.** Every numbered theorem, lemma, proposition, corollary, definition
   and conjecture keeps its number, its hypotheses and its conclusion with the same formulas and
   constants. Wording may shrink; quantifiers, ranges and conditions may not. Unnumbered
   statements that a proof uses get a label such as `(L2.a)`.
2. **Numbers stay findable.** Equation numbers are kept as `\tag{n}` wherever the equation is
   kept, so that "(3)" in the paper and in a claim mean the same thing. An equation that is
   dropped is not renumbered around.
3. **Proofs become step chains.** One line per step: the new fact, then `⇐` and its reasons
   (lemma numbers, equation numbers, "convexity", "Stirling (6)"). Keep every inequality with an
   explicit constant, every case split and every threshold such as "for B ≥ 35". Algebra that a
   reader can redo in a minute becomes "⇒" without the intermediate lines.
4. **Omissions are marked.** Anything left out that carries content is replaced by
   `[omitted: what, §/p.]`. Motivation, history, the survey of earlier work and restated results
   go without a mark.
5. **Nothing is added or fixed silently.** No new mathematics, no corrected constants, no
   modern notation for the author's. If the source looks wrong or inconsistent, write
   `[note: ...]` with what was seen, and keep the source's text.
6. **Notation is the author's.** Same letters and the same function names; a notation table only
   for symbols used across sections.
7. **Computations are facts.** Keep the software, precision, range, running time and outcome:
   they decide whether a computational claim can be relied on.
8. **References shrink.** Keep only the references that an argument uses, with what it uses
   from them. Their numbers stay as in the paper.

## Checks

A digest is done when all of these pass:

- **Script check** (`scripts/check_digest.py`, to write): every theorem-like number and every
  `\tag` in the literal file is either in the digest or inside an `[omitted: ...]` mark; every
  display formula of a numbered statement appears in the digest with the same LaTeX after
  normalizing spaces; the length is reported.
- **Independent read**: a second agent that did not write the digest compares it with the
  literal file and lists changed statements, lost hypotheses, lost cases and anything added.
  Findings are fixed or written as `[note: ...]`.
- The header names the model, date and literal file hash, so a digest of an outdated file can
  be found.
