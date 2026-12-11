# Handoff: exact Pell dilation spectrum and conductor limits

Branch: `research/side-pell-exact-dilation-spectrum`.

Base: `1b9187c444631a7887f18b80a284ffe490832830`.
Reservation commit: `9408f127e160900f34eba5c8c2eec0252bc7c07d`.
Research milestone: `a2cb27474b0d976e0283644001c4166f3e55f670`.
The latter's branch head, parent and full tree were read back from GitHub
and matched the locally verified objects. Main was unchanged at readback.
This handoff is a subsequent documentation commit on the same branch.
Nothing was merged.

## Strongest result

For `n>=5`, write `n!=Ds²`, and let
`A+B sqrt(n!)` be the fundamental positive norm-one unit of the integer
order `Z[sqrt(n!)]`. Put `H(f)=h⁺(4Df²)`. For every positive integer `d`
whose prime divisors are at most `n`,

\[
\boxed{H(sd)/H(s)=\gcd(d,B).}
\]

Thus, once the immediate tests `H(ps)=H(s)` pass for every prime `p<=n`,
all later conductor tests using those same primes also pass. Going
deeper in this particular conductor family cannot reveal a new
exact-valuation obstruction. The proof includes an explicit `n=4`
counterexample to dropping the lower cutoff.

The companion criterion is complete: positive integer solutions of
`r(r+1)=(n!/4)t²` with `gcd(t,n!)=1` exist exactly when `gcd(B,n!)=1`.
When they exist, all of them are powers of that generator with exponent
coprime to `n!`. They share a single ordered factorial-block assignment.
The criterion completes A6.48–A6.49 by including primes in `(n/2,n]`,
whose target coefficient valuation is zero.

The all-exponent proof uses the stronger local identity
`vp(B_a)=vp(B)+vp(a)` for every `p<=n`, `n>=5`. The exact capped identity
`gcd(B_a,n!)=gcd(aB,n!)` holds already at `n=4`. The elementary source
arguments handle 2, 3, the `n=5` boundary, and nonfundamental witnesses.

## Evidence and status

| Records | Status | Evidence |
| --- | --- | --- |
| A6.64–A6.68 | `derived` | Complete written proofs passed an independent hostile AI review. |
| A6.69 | `computed` | Two independent exact implementations agree at every `4<=n<=55`. |
| Standalone Lean ingredient | Unbuilt draft | Source supplied; no Lean/Lake runtime or axiom audit available. |

The computation compares 512 prime profiles and 61,440 uncapped
valuations for exponents `1..120`. All 61,200 cases with `n>=5` obey
the full valuation law. The 40 exceptions at `n=4,p=3` are exactly
the expected multiples of three. There are 34 compatible and 18
incompatible indices in the tested range.

The five terminal-prime exclusions beyond every positive-depth test are
`n=8,9,19,44,55`, witnessed respectively by `q=5,5,11,23,53`.
They exclude coprime dilations at every height by the theorem, but lie
inside previously known Brocard search ranges. No search extension,
unconditional finiteness or full Brocard classification is claimed.
No class numbers were independently enumerated; computed ratios are
deductions from certified unit indices.

Both retained JSON outputs replayed byte for byte. A changed local index
was deliberately rejected by the comparison. The database check
preserves all 1,296 pre-existing claims and every pre-existing source,
dependency, review and computation. All 1,302 evidence requirements and
foreign keys pass; the generated index matches, new translations and
materialized digests pass, and the existing Lean root/audit are unchanged.
This is targeted validation in a sparse checkout, not a full project
file-presence gate or integrated Lean build.

## Reproduction and navigation

Run from the repository root:

```sh
python3 scripts/arithmetic/verify_pell_exact_dilation_spectrum.py --through 55 --out docs/data/pell-exact-dilation-independent.json
python3 scripts/arithmetic/pell_exact_dilation_spectrum.py --through 55 --out docs/data/pell-exact-dilation-primary.json --compare docs/data/pell-exact-dilation-independent.json
```

- [Claim translations and limitations](../../branches/A-pell-exact-dilation-spectrum.md)
- [Complete proof, primary-source normalization, and failed extensions](A6-exact-dilation-proof.md)
- [Independent AI referee](A6-exact-dilation-referee.md)
- [Computation methods and exact verification scope](A6-exact-dilation-verification.md)
- [Validation results and artifact hashes](../data/pell-exact-dilation-validation.json)
- [Branch and claim-ID coordination snapshot](../data/pell-exact-dilation-registration-heads.json)
- [Unbuilt Lean auxiliary](../../lean/PellExactDilationDraft.lean)

The source audit read Sanna's Lucas valuation results and the
Kaneko–Sakata–Takeuchi wide class-number formula, explicitly deriving
the narrow positive-unit normalization. All deductions here are
unconditional; neither abc nor the project's announced hypotheses
are used.

## Coordination and merge considerations

The initial and post-reservation branch lists showed only main and this
reservation. Later plans on the moving-prime smooth-support,
uniform sparse-support, Padé triple-cutoff and Frey two-isogeny branches
were read; their mathematical deliverables are distinct. Immediately
before registration all six active branch heads had the same base
`claims.sql` blob, and A6.64–A6.69 were unused. The stored snapshot gives
the exact heads and blob hashes.

Other research branches may add their own records before merge. Reconcile
the text database by retaining both sets of evidence, checking claim IDs
and integer row IDs, then regenerate `INDEX.md`; do not resolve a
concurrent registry conflict by discarding either side's records.
The standalone Lean source stays outside generated imports until its
pinned build and axiom audit are actually performed.

## Most important open question

The compatible case still requires `B=1` to solve Brocard. At `n=10`,
the least coefficient is `B=4301`: its entire factorial-prime conductor
family is flat and it has infinitely many admissible dilations, but no
Brown solution. Therefore the next useful obstruction must control the
size of `B` or its primes above `n`, or use additional information from
another invariant. The deeper ratios in the already-flat family cannot
supply that missing information.
