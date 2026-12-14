# Reflection at an even index

[Paper and proofs](../docs/research/web-even-reflection-norm-descent.md) •
[Earlier square-ideal work](../ai/V5.68.md) •
[Odd root fields](V-web-odd-kummer.md)

This Git-only manuscript contains three stages. V5.98–110 remain
provisional AI arguments, with no fresh independent referee, human
verification or Lean build. Sections 14 and 15 supersede important
parts of the opening discussion.

## A resolved auxiliary question and a failed exclusion test

Set $n=2k\ge6$, $c=2k+1$, $a_j=j(c-j)$ and
$H(Y)=\prod_{j=1}^k(Y-a_j)+(-1)^k$. For a root $\alpha$ of
$\prod_{j=1}^{2k}(X-j)+1$, set $\beta=\alpha(c-\alpha)$ and
$L=\mathbb Q(\beta)$. Reflection pairs the linear factors, giving
$H(\beta)=0$ and $N_{L/\mathbb Q}(\beta)=n!+1$.

**Precise distinction.** The three questions are whether $\beta$ is
a square element, whether $(\beta)$ is a square ideal in the maximal
order, and whether its rational norm is square. Each implies the
next. Neither reverse implication has been established for a general
Brown candidate.

* Section 4 leaves $n\equiv6\bmod8$ after the dyadic tests for a
  square **element**. Then $k\equiv3\bmod4$ and some $p\mid k$
  is $3\bmod4$. Section 14 finds a nonsquare residue through
  $\chi_p(x^4+4)$ and keeps the odd residual multiplicity on
  lifting. If correct, this finishes the auxiliary nonsquareness
  assertion at every even $n\ge6$.
* Section 15 also shows why the early criterion (1.6) cannot exclude
  any $n\equiv6\bmod8$, $n\ge14$. The unit ratios alone already
  force positive 2-rank after the ordinary class group is quotiented
  by the prime classes above 2. The proposed zero-rank premise fails
  even without a Brown assumption.
* At a prime $p=n+1$ a large Eisenstein factor gives a valuation one.
  A square ideal is then impossible. Rational norm valuations sum
  the local contributions with residue degrees, so that fact alone
  does not settle the square norm.

| Claim | Manuscript | Subject |
|---|---|---|
| [V5.98](../ai/V5.98.md) | ERN.1 §§1–6, 14 (14.4) | The reflected element is never a square |
| [V5.99](../ai/V5.99.md) | ERN.2 §§14–15 (15.1)–(15.5) | The residue matrix of the paired units |
| [V5.100](../ai/V5.100.md) | ERN.3 §15.4 (15.7) | Why localized rank zero fails at 6 modulo 8 |
| [V5.101](../ai/V5.101.md) | ERN.4 §16 (16.1)–(16.6) | Prime half-degree with a full residue matrix |
| [V5.102](../ai/V5.102.md) | ERN.5 §17 (17.1) | A nonsquare dyadic twist at 2 modulo 8 |
| [V5.103](../ai/V5.103.md) | ERN.6 §18 (18.1)–(18.2) | A boundary prime obstructs both square ideals |
| [V5.104](../ai/V5.104.md) | ERN.7 §19 (19.1)–(19.4) | Arithmetic signs of the first twists |

## Which extra class could distinguish a solution?

Write $U_j=\beta-a_j$, $V_r=U_{2r}U_{2r+1}$. For odd $k$ the
paired residue algebra at $p\equiv3\bmod4$ dividing $k$ gives the
rank $R(p)$ of (15.4). At composite odd $k$ the joint image of
the $V_rV_s$ already contains the image of $\beta$. At prime
$k=p$ with $R(p)=(p-1)/2$ there is a different conclusion. The
unit basis in §16 and the missing dimension in (15.5) separate
$\beta$ from the units. Here the square-ideal hypothesis could
force one *additional* independent class. The derivative condition
$\gcd(n!+1,H'(0))=1$ is a sufficient way to pass from a Brown
root to a square ideal.

The element $\eta$ of (23.5) is a unit multiple of $\beta$ split
at all places over two. With the maximal-order index below $B_k$
of (24.1), there are $w(k)$ independent positive dyadically split
unit classes, and $(\beta)=J^2$ forces at least $w(k)+1$ independent
classes in the localized group. The same index estimate in a smaller
order controls a different unit group. Keep the loss $\delta_T$ in
(25.4). The symbolic thresholds for the power and multiplier orders
do not bound the maximal-order index.

| Claim | Manuscript | Subject |
|---|---|---|
| [V5.105](../ai/V5.105.md) | ERN.8 §22 | Exact joint rank and its limitation at composite k |
| [V5.106](../ai/V5.106.md) | ERN.9 §23 (23.3)–(23.5) | A norm representative split above two at every even index |
| [V5.107](../ai/V5.107.md) | ERN.10 §24 (24.1)–(24.7) | Quadratic-node interpolation bounds the order index |
| [V5.108](../ai/V5.108.md) | ERN.11 §25 (25.1)–(25.4) | Localized rank with the loss to the maximal order retained |
| [V5.109](../ai/V5.109.md) | ERN.12 §26 (26.3)–(26.12) | A slope and residual test for square ideals |
| [V5.110](../ai/V5.110.md) | ERN.13 §27 (27.1)–(27.3) | Artin signs without the derivative condition |

**Speculation.** In the prime half-degree case, try to find a relation
modulo squares between the specified degree-two prime classes of
(16.6). For the exceptional repeated residual factor in (26.11),
compute the contribution symbolically from the *field* different of
that block. A polynomial discriminant can include an index square.
For comparisons with the odd paper use the unit evaluations on $J$
first, since they need no derivative hypothesis.
