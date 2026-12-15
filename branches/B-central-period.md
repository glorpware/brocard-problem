# The period attached to a split

Use the columns, digits and cutoff from
[the middle convergent](B-middle-convergent.md).
Take $U>V>1$ and $N=UV$ nonsquare. Thus
$\alpha=\sqrt N/V>1$ is irrational. An integer $s>0$ is a
period here if $A_{i+s}=A_i$ for every $i\ge1$. The integer
part $A_0$ is left out. No theorem about the periodicity of
general quadratic irrationals is needed.

### B8.113 A period with prescribed last denominator

**Plain statement:** The number $4N+1$ is square if and only if
there is a period $s$ of $\alpha$ with $q_{s-1}=2V$.
If it exists, this period has length $2j+2$, where $j$ is the
last index with $q_j^2<V$, and the repeating word is

$$
A_1,\ldots,A_j,\thinspace2m,\thinspace A_j,\ldots,A_1,\thinspace2A_0
$$

with $m$ given by B8.111. If $U,V$ are coprime this is the
least period.

**Proof idea:** Reflect the convergent matrix around the forced
even digit. The two sums in B8.111 give its diagonal entries
and the off-diagonal entry is the proposed square root. Swapping
columns produces a matrix fixing $\alpha$. Any period gives such
a fixing matrix, and a smaller period for a coprime split would
force $N-1$ or $N+1$ to be square.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Middle.period_matrix`](../lean/drafts/MiddlePeriod.lean) — The reflected matrix identity. The continued fraction word is treated in the text.
- [`Brocard.Draft.Middle.period_converse`](../lean/drafts/MiddlePeriod.lean) — A determinant of either sign at the prescribed denominator forces a square.
- [`Brocard.Draft.Middle.no_shorter_period`](../lean/drafts/MiddlePeriod.lean) — The obstruction to a smaller denominator when U,V are coprime.

**Proof.** Write $S(t)=\left(\begin{smallmatrix}t&1\cr1&0\end{smallmatrix}\right)$.
Matrix action means the fractional linear map, so $S(t)$ acts
by $x\mapsto t+1/x$. When $4N+1$ is square, use B8.111 with
$M=S(A_0)\cdots S(A_j)=\left(\begin{smallmatrix}a&b\cr z&d\end{smallmatrix}\right)$
and $\mu=aq+rz$. Symmetry and multiplication give

$$
MS(2m)M^{\mathsf T}=\begin{pmatrix}2U&\mu\cr\mu&2V\end{pmatrix},
 \qquad
 MS(2m)M^{\mathsf T}S(0)=\begin{pmatrix}\mu&2U\cr2V&\mu\end{pmatrix}.
$$

The second matrix fixes $\alpha$. As $S(A_0)S(0)S(A_0)=S(2A_0)$,
it equals $S(A_0)T S(A_0)^{-1}$ for the product $T$ of the
displayed word. Thus $T$ fixes $1/(\alpha-A_0)>1$.
All letters are positive, so stripping off successive integer
parts really gives this word and the same complete quotient again.
The two lists from $1$ to $j$ and back are empty if $j=0$.

In general the matrix

$$
Q=S(A_0)S(A_1)\cdots S(A_s)S(A_0)^{-1}
$$

of any period fixes $\alpha$. Indeed two real numbers with the
same infinite digits agree, since after a prefix ending at $i$
they lie between the same two fractions at distance
$1/(q_i(q_i+q_{i-1}))$. The lower left entry of $Q$ is
$q_{s-1}$ by the recurrence. Thus the word just produced
has $q_{2j+1}=2V$. For any period, irrationality and
$\alpha^2=U/V$ give

$$
Q=\begin{pmatrix}x&U q_{s-1}/V\cr q_{s-1}&x\end{pmatrix},
 \quad x^2-U q_{s-1}^2/V=(-1)^s.
$$

If $q_{s-1}=2V$ the sign must be positive by reduction modulo
four, and $x^2=4N+1$. This denominator is greater than one and
occurs at most once.

When $\gcd(U,V)=1$ a shorter period would have
$0<q_{s-1}<2V$ and $V\mid q_{s-1}$. Thus $x^2=N\pm1$.
Both are strictly between $h^2$ and $(h+1)^2$ for
$N=h(h+1)$, $h\ge2$. Without coprimality take $U=6,V=2$.
Then $\sqrt3=[1;\overline{1,2}]$ has least period two,
but $q_1=1$ and $q_3=4=2V$.

In the factorial application these are periods for divisors of
$n!/4$. The squarefree kernel and extracted square in
[A6.138](../ai/A6.138.md) concern a different choice of expression
for a quadratic irrational. That heuristic is not used here.
