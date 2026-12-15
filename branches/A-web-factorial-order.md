# What the class group and its local signs would force

[Manuscript and proofs](../docs/research/web-factorial-order-exponent.md) •
[Continued fractions](A-web-period.md) •
[Earlier unit controls](A-pro-coefficients.md)

These are AI candidates awaiting independent review. A6.155 is an
open target. The other entries are heuristic pending review. The
incoming self-audits were useful for checking the arguments. No person
or Lean proof has certified these entries here.

## A candidate fraction, then an integer check

**Precise reduction.** Take $n\ge64$, $F=n!=Ds^2$ with $D>1$
squarefree. In $K=\mathbb Q(\sqrt D)$ write $\eta>1$ for the generator
of totally positive units, $c_K$ for the narrow class number, $h$ for
the index of the totally positive units of $\mathbb Z[\sqrt F]$
in that group, $\Delta$ for the field discriminant and $\chi$ for its
quadratic character. At a Brown index $\eta^h=m+\sqrt F$.
Put $e_p=v_p(F)$. The signed invariant is

$$
V_p=\frac{\sqrt{\Delta/D}}s
  \left(1-\frac{\chi(p)}p\right)^{-1} L_p(1,\chi)
    =\frac{\log_p(\eta^{c_K})}{\sqrt F}.
$$

1. The right quotient is unchanged under conjugation. Inverting the
   unit and negating the radical must occur together. Section 18 uses
   a common cyclotomic product to fix the orientation across primes.
2. With the bounds $C^\ast,H^\ast$ in (19.1), take $r$ least with
   $2^r>2C^\ast H^\ast$. At most one positive reduced $a/b$ within these
   numerator and denominator bounds, together with a sign $\sigma_2$,
   can satisfy $bV_2\equiv\sigma_2a\bmod 2^r$. Indeed the signed
   cross-difference has absolute value below the modulus. A solution
   would yield $a/b=c_K/h$. The onset 64 ensures $r\le e_2-1$.
3. At each odd $p\le n$ test $bV_p/a\equiv\sigma_p\bmod p$ for a sign.
   This requires a unit after scaling. A single raw digit of the
   unscaled $L$-value need not determine that sign.
4. Give $p^{e_p-2[p=2]}$ to $A$ for a plus sign and to $B$ otherwise.
   Require **$B-A=1$**. Then $AB=F/4$ and $(A+B)^2=F+1$.
   This last test still carries the adjacency condition.

Section 20 budgets weighted precision at $\frac12\log F+O(n)$. The
moduli of the character sums can be large. The precision estimate
alone gives no running-time bound or reason for the tests to fail.

## What can be tested earlier

The kernel of the map on narrow class groups from the factorial order
to the maximal order contains a cyclic image of order $Q/d$, with $Q$
given by (1.2)–(1.3) and $d\mid\gcd(Q,h)$. The exceptional factor 3
in $Q$ matters when $D\equiv6\bmod9$ and $9\mid s$. The local orders
are obtained before quotienting by the global units. For the gcd test
use an actual annihilator of the kernel. An upper bound for the
exponent need not be a multiple of it.

| Claim | Manuscript | Subject |
|---|---|---|
| [A6.147](../ai/A6.147.md) | FOE.1 §§1–4 (1.2)–(1.5) | A cyclic subgroup in the narrow order kernel |
| [A6.148](../ai/A6.148.md) | FOE.2 §5 (1.6)–(1.7), (5.1)–(5.2) | Annihilator obstruction at a single index |
| [A6.149](../ai/A6.149.md) | FOE.3 §§6–7 (1.8)–(1.9), (6.6) | Size of a forced cyclic subgroup |
| [A6.150](../ai/A6.150.md) | FOE.4 §7 (1.10)–(1.11) | An index bound independent of Brownness |
| [A6.151](../ai/A6.151.md) | FOE.5 §5 (5.3) | Prime factors an annihilator must carry |
| [A6.152](../ai/A6.152.md) | FOE.6 §6 (6.1)–(6.5) | From the odd factorial bands to the cyclic order |
| [A6.153](../ai/A6.153.md) | FOE.7 §7 (7.1)–(7.2) | Upper bound for the narrow factorial-order class number |
| [A6.154](../ai/A6.154.md) | FOE.8 §8 (8.1)–(8.2) | Class-group exponent thresholds for exclusion |
| [A6.155](../ai/A6.155.md) | FOE.9 §8 (8.3) | An open primary-exponent test (open) |

