# How much of each neighbor survives removing powers?

[Proofs and references](../docs/research/web-E2.12.md) •
[Valuation bands](../ai/B8.23.md) •
[Residue classes](B-web-character-distance.md)

**Status.** E2.32–47 are provisional AI arguments, without a fresh
referee, human verification or Lean check. E2.38 uses ordinary integer
abc. E2.41–42 require Dedekind GRH. The other reductions do not invoke
those hypotheses. In particular the last four statements have no GRH
premise.

## The individual-index restriction

Write $N=n!/4$, $e_p=v_p(N)$, $M=\log N$ and
$\operatorname{fr} _ r(z)=\prod p^{v_p(z)\bmod r}$.
A Brown pair gives a coprime split $N=ab$ in which each side has
logarithm $(1/2+o(1))M$. For fixed $r\ge3$ put
$\beta=(r-2)/(2(r-1))$. E2.44 predicts on **each** side at least
$n^{\beta-\epsilon}$ distinct primes with $r\nmid e_p$, for each
fixed $\epsilon>0$ and sufficiently large $n$.

**Precise reduction.** Even giving one side every block with
$r\mid e_p$ and all the remaining blocks up to $n^\alpha$ supplies at
most $(1/r+(1-1/r)\alpha+o(1))M$ by B8.23. For $0<\alpha<\beta$
this leaves at least $((1-1/r)(\beta-\alpha)-o(1))M$ to be supplied
above $n^\alpha$. Legendre's bound on the size of each such block
gives the count in (30). Every contributing prime also occurs in
$\operatorname{fr} _ r$. The construction (32) shows why block balance
alone cannot improve the exponent. For $r=2$ the calculation leaves
no positive $\alpha$.

| Claim | Manuscript | Subject |
|---|---|---|
| [E2.44](../ai/E2.44.md) | E2.12-W13 §§10.1–10.2 (28)–(31) | Nonzero valuation residues on each side of a balanced split |
| [E2.45](../ai/E2.45.md) | E2.12-W14 §10.3 (32) | Sharp support exponent without adjacency |
| [E2.46](../ai/E2.46.md) | E2.12-W15 §10.4 (33)–(36) | Cost of moving polynomial power factors |
| [E2.47](../ai/E2.47.md) | E2.12-W16 §10.5 (37) | Saturated Shabat models require large factorization data |

## Two different uses of a polynomial

For all integers $h\ge2$, ask which constants $C$ allow
$\log h\le C\log(2\operatorname{fr} _ r(h(h-1)))+O(1)$.
Polynomial integration constructs a family with many multiplicities
$r$. Lifting a simple residual root at a fixed prime then removes one
more degree of height. This forces $C\ge21/11$ when $r=3$. The
bound alone does not decide equality. [Ordinary abc](../ai/E2.14.md)
gives all $C>2$ at that degree. The lifting concentrates a positive
share of the log height at one prime. No factorial sequence has that
property.

| Claim | Manuscript | Subject |
|---|---|---|
| [E2.32](../ai/E2.32.md) | E2.12-W1 §2 (6)–(9) | Saving one degree by simple-root specialization |
| [E2.33](../ai/E2.33.md) | E2.12-W2 §3 (10)–(12) | An integrated Shabat polynomial |
| [E2.34](../ai/E2.34.md) | E2.12-W3 §§1, 3 (1)–(4) | Necessary coefficient for the broad odd-degree inequality |
| [E2.35](../ai/E2.35.md) | E2.12-W4 §4 (13)–(16) | An explicit cubic specialization |
| [E2.36](../ai/E2.36.md) | E2.12-W5 §5 (17)–(19) | Why specialization misses factorials |
| [E2.37](../ai/E2.37.md) | E2.12-W6 §7 (21)–(22) | Derivative limit for one-degree savings |
| [E2.38](../ai/E2.38.md) | E2.12-W7 §6 (20) | The conditional upper comparison for odd degrees |

For the equation $G(t)=n!$ itself, a prime in $(n/2,n]$ has valuation
one. Outside a fixed exceptional set the corresponding factor of
$G$ must be simple. When none of the simple roots is real,
complex conjugation fixes none of them. Chebotarev gives obstructing
terminal primes for all sufficiently large $n$ for fixed $G$.
A fixed polynomial also bounds the denominators of rational inputs
by the rational root theorem. For the cutoff in the specific cubic
image use [Dedekind GRH](../ai/A8.84.md), and for its entire prefix
use [P2.1](../ai/P2.1.md) separately. Arbitrary cubes are outside
the scope of that corollary.

| Claim | Manuscript | Subject |
|---|---|---|
| [E2.39](../ai/E2.39.md) | E2.12-W8 §9.1 (23) | Finiteness for a fixed polynomial without real simple roots |
| [E2.40](../ai/E2.40.md) | E2.12-W9 §9.2 | The integrated family has finitely many factorial inputs |
| [E2.41](../ai/E2.41.md) | E2.12-W10 §9.3 (24)–(26) | Height cost of a varying simple part under Dedekind GRH |
| [E2.42](../ai/E2.42.md) | E2.12-W11 §9.4 (27) | A conditional cutoff for one cubic image |
| [E2.43](../ai/E2.43.md) | E2.12-W12 §9.5 | A real obstruction to Shabat composition |

**Speculation.** For varying $G$, try to bound the primes dividing
the resultant in §10.4 using the actual two fibers of the map. The
bound proved there charges the height of the integer factorization.
One needs an extra argument to replace it by the height of the
original polynomial or to reach a general Brown candidate.
