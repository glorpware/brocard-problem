# Nine structural arguments and their Lean drafts

The [first batch](../docs/research/2026-12-14-lean-structural-drafts.md) and this
guide are AI-written. Independent review concerns the mathematical arguments. The
Lean files are standalone drafts outside the verified library. None has been
compiled or checked for axioms.

See also the [second batch](../docs/research/2026-12-14-lean-structural-drafts-2.md)
and [third batch](../docs/research/2026-12-14-lean-structural-drafts-3.md). They
contain the complete declaration lists and the explicit congruences. These are three
related groups of arguments. Each applies at every input meeting its local
hypotheses.

For $M>0$ let $r(M)$ be the least positive $x$ with $M\mid x(x+1)$,
$h(M)=r(M)(r(M)+1)/M$ and $C(M)=Mh(M)$. These are the root, height and completion.
For $n!=4M$, height one detects a solution. Write $F_t=t!+1$ for $t\ge0$. The short
intervals below refer to occurrences of a single common divisor.

For an odd prime $p$, radius $r\ge0$ and effective sign $\epsilon=\pm1$ set
$L_r=(2r-1)!!$ with $L_0=1$, $D_r(\epsilon)=L_r^2-\epsilon4^r$. A hit at depth $j$
means $p^j\mid D_r(\epsilon)$. With step $d\ge0$ put $B=\prod_{t=1}^d(2r+2t-1)$. In
the existing central test with sign $e$ the effective sign is $(-1)^r e$. These are
necessary local tests, and alone do not supply a factorial hit.

### R3.103 The unique terminal multiplier (Batch 1, least roots)

**Plain statement:** For $M,a>0$, multiplying $M$ by $a$ preserves the first root
and ends at height one exactly when $a=h(M)$.

**Proof idea:** Preservation is equivalent to $a\mid h(M)$ by R3.7. On that plateau
R3.8 gives $a h(Ma)=h(M)$. Taking $a=h(M)$ gives height one, and any terminal
multiplier therefore equals it. The draft also reuses the existing height-one
solution criterion.

**Lean:** Uncompiled draft.

- [`Brocard.RootTransport.LiftingDraft.terminal_multiplier_iff`](../lean/drafts/LeastRootLifting.lean) — Includes the height-one bridge and the lifting formulas.

### R3.104 The least consecutive-product multiple (Batch 2, §3)

**Plain statement:** $C(M)$ is the least positive multiple of $M$ of the form
$x(x+1)$. It is idempotent and numerically increasing under divisibility, and a
multiple $N$ of $M$ with $N>0$ preserves the root exactly when $N\mid C(M)$.

**Proof idea:** Each candidate has positive $x$ at least $r(M)$. The product is
increasing there, so the first candidate is minimal. Divisibility shrinks the set of
candidates. Apply R3.103 to the completion, and test the original root directly
modulo $N$. The criterion for two multipliers combines by least common multiple.

**Lean:** Uncompiled draft.

- [`Brocard.RootTransport.CompletionDraft.completion_isLeast`](../lean/drafts/LeastRootCompletion.lean) — The same module treats idempotence and the plateau criteria.

### R3.105 Least roots for prime powers (Batch 3, §1)

**Plain statement:** For $q=p^e$ with $p$ prime and $e>0$, $r(q)=h(q)=q-1$ and
$C(q)=q(q-1)$. Among all prime powers including $1$, only $2$ is a positive
consecutive product. A factorial quarter that is a prime power rules out a solution
at $n\ge4$.

**Proof idea:** Coprimality forces all of $q$ onto one side of $x(x+1)$. The first
positive possibility $q-1$ works, giving both formulas. Height one forces $q=2$, and
separately $h(1)=2$. At $n\ge4$ the quarter is at least six.

**Lean:** Uncompiled draft.

- [`Brocard.RootTransport.PrimePowerDraft.prime_power_consecutive_iff`](../lean/drafts/PrimePowerLeastRoots.lean) — See also first_prime_power, height_prime_power and no_solution_with_prime_power_quarter.

### U1.19 Separation at a fixed effective sign (Batch 1, reflected radii)

**Plain statement:** Two hits at $r,r+d$ with the same effective sign and $d>0$
require $p^j\le B+2^d$. At depth two, if $p>2(r+d)+1$, gaps one and two are
impossible.

**Proof idea:** Subtract $B^2D_r$ from the later defect. The remaining factor
outside $B^2-4^d$ is a unit. The odd factors $B\pm2^d$ are nonzero and have no
common odd prime, so one absorbs $p^j$. For steps one and two the resulting bound is
strictly below $p^2$.

