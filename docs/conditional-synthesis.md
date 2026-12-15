# Brocard–Ramanujan under the standing hypotheses

**Separate result, December 15, 2026.** The [conditional classification E8](research/conditional-height.md) uses a quadratic unit height estimate. Its [source comparison](research/conditional-height-sources.md) gives two ways to supply that estimate. The [isolated Lean 4.36.0 build](research/height-verification.md) checked the full classification using the cyclic route, without the standing hypotheses discussed here.

**Research review, 8 December 2026; wording and statuses revised 9 December 2026.** For the approaches below, the exact classification turns on an interval between a finite search and a height bound. The most promising way found so far to reduce that interval is to study consecutive smooth neighbours carrying the factorial powers of **2 and 3**. Ordinary abc already excludes this broader family eventually. It does so without knowing the height of either neighbour. Conditional on [E1.43](../branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality), every solution index has an explicit bound. E1.43 is the explicit rational abc inequality announced in December 2026; it has no published proof, and this project assumes it. Separately, the geometry identifies the smallest possible conductor of an elliptic curve attached to *any* factorial. These three conclusions use different hypotheses: ordinary abc, E1.43, and none.

The [proof dependency tree](brocard-proof-tree.md) develops the least-root, local Pell-unit, class-number and modular-witness routes with new interval certificates.

## What happens to a factorial at distance one from a square?

Put $F=n!$ and $P_n=\prod_{p\le n}p$. The same putative solution has three exact descriptions. Each isolates a different missing step.

| Object | Information retained | Consequence |
|---|---|---|
| Consecutive factors $a,a+1$, with $a=(m-1)/2$ | $4a(a+1)=F$. Each prime-power block of $F/4$ goes wholly to one side. Their radical is exactly $P_n$ for $n\ge4$. | The logarithm of the height of $a+1$ is about $\tfrac12 n\log n$, while $\log P_n\sim n$. A further solution after the published $10^9$ search needs abc quality above 9.86. |
| Prime factorization $F+1=d r^2$, $d$ squarefree | The square test asks whether $d=1$. Under ordinary abc, primes dividing $F+1$ exactly once contribute an asymptotic fraction one of its logarithm. | The exceptional event removes all that mass. A single prime dividing $F+1$ exactly once would exclude an individual index. |
| Curves with $j=256(N+1)^3/N^2$, $N=F/4$, $n\ge8$ | The smallest conductor among all rational elliptic curves with this $j$ is exactly $P_n d^2$. Every conductor in the fibre is a multiple of it. | A Brown index is exactly a fibre with a curve having no bad primes above $n$. At all other indices, the formula identifies the unavoidable extra primes and their conductor exponents. |

A useful difference appears in the two abc triples. Applying exponent-two abc directly to $1+F=m^2$ can lose both powers of $m$ in bounding the radical. Applying the same statement to $1+a=a+1$ removes $m$ from the radical entirely. Conversely, keeping the factorization of $1+F$ is precisely what yields the prime-mass result for every $n$. [Height bounds and mass theorem](../branches/E-conditional-abc.md) · [Conductor and 2-isogeny](../branches/E-factorial-conductors.md)

## How far the assumptions reach

The rational abc statement of the December 2026 announcement is recorded as the hypothesis [E1.43](../branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality): the constant $K_j=2^{2^{2^{12j+90}}}$ at exponent $1+1/(j+1)$. It has no published proof. The released archive contains theorem statements with proof placeholders. By the owner's decision the project assumes the announced statements, as it assumes ordinary abc; each deduction names the statement and the parameter $j$ it uses, and Lean takes the inequality as an explicit argument. The archive was retrieved and its SHA-256 recorded on 2026-12-08. The referee pass of 2026-12-09 opened only the archive's description page. The cutoffs below use only the specified hypotheses.

| Input | Result | Remaining interval or missing datum |
|---|---|---|
| Ordinary integer abc | Finitely many indices (existing E1.1). The simple-prime mass result and the two-prime obstruction add information about all large indices. | Ordinary abc gives no numerical constant at a specified exponent. |
| E1.43 at $j=0$ (announced, no published proof, assumed here) | Conditional on it, every solution has $n<(2\cdot2^T+2)/(T-99)<2^{T-88}$, $T=2^{90}$. Lean checks both deductions with the inequality as a hypothesis (E1.22). | Even the dyadic endpoint has about $3.73\times10^{26}$ decimal digits. Under E1.43 an exhaustive search would terminate in principle. |
| An exponent-two bound on the relevant consecutive triples with constant at most $10^{141698}$ | The exact primorial comparison closes the Lean-certified search through $100000$. The limiting index in that comparison is $100003$. | This is a sufficient target for a stronger family-specific estimate. The constant $K_0$ of E1.43 exceeds it, so E1.43 does not supply it. The existing exponent-$3/2$ target is $10^{163347}$ and uses a different constant. |
| Dirichlet GRH, as used for quadratic characters | Every nonsquare $F+1$ has a witness prime $n<p\le3(\log(F+1))^2$. For width $c\log X$ the mean witness count tends to $c/2$. | The pointwise certificate bound assumes nonsquareness. The mean gives no all-index exclusion. |
| Szpiro statements of the same archive (announced, proof placeholders, not opened in the referee pass; no claim assumes them) | With no hypothesis: at a solution a 2-isogenous curve raises the discriminant from order $F^2$ to order $F^{5/2}$ at exactly the same conductor $P_n$. | The displayed rational and number-field constants examined here do not bring this approach within an existing search. |

