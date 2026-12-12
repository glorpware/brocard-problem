# The exact scale of uniformity for one eligible prime

For odd $p$ let $E_p$ be the set of $n\ge0$ for which
$e=v_p(n!)$ is positive and even and
$$
             \left(\frac{-n!/p^e}{p}\right)=1 .
$$
Here $p$ is prime and the quotient in the numerator is integral.
These are exactly the eligible odd blocks in
[PRO-02-L9, L17–18](2026-12-12-pro-02-fundamental-unit.md) and
[PRO-04-L6](2026-12-12-pro-04-square-neighbor.md). The question
is uniformity as the **index** varies in an interval and the prime
also varies with the interval length. This does not give a law
for all the primes at one fixed $n$.

## 1. Two limiting profiles and the sharp threshold

Write $P_p(A,H)=\#(E_p\cap[A,A+H))/H$ for nonnegative integers
$A$ and integers $H\ge1$. For real $x>0$ define
$$
  f(x)=\operatorname{dist}(x,2\mathbb Z),\qquad
  g(x)=
  \begin{cases}
     x&0<x\le2,\\
     2-f(x)&x\ge2.
  \end{cases}
$$
For each fixed $0<\epsilon<1$ there is $c_\epsilon>0$ such that
**uniformly in all odd primes** $p\le H^{2-\epsilon}$, with $x=H/p$,
$$
\begin{aligned}
 P_p(0,H)
   &=\tfrac14-\frac{g(x)}{4x}+O_\epsilon(H^{-c_\epsilon}),\\
 \sup_{A\ge0}P_p(A,H)
   &=\tfrac14+\frac{g(x)}{4x}+O_\epsilon(H^{-c_\epsilon}),\\
 \inf_{A\ge0}P_p(A,H)
   &=\tfrac14-\frac{g(x)}{4x}+O_\epsilon(H^{-c_\epsilon}).
\end{aligned}                                                    \tag{1}
$$
For instance, on the scale $p\sim H/3$ the limiting extremes are
$1/6$ and $1/3$. For $H/2\le p\le H^{2-\epsilon}$ they are
0 and $1/2$. Consequently for a real bound $P(H)\ge3$,
$$
 \sup_{\substack{3\le p\le P(H)\\p\ {\rm prime},\ A\ge0}}
         |P_p(A,H)-1/4|\ \longrightarrow\ 0
       \quad\Longleftrightarrow\quad P(H)=o(H).                   \tag{2}
$$
The equivalence is unchanged if one takes only $A=0$.
The sufficiency follows since $g\le2$. If $P(H)\ge\delta H$ on a
subsequence, take $0<\delta\le1$ and a prime in
$(\delta H/2,\delta H]$ for large $H$ by Bertrand's postulate.
One can apply it to $\lfloor\delta H/2\rfloor$. On this range
$1\le x<2/\delta$ so that $g(x)/(4x)>\delta/8$.

These are informal AI deductions. The project already records
the fixed-prime estimates in [A9.26](../../ai/A9.26.md) and
the large-prime block argument in
[N4.50, (50.3)](../../branches/N4-free-block-mass.md).
We rederive what we use below, including the contribution of
partial blocks and of valuation zero.

## 2. Small primes