**Lean:** Uncompiled draft.

- [`Brocard.PrimeJets.Draft.RadiusSeparation.common_radius_bound`](../lean/drafts/ReflectedRadiusSeparation.lean) — The gap exclusion is no_nearby_radius_square_lifts.

### U1.20 Changing the effective sign (Batch 2, §2)

**Plain statement:** After a hit at $r$, the hit at $r+d$ with parameter $\eta$ is
equivalent to $p^j\mid B^2-\epsilon\eta4^d$. At positive depth the effective sign of
a hit is unique, and must be positive for $p\equiv3\bmod4$.

**Proof idea:** Subtract the two signed defects as in U1.19, using only
$\epsilon^2=1$ for the equivalence. Cancel $\epsilon4^r$. Two signs at one radius
would force the odd prime to divide twice a power of four. A negative hit would make
$-1$ a square modulo $p$.

**Lean:** Uncompiled draft.

- [`Brocard.PrimeJets.Draft.SignedRadiusCompatibility.signed_radius_iff`](../lean/drafts/SignedRadiusCompatibility.lean) — See also effective_sign_unique and effective_sign_eq_one.

### U1.21 Chains of compatible radii (Batch 3, §3)

**Plain statement:** After one hit, two successive signed block tests detect the
next two hits provided the middle parameter also squares to one. For strictly
increasing hits $r_0,\dots,r_k$ at depth two with fixed effective sign and
$p>2r_k+1$, one has $r_k\ge r_0+3k$.

**Proof idea:** Apply the equivalence of U1.20 twice. Alternatively, expand the
combined block defect as the second block squared times the first defect plus
$\epsilon\eta4^d$ times the second defect. The intermediate sign squares to one. Sum
the gap bounds from U1.19 with the common endpoint restriction.

**Lean:** Uncompiled draft.

- [`Brocard.PrimeJets.Draft.RadiusChainCompatibility.same_sign_chain_span`](../lean/drafts/RadiusChainCompatibility.lean) — The compatibility statement is three_radius_iff.

### W1.6 No common divisor at three of six successors (Batch 1, six terms)

**Plain statement:** The gcd of $F_i,F_j,F_k$ is one for $0\le i<j<k\le i+5$.

**Proof idea:** W1.4 handles span at most four. A common prime exceeds $k$, and
adjacent gaps are impossible even at start zero in such a triple. For successive
gaps $(2,3)$ and $(3,2)$ the quadratic and cubic block products minus one force
$(p,i)=(11,2)$ and $(101,18)$ respectively. Neither starting factorial is $-1$
modulo its prime.

**Lean:** Uncompiled draft.

- [`Brocard.FactorialSuccessorTransportDraft.six_term_gcd_eq_one`](../lean/drafts/FactorialSuccessorTransport.lean)

### W1.7 No common divisor at three of seven successors (Batch 2, §1)

**Plain statement:** The gcd of $F_i,F_j,F_k$ is one for $0\le i<j<k\le i+6$.

**Proof idea:** W1.6 leaves the three gap pairs $(2,4),(3,3),(4,2)$. Elimination
with block products forces $(p,i)$ respectively $(199,60),(347,322),(199,132)$. The
first fails directly. Reflect the last two final indices using U1.11 to get the
impossible predecessor tests $347\mid18!-1$ and $199\mid60!-1$.

**Lean:** Uncompiled draft.

- [`Brocard.FactorialSuccessorWindowsDraft.seven_term_gcd_eq_one`](../lean/drafts/FactorialSuccessorWindows.lean)

### W1.8 Incidence and products of gcds (Batch 3, §2)

**Plain statement:** A fixed $d>1$ divides at most $2\lceil L/7\rceil$ successors in
an interval of $L$ consecutive nonnegative indices. In one seven-term window the
gcds with one fixed successor and distinct other terms are pairwise coprime and
their product divides that fixed successor.

**Proof idea:** Three hits contradict W1.7. Cover the interval by seven-term blocks,
allowing an empty cover and a final partial block. A prime shared by two gcds would
also yield three hits. Combine the individual divisibilities using pairwise
coprimality.

**Lean:** Uncompiled draft.

- [`Brocard.FactorialSuccessorIncidenceDraft.successor_hits_interval_bound`](../lean/drafts/FactorialSuccessorIncidence.lean) — The product statement is overlap_product_dvd.
