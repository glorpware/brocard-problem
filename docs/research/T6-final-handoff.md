# Final handoff: moving-prime smooth support (T6)

Date: 2026-12-11. Branch research/side-moving-prime-smooth-support.
The branch is finalized for owner integration; no merge is requested.

## Research sequence

- Reservation 76d4280586a68d0fa9f7f6db9ba477dda162791e and first
  mathematical milestone 06ce31102971eb1f444c62e9e85d6c02010baf94.
- Reviewed first result eae13d8d1bb3704c8b19f3f2a6dfb0df89e3e9ef,
  registered as T6 after a concurrent T5 collision. See
  [initial evidence handoff](T6-moving-prime-closeout.md) and
  [registration map](T6-registration-and-review-map.md).
- Continuation 6230ddb99c0460939e39de381811a6ff504516d2, T6.9–T6.15:
  [Stewart rank-one bounds and exact order certificates](../../branches/T-moving-prime-stewart-order.md).
- Final continuation T6.16–T6.21:
  [rank-padding proof candidates and evidence](../../branches/T-moving-prime-rank-padding.md).

## Strongest result and exact scope

For consecutive positive n-smooth X,Y, one prescribed p|X with
v_p(X)>=v_p(n!/4), k=omega(Y), the reviewed first result gives
k(loglog n+23)>log n-2log p-loglog n-6. The final written argument
extends Stewart's artificial-rank technique to k distinct prime bases
with their own integer exponents. Put lambda=1/(7e^2). For p with
loglog p>=10 and 1<=k<=floor(lambda log p/loglog p), it proves
the explicit local candidate

    v_p(prod q_i^b_i-1) <
      40000 (log p)^5 p exp(-lambda log p/loglog p)
         prod(log q_i) log(max(2,max |b_i|)).

Combining it with T6.2 gives the height-free inequality
n<400000 p^2 (log n)^(k+6) exp(-lambda log p/loglog p).
At p<=sqrt(n) exp(beta log n/loglog n), beta<lambda/4,
it forces liminf k(loglog n)^2/log n>=lambda/2-2beta.
In particular fixed k cannot occur even at sqrt(n) multiplied by
exp(c log n/loglog n) for c<lambda/4. A weaker explicit consequence
at p<=sqrt(n) is k>(lambda/4)log n/(loglog n)^2 for loglog n>=14.
All statements are one-depth relaxations. No new Brown index is
excluded beyond the prior search, and R4.7's full-product support
bound is stronger in its own setting.

Rank one has additional structure (unreviewed T6.9–T6.12): uniform
exponent decay, no prescribed-prime lifting eventually and a bound
on how many prime bases can meet the full prescribed depth. The
finite order scan T6.13 and small census T6.14, with the written
transfer T6.15, cover 10<=n<=100000,p<=n/3,k=1; the seven surviving
indices 21..27 use the same X=6860,Y=6859 pair. They are not Brown
solutions. Fermat numbers (reviewed T6.7) show growing support
cannot be forced for unrestricted p<=n.

## Evidence inventory and limitations

| Claims | Status and verification scope |
| --- | --- |
| T6.1–T6.5,T6.7–T6.8 | Derived after independent AI review on the first milestone; auxiliary Lean T6.8 draft. |
| T6.6 | Computed dual binary census, 27 tuples; 8270 bounded-height diagnostic records. |
| T6.9–T6.12,T6.15 | Written deductions, heuristic pending independent review; no new conjectural hypothesis. |
| T6.13–T6.14 | Computed two-path order and smooth-neighbour censuses; previous execution reports and source hashes retained. |
| T6.16–T6.20 | Written proof candidates from Stewart Lemma 5, Rosser–Schoenfeld (3.13), and the reviewed height bound; heuristic pending independent review. |
| T6.21 | Computed finite rational/modular audit, 55584 records per path, 1476 structures, nine scalar anchors. |

New primary-source checks in the final continuation: rendered Stewart
manuscript pp.8–9,11–12 and Rosser–Schoenfeld printed p.69, with
the full parameter specialization in the final proof note. The
original external proofs were not reconstructed. The main analytical
advance is not independently reviewed or machine verified.

Reproduction commands for all retained scripts (from repository root):

    python3 scripts/arithmetic/moving_prime_support.py
    python3 scripts/arithmetic/verify_moving_prime_support.py
    python3 scripts/arithmetic/moving_prime_support_census.py
    python3 scripts/arithmetic/moving_prime_order_census.py --method lte
    python3 scripts/arithmetic/moving_prime_order_census.py --method direct
    python3 scripts/arithmetic/moving_prime_order_small.py
    python3 scripts/arithmetic/rank_padding_audit.py

The previous large order scan was not rerun in the final continuation.
The final rank-padding script ran twice under Python 3.13.5 with
byte-identical output; the complete output and hashes are retained.
Run Python without -O so assertions remain active. All data files
are under docs/data/moving-prime-support/. No external services or
costly compute used.

The new standalone Lean source is unbuilt; no pinned Lean 4.24.0
or Lake binary is available here. No full project checker or test
suite run. The final branch registry adds six claims, keeping the
prior insertion records unchanged; the index projection is updated
in the same tree. The earlier reviews retain their original evidence
scope. No independent hostile review of either continuation is claimed.
The external workspace files are unavailable in this environment;
publication through the authorized GitHub connector and remote head
read-back are the delivery path.

## Open mathematical questions and integration priorities

1. Obtain a fresh hostile review of T6.9–T6.12,T6.15,T6.16–T6.20,
   with particular attention to Stewart Lemma 5's coefficient, rank
   inflation, the exact inequality (A) and the uniform subsequence
   argument in T6.19. Preserve computed/derived distinctions.
2. Investigate a stronger p-dependence beyond the subpolynomial
   multiplier, or a uniform upper bound for the number of high-depth
   bases. The Fermat counterfamily rules out a bound across all p.
3. The original equation imposes every factorial block, not just one.
   The new restrictions do not yet create a contradiction for a
   complete factorial allocation. A bridge to that stronger model
   remains open.

The branch is an evidence-complete handoff at its stated statuses,
not a claim of completed formal or human verification.
