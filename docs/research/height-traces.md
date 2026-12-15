# Testing the height hypothesis by integer traces

We study [H as stated](conditional-height.md#1-the-height-input), with **every**
trace $k\ge 2^{36}$ and **every** finitely supported choice of exponents.
This note gives a way to search for counterexamples without sampling a
derivative. It also identifies which step of the reduction needs a nontrivial
jet. This step is independent of the [cyclic proof](conditional-height-sources.md#2-the-cyclic-source-statement-implies-h).

## The arithmetic criterion

Let $\Delta=(k-2)(k+2)$ and write $v_p$ for the exponent of $p$.
Consider all integers $k\ge2^{36}$ such that $4\nmid k$ and $3^5\mid\Delta$.
Put $m_2=\max(v_2(k-2),v_2(k+2))$ and set

$$
A=A(k)=
 \begin{cases}
 \Delta & k\text{ odd},\\
 \Delta/4 & k\equiv2\pmod4,\quad m_2\text{ even},\\
 \Delta/16 & k\equiv2\pmod4,\quad m_2\text{ odd}.
 \end{cases}
$$

Write $R$ for the product of the distinct primes of $A$ and $S$ for the
product of the primes occurring just once in $A$. Empty products are one.
Consider the following assertion for **all** these traces.

$$
\boxed{ A^7 \le \exp(90)\thinspace k^{10}\thinspace3^{21}R^{14} S^8. }\tag{T}
$$

**Theorem.** H implies (T). Conversely, (T) implies H provided that at
each prime there is a jet in the sense of H with $V(Dp)=0$. Call this
existence statement **J₁**. It is enough to have one such jet for each
prime, with no relation between primes. The [finite-extension construction](height-jets.md)
proves J₁, so **H is equivalent to (T)**. The [local source](#a-local-source-for-normalized-jets)
below provides an alternative way to obtain the same hypothesis.

[TraceCriterion.lean](../../lean/drafts/ConditionalHeight/TraceCriterion.lean)
checks the equivalence between the logarithmic and product forms. It
takes the radical in the natural numbers before casting it to the reals.
The cost is $7\log R+4\log S$ because a prime of exponent one receives
both contributions. Multiplying the height inequality by 30 gives
$7\log A-14\log R-8\log S-21\log3\le10\log k+90$ exactly.
[Applying the proof of H](height-verification.md) therefore gives (T)
for every admissible trace, independently of J₁.

In particular a single counterexample to (T) would refute H even without
J₁. In the Brocard family, $k=4a+2$ gives $\Delta=16a(a+1)$.
For $N=a(a+1)$ one has $m_2=v_2(N)+2$. Thus $A=N$ for odd $v_2(N)$
and $A=4N$ for even $v_2(N)$. Allowing all exponent assignments in H can
increase the weight at 2 compared with the assignment used in the
[proof for consecutive factors](conditional-height.md#2-from-a-trace-to-consecutive-factors).

## An unconditional bound near the cutoff

A useful check on H works **without** J₁ or either spectral source. Let
$k,N$ satisfy the hypotheses of H. At each prime with $e=v_p(N)>0$,
choose any local root $z$ and take the sign given by the test. Such a root
exists in the algebraic closure and is a unit. Then
$(z-\varepsilon)^2=(k-2\varepsilon)z$ gives $e\le v_p(k-2\varepsilon)$.
Hence $N\mid\Delta$ and $N<k^2$. In particular $3^5\mid\Delta$.
At the exact cutoff $k=2^{36}$ the two neighbors $k-2$ and $k+2$ are
both nonzero modulo $3^5$, so the antecedent is impossible there.

Write $W(N)=7\sum_{p\mid N}\log p+4\sum_{p\parallel N}\log p$.
The [exact gain identity](conditional-height.md#summing-the-gains) gives

$$
30\sum_p g(p,e_p)\log p
 =7\log N-2W(N)-21\log3
 <14\log k-2W(N)-21\log3.
$$

Consequently H holds whenever $4\log k\le90+2W(N)+21\log3$.
Because $W(N)\ge 7\log3$, this includes **all** traces
$2^{36}\le k\le2^{46}$, including all assignments at 2. Indeed
$4\cdot46\cdot 0.694<90+35\cdot1.09$, using the
[logarithm bounds](conditional-height.md#4-the-analytic-comparison).
We can increase this to **every trace through $2^{53}$**. First suppose
$N$ has no prime divisor other than 3. Since the whole 3-part divides
one of $k\pm2$, we have $N\le k+2\le2k$. This is enough at any size,
since $7\log N\le7\log k+7\log2<10\log k+90$.

Otherwise choose $p\mid N$ different from 3. In all cases

$$
7\log(\Delta/N)+2W(N)\ge 14\log3+28\log2. \tag{15}
$$

* If $p$ is odd, $p\ge5$ and $2W(N)\ge14(\log3+\log p)$
  suffices by itself.
* If $p=2$ and $e_2=1$, one neighbor is even and so is the other.
  Thus $2N\mid\Delta$ and the cost at 2 contributes $22\log2$
  to $2W(N)$. Including the unused factor yields $29\log2$.
* If $p=2$ and $e_2\ge2$, one neighbor is divisible by $2^{e_2}$
  and the other by 4, since they differ by 4. Thus $4N\mid\Delta$.
  The unused factors and the cost at 2 give $28\log2$ together.

Use (15) and $\Delta<k^2$ in the gain identity. It suffices that
$4\log k\le90+35\log3+28\log2$, which holds through $2^{53}$
since $4\cdot53\cdot0.694=147.128<147.47=90+35\cdot1.09+28\cdot0.69$.
This estimate puts a necessary upper bound on the prime cost of any
counterexample. It does not control the unbounded range of small prime cost.

The [capped exponent search](height-range.md) uses only the ordinary
value test. Two independent enumerations extend the finite evidence
through $2^{100}$. That note also isolates what ordinary abc would imply
about exceptional traces.

## A derivative calculation

Fix $p$ and any jet $D$ from H. We use $V$ normalized by $V(p)=1$ and
$V(0)=+\infty$. The jet rules at zero, one and sums show that $D0=0$
and that $Dn$ is integral for every integer $n$.
For an integer $c=p^m u$ with $m\ge1$ and $p\nmid u$,

$$
V\big(Dc-mp^{m-1}u\thinspace Dp\big)\ge m. \tag{12}
$$

For $p^1$ the remainder is zero. For $p^{j+1}=p^j p$ the product
error has valuation at least $j+1$, and multiplying the previous
remainder by $p$ gives the same bound. Multiplication by $u$ adds a
term $p^mDu$ and a product error, both with valuation at least $m$.
This proves (12). Thus $V(Dc)\ge m-1$ for every jet, improved to
$m$ if $p\mid m$. When $p\nmid m$ and $V(Dp)=0$ we have equality
$V(Dc)=m-1$.

Let $z$ be either root in $\overline{\mathbb Q} _ p$ of $z^2+1=kz$.
It is a unit since it and its inverse are integral. For either sign
$\varepsilon$ put $c=k-2\varepsilon$, $L=z-\varepsilon$,
$m=v_p(c)$ and $\delta=v_p(\Delta)/2$. Then

$$
L^2=cz,\qquad 2L-c=2z-k,\qquad (2z-k)^2=\Delta,
 \qquad V(L)=m/2 .
$$

The product errors in differentiating $L^2$ and $cz$ have valuation
at least $m$. Also $Dz-DL$ is integral by addition at $L+\varepsilon$.
Combining these facts gives

$$
V\big((2z-k)DL-z\thinspace Dc\big)\ge m. \tag{13}
$$

For $m\ge1$, (12) and (13) imply

$$
V(DL)\ \ge\space
 \begin{cases}
 m-\delta & p\mid m,\\
 m-1-\delta & p\nmid m .
 \end{cases} \tag{14}
$$

In the second row each jet with $V(Dp)=0$ attains equality.
For $m=0$, (13) gives $V(DL)\ge-\delta$.
Whenever $V(DL)<0$, both $Dz$ and $D(z+\varepsilon)$ have that
same valuation, because their differences from $DL$ are integral.
All these arguments work at both roots and do not assume a sign chosen
after seeing a jet.

## The largest possible gain

For each prime $p$ choose the sign that maximizes $m=v_p(k-2\varepsilon)$.
The choices may differ from prime to prime. When several signs attain the
maximum either will do. Any positive exponent $e$ passing H satisfies
$e\le m$ by the ordinary valuation test. In the following cases the
exponent in the right column passes the two tests at both roots for
every jet. The row marked impossible is a conclusion under J₁.

| Place | Condition | Exponent for the largest gain under J₁ |
| --- | --- | --- |
| Any | $p\nmid\Delta$ | $0$ |
| Odd | $p\mid\Delta$ | $m=v_p(\Delta)$ |
| $2$ | $4\mid k$ | impossible |
| $2$ | $k\equiv2\pmod4$, $m$ even | $m$ |
| $2$ | $k\equiv2\pmod4$, $m$ odd | $m-2$ |

Only traces with $v_3(\Delta)\ge5$ can satisfy the antecedent of H, since
$e_3\ge5$ and the two factors of $\Delta$ differ by 4. At any prime
away from $\Delta$, $m=\delta=0$, so $Dz$ is integral by (13).

For an odd prime dividing $\Delta$, only one sign gives positive $m$,
and $\delta=m/2$. Thus (14) gives the required derivative bound for
$e=m$. If $m=1$, a jet as in J₁ has $V(DL)=-1/2$, which rules out
the inactive choice $e=0$. This exclusion matters because $g(p,1)<0$.
For $m\ge2$, $g(p,m)$ is nonnegative at the allowed primes and at
least as large as every gain at a smaller allowed exponent, including zero.

When $4\mid k$, both signs give $m=1$ and $\delta=1$. For the jet in
J₁ both derivatives have valuation $-1$. This fails even the test at
$e=1$ and also fails the inactive test.

Finally let $k\equiv2\pmod4$. One of $k-2,k+2$ has valuation 2 at 2,
the other $m\ge3$, and $\delta=m/2+1$. If $m$ is even the first row of
(14) gives $V(DL)\ge m/2-1$, so $e=m$ works. If $m$ is odd the second
row gives $V(DL)\ge m/2-2$, so $e=m-2$ works. For a jet in J₁ this last
bound is sharp. At $m\ge5$ the opposite sign has ordinary contact only
1 and hence allows $e\le2<m-2$. At $m=3$, the chosen derivative has
valuation $-1/2$ for that jet. Thus the opposite sign also has derivative
valuation $-1/2$, and the inactive test fails. Only $e=1$ works. This
explains why simply selecting the sign with the highest ordinary contact
and using its full depth can give a wrong answer at 2.

For a trace in (T), the table assigns exactly the exponents of $A(k)$.
They have finite support. The proofs that they pass H use only the lower
bounds, hence do not need J₁. With these exponents the gain sum multiplied
by 30 is

$$
7\log A-14\log R-8\log S-21\log3 .
$$

Applying H and exponentiating gives (T). Conversely assume J₁ and let
any trace and any assignment pass H's local tests. The table places that
trace in the domain of (T) and bounds each actual gain above by the
corresponding gain for $A$. The factors $\log p$ are positive. Summing
and taking logarithms of (T) now gives the conclusion of H. $\square$

## A local source for normalized jets

The following argument uses only local coefficient data. It does not use
the spectral inequality. In the notation of the [Beal source](conditional-height-sources.md#sources),
the [Witt construction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Jets/FontaineWitt.lean#L224-L225)
provides a Fontaine object $F$ for each prime. Its
[parameter](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Jets/FontaineBase.lean#L84)
is $p-[p]$, where brackets denote the selected lift. The ring map to
dual numbers has [second component](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Jets/FontaineDual.lean#L132-L136) $-1$ on this parameter.
The second component of the image of the natural number $p$ is zero.
Consequently the second component at $[p]$ is 1. By
[the definition](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Jets/FontaineDual.lean#L178-L235) of $D$ on integral inputs and its error bounds,
restricting $D$ to the integral algebraic elements gives a jet in H and
$Dp=1$. This supplies J₁. The
normalization also appears in [B, §4.3, p. 17](conditional-height-sources.md#sources).
The [local application](../../lean/drafts/ConditionalHeight/Normalized.lean)
compiled with the eleven reachable OAI modules under the same
[4.36.0 pins](height-verification.md#reproduction).
