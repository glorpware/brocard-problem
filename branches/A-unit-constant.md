# Removing the leading factor for a two-assignment bound

Use the integer recursion in [A4.67](A-exchange-integrality.md),
the logarithms in [A4.68](A-exchange-growth.md) and the notation
of [A4.69](A-endpoint-height.md). In particular
$\lambda=(5+\sqrt{21})/2$ and $z_i=|\Delta_i|/2$.
Put $l_i=s_i-z_i$, $M_i=s_i+z_i$. These are the logarithms of the
smaller and larger of the two entries. All claims here are
AI-written. The arguments are elementary.

### A4.71 An obstruction for unit coefficients

**Plain statement:** Suppose $p=d=1$ and two initial positive
integer pairs give integral outputs through the first zero, or
forever in its absence, as in A4.68. If $|\Delta_0|\le|\Delta_1|$ and $\Delta_1\ne0$, then
$l_0\le\lambda M_1$.

**Proof idea:** Suppose the first pair is too large. Dividing by
the previous entries still makes the ratio between the larger and
smaller entries grow, regardless of which entry is larger. At the
same time the maximum must decrease strictly, which is impossible
for an infinite sequence of positive integers.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.unit_log_bound`](../lean/drafts/UnitExchangeOnes.lean) — The ratio comparison and descent for integer sequences with errors of absolute value at most one in the two products.

**Proof.** All the coefficients have absolute value one. Suppose at
step $i\ge1$ that $l_{i-1}>\lambda M_i$ and
$0<|\Delta_i|\ge|\Delta_{i-1}|$. Write $A>B\ge1$ for the two entries
at $i$ in decreasing order. Both numerators are positive. The ratio
of the numerator involving $A^4$ to the other is at least

$$
\frac{BA^4-1}{AB^4+1}>(A/B)^2.
$$

Indeed $A^3B^3(A-B)>A^2+B^2$ since $A\ge2$ and $A>B$. The ratio
of the corresponding denominators is at most $A/B$. Thus the next
pair is positive with $|\Delta_{i+1}|>|\Delta_i|$.

Also $\lambda-4=1-\lambda^{-1}>3/4$, so

$$
\log(1+1/(A^4B))<1/(A^4B)<(\lambda-4)/A
 \le (\lambda-4)\log(A/B).
$$

The logarithm of the larger output is at most
$\log(A^4B+1)-l_{i-1}<(\log B)/\lambda$.
Hence $l_i>\lambda M_{i+1}$. Were $l_0>\lambda M_1$, the argument
would continue forever and give a strictly decreasing infinite
sequence of positive integer maxima. This proves the claim.

### A4.72 A smaller allowance when the coefficients grow

**Plain statement:** In the setting of A4.68 take $pd\ge2$,
$\gamma\ge|\sigma|$, and retain the hypotheses on $4\Delta_0+3\Delta_1-\theta$ and
$3\Delta_1-\theta$ there. In place of the tolerance $1/10$, if both initial errors
$|\Delta_0-\theta+3\sigma|,|\Delta_1+\theta-4\sigma|$ are at most
$m/300$ where $m=\log(pd)$, then

$$
s_0-\lambda s_1<1.52m+13\gamma .
$$

**Proof idea:** The logarithm of the coefficient product parameter
is now bounded below. From the second step the coefficient sizes
grow more slowly than the initial allowance. At a positive step
at least one coefficient is positive, so at least one product must
be large. This bounds the errors in both logarithms. A zero must
occur in both entries at once, which the separation of rational
numbers rules out.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.sharp_separation`](../lean/drafts/UnitExchangeSeparation.lean) — The final separation argument with the smaller lower bound on the means. The size, rational representation and logarithmic error estimates are inputs.

**Proof.** Use $m\ge\log2>2/3$ and $4.79<\lambda<4.8$. As in
A4.68 put $\Lambda_i=\lambda^{i-1}$ for $i\ge1$ and $\Lambda_0=1$.
For $i\ge2$ the sequences $c,e,f$ there satisfy

$$
\tfrac43\Lambda_i<c_i\le\tfrac{11}8\Lambda_i,\qquad
 e_i\le0.43\Lambda_i,\qquad f_i\le\tfrac23\Lambda_i.
$$

