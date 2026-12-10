# Research reservation: sharp exponent-layer capacity thresholds

Date: 2026-12-10. Base: main `1b9187c444631a7887f18b80a284ffe490832830`.
Branch: `research/side-exponent-capacity-sharpness`.

## Exact question and payoff

For a hypothetical Brocard solution n!+1=m^2, write N=n!/4=a(a+1), and distinguish the odd and even normalized neighbors d_o,d_e. Determine a rigorously justified explicit lower bound for the largest odd-prime exponent in each neighbor, on the whole range n>=10^9. Test the proposed improvement K_odd(d_o)>.92 sqrt(n), K_odd(d_e)>.46 sqrt(n); these numbers are targets, not established results.

Set c0=exp(1/2-gamma). The complementary new question is whether c0 for the odd factor and c0/2 for the even factor are exact thresholds for the capacity method: can coprime full-prime-power splits u v=N with log u=log v+o(n) attain those exponent caps, despite not being consecutive? Prove a sharp converse, or identify the precise obstruction. Such a converse would close attempts to improve the leading constants using only factorial-block indivisibility and factor size. The direct bounds exclude bounded-exponent families of hypothetical solutions; neither conclusion is a classification of all Brown indices.

## Closest existing work

- H5.7: reviewed maximum-exponent inequality and 10-free classification.
- R4.6-R4.9 and R3.20: prime-block capacity and the weighted-prime constant.
- docs/research/H-exponent-capacity-extension.md (unregistered ELC1-ELC4): exact layer identity, candidate .91/.455 bounds, 28,901-free classification, and asymptotic exponent/order-statistic bounds. This is prior work and will be credited; it will not be silently relabelled as a new theorem.
- P2.1: the published finite search through 10^9, to be read before any complete restricted classification.

The distinct deliverable is a reviewed, sharpened explicit result together with a sharp capacity-converse theorem, exact reproducible arithmetic, and an honest Lean record. The existing higher-order-statistic/count table is outside scope unless needed for these deductions.

## First decisive tests

1. Recompute low-depth block capacity from direct Legendre valuations and from the theta/primorial tail identity, including boundary primes and the normalized 2-block.
2. Audit the primary explicit theta estimates and their domains. Test .92/.46 using exact rational certificates; if false or not justified, preserve the failed margin and replace it with a supported constant. Investigate weighted-prime bounds only if they resolve a genuine remaining loss.
3. Prove or break the converse by taking all permitted low-depth blocks at the critical constant, and by greedy selection of whole blocks above it. Check parity, coprimality, the scale o(n), floor effects, and the distinction between separate odd/even constructions and a simultaneous cap.
4. Obtain independent hostile reviews of the analytic inequalities and of the converse. Register claims only after refreshing every active branch and checking claim IDs. Supply elementary Lean source; use formalized only after the pinned build and axiom audit actually succeed.

## Coordination and environment

Read AGENTS.md, README.md, ai/DIGEST.md, the proof tree and relevant H5/R4/W2 claim records. The referenced ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md are absent in this environment. The isolated sparse checkout reconstructs main from exact Git objects, with all tree and materialized blob hashes verified. Direct Git transport lacks credentials; authenticated connector reads and writes are available. Commits will be published through GitHub with a subsequent head read-back.

Inspected all current research plans: Frey 2-isogeny optimality; the complementary no-odd-isogeny theorem; moving-prime smooth support; shifted-factorial support/size; exact Pell dilation; and explicit Pade triple cutoff. None claims exponent-layer capacity or its sharp converse. No open pull requests or issues were returned. Refresh the branch list and neighboring plans immediately after publication, before substantial work, and again before claim registration.

This owner-authorized first commit is a reservation, not a mathematical evidence claim. All subsequent work remains on this one branch; merging is left to the owner.
