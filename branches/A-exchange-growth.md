# A logarithmic obstruction for the integral recurrence

We use the sequences of [A4.67](A-exchange-integrality.md) with
$p,d$ positive integers. We can start with any positive integer
pairs $(a_0,b_0),(a_1,b_1)$ for which (2) there gives integers
through the first zero, or indefinitely if there is none. The
coefficients, including the signs at zero, are unchanged. The
indices on logarithms below refer only to positive pairs. All logs
are natural. This is an AI-written argument.

Put

$$
\lambda=\frac{5+\sqrt{21}}2,\quad m=\log(pd),\quad \theta=\log(p/d),
 \quad x_i=\log a_i,\quad y_i=\log b_i,\quad
 s_i=\tfrac12(x_i+y_i),\quad \Delta_i=x_i-y_i .
$$

In particular $\lambda^2=5\lambda-1$ and $19/4<\lambda<5$.
The two free real parameters $\gamma\ge|\sigma|$ below will come
from the sizes of the target coordinates in A4.69.

### A4.68 The means cannot decrease this fast

**Plain statement:** Suppose

$$
\begin{aligned}
 |\Delta_0-\theta+3\sigma|,\quad |\Delta_1+\theta-4\sigma| &\le 1/10,\\
 |4\Delta_0+3\Delta_1-\theta|&\le e^{-4s_1},\qquad
 3\Delta_1\ne\theta .
\end{aligned}                                                     \tag{1}
$$

Then

$$
s_0-\lambda s_1<\tfrac32m+13\gamma+4.                        \tag{2}
$$

