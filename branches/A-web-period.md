# Short returns and the period of a factorial square root

[Manuscript and proofs](../docs/research/web-A6.109.md) •
[Earlier period bounds](A-period-bounds.md) •
[Order invariants](A-web-factorial-order.md)

**Status.** A6.128–146 are provisional AI arguments. The manuscript's
first audit covers only its first six labels. There has been no fresh
independent referee, human verification or Lean check of this series.
A6.109 keeps its prior status and finite bounds.

## What the coefficient means

For a nonsquare integer $D>1$, set $a=\lfloor\sqrt D\rfloor$,
$r=D-a^2$, $U=2\sqrt D$. Multiply the complete quotients in the least
reduced cycle starting at $a+\sqrt D$ to obtain $\Lambda$. Write $\ell$
for the ordinary period. A6.143 proposes

$$
\Lambda^2 < 2^{9000\ell+7} U^{(4429/4000)\ell+6}.
$$

The 9000 improves to 4 for $a\ge2^{10000}$. The four successive exponents
of $U$ per step were $277/250$, $443/400$, $5537/5000$ and $4429/4000$.
These are successive refinements of the same argument.

**Precise transfer.** For a Brown index $n\ge7$ take $n!=Ds^2$ with
$D$ squarefree, and $m+\sqrt{n!}=\eta^h$ with $\eta>1$ the least
totally positive unit of the maximal order. A prime $3\bmod4$ dividing
$D$ obstructs negative norm. Consequently $\ell$ is even,
$\eta\le\Lambda$ and $4n!<\Lambda^{2h}$. For the prime input see
[P. Erdős (1935), Math. Z. 39, §15, p. 491](https://www.renyi.hu/~p_erdos/1935-10.pdf).
Even the weaker reading of the interval statement starting at 35 works
for $n\ge70$. For $7\le n\le69$ the intervals $[p,2p-1]$ for
$p=7,11,19,31,43$ cover the range and give valuation one.

The central binomial factor gives $\log U\le(n\log 2)/2+O(\log n)$.
Hence at fixed $h$ the proposed bound gives
$\ell\ge(8000/(4429h\log 2)-o(1))\log n$.
The uniform coefficient $4000/(4429\log 2)$ uses the eventual
$h\in\lbrace1,2\rbrace$ from [A6.94](../ai/A6.94.md). A longer required period
does not imply an exclusion. No conflicting upper bound is known here.

## Where the gain comes from

A visit is a complete quotient $(P_i+\sqrt D)/Q_i$ with $P_i=a$.
Between visits separated by three steps, write the two interior
numerators as $a-u,a-v$ and the middle denominator as $w$. For a tame
return, both deficits are $\le S$ and $k=(r+uv)/w\le K$. When (18)
holds, the ratios $(2a-u-v)/(r+uv)$ lie in an interval shorter than
$K^{-2}$ and all have denominators $\le K$. Thus they agree. Under
(20), successive tame returns either repeat the state in six steps or
violate a divisibility estimate. This needs a **least** period above six.

| Claim | Manuscript | Subject |
|---|---|---|
| [A6.128](../ai/A6.128.md) | A6.109-W1 §4 (16)–(19) | One rational parameter for short returns |
| [A6.129](../ai/A6.129.md) | A6.109-W2 §4 (20)–(21) | Separation of tame returns |
| [A6.130](../ai/A6.130.md) | A6.109-W3 §§5–6 (22)–(33) | Unused boundary factors and first loss bound |
| [A6.131](../ai/A6.131.md) | A6.109-W4 §§1–3, 7 (1)–(2) | First refined cycle bound |
| [A6.132](../ai/A6.132.md) | A6.109-W5 §8 (3)–(5), (37)–(38) | First transfer from cycle height to Brown periods |
| [A6.133](../ai/A6.133.md) | A6.109-W6 §8 (39)–(40) | Divisor-sensitive period floor |
| [A6.134](../ai/A6.134.md) | A6.109-W7 §11, Theorem 11.1 (43)–(54) | Tighter optimization at the central residual |
| [A6.135](../ai/A6.135.md) | A6.109-W8 §11, Lemma 11.3 (58) | Reflection and palindromic gaps |
| [A6.136](../ai/A6.136.md) | A6.109-W9 §11, Proposition 11.4 (59)–(60) | Prime-power residual alternative |

The scalar count optimized in A6.142 ignores which gaps are neighbors.
Its sharp coefficient is a limit on that relaxation only. A6.144 retains
the two incident tame returns. In the specified central range, a
non-tame return between them contributes $a^{73/1000}$ where the old
bound gave $a^{70/1000}$. Counting these incidences in (98)–(99) and
using the exterior estimates is what lowers the exponent past (79).
The conclusion does not assume that every non-tame return has this form.

| Claim | Manuscript | Subject |
|---|---|---|
| [A6.137](../ai/A6.137.md) | A6.109-W10 §12, Proposition 12.1 (63)–(66) | Identifying the period unit with the positive generator |
| [A6.138](../ai/A6.138.md) | A6.109-W11 §12, Corollary 12.2 (67)–(68) | Exact final convergent of a factorial unit |
| [A6.139](../ai/A6.139.md) | A6.109-W12 §13, Lemma 13.1 (69)–(70) | Counting asymmetric returns by a quotient of r |
| [A6.140](../ai/A6.140.md) | A6.109-W13 §13, Proposition 13.2 (71)–(72) | Height bound using the residual quotient |
| [A6.141](../ai/A6.141.md) | A6.109-W14 §13, Theorem 13.3 (73)–(77) | Second improvement to the cycle coefficient |
| [A6.142](../ai/A6.142.md) | A6.109-W15 §14, Proposition 14.1 (78)–(84) | Best coefficient from scalar gap counts alone |
| [A6.143](../ai/A6.143.md) | A6.109-W16 §15, Theorem 15.1 (85)–(89), (100)–(105) | Period bound from adjacent gap information |
| [A6.144](../ai/A6.144.md) | A6.109-W17 §15, Lemma 15.2 (90)–(96) | Extra factor between two tame gaps |
| [A6.145](../ai/A6.145.md) | A6.109-W18 §15, Lemma 15.3 (97)–(99) | Incidence bound for intervening gaps |
| [A6.146](../ai/A6.146.md) | A6.109-W19 §16, Lemma 16.1 (106) | Pairing the realized return multipliers |

**Speculation.** At $h=1,2$ a half-integral generator with odd
numerators would still have a half-integral coefficient after squaring.
Thus the last convergent $P/Q$ gives $\eta=P+Q\sqrt D$ and forces
$s=Q$ or $2PQ$. Try to bound the number of realized multipliers in
(106) using the exact forced prime powers in $Q$. Counting every
divisor of $r/L$ discards the order in which the returns occur.
[A6.161](../ai/A6.161.md) supplies a second description of the same
ramified depths. Their agreement alone supplies no independent obstruction.
