# A vanishing exponent for the checked prime cutoff

This is a consequence of [the conditional proof](2026-12-11-conditional-fibers.md), (1) and the factorial partition estimate.

It assumes the project's unproved E1.43 for **every** $j\ge0$, with
the constants stated there. Ordinary abc without control of its
constants gives no such rate by this argument.

For $N=n!/4$ in prime power blocks put $L=\log_2\log_2 n$.
Uniformly for divisors $Q\mid N$, a collision at any target requires

$$
\log_N Q\le (c+o(1))/L,\qquad
 c=12\ \text{for the difference map},\qquad c=36\ \text{for }\Phi .
$$

Consequently, for each fixed $\eta>0$ the map is eventually injective
if one checks the full prime powers through

$$
y=\left\lfloor n^{(c+\eta)/L}\right\rfloor.
$$

This uses at most $y=n^{o(1)}$ blocks. For the all-ones $\Phi$ target
the smaller constant 12 suffices to leave only the empty word.
Indeed at a zero bit both target tests require $b\equiv1$, and at a
one bit both require $a\equiv-1$ modulo the checked block. The empty
word has difference $1-N\equiv1\pmod Q$.

For $L\ge90$, choose $j=\lfloor (L-90)/12\rfloor$. Then
$M_j=\log_2 K_j=2^{2^{12j+90}}\le n$ and
$\delta=1/(j+2)=(12+o(1))/L$. In (1), $\log_2 P_Q\le\log_2 P\le2n$,
so the upper bounds for $\log_2 Q$ become respectively
$\delta\log_2 N+O(n)$ and $3\delta\log_2 N+O(n)$.
Since $\log_2 N=n\log_2 n+O(n)$, dividing gives the assertion.

For $\alpha=(c+\eta)/L$, eventually $0<\alpha<1$.
The factorial partition estimate applies at each $n$ and yields
$\log_2 Q\ge \alpha n\log_2 n-4n-2$ for the indicated prime cutoff.
Thus $L\log_N Q\ge c+\eta-o(1)$, contradicting the collision bound
for sufficiently large $n$. This is an asymptotic separation result.
It provides neither a practical index cutoff nor an efficient inverse.
