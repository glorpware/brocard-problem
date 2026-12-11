# Publication record: sharp exponent capacity

Date: 2026-12-10.

The research milestone was published on
[`research/side-exponent-capacity-sharpness`](https://github.com/glorpware/brocard-problem/tree/25c3d15125b4d7913026701ccb5c97427c9005ae).

- Verified research commit: [`25c3d15125b4d7913026701ccb5c97427c9005ae`](https://github.com/glorpware/brocard-problem/commit/25c3d15125b4d7913026701ccb5c97427c9005ae).
- Exact tree: `1a6e12c4c486c4c3b7b225924d6e38df330990f8`.
- Reservation parent: `1d5beeae6d1997384b3891d29290c8f5ff70f387`.
- Unchanged main at read-back: `1b9187c444631a7887f18b80a284ffe490832830`.

After the non-forced update with an expected-head lease, separate authenticated
reads verified the live branch head, commit parent, tree and all 26 changed
file blobs against the local staged Git objects. Every one of the 1576
unchanged main blob entries retained its original object and mode. The local
checkout was synchronized to the exact remote commit object and was clean.

The final metadata check passed 63 targeted checks. All 1296 pre-existing
claims and every pre-existing source, review, dependency and computation row
were preserved; six claims, five dependencies, five review records, two
computation records and 24 source records were added. H5.8, H5.10, H5.11 and
H5.12 are `derived`; H5.9 and H5.13 are `computed`. No new claim is formalized.
The unchanged generated Lean root/audit manifests were compared by Git object
hash, which is not a Lean build or axiom audit.

[Research handoff](H5-sharp-capacity-handoff.md) ·
[Canonical proof](H5-sharp-capacity-proof.md) ·
[Machine-readable publication read-back](../data/sharp-exponent-capacity/publication.json) ·
[Targeted verification and file hashes](../data/sharp-exponent-capacity/verification.json).

This record is added in a subsequent documentation commit. Its recorded
verification applies to the research milestone above; the final response
identifies the separately read-back branch tip containing this record.
