# When two roots three indices apart share a prime

[Paper and proofs](../docs/research/web-gap-three-cubic-collision.md) •
[Four cells](../ai/C5.52.md) •
[Earlier zero condition](../ai/C5.79.md)

**Status and scope.** C5.110–130 are provisional AI deductions.
The implications through C5.130 do not assume GRH. Ruling out the
zeros by GRH would be a separate conditional step. There is no
fresh independent referee, human verification or Lean check here.

## Start with the gcd

Suppose $n\ge4$, $x^2=n!+1$, $y^2=(n+3)!+1$, with positive roots.
Set $F=n!$, $t=n+2$, $R=t^3-t$ and $f(t)=R-1$. Then
$\gcd(x,y)^2=\gcd(F+1,R-1)$. Every prime in this gcd exceeds $n+3$,
so $R-1<(n+3)^3$ leaves at most one prime to the first power in
$\gcd(x,y)$. The rest of this branch examines **only** the case when
that prime $P$ exists.

**Precise reduction.** Then $f(t)=hP^2$, $h\mid F$, $5\le h\le n$
and $h\equiv5\bmod6$. The first screen is a cubic with a large square
divisor. Even a correct upper bound on the number of such inputs
would not produce the two factorial identities of C5.116.

| Claim | Manuscript | Subject |
|---|---|---|
| [C5.110](../ai/C5.110.md) | GTC.1 §2 (2.1)–(2.2) | Exact gcd and maximum number of common root primes |
| [C5.111](../ai/C5.111.md) | GTC.2 §§2–3 (1.3)–(1.4) | A cubic with a large prime square at gap three |
| [C5.112](../ai/C5.112.md) | GTC.3 §3 (3.5) | The common prime in the four cells |
| [C5.113](../ai/C5.113.md) | GTC.4 §4 (1.6)–(1.8) | A fifth-power separation from the input |
| [C5.114](../ai/C5.114.md) | GTC.5 §§5–6 (1.9)–(1.10) | A bounded descent in the cubic of discriminant −23 |
| [C5.115](../ai/C5.115.md) | GTC.6 §7 (7.1) | A power saving for the scalar candidate set |
| [C5.116](../ai/C5.116.md) | GTC.7 §8.2 (8.4) | Restoring both factorial equations |
| [C5.117](../ai/C5.117.md) | GTC.8 §8.1 (8.1)–(8.3) | One elliptic shape with a varying twist |
| [C5.118](../ai/C5.118.md) | GTC.9 §14 (13.1) | Separation from any fixed rational ratio |

## Three ways to use the same scalar equality

* In the fixed cubic field $K=\mathbb Q(\alpha)$, $f(\alpha)=0$,
  factor $t-\alpha$ into a bounded representative times a square.
  The norm alone loses the two coefficient equations at $\alpha$
  and $\alpha^2$. For the varying elliptic twist use the polynomial
  discriminant $-23D^6$ for the height bound and the displayed
  elliptic discriminant $-16\cdot23D^6$ for the count. The
  [pointwise theorem of Alpöge and Ho](https://arxiv.org/abs/1807.03761v3)
  is independent of the 2026 announcement.
* At $P$ the two tests concern $Q=(F+1)/P^2$ and $RQ-h$. On the
  boundary residues $Q\equiv0,h\bmod P$ a Legendre symbol is
  insufficient. The nonunit needs even valuation and a square leading
  unit. The complementary Wilson product is a way to read the same
  residue, so its two ends are dependent.
* In the order $\mathbb Z[\sqrt R]$ the equation $v^2-Ru^2=-h$
  already has unit-coordinate solutions locally. Away from $P$
  use $u=v=1/P$. At $P$ use $2v=1-h$ and
  $2u=(1+h)/\sqrt R$. Primitivity over the integers requires (21.3)
  or equivalently the odd-denominator-index test (22.3).
  The additional orbit interval in (22.5) has relative length
  $1/(2F)$ and restores the missing height.

| Claim | Manuscript | Subject |
|---|---|---|
| [C5.119](../ai/C5.119.md) | GTC.10 §15 (15.1) | Removing every square in the cubic descent |
| [C5.120](../ai/C5.120.md) | GTC.11 §§16.1–16.2 (16.1)–(16.7) | Pointwise rank and count for each twist |
| [C5.121](../ai/C5.121.md) | GTC.12 §16.3 (16.8)–(16.11) | The squarefree twist grows with the input |
| [C5.122](../ai/C5.122.md) | GTC.13 §17.1 (17.1)–(17.5) | Simultaneous square conditions at the common prime |
| [C5.123](../ai/C5.123.md) | GTC.14 §17.2 (17.6)–(17.8) | The Wilson quotient at the collision prime |
| [C5.124](../ai/C5.124.md) | GTC.15 §18 (18.1)–(18.2) | Locating the quotient blocks in the four cells |
| [C5.125](../ai/C5.125.md) | GTC.16 §21.1 (20.1)–(21.1) | Local solubility of the reduced norm equation |
| [C5.126](../ai/C5.126.md) | GTC.17 §21.2 (21.2)–(21.3) | Narrow class criterion for the primitive norm |
| [C5.127](../ai/C5.127.md) | GTC.18 §22.1 (22.1)–(22.3) | The primitive norm in one or two periods |
| [C5.128](../ai/C5.128.md) | GTC.19 §22.2 (22.4)–(22.5) | Exact height in a real quadratic unit orbit |

## A different consequence of the four cells

Use $A,B,C,D$ as in C5.52, with $(x-1)/2=AB$, $(x+1)/2=CD$,
$(y-1)/2=pAC$, $(y+1)/2=qBD$ and $pq=R$.
For $k=qD^2-pA^2$ set $a=-R$, $b=-h$, $c=qk$ as squareclasses.
The first two are independent by sign, coprimality and the nonsquare
$h$. Only the third has odd $P$-valuation. At an odd prime
$r\le n$ outside $R(R-1)$ the four cells force one of
$c,abc,bc,ac$ to be a square. This rules out $(+,+,-)$ on $a,b,c$.

Expand $(1+\chi_a)(1+\chi_b)(1-\chi_c)$ on eligible prime powers.
Odd powers retain the missing pattern, even powers kill the last
factor. In the smoothed explicit formula the seven conductor bounds
are polynomial in $n$. The uniform tail bound in §24.1 is essential
to choosing a single absolute rectangle. Inside it a real zero from
a term involving $c$ contributes with the wrong sign to supply the
missing main term by itself.

| Claim | Manuscript | Subject |
|---|---|---|
| [C5.129](../ai/C5.129.md) | GTC.20 §23 (23.1)–(23.4) | A missing pattern of three quadratic characters |
| [C5.130](../ai/C5.130.md) | GTC.21 §24 (20.2), (24.1)–(24.8) | A near-one zero forced by a common root prime |

[Dirichlet GRH](../ai/B3.15.md) would exclude that rectangle for
large $n$. Compare the earlier [C5.71](../ai/C5.71.md) fourth-power
condition, which is incompatible with $v_P(k)=v_P(\ell)=1$ here.
**Speculation.** Try to bound the zeros of the three base characters
using the shared factorization $R-1=hP^2$, before estimating the
four mixed characters. The coprime case and singletons require
separate arguments.
