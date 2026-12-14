# Odd division fields of a hypothetical Brocard solution

## Reservation and evidence status

- Date: 14 December 2026.
- Author/model attribution: `gpt-6-pro-web` (AI).
- Branch: `research/web-odd-division-field-maximality`.
- Base: live `main` at `b8e880e8832e69f9c555d469284b6b92043a58f6`.
- Owned file: this manuscript only.
- Primary question: a new direction, **odd division field maximality**; background claims E7.1–E7.3 and E3.37, not a reassignment of those claims.
- Status: reservation and proof plan; all new mathematical results are **AI proposals pending review**. No formal verification, computation, or new excluded factorial index is claimed.

### Precise question

If positive integers n,m satisfy n!+1=m² and n≥8, set a=(m−1)/2 and attach E_a: y²=x(x−a)(x+1). Does its Galois action on E_a[M] equal GL₂(Z/MZ) for every odd positive integer M? If so, what exact lower bounds follow for the degree of a number field over which an odd torsion point or a cyclic odd isogeny is defined, including simultaneous conditions at several primes?

### Method

Use the reviewed integral-Frey no-odd-isogeny result to obtain irreducibility modulo every odd prime. Use Bertrand's postulate and small factorial valuations to exhibit a multiplicative-reduction prime away from each residual characteristic whose discriminant valuation is a unit in that characteristic. Tate uniformization should supply an entire unipotent subgroup. Prove the needed finite and prime-power group lemmas directly, then check cross-prime independence rather than assuming that individual surjectivity implies a product. Derive field-degree consequences by orbit–stabilizer. Inspect primary sources for every imported theorem.

### Scope and exclusions

This reservation concerns the **full odd torsion image, entanglement, and exact degrees of fields of definition** at one hypothetical index. It does not redo the existing residual-conductor minimization (PRO-06), rational odd-isogeny exclusion (E7.1–E7.3), marked 3-division class groups, factorial-polynomial Kummer fields, Pell orders, assignment-support counts, or Wilson independence. A large Galois group alone is not a contradiction to Brocard; the manuscript must identify precisely what extra input would be required to exclude an index.

Only pure mathematics is authorized here. No Lean, research code, experiments, numerical enumeration, or counterexample search will be used. Ordinary abc and the repository's announcement hypotheses remain standing project hypotheses but are not intended inputs to this argument. Any dependent conclusion would explicitly identify such an input.

### Coordination audit before reservation

Read AGENTS.md, README.md, ai/DIGEST.md, ai/P.md, the December 14 integration and source summaries, and the relevant E7 argument. Inspected all nineteen live research branches and their reservation/topic manuscripts, with separate read-only audits of the ten web branches and the eight PRO plus Wilson branches. There were no open pull requests or issues. In particular the new joint-valuation-residue-support branch reserves K130; this manuscript does not overlap it. The eight PRO heads and Wilson head are already ancestors of main. No inspected reservation owns the precise odd-division-image question above. Branch absence and live main were rechecked immediately before creation.

The host files referenced by AGENTS.md (`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md`) are unavailable at the indicated and mounted workspace locations. This limitation is recorded; the accessible repository instructions and the user's explicit pure-mathematics, single-manuscript workflow govern this work. Git clone authentication is unavailable, so repository reads and the authorized single-branch commits use the connected GitHub interface.

### First gap and next lemma

The first unproved step in this reservation is the uniform prime-power and cross-prime image claim. The next lemma is: for every n≥8 and every odd prime ℓ, there is an odd prime p≤n, p≠ℓ, such that ℓ does not divide 2v_p(n!). This would make the local transvection primitive at every ℓ-power level. The group-theoretic lifting and entanglement arguments must then be written and challenged independently.