The published Berndt–Galway range reaches $10^9$. P4 is the repository’s kernel-checked certificate through $10^5$. P2 records a separately reported search to $10^{15}$. Two independent computations exclude the **isolated** interval $10^{15}<n\le10^{15}+10000$ (I5.1, `computed`). Twelve of the fourteen original witness primes cover those 10,000 indices. [Published search](https://doi.org/10.1023/A:1009873805276) · [P4](../branches/P-problem.md) · [Frontier verification and Wilson windows](../branches/B-witness-scales.md) · [Original announced statements](https://alpo.ge/statements_only.tar.gz)

## Research priorities

**A10 continuation, 10 December 2026.** Assume Dirichlet GRH B3.15.
For n≥8 and 2≤|c|<n the shifts c=u²±1 are precisely those passing all
local tests supported on primes through n. It suffices to test those
primes and one fixed modulus, 39200 (signed) or 288 (upper shifts only).
These minima follow from explicit counterexamples; the unbounded
sufficiency proof uses GRH. Special shifts lift unconditionally, so
excluding them requires information beyond this family of local tests.
[Proof and optimal tests](../branches/A-signed-square-windows.md).

1. **Make the two-prime obstruction practical.** For consecutive $a,a+1$, set $B=a(a+1)$, $R=\operatorname{rad}(B)$. Ordinary abc bounds $B/R$ by $K_\varepsilon^2R^{1+2\varepsilon}$. The two factorial valuations alone contribute about $(\log2+\tfrac12\log3)n=1.242453\ldots n$ to $\log(B/R)$. Smoothness allows only about $n$ to first order. Prove a practical upper bound on the 2- and 3-adic contributions for consecutive $n$-smooth numbers, separately for the four possible allocations to the neighbours. A bound of $1.2421n$ from $n=100001$ would close the Lean-certified range; the explicit Legendre error already fits at that endpoint. This target allows pairs of arbitrary height, with arbitrary exponents at all other primes. Conditional on E1.43 at $j=0$, retaining the ten factorial valuations through 29 already gives an explicit upper bound (E1.28) within a factor $2^{94}$ of the dyadic bound of E1.22 for the exact equation, while allowing arbitrary height. The corrected 100-smooth catalogue leaves precisely two false-positive indices, 6 and 8 for the two-prime test. At 8, $224\cdot225=5(8!/4)$, so a proof that uses only these valuations must allow such exceptions. A first milestone is an explicit bound for one of the four allocations; the remaining allocations determine whether it can lead to classification. [Proof and constants](../branches/E-two-prime-obstruction.md) · [Complete catalogue test and controls](../branches/T-smooth-profiles.md)
2. **Use the specified $j$ and multiplicative reduction together.** For factorial $j_n$, ask whether a curve of conductor exactly $P_n$ can have the required local multiplicative valuations at all the old primes. A result for this family that forces *one* additional bad prime would suffice. The twist-minimal formula gives an exact test of any proposal. A computation that first factors $F+1$ simply recovers $d$ and gives no independent exclusion. Likewise, at odd $n/2<p\le n$ the original Brown Frey curve has $v_p(\Delta)=2$. An odd level-lowering prime cannot remove the whole top band by divisibility of those valuations. Compare the two isogenous models before choosing a discriminant estimate. [Integral models, conductor proof, numerical targets and PARI check](../branches/E-factorial-conductors.md)
3. **Exploit prime-band information in the surviving Pell subclasses.** The cubic normalized-neighbour case has a finite exclusion through $10^8$ and a reviewed tail from $\log n\ge13500$. The doubled case has a small-prime reconstruction of the omitted cofactor and finite checks through $10000$. These provide concrete attempts with a defined failure mode. Track the integer Pell index-one case separately, since an exclusion for cubic neighbours or doubled units says nothing about a fundamental solution. A credible advance would reduce one explicit gap or exclude a cofactor on the whole residual range. [A6–A8](../branches/A-arithmetic.md) · [B8](../branches/B-modular.md)
4. **Use the sieve for certificates and to study dependencies.** At fixed width $D$, the number of witnessed indices in $[X,2X)$ is asymptotic to $(D-1)X/(2\log X)$ unconditionally. Even under GRH a window of width $c\log X$, $c<2$, misses a positive proportion of nonsolutions. For example, width 8 on $[10^6,2\cdot10^6)$ gives 246,502 incidences but only 230,313 distinct indices. A second-moment estimate for *distinct* witnesses at growing width is a meaningful next result. Additional finite search is most valuable when a numerical tail can meet it. [Proofs, counts and commands](../branches/B-witness-scales.md)

## Which prior research changes these priorities?

**10 December 2026, T4 extension.** The five-prime same-side arrangement
`2^i3^j t^k` opposite `p^r q^s` now has a simultaneous 2,3-adic lattice
certificate through index 100000, covering arbitrary heights by a published
real logarithm bound. A separate application of Bugeaud's simultaneous
`m`-adic theorem gives `n<1000000` unconditionally for that arrangement.
Combined with the existing other-allocation results, the finite five-prime
classification extends from 401 to 100000. Under E1.43 at `j=0`, Chim's 2025
two-logarithm bound also gives smaller numerical cutoffs for a two-prime
member with arbitrary support on the opposite side. These remain restricted
families, with no change to the global Brocard bound.
[T4 statements, evidence and limits](../branches/T-simultaneous-smooth-depth.md)

The table reads the earlier branches of the claim tree for what they contribute to the model above. It draws on the claim registry, the branch notes and the recorded evidence statuses. It is not a second referee pass of those earlier claims.

| Existing work | What carries into the model |
|---|---|
| P, A, B, R | Exact factor splits, Pell indices, prime-power assignments, modular witnesses and lifted roots preserve complementary information. The first positive root of $M\mid x(x+1)$ detects a hit only at height one. Matching old-prime exponents can still allow an extra cofactor. |
| C, D, G, I | Counts in short intervals and prescribed-gap exclusions constrain clusters. They permit an isolated fourth solution. Relative smooth gaps, fixed moduli and random split laws do not resolve the unit gap. The published power-saving count is useful when subtracting actual solutions from sieve misses. |
| E, T | Overholt’s finiteness argument already uses the consecutive-factor triple. Browkin’s Theorem 6.1 uses a separate global quality bound. The smooth-twin comparison, exact primorial thresholds and prescribed Mordell coordinate are the relevant precedents. At $7!$ and $8!$ the Mordell curve can be identical while its required coordinate changes. |
| H, J, K, M, N | Nonsquare offsets can have an inert-prime obstruction that the shift $+1$ evades. Fixed-exponent and variable-exponent results, exact distance bounds, shared-shift identities and Gamma estimates identify where squareness and microscopic precision enter. J7’s normalized abc triple retains gcd information when the shift varies. |
| F, S | Finite-field factorials and the group-order analogue have classifications in different families. The Turing-machine encoding preserves the original decision problem. Neither supplies a uniform height estimate for the integer factorial. |

Precise inputs matter especially for the other statements of the December 2026 announcement. Like E1.43 they have no published proof and the project assumes them; none has a claim node yet, and no claim here uses one as a hypothesis. Effective Roth or the subspace theorem needs specified linear forms, places, heights and exceptional subspaces; smooth cofactors can introduce new places as $n$ grows. Effective Mordell/Shafarevich can enumerate fixed curves or bad-prime sets; the factorial changes the set, and the Mordell curve in T2 has genus one. Vojta/Bombieri–Lang and effective Zilber–Pink require an identified variety and control of the exceptional locus. No such reduction closing the residual interval appears in the reviewed material. Skolem decidability concerns constant-coefficient linear recurrences; $n!$ grows faster than any such sequence. The candidate absolute shtuki and tentative motivic and automorphy extensions have the status stated by the author. These inputs are available as hypotheses when an application supplies the missing mathematical setup. [E1.43 and what was opened](../branches/E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality) · [Announcement](https://x.com/__alpoge__/status/2130080183470411888) · [Archive guide](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/) · [Overholt (1993)](https://doi.org/10.1112/blms/25.2.104) · [Browkin, Theorem 6.1](https://doi.org/10.7169/facm/1229696557)

## Verification

On 2026-12-09 the merged project built in full with Lean 4.24.0 and the pinned Mathlib (7,638 jobs), and the audit of all 2,283 theorem declarations in its 287 modules found no project axiom and no dependency other than `propext`, `Classical.choice` and `Quot.sound`. That build checks the cutoff E1.22, the prime-mass limits E1.24, the radical-excess inequality E1.26 and the elliptic-curve identities E3.3; the abc inequalities remain explicit hypotheses of the conditional theorems. The written proofs of this synthesis were refereed on 2026-12-09 by a fresh Claude agent (recorded in the claims database), and the claims left `heuristic` there await a completed pass. The individual branch notes give the inputs and reproduction commands. [Project-wide axiom audit](../lean/AuditAll.lean) · [Registered Lean audit](../lean/Audit.lean) · [Catalogue and data checksum](../branches/T-smooth-profiles.md) · [Conductor computation](../branches/E-factorial-conductors.md) · [Witness verification](../branches/B-witness-scales.md)

### A10 final scope note (2026-12-10)

The later [A10.73–86 investigation](../branches/A-class-field-shift-obstructions.md) gives a written unconditional positive linear-window classification using ordinary class fields, awaiting independent review. It does not remove B3.15 from the signed classification or the fixed optimal supplement/prime-only bounds of A10.56–58. A10.68–69 and A10.84 explicitly retain B3.15; A10.71 explicitly uses ordinary abc. The mass-sign certificates and finite capacity scan do not classify all actual Brown roots. See the [final A10 handoff](research/A10-closeout.md).
