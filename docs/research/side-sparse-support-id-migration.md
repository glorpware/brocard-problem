# Concurrent identifier collision and final registration

Date: 2026-12-10. Branch: `research/side-uniform-sparse-support`.

Immediately before the original registration, all then-current branches
had main's identical claims blob
`f234a5193ba0be2a768d0b179d78a7f129c86f0a`. The rank-one claims were
published provisionally as T5.1--T5.3 under a new organizing group T5.

The final read-back audit discovered that the independent branch
`research/side-moving-prime-smooth-support`, at
`06ce31102971eb1f444c62e9e85d6c02010baf94`, had registered its distinct
moving-prime results as T5 and T5.1--T5.8 during the same period.
This was a namespace race, not a mathematical overlap or a change to main.

The final registration on this branch is:

| Provisional local registration | Final canonical ID | Mathematical content |
| --- | --- | --- |
| T5.1 | T1.24 | Elementary exponent ceiling and local prime-power bound |
| T5.2 | T1.25 | Complete two-method finite census |
| T5.3 | T1.26 | Sharp global one-depth classification |
| T5 organizing record | withdrawn | Existing group T1 supplies the organization |

The replacement identifiers were checked against all current branch
heads immediately before registration and were unused. They extend the
existing T1 smooth-neighbour family, whose largest main ID was T1.23.
W4.2--W4.5 are unchanged. No other branch was edited.

To avoid treating colliding provisional IDs as reusable canonical records,
the working claims database was reconstructed from unchanged main and
only this branch's final additions were registered with the normal claims
tool. The earlier provisional registrations remain visible in this
branch's published history and are explicitly withdrawn from its final
state. All original main claims, sources, dependencies, computations and
review rows are preserved. The final total is 1,303 claims, seven more
than main: one published, five derived, and one computed.

The proof note changes only the three claim labels and their cross-references.
The new source and data are byte-identical to those independently replayed.
The review record retains its historical hashes and an additional
confirmation of the label-only migration. `INDEX.md` is regenerated from
the final database; the provisional `ai/T5.md` is replaced by `ai/T1.md`.

This correction adds a normal forward commit. It does not rewrite any
published branch history or merge main. The final handoff and final
response identify the corrected IDs and final branch head.