Indeed $c_i/\Lambda_i$ decreases from $c_2/\lambda=13/(2\lambda)$
towards $(3\lambda/2-1)/(\lambda-1/\lambda)>4/3$ by the two roots
of the recurrence. The other bounds follow from $e_2=2,f_2=3$ and
growth by a factor of at most three. Thus

$$
\Lambda_i m\le\min(\log|C_i|,\log|D_i|)\le U_i
 \le\tfrac74\Lambda_i m\qquad(i\ge2).                        \tag{1}
$$

At $i=1$ we have $U_1\le2m$. The coefficient signs at $i\ge1$
repeat $(+,+),(-,+),(+,-)$ by their recursion.

Suppose the stated inequality fails. Take a step $i\ge1$ with
positive inputs and all earlier coordinate errors (4) of A4.68
bounded by $m/1000$. There are none at step one. Then

$$
s_{i-1}-\lambda s_i\ge\Lambda_i(1.5m+13\gamma),\qquad
 |\Delta_j-(-1)^j(e_j\theta-(3e_j+f_j)\sigma)|
 \le\Lambda_j m/100 \quad(0\le j\le i).                      \tag{2}
$$

For the means, the total loss after normalization is at most
$\lambda m/(1000(\lambda-1))<0.02m$ as in A4.68. For the differences
use $3\Lambda_j+\Lambda_{j-1}+1/5\le\Lambda_{j+1}$. In particular

$$
z_i,z_{i-1}\le\Lambda_i(m/4+5\gamma/4)\qquad(i\ge2),         \tag{3}
$$

including $z_1$ at $i=2$ since $z_1\le0.505m+2\gamma$.

As for (7) of A4.68, from $2s_i\ge|\Delta_i|$ and
$e_i-e_{i-1}/2=f_i/2$ we have

$$
2s_i-z_{i-1}\ge f_i|\theta|/2-\Lambda_i(7.5\gamma+0.015m).
$$

It follows that

$$
l_{i-1}-U_i\ge(\lambda-2)s_i+
 \Lambda_i\big((1.5-c_i/\Lambda_i-0.015)m+5.5\gamma\big)>0   \tag{4}
$$

for $i\ge2$. At $i=1$ use $1.52$ in place of $1.5$ and
$c_1=1.5$ to get the same strict positivity. So a negative
numerator would have magnitude below its denominator. All nonzero
outputs are positive integers.

**Two positive outputs.** At least one coefficient is positive,
so $5s_i+3z_i\ge s_{i-1}-z_{i-1}$. For $i\ge2$, (2) and (3) give
$(5-\lambda)s_i\ge\Lambda_i(0.5m+8\gamma)$. Using
$5-\lambda=1/\lambda$ yields

$$
U_i-5s_i+3z_i
 \le\Lambda_i\big(2.5m+3.75\gamma-5\lambda(0.5m+8\gamma)\big)
 <-9\Lambda_i m<-24.
$$

At $i=1$ both coefficients are positive, hence $5s_1>s_0$,
$s_1>\lambda(1.5m+13\gamma)>19/4$ and
$U_1-5s_1+3z_1<-4s_1<-19$. Thus in both cases each log error is
at most $2e^{-19}<m/1000$, by bounding the coefficient divided by
its product before taking logarithms. This closes the induction.

**A zero output.** At a zero, $2s_i\le U_i$ because one of the
two products equals its coefficient. For $i\ge2$ also
$8s_i\ge\Lambda_i m$ by (1). Then (4) is above
$(\lambda-2)\Lambda_i m/8>\log2$. For the products themselves
the smaller of $x_{i-1}-(x_i+4y_i)$ and $y_{i-1}-(4x_i+y_i)$ is

$$
s_{i-1}-5s_i-|\Delta_{i-1}+3\Delta_i|/2
 \ge\Lambda_i(1.5m+13\gamma)-s_i/4-z_{i-1}-3z_i
 \ge\Lambda_i(9m/32+8\gamma)>\log2 .
$$

Here $s_i\le7\Lambda_i m/8$. So both products and both absolute
coefficients are less than half their respective denominators.

For $i=1$ we have $s_1\le m$ and
$|\Delta_0+3\Delta_1|/2\le1.01m+4.5\gamma$ directly from the
initial errors. The same product gap is therefore positive. Both
coefficients are positive, so each numerator, being a difference
of positive quantities smaller than its denominator, is smaller
in absolute value too. Thus in **all** cases both outputs vanish.

