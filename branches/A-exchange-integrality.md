# Keeping integer quotients through the whole recurrence

This continues [A4.60–63](A-further-height.md) and
[A4.64–66](A-fifth-exchange.md). The problem is whether the
divisibilities continue without the extra factors in (1) of A4.64.
This AI argument uses only integer arithmetic.

### A4.67 Integrality up to the first zero

**Plain statement:** Use the integral data and coprimalities of
(1) below, as supplied by A4.60–61 for $q=-d<0$ and $h>0$.
Start with $(a_0,b_0)=(K,L)$, $(a_1,b_1)=(h,j)$, and the signed
coefficients and rule below. Every pair is integral through and
including the first pair with a zero, or forever if no zero occurs.

**Proof idea:** Clear two earlier steps together. A large valuation
at one step then makes the numerator at the next step divisible to
the required precision. At small valuations a direct lower bound
propagates. The initial step is special because two older quotients
could have denominators, whose sizes are known prime by prime.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.UnitHeight.Exchange.combined_bound`](../lean/drafts/UnitExchangeValuation.lean) — The cleared identity and its estimate for a rational valuation, including the initial denominator allowance.
- [`Brocard.Draft.UnitHeight.Exchange.initial_estimate`](../lean/drafts/UnitExchangeInitial.lean) — The initial valuation alternatives after substituting the one-step and two-step lower bounds.
- [`Brocard.Draft.UnitHeight.Exchange.valuation_step`](../lean/drafts/UnitExchangeInduction.lean) — One coordinate of the induction for a nonzero output. Interchanging the coordinates gives the other.

**Initial data.** All of $u,v,e,f,K,L,h,j,p,d$ are positive integers.
The relevant relations from A4.54, A4.59 and A4.61 are

$$
\begin{aligned}
 uh&=efL-K^2,& vj&=efK+L^2,\\
 ep&=hj+KL^2,& fd&=K^2L-hj,\\
 (K,uve)&=(L,uvf)=1,\\
 h&\mid K^2(KL^4-pd), & j&\mid L^2(LK^4+pd),\\
 K&\mid hj^4-pd^2, & L&\mid jh^4-p^2d .
\end{aligned}                                                    \tag{1}
$$

These hypotheses alone suffice, regardless of height.

**Recurrence.** Start with

$$
(C_0,D_0)=(pd,-pd),\qquad (C_1,D_1)=(pd^2,p^2d).
$$

For $i\ge1$ put

$$
C_{i+1}=-C_iD_i^4/C_{i-1},\qquad D_{i+1}=-D_i C_i^4/D_{i-1},
$$

$$
a_{i-1}a_{i+1}=a_i b_i^4-C_i,\qquad
 b_{i-1}b_{i+1}=b_i a_i^4-D_i.                              \tag{2}
$$

Stop once either coordinate vanishes. The next pair $(a_2,b_2)$ is $(A,B)$ of A4.64 when positive.
The next relations read

$$
ha_3=AB^4+p^8d^5,\qquad jb_3=BA^4-p^5d^8.
$$

For bookkeeping put $a_{-1}=(KL^4-pd)/h$, $b_{-1}=(LK^4+pd)/j$.
They need not be assumed integral. Equation (2) for $a,b$ now
holds also at $i=0$.

**Proof.** Fix a prime and write $v_\ell$ for its valuation on
rationals, using $+\infty$ at zero. Denote the valuations of
$a_i,b_i,C_i,D_i$ by $x_i,y_i,c_i,d_i$, respectively. Set
$P=v_\ell(p)$, $Q=v_\ell(d)$ and $r_i=\min(c_i,d_i)$.
All coefficients are nonzero integers. Indeed

$$
c_0=d_0=P+Q,\quad c_1=P+2Q,\quad d_1=2P+Q,\qquad
 c_{i+1}=c_i+4d_i-c_{i-1},\quad d_{i+1}=d_i+4c_i-d_{i-1}.
$$

For $i\ge1$ induction gives

$$
\max(c_{i-1},d_{i-1})\le r_i,\qquad
 \max(c_i,d_i)\le2r_i,\qquad r_{i+1}\ge4r_i.                 \tag{3}
$$

The first two hold at $i=1$. They imply the third, and
$2d_{i+1}-c_{i+1}=7c_i-2d_i+c_{i-1}-2d_{i-1}\ge r_i$,
with the same estimate on interchanging the coefficients.

For two consecutive steps take $t\ge1$ and write
$z=a_t$, $w=b_t$, $C=C_t$, $D=D_t$. Eliminating the intermediate
pair from (2) gives

$$
a_{t-1} b_{t-1}^4 a_{t+2}
 =w^4(wz^4-D)^4-C\thinspace\frac{(wz^4-D)^4-D^4}{z}
       -C_{t+1}a_{t-2}.                                    \tag{4}
$$

To check this, multiply through by $z$. The constant terms cancel
by $C_{t+1}C_{t-1}=-CD^4$ and
$a_{t-1} b_{t-1}^4=C_{t-1}+a_{t-2}z$. The fraction on the right
is a polynomial. In particular, when $x_t,y_t\ge0$,
$4x_t\ge d_t$ and $c_t+3x_t\ge d_t$, the first two terms have
valuations at least $4d_t$. For the second term the difference of
fourth powers supplies $wz^3$ and a sum of products of three factors,
each factor of valuation at least $d_t$.

We prove simultaneously, for every $i\ge2$ at which the next pair
is taken, that

$$
2x_{i+1}\ge \min(c_i,x_i+4y_i),\qquad
 2y_{i+1}\ge \min(d_i,y_i+4x_i).                            \tag{5}
$$

This suffices since the initial pairs through $i=2$ are integral
by (1). We can assume $a_i b_i\ne0$ at a step using (5). If the
output has a zero its own lower bound holds automatically.

**First step, $i=2$.** Write $k=x_0$, $l=y_0$, $x=x_1$, $y=y_1$.
We give the argument for the first coordinate. It uses only the
valuation bounds on the sums and differences in (1), including
exactness when the valuations differ. Hence swapping
$(K,L),(h,j),(u,v),(e,f),(p,d)$ in the sense of exchanging the
two entries in each pair gives the other argument, exchanging also
$C_i,D_i$ including their signs at $i=0$. The bound
$x_{-1}\ge-2k$ is then replaced by $y_{-1}\ge-2l$.

Put $M_2=\min(c_2,x_2+4y_2)$. Directly
$x_3\ge M_2-x$, so $2x\le M_2$ suffices. This includes $x=0$.
For $x>0$ and $k=l=0$, (1) forces $P=Q=0$. Equation (4) at $t=1$
then has integral right side at this prime, because $x_{-1}\ge0$.
This proves (5) since $M_2=0$. If $l>0$ and $k=0$ then $uh$ is
a unit, incompatible with $x>0$.

It remains to take $k>0$, so $u,v,e$ are units.

- If $l=0$, then $y=0$ and $P\ge\min(x,k)$. Thus $y_2\ge2\min(x,k)$
  by (2), and $c_2=8P+5Q\ge8\min(x,k)$. This suffices for $x\le2k$.
  For $x>2k$, the equations for $uh,ep,fd$ give, in order,
  $v_\ell(f)=2k$, $P=k$, $Q=0$. In (4) the first two valuations
  are at least $4d_1=8k$ and the last at least $c_2-2k=6k$.
  Thus $x_3\ge5k\ge c_2/2$.
- If $l>0$, then $f$ is a unit as well. Whenever $x=l\le2k$,
  both $P,Q\ge l$, so $y_2\ge\min(y+4l,2P+Q)-l\ge2l$
  and $c_2\ge13l$. This covers $0<l<2k$ by the first equation
  of (1).
- If $l>2k$, then $x=2k$, $y=k$ and $P=Q=3k$.
  Hence $x_2\ge5k$ and $c_2=39k$, as required.
- Finally if $l=2k$, then $x\ge2k$, $y=k$ and $P,Q\ge3k$.
  Hence $y_2\ge7k$, $c_2\ge39k$. This suffices for $x\le5k$.
  For $x>5k$ we have $P=5k$, $Q=4k$, $c_1=13k$, $d_1=14k$,
  $c_2=60k$. In (4) the first two valuations are at least $56k$
  and the last at least $58k$. Thus $x_3\ge56k-k-4l=47k>c_2/2$.

**Induction.** Suppose now $i=t+1\ge3$. If $x_t\le r_t$, then by
(5) at $t$ both $x_{t+1}$ and $y_{t+1}$ are at least $x_t/2$.
By (3) the minimum on the right of (5) at $i$ is at least $2x_t$.
The direct valuation of (2) subtracts at most $x_t$ from this
minimum, proving the desired bound.

If $x_t>r_t$, (3) gives $x_t>c_{t-1}$. As $x_{t-2}\ge0$,

$$
x_{t-1}+4y_{t-1}=c_{t-1}
$$

by (2). In (4) all three terms have valuation at least $4d_t$,
using $d_t\le2r_t$ and $c_{t+1}\ge4d_t$. Thus

$$
x_{t+2}\ge4d_t-c_{t-1}\ge c_{t+1}/2
$$

since $4d_t\ge c_t+c_{t-1}$. Exchange the two coordinates for
the other bound. This completes the induction, also at primes away
from $pd$ where $r_t=0$. Every nonzero quotient has nonnegative
valuation at every prime, proving the claim.