**Proof idea:** A violation propagates to the logarithmic means with
a gap growing like $\lambda^i$. This makes the two subtracted terms
in the recurrence smaller than the earlier moduli. Integrality
forces the next pair to be positive or simultaneously zero. A
normalized logarithm of a rational number has increasing absolute
value until a zero, and would have to vanish just before it. Without
a zero, the means would eventually become negative.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.no_zero_log`](../lean/drafts/UnitExchangeGrowth.lean) — The separation and strict increase excluding a simultaneous zero, given the rational representation, size and error estimates.

**Coefficient sizes.** Write $\Lambda_i=\lambda^{i-1}$ for $i\ge1$
and $\Lambda_0=1$. Define three sequences

$$
\begin{array}{c|cc|l}
 &0&1&\text{recurrence for }i\ge1\cr \hline
 c&1&3/2&c_{i+1}=5c_i-c_{i-1}\\
 e&1&1&e_{i+1}=3e_i-e_{i-1}\\
 f&0&1&f_{i+1}=3f_i-f_{i-1}.
\end{array}
$$

Here $e_i,f_i$ are auxiliary numbers, separate from the unindexed
assignment parameters $e,f$. Taking logarithms of the absolute
coefficient recursion gives

$$
\log|C_i|=c_i m+(-1)^i f_i\theta/2,\qquad
 \log|D_i|=c_i m-(-1)^i f_i\theta/2.
$$

For $i\ge1$ use

$$
c_i\le\tfrac32\Lambda_i,\quad
 e_{i-1}\le e_i\le\Lambda_i,\quad e_{i+1}\le2\Lambda_i,\quad
 f_i=2e_i-e_{i-1},\quad 0<f_i\le2e_i.                       \tag{3}
$$

Indeed $c_{i-1}-\lambda^{-1}c_i$ is initially positive and is
multiplied by $\lambda^{-1}$ at each step. For $e_i$ use monotonicity
and growth by a factor at most three, starting with $e_2=2$. The
formula for $f_i$ follows by checking $i=1,2$ and recurring.
In particular the larger coefficient logarithm
$U_i=c_i m+f_i|\theta|/2$ is at most $5\Lambda_i m/2$.

**Control before a possible zero.** Suppose (2) fails. At each step
$i\ge1$ assume the pairs through $i$ are positive and all earlier
steps have logarithmic errors at most $1/8$ per coordinate. That is,
for $1\le j<i$,

$$
x_{j+1}=x_j+4y_j-x_{j-1}+\epsilon_j,\qquad
 y_{j+1}=y_j+4x_j-y_{j-1}+\epsilon' _ j
 \quad (|\epsilon_j|,|\epsilon' _ j|\le1/8).                  \tag{4}
$$

There is no such assumption at the first step. We have

$$
s_{i-1}\ge\lambda s_i+\Lambda_i
      (\tfrac32m+13\gamma+15/4),                            \tag{5}
$$

$$
\left|\Delta_j-(-1)^j\big(e_j\theta-(3e_j+f_j)\sigma\big)\right|
 \le\Lambda_j/3\qquad(0\le j\le i).                          \tag{6}
$$

Indeed $s_{j-1}-\lambda s_j$ is multiplied by $\lambda$ at the
next step, with error at most $\lambda/8$. After normalizing by
$\Lambda_i$ the total error is at most
$\lambda/(8(\lambda-1))<1/4$. The differences follow the recurrence
$\Delta_{j+1}=-3\Delta_j-\Delta_{j-1}+\epsilon_j-\epsilon' _ j$.
The reference term of (6) solves the homogeneous recurrence and
(1) gives the first two estimates. For induction use
$\Lambda_j+\Lambda_{j-1}/3+1/4\le\Lambda_{j+1}/3$.

Put $z_j=|\Delta_j|/2\le s_j$. Since $2s_i\ge|\Delta_i|$, (3) and
(6) imply

$$
2s_i-z_{i-1}\ge \tfrac12 f_i|\theta|
                   -\Lambda_i(15\gamma/2+1/2).
$$

Here the coefficient of $|\theta|$ is $e_i-e_{i-1}/2$. Combining
this with (5) gives

$$
\min(x_{i-1},y_{i-1})-U_i
 \ge(\lambda-2)s_i+\Lambda_i(11\gamma/2+13/4)>3\Lambda_i.     \tag{7}
$$

In the recurrence a negative numerator would have magnitude smaller
than its positive denominator. Hence every nonzero output is positive.
For such an output,

$$
\epsilon_i=-\log(1+C_i/(a_{i-1}a_{i+1}))
$$

and likewise for $b$. The added ratio has magnitude below $e^{-3}<1/16$.
Thus each error is at most $1/15<1/8$ by integration of $1/x$.
If neither output is zero the induction continues.

**One zero forces the other.** If either output is zero, one of
$x_i+4y_i,4x_i+y_i$ is at most $U_i$, so
$2s_i\le U_i\le5\Lambda_i m/2$. By (3) and (6),

$$
|\Delta_{i-1}+3\Delta_i|/2
 \le \Lambda_i(m+5\gamma+2/3).
$$

Indeed the coefficients of the reference terms in this combination
have magnitudes $e_{i+1},3e_{i+1}+f_{i+1}$. Consequently the smaller
of $x_{i-1}-(x_i+4y_i)$ and $y_{i-1}-(4x_i+y_i)$ is

$$
s_{i-1}-5s_i-|\Delta_{i-1}+3\Delta_i|/2
 \ \ge\ \Lambda_i\big((1/2-5/16)m+8\gamma+15/4-2/3\big)
 \ >\ 3\Lambda_i.
$$

We used $5-\lambda<1/4$. This and (7) make both numerators smaller
in absolute value than their denominators. Both outputs must be zero.

**Why a simultaneous zero is impossible.** Set

$$
Z_j=3(-1)^j\Delta_j+f_j\theta.
$$

Two zero outputs at step $i$ give $a_i b_i^4=C_i$ and $b_i a_i^4=D_i$,
so $Z_i=0$. By (1), $Z_1\ne0$. If $i\ge2$, we show that $|Z_j|$
increases strictly through $i$.

For $1\le j<i$, (5) at $j+1$ gives

$$
s_j\ge\lambda\Lambda_j(\tfrac32m+13\gamma+15/4)>17 .
$$

Thus $z_j\le s_j/12$ by (6), and $U_j,f_jm\le s_j/2$ by (3).
In (4), write the error as
$\epsilon_j=\log(1-C_j/(a_j b_j^4))$. The log of the absolute
ratio being subtracted is at most $U_j-5s_j+3z_j\le-17s_j/4$.
The other coordinate has the same bound. It follows that

$$
|Z_{j+1}-3Z_j+Z_{j-1}|\le12e^{-17s_j/4}.                   \tag{8}
$$

On the other hand $Z_j$ is the logarithm of a positive rational
with numerator and denominator at most
$\exp(3(s_j+z_j)+f_jm)\le\exp(15s_j/4)$. If $Z_j\ne0$, the two
integers differ by at least one, giving $|Z_j|\ge e^{-15s_j/4}$
by integration. Thus the error in (8) is smaller than $|Z_j|$.
At $j=1$ the initial bound
$|4Z_0/3-Z_1|\le e^{-4s_1}<|Z_1|/3$ also gives $|Z_0|<|Z_1|$.
Inductively, if $|Z_{j-1}|<|Z_j|$, (8) gives $|Z_{j+1}|>|Z_j|$.
This contradicts $Z_i=0$.

There can therefore be no first zero. But (5) at all steps would
force $s_0\ge s_i+15i/4$ for every $i$ while $s_i\ge0$.
This proves (2) without a limiting argument in the depth.
