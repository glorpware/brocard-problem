# Independent hostile review: factorial-root transport

**Verdict: passed for the written mathematics in Sections 2–6** of
[`R3-root-transport-theory.md`](R3-root-transport-theory.md).

Reviewer: the `transport_computation` research agent, separate from the
`scope_audit` author of the theory note. Review date: 2026-12-09.
This is an independent AI proof review, not a human review. It does not assert
that the complete written argument has been formalized in Lean.

## Statements reviewed

The review covers the full canonical lift classification at every transition
index `s>=5`, the exact finite survivor certificate at the minimal factorial
anchor, the explicit target-138 candidate with death delay five, and the
generic construction of arbitrarily long candidate paths for nonfactorial
initial moduli. The review tests the mathematical implications, boundary
conditions, completeness, and stated scope of those conclusions.

### Complete lifts

The decomposition `y=x+tM`, with `0<=x<M` and `0<=t<s`, is unique on
`0<=y<sM`. Reducing a new root modulo `M` produces an old root. The expanded
identity then makes the digit congruence necessary and sufficient, rather than
merely necessary.

For a prime transition `s=p>=5`, Wilson's identity gives `M^-1=-4 mod p`.
The two digits solve the two disjoint linear conditions `y=0` and `y=-1 mod p`.
They differ by four, which is nonzero modulo `p`. Divisibility by `pM` is
properly justified using the existing divisibility by `M` and `gcd(p,M)=1`.
There is no unjustified cancellation across a composite modulus.

For composite transitions other than eight, the case six is checked directly
and the existing factorial-specific theorem covers every composite at least
nine. Thus `s|M`, the quadratic term vanishes, and `(2x+1)^2=1 mod s`
supplies an actual inverse. The one-digit conclusion does not assume a field.

For `s=8`, the proof retains the quadratic term, uses `M=1260=4 mod 8`, and
reduces `4t^2` to `4t` because `t(t-1)` is even. The resulting coefficient
`2x+5` is odd and therefore self-inverse modulo eight. This exceptional
transition is accounted for completely.

The classification doubles the root count exactly at each prime, starting
from the four roots modulo six. All primes at most `n` remain in `n!/4` even
at the smallest index four, so the count `2^pi(n)` is correct throughout its
stated domain. The reflection identity expands correctly and has no fixed
point because every such modulus is even. Keeping zero is necessary for
complete enumeration.

### Finite survivor certificate and boundary cases

The minimal anchor exists because `M_N>=6` and `M_N^2>=M_N`. Every genuine
solution has `0<x<M_h`: if `x>=M_h`, its product already exceeds
`M_h^2>=M_N`. The bound on `x(x+1)` is essential and is retained in every
candidate set.

The cancellation from `M_s=M_h(s!/h!)` is over positive integers and proves
the two survivor definitions equivalent. At the target, a positive multiple
of `M_N` bounded above by `M_N` must equal it. Conversely, every exact
solution belongs to every survivor set. The natural-number right side of the
final equivalence introduces no extra solution at zero, since `M_N>0`.

The no-lift argument uses the correct inequality direction: a nonzero later
lift is at least `M_s>=M_h`, so its product is strictly greater than
`M_h^2`, which is at least the target. This is enough to rule out rescuing a
dead fixed candidate by choosing another digit.

The empty transition interval at `N=h=4` is handled: its only positive
size-admissible root is the known solution `x=2`. The enumerated candidates
and quotients for targets five and six are correct. For nonsolution
candidates the death-index set is nonempty by the exact endpoint theorem;
solutions are recorded separately. The valuation formulation includes new
primes with zero valuation, which avoids a possible false survival test.

### The explicit factorial counterexample

Independent exact integer computations verify the displayed integer `x` and
the strict inequalities

\[
(79!/4)^2<138!/4\le(80!/4)^2,\quad
0<x<80!/4,\quad137!/4<x(x+1)<138!/4.
\]

Both a successive quotient implementation and direct division by the full
factorial moduli give first death at index 85. The quotient remainders at
steps `81,82,83,84,85` are respectively `0,0,0,0,34`.
Direct valuation checks give

\[
v_5(x(x+1))=19=v_5(84!),\qquad v_5(85!)=20.
\]

Thus the valuation explanation matches the numerical remainder: the
quotient at index 84 is divisible by 17 but not by five. The witness is a
non-solution because its product is strictly below the target. Its existence
refutes a universal four-step lifetime bound, without implying a further
Brocard solution or unbounded factorial lifetimes.

The theory note correctly separates the witness from the stronger claim that
138 is the first failing target. The latter needs exhaustive predecessor
coverage, supplied separately by the dual scan through 134 and full boundary
enumeration at moduli 83 and 84. Those computations are recorded in
[`R3-computation.md`](R3-computation.md).

### Generic long paths

For `h>=4`, `L>=1`, `q=h+L` and `P=(h+1)...(h+L)`, the proposed values
`x=2qP-1`, `M=2x`, `J=qP`, `A=(q+1)P` satisfy `x(x+1)=MJ` exactly.
Positivity, `x<M`, and `J<A` follow directly. The claimed anchor-size
condition is justified by

\[
M-A=(3q-1)P-2\ge0,
\]

using `q>=5` and `P>=5`. Every prefix of the first `L` multipliers divides
`P`, and after all those divisions the remaining quotient is precisely `q`.
The next multiplier `q+1` therefore rejects it. No earlier prefix equals
`J`, since all are at most `P<J`; the final multiplier product is `A>J`.

The numerical example `h=4,L=5` is correct. A supplementary exact sanity
check over `4<=h<=30` and `1<=L<=20` found no boundary failure; the proof
above establishes the general statement independently of that finite check.

The construction uses an arbitrary initial modulus, not `h!/4`. The note
expressly states this limitation and does not treat it as a theorem about
unbounded factorial lifetimes. The inference that generic transport algebra
alone cannot impose a constant lifetime bound is supported within this scope.

## Integration issue and verification limits

The reviewed draft labels the complete lift classification as R3.26, while
the integration plan assigns R3.29 to that complete recurrence and reserves
R3.26 for the composite-digit algebra lemma. The claim identifiers must be
aligned when the registry and branch text are finalized. This is a label
correction, not a mathematical gap in the reviewed proof.

No invalid mathematical inference was found in Sections 2–6. This review
supports `derived` status for the complete written recurrence under the
repository's evidence policy. Formalized statuses for individual statements
still require their own successful pinned-toolchain build and axiom audit.
The review does not promote the unreviewed abc statements on another branch,
and it does not establish an asymptotic bound on factorial candidate lifetimes.
