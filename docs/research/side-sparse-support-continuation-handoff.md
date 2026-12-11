# Sparse-support continuation handoff — 2026-12-11

Branch: research/side-uniform-sparse-support (no merge, no additional branch).
Reservation: 465fe0f23b181027ad57c770e5b7c18621f09c79.
Proof commit: 21c9089dbfee71cf827a2f2dbd89a97d384779e9.
Finite evidence commit: 3a10997b433663bfebaf2e27ab25cdb8819584d8.

## Main result (unreviewed written deduction)

For all sufficiently large n, uniformly in integer k>=3 and x>=2, if x^k-1=Qn! with positive integer Q, then Q>4^n. For k!=4 the stronger Q>4^n*sqrt(n!) follows. Neither abc nor GRH is used. There is no numerical onset. Degree four uses a signed second-order factorial mass with c_4-log4>0.0075 certified by two integer interval methods. The degree-three case uses the sign of the analogous character logarithmic derivative, and the proof treats moving odd primes uniformly. The classical higher-perfect-power exclusion for Q=1 is not new.

For fixed n>=4, every exact signed internal factorial valuation profile for m^2-1 is attained by infinitely many primes m, of relative prime density 2/n! per profile, as well as by infinitely many squarefree m of each fixed support size. Thus exact internal conditions without a height bound cannot exclude prime Brown roots. This does not construct a Brown solution.

## Evidence and reproduction

- branches/W-higher-power-multipliers.md (written argument and scope)
- scripts/arithmetic/higher_power_multiplier.py
- docs/data/higher-power-multiplier.json
- lean/HigherPowerMultiplier.lean (uncompiled standalone auxiliary draft)
- docs/research/W4-continuation-pending-registration.sql (proposed claim records, not applied)

Reproduce from repository root:
```sh
python3 scripts/arithmetic/higher_power_multiplier.py > /tmp/higher-power-multiplier.json
cmp /tmp/higher-power-multiplier.json docs/data/higher-power-multiplier.json
```

Local code SHA-256 9f7b63470c1aff67cf2aff2ba9d437fb152e2268979083c74985d8479773e83b; output SHA-256 a769fd3ad20a3856628c4ab6411a38c1e996027d16b2e977ae4ad5f7ee680ebf. The remote Git blob SHA-1 values 95e8e9ab975d118be4aeed2ab998bcc5a9a138ad and b7c611dcba477b7201195f7a8f08451ab95bcffd match the local files used for the run.

## Limitations and coordination

Current main and the active research branches were inspected at reservation; distinct from the moving-prime, signed-witness, Pell-dilation, Frey, counting, Pade/Runge and exponent-capacity continuations. W4.6--W4.11 were unused at the claim-ID check; recheck immediately before application of the pending SQL. The global claims.sql, INDEX.md and existing historical claims have not been edited because this continuation does not have the workspace claim-index generator or full verification environment. The pending SQL allocates numeric evidence IDs automatically and preserves all previous rows; it has not been applied or tested against the full repository. Written candidates retain heuristic status and the scoped finite evidence is proposed as computed. Independent hostile review, a pinned Lean build, and the full project checker are unavailable; author self-audit and two-method computation are not independent review. The original Pollack–Shapiro quartic proof was not retrieved, so J5.9 is not promoted; its historical result is supported by Berend–Harmse. No new Brown search range.

Next: connect a signed local profile to global height in the prime-root case, or obtain a stronger quartic multiplier bound beyond the signed mass argument. The principal conjecture remains open.