The only external analytic input is
[Garaev, Luca and Shparlinski (2004), Theorem 1, preprint p. 4](https://arxiv.org/pdf/math/0403422#page=4).
At constant polynomial and quadratic character $\chi$ it gives
$$
   \left|\sum_{j\in I}\chi(j!)\right|
       \ll 1+|I|^{3/4}p^{1/8}(\log p)^{1/4}                      \tag{3}
$$
for any interval of consecutive integers $I\subseteq[0,p)$.
Separate the optional $j=0$ term, since the theorem starts at 1.
For the full digit set there exists an absolute $0<c\le1/16$ such
that
$$
      |S_p|=\left|\sum_{j=0}^{p-1}\chi(j!)\right|\le p^{1-c}.
$$
Indeed (3) gives the bound with $1/16$ for all sufficiently large
$p$. For each of the finitely many smaller primes both signs occur,
by taking the least positive nonresidue and the preceding digit.
Decrease $c$ once for that finite set. We specify no numerical $c$.

Suppose $p\le H^{1/4}$, and take $L=\lfloor\log_p(H)/2\rfloor\ge2$.
On a complete aligned block of length $p^L$ the last $L$ base-$p$
digits $d_i$ are free. The parity of $e$ is a fixed bit plus
$\sum i d_i\bmod2$. Removing factors of $p$ and using Wilson one
digit at a time gives
$$
 U(n)=n!/p^e\equiv(-1)^e\prod_i d_i!\pmod p ,
$$
the product here including the fixed higher digits. Under even
parity the character of $-U$ is a fixed sign times the product of
the digit characters. Expand the two indicators, temporarily allowing
$e=0$. Besides the constant term, the parity term is bounded
in mean by $p^{-\lfloor L/2\rfloor}$. Both the character term and
its product with the parity sign are bounded by
$(|S_p|/p)^{\lceil L/2\rceil}$ using just the even positions.
Since $p^L\ge H^{1/4}$ and $\lfloor L/2\rfloor\ge L/3$, all errors
save an absolute power of $H$. Two leftover ends cost at most
$2p^L/H\le2/\sqrt H$. Removing $e=0$ costs at most $p/H$. This
proves (1) here since $g(x)/x\le2p/H$.

## 3. Large primes and a missing alternation

Suppose now $p>H^{1/4}$. On block $t$, meaning $n=tp+j$ with
$0\le j<p$, the valuation is $e(t)=t+v_p(t!)$ and
$U(n)\equiv(-1)^t U(t) j!\bmod p$ by the same stripping argument.
Set $w(t)=1$ if $e(t)>0$ is even and $w(t)=-1$ otherwise. On
every block with $w(t)=1$, (3) gives half its sampled length up
to error. More precisely
$$
     P_p(A,H)=\frac14+
       \frac1{4H}\sum_{n=A}^{A+H-1} w(\lfloor n/p\rfloor)
          +O_\epsilon(H^{-c_\epsilon}).                         \tag{4}
$$
Indeed for $p\le H$ the at most $H/p+2$ pieces each contribute
error $O(p^{7/8}(\log p)^{1/4})$, saving an absolute power after
division by $H$. For $H<p\le H^{2-\epsilon}$ at most two pieces
cost $O(1+H^{3/4}p^{1/8}(\log p)^{1/4})$ in total, saving a power
depending on $\epsilon$. Use a common smaller $c_\epsilon$ for
these cases and §2.

Away from $t=0$ we have $e(t)-e(t-1)=1+v_p(t)$, so an alternation
can be missed only at a positive multiple of $p$. There is one
additional missed alternation at $t=1$ because $w(0)=w(1)=-1$.
If $H>p(p-1)$, the sum in (4) has magnitude $O(H/p+p)$ by
splitting at the exceptional boundaries and allowing incomplete
ends. Here $p/H<1/(p-1)$ and the required correction is within
the uniform error in (1).

Otherwise an interval can have at most one missed alternation
strictly inside. Use horizontal units of length $p$, so its length
is $x=H/p$. The sum divided by $p$ is the integral of a step
function taking values $\pm1$ on unit cells. For pure alternation
the absolute integral is at most $f(x)$ by period two and complementation.
At a missed alternation, split at the join into lengths $s,x-s$.
Integrating outward, the two halves start at cell boundaries with
the same sign. The absolute integral is
$$
       f(s)+f(x-s)\le g(x).
$$
For $x\le2$ this follows from $f(s)\le s$. For $x\ge2$ use
$1-f(s)=\operatorname{dist}(s,1+2\mathbb Z)$ and add the two
distances, which together dominate $f(x)$. The pure alternation
bound is no larger.

The interval starting at zero attains $-g(x)$ exactly before
the normalization in (4). It starts with two negative cells,
then alternates, giving $-x$ through length 2 and
$-1-f(x-1)$ thereafter. Starting at $A=(p-1)p$ instead attains
$+g(x)$ since blocks $p-1,p$ are both positive and the following
ones alternate through the required range. Thus integer starts
attain both bounds and (1) follows.

## 4. A limitation

There is no uniform extension of the two limiting extremes in (1)
to *all* larger primes. Fix $H$ and take $p>2H$ congruent to
1 modulo 8 and every odd prime through $H$. Such primes exist by
Dirichlet's theorem. For $n=2p+j$, $0\le j<H$, one has $e=2$
and $U(n)\equiv2j!\bmod p$. By quadratic reciprocity all factors
of $-2j!$ are squares modulo $p$. Thus $P_p(2p,H)=1$. This gives
no sharp outer limit for (1) near $p=H^2$. The sharp assertion (2)
concerns convergence to $1/4$.

## 5. What can be summed without assuming independence?

There are two distinct comparisons with the rest of the project.

### Selected primes, with absolute values before summation

Let $B_p(n)$ indicate $e_p=v_p(n!)>0$ even. Subtract the *actual*
count of permitted parities before studying the character bias.
For $Y\ge H\ge3$ define
$$
 D_p(A,H)=P_p(A,H)-\frac1{2H}\sum_{n=A}^{A+H-1} B_p(n).
$$
Uniformly over integer $A\ge0$, with an absolute $c>0$,
$$
  \sum_{2<p\le Y}\frac{\log p}{p-1}|D_p(A,H)|
   \ll H^{-c}+
        \frac{Y^{1/8}(\log(2Y))^{1/4}}{H^{1/4}} .               \tag{5}
$$
In particular this is $o(1)$ for $Y(\log Y)^2=o(H^2)$ even if
the set of primes or a bounded scalar weight on each prime is
chosen after looking at the individual sample averages. This
control at the level of unnormalized logarithmic weights does not
apply to choices varying *inside* the average.

For $p\le H^{1/4}$ the character terms of §2 alone suffice, since
the constant and parity terms cancel. The $e=0$ correction costs
at most $p/H$. For $H^{1/4}<p\le H$ use the first estimate after
(4). The errors still save a power after summing, as the total
weight is at most $O((\log(2H))^2)$ even using all integers.
For $p>H$ the second estimate after (4) applies without the
restriction $p\le H^{2-\epsilon}$. The weight on each dyadic
band is bounded by an absolute constant, since the primes in
$(r,2r]$ for an integer $r\ge2$ divide $\binom{2r}r\le4^r$.
Sum the geometric series back from $Y$ to obtain (5).

Compare [N4.74–83](../../branches/N-factorial-units.md), where
the absolute value or square is taken **after** adding over the
primes, with strong results on shorter intervals. Here, for
example, take $A\in[X,2X-H]$, $Y=2X$ and
$H/(\sqrt X\log X)\to\infty$. Let
$K_{\rm odd}(n)=\prod_{p>2,\ n\in E_p}p^{e_p/2}$. Keeping the integer
valuations throughout gives
$$
 \frac1H\sum_{n=A}^{A+H-1}\frac1n
 \left(\log K_{\rm odd}(n)
       -\frac14\sum_{p>2}B_p(n)e_p\log p\right)=o(1).             \tag{6}
$$
To see this directly, each partial sum of
$\mathbf1_{E_p}-B_p/2$ over a prefix of length at most $H$ satisfies
the same bounds used for (5), multiplied by $H$. For small primes
use aligned blocks of the **original** length $p^L$ and at most
two ends per prefix. For large primes the cost bounds on the
pieces are unchanged. The nonnegative weight $e_p(n)/n$ is at
most $1/(p-1)$ and has total variation at most $3/(p-1)$ over
$[X,2X)$, by monotonicity of the two factors and
$e_p(n)\le2X/(p-1)$. Summation by parts proves (6), still with
the absolute value allowed separately for each prime after
averaging over $n$. This is a comparison with an observed
parity sum. Evaluating that sum precisely is a different problem.

### An exact identity for the capacity test

Let $n\ge4$, $F=n!=Ds^2$, $D$ squarefree. As in PRO-02-L9, set
$K=K_{\rm odd}2^{(e_2-2)/2}$ if $e_2=4$ and $D\equiv3\bmod8$,
or $e_2\ge6$ is even and $D\equiv7\bmod8$. In every other case
set $K=K_{\rm odd}$. At seven this gives $K=6$ from $K_{\rm odd}=3$. For $W'$ of
[B5.38](../../branches/B-short-modulus.md), set
$W''=F/(4K^2)$. This equals $W'$ when 2 is eligible, and
$2^{e_2-2}W'$ otherwise. Indeed for an odd prime with positive
even exponent $-D$ and $-U$ have the same character. Then
$$
     4K^2(K^2-1)\ge F
      \ \Longleftrightarrow\ K^2\ge W''+1
      \ \Longleftrightarrow\ F\ge4W''(W''+1).                    \tag{7}
$$
In particular every survivor is already in the exceptional set
of B5.38. On any $Z$ consecutive indices in $[X,2X)$ for large
$X$, the number of survivors is at most
$O(Z^{3/4}\exp(C(\log X)^{3/4}))$ for an absolute $C$.
The factor $2^{e_2-2}$ explains why a refinement of the parity
screen may still differ at an individual index.

## 6. The exact maximum for short intervals

Here is a finite counterpart of (1). For $1\le H\le p$, split
the cyclic interval of digits of length $H$ starting at $j$ into
ordinary pieces $I_1(j),I_2(j)$ at the boundary $p$. Allow the
second piece to be empty. Write $S(I)=\sum_{d\in I}\chi(d!)$.
Then the minimum is zero, attained at $A=0$, and
$$
 \max_A P_p(A,H)=\frac12+
       \frac1{2H}\max_{0\le j<p}
              (|S(I_1(j))|+|S(I_2(j))|).                       \tag{8}
$$
Indeed, the block formula of §3 bounds each count by half its
length plus half the magnitude of the digit sum, even for an
ineligible block. Both contributions can be maximized at once.
Take
$$
      A=b p^4+m p^2-p+j,\qquad 0\le b<p,\quad 1\le m<p.
$$
The digits above the units digit are $(p-1,m-1,0,b)$ in increasing
order on the first piece, $(0,m,0,b)$ on the second. Both give
positive even valuation by the parity formula. The signs multiplying
$\chi(d!)$ in $\chi(-U)$ are respectively $\chi(b!(m-1)!)$ and
$\chi(-b!m!)$ by Wilson. Prescribe their ratio by choosing $m$
with the desired $\chi(-m)$, then the common sign by choosing $b$,
since the digit factorials have both signs. This proves (8)
including the case $p=3$.

There is an exact endpoint for **every** index in the interval to
qualify. Let $R_p$ be the longest consecutive run of nonzero
quadratic residues in $1,\ldots,p-1$. Let $u_p,v_p$ be the
lengths of such runs starting at 1 and ending at $p-1$ respectively,
taking length zero if the endpoint is a nonresidue. The largest
$H\le p$ for which (8) equals 1 is
$$
                    \max(R_p+1,u_p+v_p+2).                     \tag{9}
$$
Indeed $\chi(d!)$ stays constant exactly when every intervening
multiplier is a square. Inside one ordinary piece one can take
the run and its preceding digit. Across the boundary the last
piece before the wrap can have length $v_p+1$ and the piece after
the wrap length $u_p+1$. The two endpoint runs are disjoint since
there is a nonresidue, and $u_p+v_p+2\le(p-1)/2+2\le p$.
Formula (8) attains each construction. This is also the largest
run **without any condition on its length**. No full ordinary
block of length $p$ qualifies since the digit signs include both
values. Every run therefore stays in one block or crosses just one
boundary, and the same bounds apply. At three one obtains length
three, attained on $170,171,172$. In particular for
$p\equiv1\bmod4$ one has $v_p=u_p$ by reflection, whereas
$p\equiv3\bmod4$ gives $v_p=0$.

**Sources.** M. Z. Garaev, F. Luca and I. E. Shparlinski (2004),
[*Character sums and congruences with n!*](https://doi.org/10.1090/S0002-9947-04-03612-8),
Trans. Amer. Math. Soc. **356**, 5089–5102, Theorem 1.
For Bertrand's postulate see P. Erdős (1932),
[*Beweis eines Satzes von Tschebyschef*](https://www.renyi.hu/~p_erdos/1932-01.pdf#page=4),
Acta Sci. Math. (Szeged) **5**, 194–198, §§4–5.
Dirichlet for these classes also follows from the cyclotomic case
of [Serre (1981), §2.1, Theorem 1](https://doi.org/10.1007/BF02698692),
Publ. Math. IHÉS **54**, 123–201.
