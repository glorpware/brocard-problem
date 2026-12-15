# Sharp support with a larger congruence modulus

Assume **[Dirichlet GRH, B3.15](B-witness-scales.md)**.
Use the notation of [B8.132](B-sharp-balance.md). In particular,
$N=n!/4$, $L=\log n$, the fixed selector has fraction
$\rho>1/2$ and prime classes modulo $d$. Assume that the cell
containing $p\equiv1\bmod d$ and $e_p=1$ is **unselected**.
This includes the nine cells of [B8.84](B-valuation-support.md)
with $d=8$. Let $x\ge0$ be a fixed exchange parameter, and let
$A>0.29$ be the absolute constant of
[I4.29](I4-terminal-characters.md).

### B8.145 Simultaneous false positives at square-root precision

**Plain statement:** Under the assumptions above, fix
$0<\tau<A/\varphi(d)$. Let $B\mid N$ with

$$
\limsup_{n\to\infty}\frac{\log B}{\sqrt n}
       < A/\varphi(d)-\tau,\qquad h=e^{-\tau\sqrt n}.
$$

For every sufficiently large $n$ and every unit $w\bmod B$
there are coprime splits $DE=N$ attaining the two sharp
limits (1) of B8.132 and satisfying

$$
E-D\equiv w\bmod B,\qquad h<\log(E/D)<2h,\qquad E-D>1.
$$

One may instead prescribe the multiplicative target $\Phi$
modulo $B$. In either case the logarithm of the number of
such splits is at least $(1-o(1))n\log L/L^2$, with uniform
limits over the resulting family for a fixed strict margin.
This does not require $B\mid D$.

**Proof idea:** Use the ordinary prime bands to tune the
imbalance without imposing congruences. First fix a bounded
number of the largest primes to correct the target modulo
$d$. Products of the large unselected primes one modulo $d$
then adjust both the remaining residue and the logarithmic gap.
They do not use any of the selected support.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.reverse_correction`](../lean/drafts/TerminalQuotient.lean) — A quotient correction in either direction. The analytic inputs assume Dirichlet GRH.

**Setting the imbalance.** Enlarge $B$ to
$\operatorname{lcm}(B,d)$, lifting $w$ to a unit by prime
powers. This costs $O_d(1)$ in $\log B$ and still gives a
divisor of $N$ eventually. Denote the enlarged modulus
and lifted target by the same letters. Take $\mathcal P$
in [I4.35](I4-prime-subsets.md) with no extra deletions,
so these primes are one modulo $d$ and prime to $B$.
Use its mean $\mu\sim2n/L$ and deviation $\sigma\sim2\sqrt n$.

Apply B8.132 with **modulus one**, $\xi=1/2$ and
$A_n=3n/L$, choosing $s=-\mu$. Thus all of $\mathcal P$
lie in $D$, the limits (1) there hold, and

$$
0\le\log(E/D)+\mu\le n^{b/4},\qquad b=1-1/(2\rho).
$$

Here the notation $D,E$ refers first to the split before
the final changes. The strict upper bound on $\log B/\sqrt n$
allows a fixed $a<A/\varphi(d)$ as in I4.35 throughout.

**Correcting the quotient.** Moves of terminal primes prime to
$B$ preserve the placement of every prime dividing $B$. Let
$u$ be the product of the primes moved from $D$ to $E$
divided by the product moved in the other direction, taken
modulo $B$. For the difference map the multiplier is $u$ on
components where $D$ vanishes and $u^{-1}$ where $E$ vanishes.
For $\Phi$ the multiplier is $u$ everywhere by
[A4.3](A-assignment-lists.md). This gives an automorphism
of the unit group sending $u$ to the multiplier. Hence there
is a unique desired $u$ carrying the current residue to $w$.

Let $r$ be this $u$ reduced modulo $d$. For $r\ne1$ there are
$\gg_d n/L$ primes in $(n/2,n]$ of class $r$, prime to $B$,
by the fixed progression prime number theorem used in B8.115.
None belongs to $\mathcal P$. If one is in $D$, move one
such prime to $E$. If all are in $E$, move
$\operatorname{ord} _ d(r)-1$ of them to $D$. Either choice
gives net multiplier in the $u$ coordinate congruent to $r$.
When $r=1$ no such moves are needed. The remaining product
required therefore lies in $G=\ker((\mathbb Z/B)^\times\to (\mathbb Z/d)^\times)$. These moves change the logarithmic
ratio by $O_d(L)$.

**Hitting the interval.** Write $l_0$ for the log ratio after
the correction. Apply I4.35 with the remaining target in $G$
and interval $(h-l_0,2h-l_0)$ for $2\log W$. The left endpoint
minus $\mu$ is $O(n^{b/4}+L)=o(\sigma)$.
Move the corresponding primes of $\mathcal P$ to $E$.
Distinct subsets give distinct splits, and I4.35 gives the
claimed count. These last moves use only unselected primes.
In total the selected count changes by $O_d(1)$, and the
total log weight moved is $O(n/L)=o(n)$. In particular the
change in $\log(az)$ in (1) of B8.132, where $a,z$ are the
exchanged factors there, is $o(n)$. Both limits survive.
Finally $D\sim\sqrt N$ and $E-D>Dh\to\infty$.

**Nine-cell example.** Take $x=0$, $\tau=1/32$ and
$B=\operatorname{lcm}(1,\ldots,\lfloor\sqrt n/32\rfloor)$.
Then $B\mid N$ eventually by the factorial valuations, even
with the loss at two. The prime number theorem gives
$\log B\sim\sqrt n/32$. Since $1/16<0.29/4$, take $w=1$
to obtain simultaneously the leading minimum
$k_S(D)\sim\rho X/\log X$ from B8.84–86, a relative error of
order $\exp(-\sqrt n/32)$ and

$$
E-D\equiv1\bmod q\qquad(1\le q\le\sqrt n/32).
$$

Even all these tests together permit a growing absolute gap.
For unconditional comparisons see [B8.133](B-sharp-balance.md)
and [B8.147](B-quotient-tuning.md).