**Separation.** As in A4.68 this forces
$Z_i=3(-1)^i\Delta_i+f_i\theta=0$, excluded at $i=1$. For every
$1\le j<i$, (2) at step $j+1$ gives
$s_j\ge\lambda\Lambda_j(1.5m+13\gamma)>19/4$. Thus
$z_j\le s_j/12$ and $U_j,f_jm\le s_j/2$ by (1), (3) and the bounds
at $j=1$. As in (8) there, the log of each absolute coefficient
to product ratio is at most $-17s_j/4$. Use
$|\log(1-t)|\le4|t|/3$ for $|t|\le1/4$ to obtain

$$
|Z_{j+1}-3Z_j+Z_{j-1}|\le8e^{-17s_j/4}<e^{-15s_j/4}.
$$

Indeed $e^{19/16}>3$ by the first four terms of the exponential
series. As in A4.68, $Z_j\ne0$ implies
$|Z_j|\ge e^{-15s_j/4}$ by rational separation. Also
$e^{-4s_1}<e^{-15s_1/4}/3$, hence the initial hypothesis gives
$|Z_0|<|Z_1|$. The strict increase continues through $i$, a
contradiction. Now (2) would hold indefinitely with a drop of at
least $1.5m$ at each step. This contradicts $s_i\ge0$.

### A4.75 The two-assignment bound with constant one

**Plain statement:** Let $N>1$ and let $u,v$ be primitive nonzero
integer coordinates prime to $N$. If $H=\max(|u|,|v|)\ge2$ and two
distinct coprime splits $ab=N$ into positive factors satisfy
$a\mid vb-u$ and $b\mid ua+v$, then

$$
\boxed{\displaystyle N<H^{(21+\sqrt{21})/6}.}
$$

**Proof idea:** A violation would give integer pairs whose initial
logarithms are tightly constrained. When the coefficient product
parameter is at least two, the allowance in A4.72 is too small.
When it equals one, the first ratio differs from one by less than
the second ratio does on a logarithmic scale. The smaller first
entry would then exceed the bound of A4.71.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Exchange.two_assignment_strict`](../lean/drafts/UnitHeightSharpBound.lean) — The final bound using the unit descent, assuming the reduction to logarithmic data and the growing-coefficient obstruction in SharpInput.

**Proof.** Use the full prime powers of $N$ as blocks, so both
splits are assignments. Suppose $N\ge H^{(21+\sqrt{21})/6}$. By
[A4.73](A-height-reduction.md), after normalization we have
$R>3$, $h,p>0$ and $q=-d<0$. Hence
[A4.74](A-height-logarithms.md) gives $R>512$, (1) there,
$3\Delta_1\ne\theta$ and $|4\Delta_0+3\Delta_1-\theta|<e^{-4s_1}$.
As in A4.69, the algebraic divisibilities in A4.59 and A4.61
supply the remaining hypotheses of [A4.67](A-exchange-integrality.md).
In particular we have integrality through a possible first zero
or indefinitely. Use $m=\log(pd)$, $\theta=\log(p/d)$ and
$\gamma=|\sigma|$ as in A4.74.

For $pd\ge2$ we have $m\ge\log2>2/3$. Since
$0.75/R<m/300$ and $4.79<\lambda<4.8$, A4.74 gives

$$
s_0-\lambda s_1>1.537m+13\gamma-3/R>1.52m+13\gamma .
$$

This contradicts A4.72.

For $p=d=1$, the fact that $3\Delta_1\ne\theta=0$ gives $h\ne j$.
Therefore $|\Delta_1|\ge1/\max(h,j)>100/R$. From A4.74,

$$
4\gamma-0.75/R<|\Delta_1|<4\gamma+0.75/R,\qquad
 |\Delta_0|<3\gamma+0.75/R.
$$

Consequently $\gamma>24/R$ and $|\Delta_0|<|\Delta_1|$.
Using (1) there for the means gives

$$
l_0-\lambda M_1=s_0-\lambda s_1-
          (|\Delta_0|+\lambda|\Delta_1|)/2
 \gt(\lambda-2)\gamma-(3+0.375(1+\lambda))/R>0.
$$

This contradicts A4.71, completing the proof.

The bound removes the factor two in [A4.70](A-endpoint-height.md).
It does not address the height-one Brocard target. Whether the
exponent can be reduced is a separate question.
