# Character signs, block mass and prime counts

[Proofs and references](../docs/research/web-character-template-distance.md) •
[Residues of valuations](E-web-residual-mass.md) •
[Exact intersections](../ai/C8.1.md)

All entries below are **AI proof candidates** pending independent
review. This integration supplies no human verification or Lean check.
The arguments use fixed moduli unless explicitly stated. The
single-index estimates do not have numerical onsets.

## Mass of a class differs from its number of primes

At a Brown index $n\ge4$, label the neighbors $(m-1)/2,(m+1)/2$
by opposite signs in either order. Each block $p^{e_p}$ of $N=n!/4$
goes entirely to one side. Give it weight $w_p=e_p\log p$.
For a fixed nonprincipal real Dirichlet character extended to signs
$t(p)$ at primes dividing its modulus, the signed total has the
form $K_t n+o(n)$. The correction in (15) matters. Factorial
valuations weight every power of $p$ by the same $\chi(p)$, whereas
the Euler logarithmic derivative uses $\chi(p)^j$ for $p^j$.
Subtract $2\log p/(p^2-1)$ at each negative prime and include the
assigned signs at the primes dividing the modulus.

**Precise transfer.** True neighbors have almost equal logarithms.
Changing a sign moves the signed total by twice the block weight.
Thus changing a template to a solution costs at least
$(|K_t|/2-o(1))n$ in weight. For primes $2\bmod3$ the full product
of their powers on each side must exceed $\exp(n/6)$, and for
$3,5\bmod8$ it must exceed $\exp(n/500)$. A small number of repeated
prime powers could already give substantial weight.

| Claim | Manuscript | Subject |
|---|---|---|
| [B8.61](../ai/B8.61.md) | Lemmas 2.1–2.2, 11.1 §§2, 11 (9)–(17), (35) | Signed factorial mean with the prime-power correction |
| [B8.62](../ai/B8.62.md) | Theorem A §§1, 3–5 (2)–(4) | Two compulsory residue-class products per side |
| [B8.63](../ai/B8.63.md) | Theorem B §§1, 7 (5)–(6) | Weight of the changes to a character assignment |
| [B8.64](../ai/B8.64.md) | Theorem C §§1, 8 (7) | Sharpness of the weighted distance without adjacency |
| [B8.65](../ai/B8.65.md) | Theorem 11.2 §11 (35)–(41) | Rigidity of bounded sign corrections |
| [B8.66](../ai/B8.66.md) | Theorem 12.1 §12 (42), Corollary 12.2 | The mod-three template requires at least two changes |
| [B8.67](../ai/B8.67.md) | Theorem 13.1 §13 (43)–(44) | A dyadic parity condition on mod-eight mismatches |

## What actually forces many distinct primes?

Take a fixed union of reduced residue classes with density $d>1/2$
among primes, allowing fixed finite changes. Let $\alpha=1-1/(2d)$,
$\lambda_p=\log p/(p-1)$ and $\gamma$ be Euler's constant. If a
neighbor avoids all primes of a fixed finite set $S$, the proposed
minimum number of distinct primes from the union on that side is

$$
\left(\frac d\alpha
  \exp\left(\gamma-\alpha+\frac{\sum_{p\in S}\lambda_p}{d}\right)
  -o(1)\right)\frac{n^\alpha}{\log n}.
$$

The same constant $\kappa$ enters the factorial mass and the harmonic
sum in (50), so it cancels when the smallest available prime blocks
are used first. At $d=1$ this recovers [R4.7](../ai/R4.7.md) and
[R4.8](../ai/R4.8.md). At $d=1/2$ the denominator $\alpha$ is zero.
One cannot apply this formula to either half of a quadratic character.

| Claim | Manuscript | Subject |
|---|---|---|
| [B8.68](../ai/B8.68.md) | Theorem 14.1 §14 (45)–(47) | How many indices can be close in weight |
| [B8.69](../ai/B8.69.md) | Theorem 15.1 §15 (48)–(49), Corollary 15.2 | Counting a prescribed prime-weight bias |
| [B8.70](../ai/B8.70.md) | Lemma 17.1 §17 (50)–(51) | A shared constant in the factorial and harmonic means |
| [B8.71](../ai/B8.71.md) | Theorem 17.2 §17 (52)–(57) | Support in a majority of residue classes |
| [B8.72](../ai/B8.72.md) | Theorem 18.1 §18 (58)–(60) | Matching the support bound under fixed congruences |

The example (58) attains that leading constant under weaker balance
while retaining any prescribed fixed congruence $v-u\equiv1\bmod B$
and satisfying $|v-u|>1$. Adding more fixed congruences cannot restore
the exact gap in that construction.

## Several indices and one common template

For two indices, the agreeing blocks divide a difference of signed
roots and the differing blocks divide their sum plus one. Restrict
to a short range to turn this into a separation in number of changed
primes or a bound on the weighted inner product. The count in (64)
permits **one common template per dyadic shell**. Allowing an
arbitrary template for each solution would remove the restriction.
In §21 the logarithmic separation estimate applies after subtracting
a putative exact finite correction. It cannot decide whether $K_t/2$
is such a finite sum.

| Claim | Manuscript | Subject |
|---|---|---|
| [B8.73](../ai/B8.73.md) | Theorem 19.1 §19 (61)–(62) | A lower bound for both sign agreements and disagreements |
| [B8.74](../ai/B8.74.md) | Theorem 20.1 §20 (63)–(64) | Packing near a shared sign pattern |
| [B8.75](../ai/B8.75.md) | Theorem 21.2 §21 (65)–(67) | Size of every extra prime after a finite correction |

**Speculation.** Combine [B8.23](../ai/B8.23.md) with E2.44 for
intersections of fixed prime classes and valuation residues whose
joint mass exceeds half. The prime sets selected by $v_p(n!)$ move
with $n$. The cancellation in (50) would need a separate proof for
such sets.