For $p\ge5$ in $( (n+2)/4,n/3]$, $n\ge16$, the valuation of $F$ is
three. The other conductor primes cannot contribute a factor $p$ in
the local scalar quotient. The narrow class number formula and
interpolation give the test (13.8). An eligible $p>H_n$ with a nonzero
generalized Bernoulli residue would exclude the index. The character
used there has the $p$-factor removed. Vanishing by itself need not
come from the conductor kernel since $p$ can divide $c_K$.

| Claim | Manuscript | Subject |
|---|---|---|
| [A6.156](../ai/A6.156.md) | FOE.10 §12 (12.1)–(12.6) | Exact factorial valuation of a p-adic L-value |
| [A6.157](../ai/A6.157.md) | FOE.11 §12.3 (12.7)–(12.10) | Two aggregate budgets for local discrepancies |
| [A6.158](../ai/A6.158.md) | FOE.12 §13 (13.1)–(13.8) | A Bernoulli test in the valuation-three band |
| [A6.159](../ai/A6.159.md) | FOE.13 §14.1 (14.1)–(14.4) | Squared rational reconstruction at large primes |
| [A6.160](../ai/A6.160.md) | FOE.14 §14.2 (14.5)–(14.8) | A real class-number criterion and its separation cost |
| [A6.161](../ai/A6.161.md) | FOE.15 §15.1 (15.1)–(15.2) | Exact depth of the fundamental unit at ramified primes |
| [A6.162](../ai/A6.162.md) | FOE.16 §15.2 (15.3) | Many deep ramified coefficients at growing primes |
| [A6.163](../ai/A6.163.md) | FOE.17 §15.3 (15.4)–(15.5) | Prescribed ramified depths outside the factorial family |

The exact depths for the ramified primes go further. At $p\ge5$ write
$r_p=v_p(y)$ where $\eta=x+y\sqrt D$. The order of conductor $p^j$
gives a cyclic kernel of size $p^{\min(j,r_p)}$. Extracting a cyclic
quotient faithful on inertia may cost an extra factor dividing the
$p$-part of $c_K$. Section 22 does not assume a splitting of the
extension of class groups.

| Claim | Manuscript | Subject |
|---|---|---|
| [A6.164](../ai/A6.164.md) | FOE.18 §18 (18.1)–(18.3) | Coherent local signs of the class-number unit |
| [A6.165](../ai/A6.165.md) | FOE.19 §19 (19.1)–(19.3) | Dyadic uniqueness of a signed fraction |
| [A6.166](../ai/A6.166.md) | FOE.20 §20.1 (20.1)–(20.3) | Signed recovery of the two factorial factors |
| [A6.167](../ai/A6.167.md) | FOE.21 §§20.2–20.3 (20.4)–(20.7) | Finite precision for the signed recovery |
| [A6.168](../ai/A6.168.md) | FOE.22 §21 (21.1)–(21.2) | Genus factors in the numerator budget |
| [A6.169](../ai/A6.169.md) | FOE.23 §22.1 (22.1)–(22.2) | Stabilization of a ramified conductor tower |
| [A6.170](../ai/A6.170.md) | FOE.24 §§22.2–22.3 (22.3)–(22.6) | Dihedral extensions forced by ramified depth |

**Speculation.** First seek a third-band nonvanishing bound for an
explicit subfamily, or control $r_p$ for the particular fields
$\mathbb Q(\sqrt{\operatorname{sf}(n!)})$. The prescribed-depth
example in §15.3 rules out a universal constant in unrestricted
fields. The class number comparison in §14.2 and the signed test in
§20 are two ways to finish an individual decision. Neither currently
gives the needed uniform obstruction.
