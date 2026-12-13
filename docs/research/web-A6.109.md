# A6.109: rational return rigidity and periods of Brown indices

**AI mathematical deductions, pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Pure written mathematics; no human review, formal
verification, research code, numerical experiments or counterexample searches.
The Brocard--Ramanujan conjecture remains open. No additional index or finite
interval is excluded here. Sections 11--16 are successive mathematical
continuations. The final uniform bound is Theorem 15.1 (cycle exponent
4429/4000), which improves even the previous scalar-relaxation barrier by
using the exact transitions between return gaps. All new results are pending
independent mathematical review; earlier constants remain as proof milestones.

## Reservation and scope

- Primary claim: **A6.109**, improving the period estimate supported by A6.108.
- Branch: research/web-A6.109.
- Sole edited file: docs/research/web-A6.109.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Reservation: [97bb7603e607c42fde0f4370bd15878bb408dae6](https://github.com/glorpware/brocard-problem/commit/97bb7603e607c42fde0f4370bd15878bb408dae6).

**Question.** Can exact arithmetic in a reduced continued-fraction cycle
improve the loss \(\ell/9+O(1)\) in the existing unit-height inequality, and
therefore strengthen a necessary condition on a further Brown index?

**Method.** Retain denominator recurrences at visits to the largest
numerator. For three-step returns, separation of rationals with bounded
denominators forces a common parameter. Their return maps cannot occur
consecutively in a long least period. Charge the remaining gaps to the unit
product, then compare its height with factorial growth.

Ordinary abc is a standing project hypothesis but is **not used here**.
No announcement, GRH or Brocard finite-search result is used. The final
unrestricted Brown-index asymptotic uses existing A6.94: the maximal-order
exponent is eventually at most two. The continued-fraction theorem itself
is proved without that dependency.

## 1. Results and limits

All logarithms are natural. For a nonsquare integer \(D>1\), put
\[
a=\lfloor\sqrt D\rfloor,\qquad r=D-a^2,\qquad U=2\sqrt D.
\]
Let \(\ell\) be the ordinary simple continued-fraction period of \(\sqrt D\).
Starting with \(x_0=a+\sqrt D\), let \(x_i\) be its reduced complete quotients
and set \(\Lambda=\prod_{i=0}^{\ell-1}x_i\).

### Theorem 1: an explicit cycle-height inequality

For every nonsquare integer \(D>1\),
\[
\boxed{\Lambda^2<
2^{716\ell+7}U^{(277/250)\ell+6}.}                 \tag{1}
\]
When \(a\ge2^{800}\), the smaller constant
\[
\boxed{\Lambda^2<
2^{4\ell+7}U^{(277/250)\ell+6}}                   \tag{2}
\]
suffices. The large elementary constants make all quantifiers explicit;
they are not optimized. The essential improvement is
\(277/250<10/9\), the coefficient of \(\ell\log U\).

At a Brown index \(n\ge7\), write
\[
F=n!=Ds^2,\qquad m+\sqrt F=\eta^h,
\]
where \(D>1\) is squarefree and \(\eta>1\) is the least totally positive
unit in the maximal order of \(\mathbb Q(\sqrt D)\). The ordinary period
\(\ell\) is even. Theorem 1 gives the exact necessary inequality
\[
\boxed{\ell>
\frac{h^{-1}\log(4F)-6\log U-7\log2}
{(277/250)\log U+716\log2}.}                     \tag{3}
\]
Replace \(716\) by \(4\) if \(a\ge2^{800}\). A negative right side simply
gives a vacuous bound; no positivity condition is concealed.

### Corollary 2: improvement of A6.109

For each fixed positive integer \(h\), along Brown indices with that
maximal-order exponent and \(n\) tending to infinity,
\[
\ell\ge
\left(\frac{500}{277h\log2}-o(1)\right)\log n.     \tag{4}
\]
Using the existing eventual \(h\in\{1,2\}\) conclusion of **A6.94**,
\[
\boxed{\ell\ge
\left(\frac{250}{277\log2}-o(1)\right)\log n}      \tag{5}
\]
along any unbounded sequence of Brown indices. This quantifies over such
sequences if they exist; it does not assert their existence. Compared
with A6.109, the leading coefficient increases by the factor
\[
\frac{2500}{2493}=1+\frac7{2493}.
\]

Equivalently, for every \(\epsilon>0\) there is \(N_\epsilon\) such that
every Brown index \(n\ge N_\epsilon\) satisfies
\(\ell\ge(250/(277\log2)-\epsilon)\log n\).
No numerical value of \(N_\epsilon\) is asserted.

This is a modest quantitative improvement with a structural explanation.
It does not improve the existing finite floors \(52,26\), prove finiteness,
or classify the Brown indices. It requires longer periods but supplies no
incompatible upper bound for the factorial fields.

### Local result labels

These labels are local; the shared claims database is unchanged.

| Label | Result | Evidence / dependencies |
|---|---|---|
| A6.109-W1 | Three-step return equations and rational-parameter rigidity | Elementary proof; AI pending review |
| A6.109-W2 | No adjacent tame three-step gaps in a long least period | Elementary proof; AI pending review |
| A6.109-W3 | Additional product charge and loss at most \(27\ell/250+4\) | Elementary proof; AI pending review |
| A6.109-W4 | Explicit cycle inequalities (1)--(2) | W1--W3 and reproof of A6.108's boundary argument |
| A6.109-W5 | Brown inequalities (3)--(5) | (3)--(4) use Erdős's prime interval theorem; (5) also uses existing A6.94 |
| A6.109-W6 | Residual-divisor refinement, including prime \(r\) | Elementary proof in Section 8; its asymptotic uses A6.94 |

## 2. The reduced cycle and its product

The standard conventions appear in [S1, pp. 482--485]. The needed facts
are proved here to avoid ambiguity between the ordinary period, its
norm-one double, and maximal-order units.

Write
\[
x_i=\frac{P_i+\sqrt D}{Q_i},\quad d_i=\lfloor x_i\rfloor,
\quad P_0=a,\quad Q_0=1.
\]
Rationalization gives
\[
P_{i+1}=d_iQ_i-P_i,\qquad
Q_iQ_{i+1}=D-P_{i+1}^2.                          \tag{6}
\]
The denominators \(Q_i\) are positive. The conditions \(x_i>1\) and
\(-1<x_i'<0\), with prime denoting quadratic
conjugation, hold initially and are preserved by
\(x_{i+1}=1/(x_i-d_i)\). They imply
\[
0<P_i<\sqrt D,\qquad
\sqrt D-P_i<Q_i<\sqrt D+P_i.
\]
The recurrences preserve integral \(P_i,Q_i\): reduce \(P_{i+1}^2\)
modulo \(Q_i\) for the new divisibility. There are finitely many reduced
pairs. A reduced successor \(y\) has the unique reduced predecessor
\(d+1/y\), where \(d=\lfloor-1/y'\rfloor\); hence there is no preperiod.
After the first step this is also the continued fraction of \(\sqrt D\).
Its least cycle length is therefore the ordinary period \(\ell\).

The matrices
\[
M_i=\begin{pmatrix}d_i&1\\1&0\end{pmatrix}
\]
satisfy \(M_i(x_{i+1},1)^T=x_{i+1}(x_i,1)^T\). Their period product
has eigenvalue \(\Lambda\) at \((x_0,1)^T\). Its bottom row shows
\(\Lambda\in\mathbb Z[\sqrt D]\). Conjugation and the determinant give
\[
N(\Lambda)=(-1)^\ell.                            \tag{7}
\]
Multiplying (6) cyclically also gives
\[
\Lambda^2=
\prod_i\frac{\sqrt D+P_i}{\sqrt D-P_i}.            \tag{8}
\]
Since \(x_i<U\), we always have \(\Lambda^2<U^{2\ell}\).

Put
\[
s_i=a-P_i,\qquad t=\#\{i:P_i=a\},\qquad
H=\prod_{s_i>0}s_i.
\]
Call a position with \(P_i=a\) a **visit**. There is at least one.
All incoming and outgoing denominators at visits divide \(r\).
At a nonvisit \(1\le s_i\le a-1\). Its factor in (8) is less than
\(U/s_i\); a visit's factor is less than \(U^2/r\). Thus, with
\(Z=(U/r)^t/H\),
\[
\Lambda^2<U^\ell Z,\qquad Z\le(U/r)^t.            \tag{9}
\]

### Reflection and adjacent visits

The involution \(R(x)=-1/x'\) reverses the reduced cycle:
\(R(x_0)=x_1\) and
\(R(x_{i+1})=d_i+1/R(x_i)\), the unique reduced predecessor of \(R(x_i)\).
Hence \(R(x_i)=x_{1-i}\), with indices modulo \(\ell\).
If \(P_i=P_{i+1}\), then
\[
R(x_{i+1})=(P_{i+1}+\sqrt D)/Q_i=x_i.
\]
Thus \(x_i=x_{-i}\), and least periodicity forces \(2i=0\bmod\ell\).
There are at most two such positions.

Let \(J,M,G\) count cyclic gaps between visits of length one, two, and
at least three. Let \(T_4\) count gaps of length at least four. Then
\[
J\le2,\quad t=J+M+G,\quad
\ell\ge J+2M+3G+T_4,\quad t\le\ell/2+1.           \tag{10}
\]

## 3. The boundary estimate and its unspent factors

This reproves A6.108's boundary argument [R1], retaining information
needed below.

A gap from visit \(i\) to visit \(i+g\) has boundary denominators
\(Q_i,Q_{i+g-1}\). Their product over all gaps is \(r^t\), because
\(Q_{i-1}Q_i=r\) at each visit. Repetition for \(g=1\) is intentional.
For \(g=2\) the boundary product is
\[
D-P_{i+1}^2=r+s_{i+1}(2a-s_{i+1})\ge2a.          \tag{11}
\]
For \(g\ge3\), put \(s=s_{i+1},v=s_{i+2},q=Q_i,w=Q_{i+1}\). Then
\[
qw=r+s(2a-s),\quad
w\mid2a-s-v,\quad w\mid r+sv.
\]
Both divisible quantities are positive. It follows that
\[
a<q(r/s+v)\le q(r+\sqrt a)\sqrt v.               \tag{12}
\]
Indeed \(w\le r+sv\) and \(qw/s=r/s+2a-s>a\); also \(s,v\ge1\)
and \(v<a\) give the second inequality. Apply this backwards at the
other end of the gap to obtain
\[
Q_iQ_{i+g-1}\sqrt{s_{i+2}s_{i+g-2}}
>\left(\frac a{r+\sqrt a}\right)^2.              \tag{13}
\]
For \(g=4\) the deficits coincide, with total exponent one.
Otherwise they are distinct. Interiors of different gaps are disjoint.
Multiplication, bounding unspent positive integer factors of \(H\)
below by one, proves
\[
r^tH\ge(2a)^M
\left(\frac a{r+\sqrt a}\right)^{2G}.             \tag{14}
\]
For a three-step gap, the full contribution to \(H\) is \(sv\),
whereas (13) uses only \(\sqrt{sv}\). This spare factor is essential.

Using \(U<4a\), (14) gives
\[
\begin{array}{ll}
r\le\sqrt a:&Z\le16^tU^J,\\[1mm]
r\ge\sqrt a:&Z\le64^tU^{J-G}r^{2G}.
\end{array}                                                       \tag{15}
\]
More precisely, the two constants before these simplifications are
\(2^M16^G\) and \(2^{M+6G}\). They follow by using respectively
\(r+\sqrt a\le2\sqrt a\) and \(r+\sqrt a\le2r\) in (14).

## 4. Exact three-step returns

Consider the numerator sequence
\[
a,\quad a-s,\quad a-v,\quad a,\qquad 1\le s,v<a,
\]
with three consecutive denominators \(q,w,u\); the final visit has
denominator \(r/u\). The positive integers
\[
A=\frac{2a-s-v}{w},\qquad k=\frac{r+sv}{w}         \tag{16}
\]
are integral by the digit recurrence and Section 3's divisibility.
Substitution gives
\[
\boxed{q=As+k,\qquad u=Av+k,\qquad q,u\mid r.}    \tag{17}
\]

### Lemma 4.1: rational-parameter rigidity

Fix \(S,K\ge1\). Call a three-step gap **tame** if \(s,v\le S\) and
\(k\le K\). If
\[
K^2\left(\frac{2aS^2}{r^2}+\frac{2S}{r}\right)<1, \tag{18}
\]
all tame gaps have the same rational number
\[
\alpha=\frac Ak=\frac{2a-s-v}{r+sv}.              \tag{19}
\]
If also \(\alpha>2S\), they share one unordered pair \(\{s,v\}\).

**Proof.** We have
\[
0<\frac{2a}{r}-\alpha
=\frac{2asv+r(s+v)}{r(r+sv)}
\le\frac{2aS^2}{r^2}+\frac{2S}{r}.
\]
The reduced denominator of \(A/k\) is at most \(K\). Distinct rationals
with positive denominators at most \(K\) differ by at least \(1/K^2\),
by cross multiplication. They cannot both lie in this shorter common
interval. This is elementary Farey-fraction separation; no distribution
result is used.

Equality of \(\alpha\) gives equality of \(\alpha sv+s+v\). A nonzero
integer difference between products has magnitude at least one, while
the difference of sums has magnitude less than \(2S\). The products and
then the sums therefore agree. The unordered roots of the same quadratic
coincide. QED.

### Lemma 4.2: no adjacent tame gaps

Suppose \(\ell>6\), (18) holds, and the common parameter satisfies
\[
\alpha>2S,\qquad r<\alpha^3/S.                    \tag{20}
\]
No two tame gaps are adjacent in the cyclic list of visit gaps.

**Proof.** Write \(\alpha=b/c\) in lowest terms and put
\(V=bs+c,\ W=bv+c\). For an oriented tame gap, (17) says
\(q=dV,\ u=dW\) with an integer \(d\ge1\).

If the next tame gap has the same orientation, its multiplier \(d'\)
satisfies \(r=dd'VW\). After these two gaps the denominator is
\(r/(d'W)=dV=q\), and the numerator is again \(a\). The state repeats
after six steps, contradicting the least period exceeding six.

If the next orientation is reversed, then \(r=dd'W^2\).
Thus \(W^2\mid r\), while \(q=dV\mid r\) gives \(V\mid r\).
If \(s=v\), there was only the first orientation, already excluded.
Otherwise \(g=\gcd(V,W)\) divides \(s-v\), since \(\gcd(b,c)=1\);
also \(\gcd(V,W^2)\le g^2\). Hence
\[
r\ge\operatorname{lcm}(V,W^2)
\ge\frac{VW^2}{(s-v)^2}
>b^3\frac{sv^2}{(s-v)^2}\ge\frac{\alpha^3}{S}.     \tag{21}
\]
For the final estimate, if \(s>v\) the middle ratio is at least
\(v^2/s\ge1/S\); if \(v>s\), it is at least \(s\ge1\ge1/S\).
Moreover \(b=\alpha c\ge\alpha\). This contradicts (20). QED.

The same-orientation return is a fractional-linear involution of the
outgoing denominator. The opposite orientation forces a square divisor
of \(r\). These exact facts prevent repetition that the separate
boundary estimates would permit.

## 5. Additional charge in the middle residual range

Assume
\[
a\ge2^{800},\qquad a^{33/50}\le r\le a^{43/60},
\qquad S=a^{1/8},\quad K=a^{1/32}.                \tag{22}
\]
The hypotheses of Lemmas 4.1--4.2 hold. Indeed,
\[
K^2\left(\frac{2aS^2}{r^2}+\frac{2S}{r}\right)
\le2a^{-3/400}+2a^{-189/400}<1.                   \tag{23}
\]
For a tame gap, \(2S\le a\) and \(S^2\le\sqrt a\le r\), so
\[
\alpha\ge\frac a{r+\sqrt a}\ge\frac a{2r}.
\]
This exceeds \(2S\) because \(a^{19/120}>4\), and
\[
\frac{\alpha^3}{Sr}\ge
\frac18a^{3-4(43/60)-1/8}
=\frac18a^{1/120}>1.                             \tag{24}
\]
The threshold is intentionally generous: the first term of (23) is at
most \(2/64\), and \(800/120>3\) proves (24).
If there are no tame gaps, the conclusions about their count hold directly.

Let \(B\) count the **non-tame three-step gaps**. For \(\ell>6\), tame
gaps form an independent set in the cyclic list of all \(t\) gaps, so
there are at most \(t/2\) of them. There are \(G-T_4\) three-step gaps,
giving
\[
B\ge\max\left(0,\frac{G-M-J}{2}-T_4\right).       \tag{25}
\]

### Every non-tame three-step gap adds \(a^{1/16}\)

If \(s>S\) or \(v>S\), the spare factor \(\sqrt{sv}\) after (13)
exceeds \(S^{1/2}=a^{1/16}\).

Otherwise \(s,v\le S\) but \(k>K\). By (17) and (19),
\[
qusv\ge A^2(sv)^2
=k^2\alpha^2(sv)^2
>a^{1/16}\left(\frac a{r+\sqrt a}\right)^2.       \tag{26}
\]
Here \(\alpha\ge a/(r+\sqrt a)\) uses only the small deficits, not
the bound on \(k\), so it remains valid in this non-tame case.

Charged interior positions belong to disjoint gaps. Thus (14) strengthens to
\[
\boxed{r^tH\ge(2a)^M
\left(\frac a{r+\sqrt a}\right)^{2G}a^{B/16}.}    \tag{27}
\]
Set \(\kappa=1/16\), \(\rho=\log r/\log U\). Using \(r\ge\sqrt a\),
\(U<4a\), and \(B\le t\), we get
\[
Z\le2^{M+6G+2\kappa B}
 U^{J+(2\rho-1)G-\kappa B}
\le128^tU^{J+(2\rho-1)G-\kappa B}.               \tag{28}
\]
Take a weighted geometric mean of this and (9), putting weights
\(t/(t+2G)\) on (28) and \(2G/(t+2G)\) on (9). The powers of \(\rho\)
cancel:
\[
Z\le128^tU^E,\qquad
E=\frac{t(J+G-\kappa B)}{t+2G}.                  \tag{29}
\]
If \(G=0\), this simply gives \(E=J\).

## 6. The global combinatorial inequality

In the middle range, for \(\ell>6\), we prove
\[
E\le\frac{27}{250}\ell+4.                        \tag{30}
\]
First set aside \(J\), put \(t_0=M+G\), and define
\[
B_0=\max(0,(G-M)/2-T_4),\qquad
E_0=\frac{t_0(G-\kappa B_0)}{t_0+2G}.
\]
For \(G>0\), set \(x=M/G,\ y=T_4/G\). Then, writing \(z_+=\max(z,0)\),
\[
\frac{E_0}{2M+3G+T_4}
=\frac{(x+1)[1-(1-x-2y)_+/32]}
       {(x+3)(2x+3+y)}.                         \tag{31}
\]
When \(1-x-2y>0\), the derivative in \(y\) has the sign of \(3x-25\),
which is negative since \(x<1\). Outside this region the numerator is
constant and the denominator increases. Hence \(y=0\) maximizes (31).

For \(0\le x\le1\), comparison with \(27/250\) is exactly
\[
1478x^2-224x+26
=(38x-3)^2+34x^2+4x+17>0.                        \tag{32}
\]
For \(x\ge1\), the expression is at most \(1/10\), since
\((2x+1)(x-1)\ge0\). Therefore
\[
E_0\le\frac{27}{250}(2M+3G+T_4).                 \tag{33}
\]

To restore \(J\), (25) gives \(B\ge B_0-J/2\). Put
\(Q=G-\kappa B_0\), so \(0\le Q\le G\). The function
\(f(z)=z/(z+2G)\) has \(Qf'(z)\le1/2\) for \(z\ge0\). Consequently
\[
E\le f(t_0+J)Q+(1+\kappa/2)J
\le E_0+(3/2+\kappa/2)J
\le E_0+4.
\]
Together with (10), this proves (30). If \(G=0\), use \(E=J\le2\)
separately.

Since \(t\le\ell/2+1\), (9), (29), and (30) give
\[
\Lambda^2<2^{4\ell+7}U^{(277/250)\ell+4}          \tag{34}
\]
in the middle range for \(\ell>6\).

## 7. Exterior ranges and the universal theorem

Outside the middle range, the old boundary estimates already beat the
new coefficient.

### Small residual

For \(r\le\sqrt a\), (15) gives only the bounded exponent \(J\).
For \(\sqrt a<r<a^{33/50}\), we have \(\rho<33/50\), and (15) gives
\[
Z\le64^tU^{J+(8/75)\ell}.                        \tag{35}
\]
If \(2\rho-1\ge0\), use \(G\le\ell/3\); otherwise replace its
contribution by zero. Since \(8/75<27/250\), this fits (2).

### Large residual

If \(r>a^{43/60}\) and \(a\ge2^{800}\), then \(U<4a\) implies
\[
\rho>\frac{43}{60}\frac{800}{802}>\frac57.
\]
Also \(\rho<1\), because \(r\le2a<U\). Combining (9) and (15), and
setting aside a contribution at most \(J\), reduces the excess
exponent per \(2M+3G\) to
\[
\max_{x\ge0}
\frac{\min((1-\rho)(x+1),\,2\rho-1)}{2x+3}
=\frac{(2\rho-1)(1-\rho)}{3\rho-1}.              \tag{36}
\]
The increasing and decreasing branches meet at
\(x=(3\rho-2)/(1-\rho)\ge0\), proving the equality.
The derivative of the right side has the sign of \(2\rho(2-3\rho)\).
Its value is therefore at most \(3/28\), its value at \(5/7\).
Since \(3/28<27/250\), (2) follows in this range too.
For \(G=0\), use the second bound of (15) directly.

### Short periods and bounded \(a\)

For \(\ell\le6\), the elementary \(\Lambda^2<U^{2\ell}\) implies (2),
since \(2\ell<(277/250)\ell+6\).
For \(a<2^{800}\), we have \(U<2^{802}\), and
\(802(223/250)<716\) gives
\[
\Lambda^2<U^{2\ell}
<2^{716\ell}U^{(277/250)\ell+6}.
\]
This proves (1)--(2) for every nonsquare integer \(D>1\).
No enumeration of fields or continued fractions is used.

## 8. Transfer to factorials and a divisor-sensitive refinement

### Why the Brown period is even

Erdős [S2, Section 15, p. 491] gives a prime \(p\equiv3\pmod4\) in
\((n/2,n]\) for every integer \(n\ge7\). Its factorial valuation is one,
so \(p\mid D\). A maximal-order unit of norm minus one would give
integers \(X,Y\) with \(X^2-DY^2=-4\). Modulo \(p\), this would make
minus one a square, impossible. Thus no such unit exists.
In particular (7) makes \(\ell\) even and \(\Lambda\) totally positive.

The maximal-order generator satisfies \(\eta\le\Lambda\); equality is
neither needed nor asserted. Now
\[
4F<(m+\sqrt F)^2=\eta^{2h}\le\Lambda^{2h},
\]
so Theorem 1 proves (3).

### Factorial growth

Let \(q=\lfloor n/2\rfloor\). The integer
\[
C_n=\frac{n!}{(q!)^2}
\]
has squarefree part \(D\). For even \(n\), it is a central binomial
coefficient; for odd \(n\), it is \(n\) times that coefficient at \(n-1\).
The sum of a binomial row is a power of two, so
\[
4D\le n2^{n+1}\quad(n\ge7),\qquad
\log U\le\tfrac12(n\log2+\log(2n)).               \tag{37}
\]
Integration of the increasing function \(\log x\) gives
\[
\log(n!)>n(\log n-1).                            \tag{38}
\]
For fixed \(h\), the numerator of (3) is at least
\(h^{-1}n\log n-O_h(n)\), and its denominator is at most
\((277/500)n\log2+O(\log n)\). This proves (4).
Uniformity over \(h=1,2\) and existing A6.94 prove (5).

No asymptotic formula or new lower bound for \(D\) is assumed.
The upper bound (37) is sufficient. A6.94 is an existing independently
AI-reviewed project deduction. Its substantial factorial prime-block
argument is not re-proved here and is not represented as newly verified
or externally published by this manuscript.

### Few divisors in the residual \(r\)

Distinct visits have distinct pairs \((a,Q_i)\), with \(Q_i\mid r\);
hence \(t\le\tau(r)\), where \(\tau\) counts positive divisors.
Equation (9) gives
\[
\Lambda^2<U^\ell(U/r)^{\tau(r)}.
\]
Every Brown index \(n\ge7\) therefore satisfies the exact refinement
\[
\boxed{\ell>
\frac{\log(4F)}{h\log U}
-\tau(r)\left(1-\frac{\log r}{\log U}\right).}    \tag{39}
\]
If \(r\) is prime, both divisors occur: the first states are
\((a,1)\) and \((a,r)\). Thus \(t=2\), exactly.

Using A6.94 again, along any unbounded Brown sequence satisfying
\(\tau(r)=o(\log n)\), (37)--(39) yield
\[
\ell\ge(1/\log2-o(1))\log n.                     \tag{40}
\]
This includes a sequence on which \(r\) has a bounded number of
divisors. The residual property is an explicit additional assumption;
it is not proved for all Brown indices. No particular residual is
asserted to be prime.

## 9. First remaining gaps and next lemmas

### Improving the cycle theorem

The proof prevents adjacent tame three-step gaps. It still permits
alternating tame and non-tame gaps and discards most exact equations
for the latter. Inequality (32) has slack; \(27/250\) is not claimed
optimal even within this relaxation.

A concrete next lemma would strengthen (25):

> In the middle range (22), prove that absolute constants
> \(\epsilon>0,C>0\) exist with
> \[
> B\ge (G-M-J)/2-T_4+\epsilon G-C,
> \]
> or prove an equivalent additional product charge by retaining the
> transitions across intervening non-tame gaps.

This is **not proved here**. The inequality is substantive only when
its right side is positive. The exact recurrence (17) identifies the
information to retain in an attempted proof.

A stronger, more distant target is an absolute \(C\) such that
\[
\log\Lambda^2\le
\ell\log(2\sqrt D)+C\ell+C\log(2\sqrt D).          \tag{41}
\]
It would give the leading Brown-period coefficient \(1/\log2\)
using A6.94. Neither (41) nor its failure is established here.
Even (41) would remain a necessary period restriction.

### The gap toward Brocard

The first missing step is an incompatible **upper** bound for periods
of these factorial squarefree kernels, or another obstruction that
excludes all their possible long cycles.

For example, set \(c_*=250/(277\log2)\). A sufficient next lemma for
finiteness is
\[
\exists\epsilon,N>0\ \forall n\ge N,\quad
n\text{ Brown}\Longrightarrow
\ell(\sqrt{\operatorname{sf}(n!)})
\le(c_*-\epsilon)\log n.                         \tag{42}
\]
Combined with (5), this would contradict every sufficiently large
Brown index. It is a precisely quantified missing lemma, not a
prediction or a proved bound; no argument for it is supplied.
Classification would additionally require effective constants and
an initial range reaching the resulting cutoff.

Ordinary abc already gives conditional finiteness in the project.
The present unconditional cycle theorem does not remove that
hypothesis or provide the missing classification.

## 10. Proof audit, sources and coordination

### Audit record

Three delegated mathematical agents checked the return equations,
rational separation, both orientations, additional charge, scalar
optimization and exterior ranges. The root independently reconstructed
the argument, supplied the deliberately loose explicit constants
(1)--(2), and checked the factorial transfer.

After the proof checkpoint
[4465ee96332035b334ba238571b9182064fa724e](https://github.com/glorpware/brocard-problem/commit/4465ee96332035b334ba238571b9182064fa724e),
all three agents read the complete manuscript and returned a mathematical
PASS. Their assigned focuses were respectively the reduced cycle and
return lemmas, the global constants and exterior ranges, and the Brown
transfer and dependencies. The final edits explicitly state positivity
of the denominators, spell out the asymptotic quantifiers, and clarify
that both (5) and (40) use A6.94. No mathematical defect requiring a
proof change was reported. These are AI checks only; all new results
remain pending review.

The following distinctions were retained:

1. Adjacency refers to the **visit-gap cycle**, not arbitrary occurrences.
2. Six-step closure contradicts a **least** period greater than six;
   short periods are handled separately.
3. Equal deficits cannot use the gcd estimate involving \(s-v\).
   They use same-orientation closure.
4. The reduced denominator of the rational parameter is at most \(K\).
   There is no distribution or probabilistic premise.
5. The small-deficit bound on \(\alpha\) remains valid when \(k>K\).
6. The asymptotics with variable exponent \(h\), (5) and (40), use A6.94;
   the standalone cycle theorem and exact necessary inequalities are
   separate.
7. Bounded \(D\) is absorbed by an explicit constant, without a new
   factorial squarefree-kernel growth premise.
8. No new finite period floor or excluded Brown range is asserted.

### Verified primary sources

**[S1]** A. J. van der Poorten, *Quadratic irrational integers with
partly prescribed continued fraction expansion*, Publ. Math. Debrecen
65(3--4) (2004), 481--496.
[Journal PDF](https://publi.math.unideb.hu/paper/990/download/10_5486_PMD_2004_3260.pdf).
The root read pp. 482--485, including equations (2)--(4),
complete-quotient conventions and conjugation symmetry.
The facts needed here are also proved in Section 2.
The new constant and return obstruction are not attributed to that paper.

**[S2]** P. Erdős, *Über die Primzahlen gewisser arithmetischer Reihen*,
Mathematische Zeitschrift 39 (1935), 473--491.
[Primary scan](https://www.renyi.hu/~p_erdos/1935-10.pdf).
Section 15, p. 491, states the \(3\bmod4\) prime interval from real
lower endpoint \(3.5\); the root checked extracted text and page image.
Apply it at \(n/2\) in Section 8. The paper's historical finite
verification is not rerun here. No new search is used.

**[S3]** H. W. Lenstra Jr., *Solving the Pell equation*, Algorithmic
Number Theory, MSRI Publications 44 (2008), 1--23.
[Publisher text](https://library.slmath.org/books/Book44/files/01lenstra.pdf).
The root checked pp. 2--3 for unit/period conventions and p. 7 in text
and page image for the standard regulator/period comparison.
This is context only. Its norm-one period is doubled when the ordinary
period is odd, and its displayed estimate does not imply (41).

### Existing project sources read at the base commit

**[R1]** [A6.108--109](../../branches/A-period-bounds.md), with the full
[period and support proof, Section 1](2026-12-12-period-and-support.md).
The boundary argument is re-proved above. The improvement retains
arithmetic and unspent factors discarded there.

**[R2]** [A6.94](../../ai/A6.94.md), the eventual maximal-order exponent
bound, and [A6.99](../../branches/A-pro-coefficients.md) for generator
conventions. The all-Brown asymptotic (5) uses A6.94; explicit cubic
cutoffs A6.118 are not required.

**[R3]** [A6.116--119](../../branches/A-signed-exponents.md) and the
[PRO integration review](2026-12-12-pro-integration.md), inspected
to separate existing restrictions from the present result.

No literature-priority claim is made. Checking cited statements and
conventions does not make this new AI proof an externally published theorem.

### Coordination record

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md from live main.
The additional local paths ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md, including their /workspace counterparts,
were absent. The user's pure-mathematics and sole-manuscript instructions
govern this run.

All live research branches were inspected before reservation. Eight PRO
branches had no commits ahead of main and were already incorporated.
The active web-E2.12 manuscript concerns power-free heights and Shabat
polynomials; the Wilson smooth-density branch concerns Wilson rows.
Both were avoided. Open PR and open issue lists were empty.
A fresh listing and main tree showed this branch and manuscript absent.
The reservation was pushed immediately, its tip and content read back,
and the collision recheck found no overlap.

After the proof checkpoint, main remained at the original base and
the open PR list was still empty. The two other active branches had
advanced; their current scope and changed-path records remained in the
power-free-height and Wilson directions. The comparison with main
showed exactly one changed path, this manuscript. Final tip, trailers
and complete content read-back are verified at delivery.

Only this manuscript is changed. No merge, force-push, deletion, shared
index edit, claims-database mutation, Lean work or mathematical experiment
was performed. Final branch, trailer, changed-path and content verification
accompany delivery.


---

## 11. Continuation: a sharper period coefficient and a rigid exceptional pattern

**New work on 13 December 2026, AI-written, pending independent review.**
This continuation does not change the hypotheses, claim status or scope of
Sections 1--10. It sharpens Theorem 1 by moving the Farey thresholds with
the size of the near-square residual. It also identifies a symmetry
obstruction that the original nonadjacency argument did not exploit.

### Theorem 11.1 (A6.109-W7): an improved universal cycle inequality

For every nonsquare integer \(D>1\), retain the definitions
\(a=\lfloor\sqrt D\rfloor\), \(r=D-a^2\), \(U=2\sqrt D\),
\(\ell\), and \(\Lambda\) from Sections 1--2. Then

\[
\boxed{\Lambda^2<2^{9000\ell+7}
 U^{(443/400)\ell+6}.}                                  \tag{43}
\]

If \(a\ge2^{10000}\), the stronger explicit version is

\[
\boxed{\Lambda^2<2^{4\ell+7}
 U^{(443/400)\ell+6}.}                                  \tag{44}
\]

In particular the excess coefficient over the baseline \(\ell\log U\)
decreases from \(27/250\) to \(43/400\). The latter is an admissible
rational constant, not an optimal value for all continued fractions.

At any Brown index \(n\ge7\), with \(F=n!=Ds^2\) and
\(m+\sqrt F=\eta^h\), (43) implies

\[
\boxed{\ell>
\frac{h^{-1}\log(4F)-6\log U-7\log2}
     {(443/400)\log U+9000\log2}.}                       \tag{45}
\]

For \(a\ge2^{10000}\), replace \(9000\) by \(4\). Consequently, for
every fixed \(h\) along a sequence of Brown indices of exponent \(h\),

\[
\ell\ge\left(\frac{800}{443h\log2}-o(1)\right)\log n.    \tag{46}
\]

Using the existing eventual \(h\in\{1,2\}\) result A6.94,

\[
\boxed{\ell\ge
 \left(\frac{400}{443\log2}-o(1)\right)\log n}            \tag{47}
\]

along any unbounded sequence of Brown indices. This improves (5) by
the exact factor

\[
\frac{400/443}{250/277}=\frac{2216}{2215}.
\]

The statements (43)--(46) are unconditional apart from the explicit
Brown-solution premise and, for fixed-\(h\) (46), the stated restriction
on \(h\). Only (47) uses A6.94; ordinary abc is not used.

### Lemma 11.2: a flexible tame-gap penalty

Let real \(S,K\ge1\) satisfy \(2S\le a\) and
\(S^2\le\sqrt a\). Suppose that (18), \(\alpha>2S\), and
\(r<\alpha^3/S\) hold for the tame three-step gaps defined in
Section 4, and that \(\ell>6\). Let \(\delta>0\) satisfy

\[
S^{1/2}\ge a^\delta,\qquad K^2\ge a^\delta.              \tag{48}
\]

Write \(B\) for the number of non-tame three-step gaps, while
\(J,M,G,T_4,t\) retain the meanings of Sections 2--5. Then

\[
B\ge \max\left(0,\frac{G-M-J}{2}-T_4\right),             \tag{49}
\]
\[
r^tH\ge (2a)^M
       \left(\frac a{r+\sqrt a}\right)^{2G}a^{\delta B}.
                                                                  \tag{50}
\]

If also \(r\ge\sqrt a\) and \(0<\delta\le1/2\),
writing \(\rho=\log r/\log U\), one further has

\[
Z\le128^t U^{J+(2\rho-1)G-\delta B},\qquad
Z\le U^{(1-\rho)t},                                     \tag{51}
\]
and therefore

\[
Z\le128^t U^{E_\delta},\qquad
E_\delta=\frac{t(J+G-\delta B)}{t+2G}.                   \tag{52}
\]

**Proof.** Lemmas 4.1--4.2 exclude consecutive tame gaps; their count
is at most \(t/2\), which gives (49). The proof of (27) shows that
each non-tame three-step gap supplies either the unused factor
\(\sqrt{sv}>S^{1/2}\), or the factor \(k^2>K^2\); (48) gives (50).
As in (28), using \(r\ge\sqrt a\), \(U<4a\) and \(B\le G\le t\)
turns (50) into the first inequality of (51): its power-of-two
prefactor is at most
\(2^{M+6G+2\delta B}\le128^t\) because \(2\delta\le1\). The second inequality is (9). Taking the
geometric mean of the two estimates with weights
\(t/(t+2G)\) and \(2G/(t+2G)\) cancels \(\rho\), proving (52).
The \(G=0\) case has \(E_\delta=J\). QED.

The conditions \(2S\le a\) and \(S^2\le\sqrt a\) guarantee
\(\alpha\ge a/(r+\sqrt a)\) whenever \(s,v\le S\), including the
non-tame case \(k>K\). Both applications below check these conditions.
The restriction \(\delta\le1/2\) is used only for the uniform
power-of-two prefactor in (51)--(52), not for (49)--(50).

### Proof of Theorem 11.1

It suffices first to prove (44) for \(a\ge2^{10000}\).
For \(\ell\le6\), use \(\Lambda^2<U^{2\ell}\), since
\((357/400)\ell<6\). Hence assume \(\ell>6\).

**Range I: \(r<a^{33/50}\).** For \(r\le\sqrt a\), (15) gives
\(Z\le16^tU^J\). For \(\sqrt a<r<a^{33/50}\), use the second estimate
in (15):

\[
Z\le64^tU^{J+(2\rho-1)G}
   \le64^t U^{J+(8/25)G}.
\]

Since \(G\le\ell/3\), \(J\le2\) and
\(8/75<43/400\), both cases satisfy (44), using
\(t\le\ell/2+1\).

**Range II: \(a^{33/50}\le r<a^{169/250}\).** The old thresholds
\(S=a^{1/8}\), \(K=a^{1/32}\) obey the hypotheses of
Lemma 11.2 and give \(\delta=1/16\).
Since \(\rho<169/250\), (51) yields

\[
Z\le128^t U^{J+(44/125)G-B/16}.
\]

Set \(B_0=\max(0,(G-M)/2-T_4)\).
From (49), \(B\ge B_0-J/2\). When \(G>0\), put
\(x=M/G\), \(y=T_4/G\). We claim

\[
\frac{(44/125)G-B_0/16}{2M+3G+T_4}
       \le\frac{1283}{12000}<\frac{43}{400}.            \tag{53}
\]

Indeed, if \(0\le x\le1\) and
\(0\le y\le(1-x)/2\), the left-hand ratio equals

\[
\frac{1283/4000+x/32+y/16}{2x+3+y}.
\]

Its derivative with respect to \(y\) has the sign of
\(3x/32-533/4000<0\). Beyond \(y=(1-x)/2\)
the numerator is constant while the denominator grows.
At \(y=0\) the ratio is
\((1283/4000+x/32)/(2x+3)\), strictly decreasing in \(x\).
For \(x\ge1\) it is at most \((44/125)/5\).
This proves (53); \(G=0\) is immediate. The removed \(J\) contributes
at most \((1+1/32)J<3\). Thus the exponent of \(U\) in the
bound for \(Z\) is at most \((43/400)\ell+3\).
Since \(128^t\le2^{(7/2)\ell+7}\), (44) follows.

**Range III: \(a^{169/250}\le r\le a^{713/1000}\).**
Choose new thresholds

\[
S=a^{7/50},\qquad K=a^{7/200},\qquad
\delta=\frac7{100}.                                    \tag{54}
\]

The rational-separation condition (18) follows from

\[
K^2\left(\frac{2aS^2}{r^2}+\frac{2S}{r}\right)
 \le2a^{-1/500}+2a^{-233/500}<1.
\]

For a tame gap, \(2S<a\) and \(S^2\le\sqrt a\le r\),
so \(\alpha\ge a/(r+\sqrt a)\ge a/(2r)\). In particular,

\[
\frac{\alpha}{2S}
 \ge\frac14a^{147/1000}>1,\qquad
\frac{\alpha^3}{rS}\ge\frac18a^{1/125}>1.
\]

All strict inequalities hold at \(a\ge2^{10000}\). Lemma 11.2
therefore applies. Put

\[
B_0=\max\left(0,\frac{G-M}{2}-T_4\right),\qquad
t_0=M+G.
\]

For \(G>0\), write \(x=M/G\), \(y=T_4/G\). The exponent (52)
with \(J\) removed is bounded by

\[
\frac{E_0}{2M+3G+T_4}=
\frac{(x+1)[1-(7/200)(1-x-2y)_+]}
     {(x+3)(2x+3+y)}.                                  \tag{55}
\]

For \(0\le x\le1\) and \(y<(1-x)/2\), differentiation in
\(y\) gives the sign of \((7/200)(3x+7)-1<0\).
For larger \(y\), the numerator stays constant. Thus \(y=0\)
maximizes (55). At \(0\le x\le1\), its value there is

\[
\frac{(x+1)(193+7x)}
     {200(x+3)(2x+3)}
     <\frac{43}{400},                                  \tag{56}
\]

because, after clearing positive denominators, this is exactly

\[
72x^2-13x+1>0,
\]

whose discriminant is \(169-288<0\) and leading coefficient positive.
For \(x\ge1\), (55) is at most \(1/10<43/400\).
Restoring \(J\) raises \(E_\delta\) by at most
\((3/2+\delta/2)J<4\): this follows from
\(B\ge B_0-J/2\) and from
\((G-\delta B_0)\frac{d}{dz}[z/(z+2G)]\le1/2\).
Consequently,

\[
E_\delta\le(43/400)\ell+4.
\]

Equation (52) and \(128^t\le2^{(7/2)\ell+7}\)
give (44).

**Range IV: \(r>a^{713/1000}\).**
Here \(U<4a\) and \(a\ge2^{10000}\), so

\[
\frac{89}{125}
 <\frac{713/1000}{1+1/5000}
 <\rho=\frac{\log r}{\log U}<1.
\]

Use (9) and (15), discarding the \(J\) contribution at cost at
most \(J\). With \(x=M/G\), their minimum exponent per
\(2M+3G\), when \(G>0\), is at most

\[
\max_{x\ge0}
 \frac{\min((1-\rho)(x+1),\,2\rho-1)}{2x+3}
 =
 \frac{(2\rho-1)(1-\rho)}{3\rho-1}.                     \tag{57}
\]

The intersection lies at \(x=(3\rho-2)/(1-\rho)\ge0\).
The last expression decreases for \(\rho>2/3\), and at
\(\rho=89/125\) it equals

\[
\frac{1908}{17750}<\frac{43}{400},
\]

the strict inequality being \(763200<763250\).
For \(G=0\) only the \(J\) contribution remains.
Using \(64^t\le2^{3\ell+6}\), we obtain (44).

This exhausts \(1\le r\le2a\). Finally, if
\(a<2^{10000}\), then \(U<2^{10002}\) and

\[
\Lambda^2<U^{2\ell}
=U^{(443/400)\ell}U^{(357/400)\ell}
<2^{9000\ell}U^{(443/400)\ell},
\]

because \(10002(357/400)<9000\).
The universal inequality (43) follows.

At a Brown index (43) and
\(4F<(m+\sqrt F)^2=\eta^{2h}\le\Lambda^{2h}\)
give (45). The factorial bounds (37)--(38) then yield (46).
The dependency on A6.94 in (47) is explicit. QED.

### Lemma 11.3 (A6.109-W8): reflection, palindromic gaps and the residual

The reduced cycle has the exact symmetry

\[
P_{1-i}=P_i,\qquad Q_{1-i}=Q_{i-1}
\quad(\text{indices modulo }\ell).                   \tag{58}
\]

If \(\ell\) is even, the number \(t\) of visits \(P_i=a\) is even.
For any period, **at most one** three-step gap can have equal
interior deficits \(s=v\). If \(\ell\) is odd, none can.

At a Brown index \(n\ge7\), the residual
\(r=D-\lfloor\sqrt D\rfloor^2\) is not a perfect square.

**Proof.** The first identity in (58) follows from the reflection
\(R(x_i)=-1/x_i'=x_{1-i}\), since
\(R(x_i)=(P_i+\sqrt D)/Q_{i-1}\). The second follows by comparing
denominators. If \(\ell\) is even, \(i\mapsto1-i\) has no fixed index
because \(2i\equiv1\pmod\ell\) has no solution, so the visits pair up.

Equality \(P_j=P_{j+1}\) implies \(2j\equiv0\pmod\ell\)
by the proof in Section 2. In a three-step gap with \(s=v\),
this equality holds at the pair of interior positions, with
\(j=i+1\). If \(\ell\) is odd, the only possible \(j\) is
\(0\), where \(P_0=P_1=a\), not an interior deficit. If
\(\ell\) is even, the only remaining index is \(j=\ell/2\).
Therefore there is at most one such gap.

At a Brown index, Erdős's \(3\bmod4\) prime in
\((n/2,n]\) divides squarefree \(D\) exactly once (Section 8).
If \(r=b^2\), then \(D=a^2+b^2\). For a prime
\(p\equiv3\pmod4\) dividing a sum of two squares, reduction
modulo \(p\) forces \(p\mid a,b\) (otherwise \(-1\) would
be a quadratic residue); hence \(p^2\mid D\), a contradiction.
QED.

### Proposition 11.4 (A6.109-W9): a stronger exceptional-pattern dichotomy

Assume the central residual range of Theorem 11.1,
\(a\ge2^{10000}\) and
\(a^{169/250}\le r\le a^{713/1000}\), with thresholds (54).
Suppose the cycle contains **no tame three-step gap with
unequal interior deficits**. Then

\[
\boxed{\Lambda^2<
 2^{4\ell+7}U^{(331/300)\ell+6}.}                     \tag{59}
\]

In particular this applies if \(r\) is a prime power.

Conversely, if a tame three-step gap with \(s\ne v\) exists,
all tame gaps share the same unordered pair \(\{s,v\}\) and
the same rational parameter \(\alpha=b/c\), and

\[
V=bs+c\mid r,\qquad W=bv+c\mid r,\qquad
\gcd(V,W)\mid |s-v|<S.                                \tag{60}
\]

It follows that the exceptional alternative cannot occur when
\(r\) is a prime power.

**Proof.** In the first alternative, Lemma 11.3 says at most
one tame three-step gap exists, because Lemma 4.1 makes their
unordered deficit pairs equal. Hence
\(B\ge G-T_4-1\). For \(G>0\), with
\(t_0=M+G\), the estimate (52) without \(J\), and without
the one exceptional gap, becomes

\[
E_0=\frac{t_0[G-\delta(G-T_4)]}{t_0+2G},
\quad \delta=\frac7{100}.
\]

Put \(x=M/G,\ y=T_4/G\) (so \(0\le y\le1\)).
The bound

\[
\frac{E_0}{2M+3G+T_4}\le\frac{31}{300}                \tag{61}
\]

is equivalent, after clearing positive denominators, to

\[
9(x+1)(93+7y)
 \le93(x+3)(2x+3+y).
\]

The right side minus the left side is
\(186x^2+(30x+216)y\ge0\), proving (61).
The removed gap and \(J\le2\) contribute less than
\(\delta+(3/2)J+\delta J/2<4\).
Thus \(E_\delta\le(31/300)\ell+4\), and (52) proves (59);
the cases \(G=0\) or \(\ell\le6\) are immediate from the
previous inequalities.

For the converse use (17) and \(\alpha=b/c\):
writing \(A=bd\), \(k=cd\), one has
\(q=dV\mid r\) and \(u=dW\mid r\), hence \(V,W\mid r\).
Since \(\gcd(b,c)=1\), any common divisor of \(V,W\)
divides \(s-v\). Moreover \(V,W>b\ge\alpha>2S\).
If \(r=p^e\), then \(V,W\), both divisors of \(r\),
are powers of the same prime; their gcd is their smaller
member, strictly greater than \(2S>|s-v|\), a contradiction.
QED.

For a hypothetical unbounded sequence of Brown indices satisfying
the **explicit central-range condition and no asymmetric tame gap**,
(59), A6.94 and the factorial bounds give

\[
\ell\ge\left(\frac{300}{331\log2}-o(1)\right)\log n.   \tag{62}
\]

In particular (62) holds on such a sequence if every residual \(r\)
is a prime power. No such sequence is asserted to exist.
The condition is genuinely additional, and (59) does not replace the
unrestricted theorem (43).

A complementary extension of Lemma 4.2 follows from its proof:
if the largest integer \(w\) with \(w^2\mid r\) is less than the
common \(\alpha\), the opposite-orientation adjacency is impossible
because it forces \(W^2\mid r\) with \(W>\alpha\). Thus a squarefree
\(r\) does not need the separate condition \(r<\alpha^3/S\) for
nonadjacency, provided the rational-rigidity and \(\alpha>2S\)
hypotheses hold.

### Audit and first open gap after the continuation

The algebra in Theorem 11.1 separates four exhaustive ranges of the
near-square residual. Its critical strict margins are the positive
quadratics \(72x^2-13x+1\), the rational comparison
\(1908/17750<43/400\), and the explicit powers of \(a\) in (54).
All statements are written proof candidates, pending independent
review. No Lean or finite experimental validation was performed.

The first gap toward a further **uniform** improvement is now
more specific. In the central range, near-extremal cycles require
many tame gaps with **unequal** deficits, all sharing the single
rational parameter \(\alpha\), with divisors \(V,W\mid r\)
satisfying \(\gcd(V,W)<S\). It remains unproved whether this
divisor configuration can support an unbounded positive proportion
of tame gaps in one principal reduced cycle. A useful next lemma
would show that it cannot, or supply an additional multiplicative
charge for the intervening non-tame gaps.

No part of this continuation excludes a new Brown index or gives
an incompatible upper bound for its continued-fraction period.
The results and the entire branch remain AI deductions pending review.


---

## 12. Continuation: the period unit is the exact Brown generator

This section strengthens the **interpretation**, rather than the numeric
constant, of the period bounds. It distinguishes the maximal-order
generator from the least integral-coordinate generator and removes
that distinction at all Brown indices whose maximal-order exponent
is one or two. This observation is independent of the central-residual
estimates of Section 11.

### Proposition 12.1 (A6.109-W10): exact generator at small exponent

Let \(D>1\) be squarefree with even ordinary period \(\ell\).
Let \(\eta>1\) generate the totally positive units of
\(\mathcal O_{\mathbb Q(\sqrt D)}\) and let
\(\Lambda=\prod_{i=0}^{\ell-1}x_i\), as before. If

\[
\eta^h\in\mathbb Z[\sqrt D],\qquad h\in\{1,2\},         \tag{63}
\]

then

\[
\boxed{\eta=\Lambda.}                                  \tag{64}
\]

Consequently, at every Brown index with maximal-order exponent
\(h\in\{1,2\}\), and in particular at every sufficiently large
Brown index by A6.94,

\[
\boxed{m+s\sqrt D=\Lambda^h.}                           \tag{65}
\]

**Proof.** If \(D\equiv2,3\pmod4\), the maximal order is already
\(\mathbb Z[\sqrt D]\), so \(\eta\) has integral coordinates.
If \(D\equiv1\pmod4\), the maximal order is
\(\mathbb Z[(1+\sqrt D)/2]\).
Suppose \(\eta\notin\mathbb Z[\sqrt D]\). Then

\[
\eta=(u+v\sqrt D)/2
\]

with \(u,v\) both odd integers. For \(h=1\), this contradicts
(63) directly. For \(h=2\),

\[
\eta^2=\frac{u^2+Dv^2}{4}+\frac{uv}{2}\sqrt D
\]

has a half-integral \(\sqrt D\)-coefficient, again contradicting
(63). Thus \(\eta\in\mathbb Z[\sqrt D]\) in either case.

The classical Pell--continued-fraction theorem states that when
\(\ell\) is even, the period product \(\Lambda\) is the
**least** integral-coordinate unit greater than one of norm \(+1\).
Equivalently, if \(P_j/Q_j\) are the ordinary convergents of
\(\sqrt D\), with indices beginning at \(0\), then

\[
\Lambda=P_{\ell-1}+Q_{\ell-1}\sqrt D,                   \tag{66}
\]

and this is the smallest positive integral solution to
\(P^2-DQ^2=1\). A proof by the convergent approximation
criterion and the first repeated complete quotient is given in
[S4]; see also [S3]. Since the maximal-order unit \(\eta\)
belongs to \(\mathbb Z[\sqrt D]\) and is least already in
the larger maximal order, it is also the least in the smaller
order. Therefore \(\eta=\Lambda\).

At a Brown index, Section 8 proves that \(\ell\) is even, and
\(m+s\sqrt D\in\mathbb Z[\sqrt D]\); (65) follows. QED.

**Scope caution.** The assertion is not that every Brown index
has \(h\le2\). That eventual restriction is the existing
project deduction A6.94, and it is needed to apply (65)
uniformly to hypothetical large Brown indices. No new
effective cutoff follows.

### Corollary 12.2 (A6.109-W11): exact continuant coefficients

Under the hypotheses of Proposition 12.1, write

\[
P=P_{\ell-1},\quad Q=Q_{\ell-1},\quad
P^2-DQ^2=1.
\]

At a Brown index the two cases are exactly:

\[
\begin{array}{c|cc|c}
h&m&s&n!\\ \hline
1&P&Q&DQ^2\\
2&2P^2-1&2PQ&4P^2(P^2-1)
\end{array}                                             \tag{67}
\]

Thus the square root of the factorial square part is exactly
one final convergent denominator when \(h=1\), and exactly
twice the product of the final convergent numerator and
denominator when \(h=2\).

For every odd prime \(p\le n\) with \(v_p(n!)=2k+1\),
both cases force

\[
\boxed{v_p(Q)=k.}                                       \tag{68}
\]

**Proof.** Expand \(\Lambda\) and \(\Lambda^2\) using
\(P^2-DQ^2=1\), giving (67). If \(h=1\),
then \(s=Q\) and \(v_p(s)=\lfloor v_p(n!)/2\rfloor=k\).
If \(h=2\), \(s=2PQ\). Since the odd exponent of \(p\)
in \(n!\) means \(p\mid D\), the Pell equation gives
\(P^2\equiv1\pmod p\), so \(p\nmid P\).
For odd \(p\), \(v_p(s)=v_p(Q)=k\). QED.

This connects the full prime-power blocks of the factorial to a
**specific continuant**, not merely to an arbitrary Pell unit
or a vector of locally permissible residues. It is an exact
reformulation, not a claim that the valuations in (68)
alone prevent the convergent from existing.

### A precise next step: period height versus prescribed valuations

Theorem 11.1 controls a *real* statistic, the product of the reduced
complete quotients, and obtains a lower bound for \(\ell\).
Equation (68) imposes large, correlated *local* divisibility
conditions on the final denominator of the **same** period.
A stronger obstruction would couple these two requirements.

For example, one sufficient but unproved target is:

> For each sufficiently large \(n\), let \(D=\operatorname{sf}(n!)\)
> and assume its period is even. If the final convergent
> denominator \(Q_{\ell-1}\) has all valuations required in
> (68) at primes with odd \(v_p(n!)\), and \(P_{\ell-1}\)
> satisfies the complementary factorial coefficient equality
> of (67), derive an upper bound for \(\ell\) that contradicts
> (47), or another direct inconsistency.

The **complementary coefficient equality** is indispensable:
a single large integer can meet many prime-power divisibility
conditions without being the required exact factorial square part.
Thus the statement is a research target, not an established
period upper bound, and no local-to-global inference is claimed.

### Primary source checked for the generator identification

**[S4]** Ben Lynn, *Continued Fractions -- The Pell Equation*,
[Stanford mathematics notes](https://crypto.stanford.edu/pbc/notes/contfrac/pell.html),
the theorems relating Pell solutions, convergents, periods and
the least positive solution. The HTML statements and proofs were
read on 13 December 2026. Their convergent indexing differs by one
from (66), which follows the usual \(P_0/Q_0\) convention.
The maximal-order integrality argument above is proved directly;
it is not attributed to this source.

All deductions W10--W11 remain AI-written and pending review.


---

## 13. Continuation: the exact divisor budget of asymmetric returns

This section refines the exceptional alternative of Proposition 11.4.
An asymmetric tame return does not merely require two divisors of
the residual; **each occurrence consumes a distinct multiplier in
one residual divisor lattice**. The observation permits a quantitative
replacement for the loose half-density bound. A final rational
optimization also slightly improves the uniform constant.

### Lemma 13.1 (A6.109-W12): divisor-count bound for tame returns

Assume the hypotheses of Lemma 4.1, including
\(\alpha>2S\), and that at least one tame three-step gap
has distinct deficits \(s\ne v\). All tame gaps then have the
same unordered pair \(\{s,v\}\) and the same reduced positive
rational number \(\alpha=b/c\). Put

\[
V=bs+c,\quad W=bv+c,\quad L=\operatorname{lcm}(V,W).
\]

Then \(L\mid r\), and if \(T\) is the total number of tame
three-step gaps in the least reduced cycle,

\[
\boxed{T\le2\tau(r/L).}                                \tag{69}
\]

Moreover,

\[
\gcd(V,W)\mid(s-v),\quad
L\ge\frac{VW}{|s-v|}>\frac{\alpha^2}{S},                 \tag{70}
\]

so the existence of such a gap forces
\(r\ge L>\alpha^2/S\).

**Proof.** In an oriented gap, write \(A=bd\) and
\(k=cd\). Equation (17) gives
\(q=dV\) and \(u=dW\), both dividing \(r\).
Thus \(dL\mid r\), so \(d\mid r/L\).
For each fixed \(d\) and orientation there is at most one
gap in the least cycle: its starting reduced state
\((P_i,Q_i)\) is uniquely \((a,dV)\) or \((a,dW)\),
and a state does not repeat before the full period.
There are at most two orientations, giving (69).

If a number divides both \(V\) and \(W\), it divides
\(b(s-v)\), and it is coprime to \(b\) because
\(\gcd(b,c)=1\). Hence it divides \(s-v\).
Since \(V>bs,\ W>bv\) and \(b\ge\alpha\),
the lcm bound (70) follows from
\(|s-v|<S\) and \(sv\ge1\). QED.

This is a **pointwise exact divisor budget**, not an assertion that
\(\tau(r/L)\) is uniformly small. In particular a bound for
\(\tau(r)\) is not automatically a bound small enough to control
a positive proportion of all visits.

### Proposition 13.2 (A6.109-W13): a refined cycle bound with a quotient residual

Assume the central range and thresholds (54):
\(a\ge2^{10000}\),
\(a^{169/250}\le r\le a^{713/1000}\),
\(S=a^{7/50}\), \(K=a^{7/200}\).

If an asymmetric tame three-step gap occurs, define \(L\) by
Lemma 13.1. Then

\[
\boxed{
\Lambda^2<
2^{4\ell+7}
U^{(331/300)\ell+6+(7/50)\tau(r/L)}.}                 \tag{71}
\]

If no asymmetric tame gap occurs, (59) holds, which is the
same bound without the divisor term.

**Proof.** With \(\delta=7/100\), the exact identity
\(B=G-T_4-T\), where \(T\) counts tame three-step gaps,
turns (52) into

\[
E_\delta=
\frac{t\{J+(1-\delta)G+\delta T_4+\delta T\}}
     {t+2G}.
\]

Put \(t_0=M+G\) and \(Q=(1-\delta)G+\delta T_4\);
then \(0\le Q\le G\). As in Section 6, the function
\(z/(z+2G)\) changes \(Qz/(z+2G)\) by at most \(J/2\)
when \(z\) increases from \(t_0\) to \(t_0+J\).
The remaining terms add at most \(J+\delta T\).
The elementary inequality (61), whose proof uses only
\(x=M/G\), \(y=T_4/G\), gives

\[
E_\delta\le (31/300)\ell
                  +(3/2)J+\delta T
             \le(31/300)\ell+3+\delta T.
\]

For \(G=0\) there are no tame gaps, and the same conclusion
holds directly. Lemma 13.1 gives
\(\delta T\le(7/50)\tau(r/L)\).
Now (52), \(t\le\ell/2+1\), and
\(128^t\le2^{(7/2)\ell+7}\)
prove (71), with room for the displayed constants. QED.

**Conditional interpretation.** Along any hypothetical unbounded
sequence of Brown indices satisfying the central-range restriction,
if the exceptional quotient obeys
\(\tau(r/L)=o(\log n)\), then, using A6.94,

\[
\boxed{
\ell\ge
\left(\frac{300}{331\log2}-o(1)\right)\log n.}          \tag{72}
\]

The same conclusion holds if there are no asymmetric tame gaps.
The condition \(\tau(r/L)=o(\log n)\) is a genuine additional
arithmetic hypothesis, not a fact established for factorial
squarefree kernels. The result sharpens the *description* of a
possible exceptional cycle; it does not rule one out.

### Theorem 13.3 (A6.109-W14): a final sharper rational coefficient

The coefficient \(43/400\) in (43)--(44) can be replaced by
\(537/5000\). Explicitly, for every nonsquare integer \(D>1\),

\[
\boxed{
\Lambda^2<
2^{9000\ell+7}U^{(5537/5000)\ell+6},}                \tag{73}
\]

and for \(a\ge2^{10000}\),

\[
\boxed{
\Lambda^2<
2^{4\ell+7}U^{(5537/5000)\ell+6}.}                   \tag{74}
\]

At a Brown index with maximal-order exponent \(h\),
the exact analogue of (45) holds with \(443/400\)
replaced by \(5537/5000\). For fixed \(h\), the
period lower bound becomes

\[
\ell\ge
\left(\frac{10000}{5537h\log2}-o(1)\right)\log n.
                                                                  \tag{75}
\]

Using A6.94 for an unrestricted hypothetical unbounded
Brown sequence,

\[
\boxed{\ell\ge
\left(\frac{5000}{5537\log2}-o(1)\right)\log n.}       \tag{76}
\]

This improves (47) by the exact factor \(11075/11074\).
The improvement is quantitative only and does not remove
the first gap toward classification.

**Proof.** Repeat the four-range proof of Theorem 11.1,
with the following precise changes. The first boundary
\(a^{169/250}\) and the middle thresholds
\(S=a^{7/50}\), \(K=a^{7/200}\) remain unchanged.
Move the upper boundary of Range III from
\(a^{713/1000}\) to \(a^{357/500}\).

The inequality (18) continues to hold throughout Range III.
The only new endpoint check is

\[
\frac{\alpha^3}{rS}\ge
\frac18a^{3-4(357/500)-7/50}
=\frac18a^{1/250}>1,
\]

which holds for \(a\ge2^{10000}\).
The bound \(\alpha>2S\) also continues to hold, with
more room than this inequality.

For \(0\le x\le1\), the scalar expression at \(y=0\)
in (56) is **strictly less than** \(537/5000\).
Indeed, after multiplying positive denominators,
the comparison is exactly

\[
899x^2-167x+8>0.                                    \tag{77}
\]

The discriminant is \(167^2-4(899)(8)=-879<0\).
For \(x\ge1\) the bound \(1/10<537/5000\)
still applies. The monotonicity in \(y\) is unchanged.
Thus the middle range has coefficient \(537/5000\).

Range II remains below \(1283/12000<537/5000\);
Range I remains below \(8/75<537/5000\).
In Range IV, now \(r>a^{357/500}\), and

\[
\rho>
\frac{357/500}{1+1/5000}
>\frac{713}{1000}>\frac23.
\]

The decreasing function in (57) is bounded by its
value at \(713/1000\), namely

\[
\frac{122262}{1139000}<\frac{537}{5000},
\]

where cross multiplication gives
\(611310000<611643000\). This proves (74)
with the same power-of-two and additive constants.
For \(a<2^{10000}\) the trivial
\(\Lambda^2<U^{2\ell}\) gives (73), since

\[
10002\left(2-\frac{5537}{5000}\right)
=\frac{10002\cdot4463}{5000}<9000.
\]

The Brown transfer follows exactly as in Section 8,
and only the eventual \(h\le2\) step invokes A6.94.
The ratio of the coefficients in (76) and (47) is

\[
\frac{5000\cdot443}{5537\cdot400}
=\frac{11075}{11074}.
\]
QED.

### Remaining mathematical target

The most promising next question is not another tiny optimization
of the rational constant. It is whether the divisor-lattice
multipliers \(d\mid r/L\) of Lemma 13.1 can support a **positive
proportion** of all visits of the *same principal reduced cycle*.

Proving that they cannot, or showing that intervening gaps must
pay an additional power of \(a\), would move beyond the
present one-dimensional density relaxation. A result on the
number of divisors of \(r/L\) without a relation to \(\ell\)
would not suffice: the quantifiers must be uniform over the
factorial squarefree kernels or retain an explicit additional
hypothesis. No such theorem is established here.

W12--W14 are pure mathematical written deductions pending independent
review. No experimental or formal verification was performed.


---

## 14. The exact limit of the scalar gap-count relaxation

The coefficient in (76) is already close to the best obtainable
from the particular **scalar** relaxation used in Sections 11--13.
This matters because pursuing further numerical changes in that
constant without using more arithmetic would not materially narrow
the problem.

### Proposition 14.1 (A6.109-W15): sharp scalar coefficient

Fix \(\delta=7/100\). Consider only the abstract constraints

\[
t=J+M+G,\quad
\ell\ge J+2M+3G+T_4,\quad
B\ge\max(0,(G-M-J)/2-T_4),                              \tag{78}
\]

with \(J=O(1)\), and the two scalar upper bounds for \(Z\)
appearing in (51). These constraints do **not** require the
complete-quotient recurrences, principal-class membership, or
integer realization of the boundary factors.

When \(J/\ell\to0\), the least possible uniform leading excess
coefficient for this relaxed model is

\[
\boxed{
\beta_{\mathrm{relax}}
 =\frac{451-2\sqrt{31390}}{900}.
}                                                       \tag{79}
\]

In particular,

\[
\frac{31}{300}
 <\beta_{\mathrm{relax}}
 <\frac{537}{5000}
 <\frac{43}{400}.                                       \tag{80}
\]

The last inequality in (80) is also the strict algebraic
certificate (77). The scalar gap between the final universal
coefficient and (79) is small but positive; it is not a
claim of actual continued-fraction optimality.

**Proof.** Set \(J=0\) at leading order. For \(G>0\)
put \(x=M/G\) and \(y=T_4/G\). The geometric mean of the
two scalar bounds, after the non-tame charge, gives

\[
f(x,y)=
\frac{(x+1)
 [1-(7/200)(1-x-2y)_+]}
 {(x+3)(2x+3+y)}.                                     \tag{81}
\]

As in the proof of (55), \(y=0\) maximizes this ratio.
For \(x\ge1\), \(f(x,0)\le1/10\).
For \(0\le x\le1\),

\[
f(x,0)=
\frac{7x^2+200x+193}
 {200(2x^2+9x+9)}.                                   \tag{82}
\]

Its derivative has the sign of
\(-337x^2-646x+63\). The unique maximum on
\([0,1]\) occurs at

\[
x_*=\frac{-323+2\sqrt{31390}}{337}\in(0,1).           \tag{83}
\]

To identify the maximum exactly, the quadratic
\[
(400b-7)x^2+(1800b-200)x+(1800b-193)
\]
must have a double zero at \(x_*\).
Its discriminant is zero exactly when

\[
90000b^2-90200b+8649=0.
\]
The smaller root, which has the required tangency in
\(x\in(0,1)\), is (79). Its value exceeds \(1/10\),
so the \(x\ge1\) branch does not dominate.

It remains to show that this optimum is not merely an artifact
of taking a weighted geometric mean where the two input bounds
cannot meet. For any \(x\in(0,1)\) choose the abstract residual
exponent

\[
\rho(x)=
\frac{x+2+(7/200)(1-x)}{x+3}.                         \tag{84}
\]

Then the two scalar exponents
\((1-\rho)(x+1)\) and
\(2\rho-1-(7/200)(1-x)\) are equal.
At \(x=x_*\) the value of \(\rho(x_*)\) belongs strictly
between \(169/250\) and \(357/500\):
indeed \(0<x_*<1/5\) gives
\(407/600<\rho(x_*)<\)
\( (11/5+7/200)/(16/5)\);
the lower fraction exceeds \(169/250\),
and the upper one is less than \(357/500\).
[These two coarse fractions are not needed for the main bound;
they merely place the scalar equality inside the central range.]

To see that the gap-count constraint itself is asymptotically
attainable *as a combinatorial model*, take long even cyclic
words of visit gaps with \(G\) length-three entries,
\(M/G\to x_*\) length-two entries, and \(J=T_4=0\).
Choose \((G+M)/2\) of the length-three gaps tame and
arrange them alternately with all the other gaps.
The remaining length-three gaps number \((G-M)/2\),
so the lower bound on \(B\) in (78) is attained
up to rounding. Assign the abstract non-tame cost
\(a^\delta\). Choosing (84) balances the two scalar
bounds. Therefore no smaller leading coefficient
can be deduced **solely** from (78) and these two bounds.

This construction is a formal weighted gap model, **not**
a construction of a squarefree \(D\), a continued-fraction
cycle, a factorial, or a Brown solution. It does not
satisfy or purport to satisfy the exact equations (16)--(17).
QED.

### Why the next lemma must be arithmetic

Proposition 14.1 isolates the point at which scalar
optimization stops being useful. The relaxed extremizer has
asymptotically alternating tame and non-tame gaps with
\(M/G\) close to (83), and a residual exponent near (84).
The exact return equations, the distinguished
principal reduced cycle, and the quotient-divisor budget
of Lemma 13.1 are absent from that model.

A meaningful next lemma would exclude this asymptotic
pattern **for actual reduced cycles**, for example by
showing that the multipliers \(d\mid r/L\) cannot support
the required tame-gap density while the intervening
gaps satisfy the reciprocal denominator transitions.
Without such a structural lemma, improvements in the
constant beyond (76) would remain minor and would not
approach Brocard classification.

This scalar-barrier result is an AI-written mathematical
deduction pending independent review. No numerical
experiment, enumeration or counterexample search was
used; the extremal formulas follow from differentiation,
quadratic algebra, and explicit cyclic-word construction.


---

## 15. Final continuation: an arithmetic improvement beyond the scalar barrier

**Status: AI-written mathematical deductions pending independent review.**
This section uses no Lean, numerical experiments, counterexample search,
or new analytic hypothesis. The main improvement is *structural*: a
non-tame three-step gap flanked on both sides by tame gaps must pay
more than the ordinary non-tame penalty. This defeats the alternating
abstract extremizer in Section 14 and sharpens the uniform coefficient.

### Theorem 15.1 (A6.109-W16): an improved cycle bound

For every nonsquare integer \(D>1\), with the definitions of Sections
1--2,

\[
\boxed{\Lambda^2<
2^{9000\ell+7}U^{(4429/4000)\ell+6}.}                  \tag{85}
\]

When \(a\ge2^{10000}\),

\[
\boxed{\Lambda^2<
2^{4\ell+7}U^{(4429/4000)\ell+6}.}                     \tag{86}
\]

These are unconditional statements about continued fractions. Their
coefficient \(429/4000\) *above* the baseline \(\ell\log U\) is strictly
smaller than the scalar-relaxation barrier (79).

Consequently a Brown index \(n\ge7\), written
\(n!=Ds^2\), \(m+\sqrt{n!}=\eta^h\), satisfies

\[
\boxed{
\ell>
\frac{h^{-1}\log(4n!)-6\log U-7\log2}
{(4429/4000)\log U+9000\log2}.}                        \tag{87}
\]

For \(a\ge2^{10000}\), replace \(9000\) by \(4\).
For every fixed \(h\), along Brown indices tending to infinity
with that exponent,

\[
\ell\ge
\left(\frac{8000}{4429h\log2}-o(1)\right)\log n.
                                                                  \tag{88}
\]

Using the existing project deduction A6.94, sufficiently
large Brown indices have \(h\in\{1,2\}\), hence

\[
\boxed{\ell\ge
\left(\frac{4000}{4429\log2}-o(1)\right)\log n.}        \tag{89}
\]

The quantifiers of (88)--(89) are those of (4)--(5):
in particular these are necessary conditions on any hypothetical
unbounded sequence; no such sequence is asserted to exist.

### Lemma 15.2 (A6.109-W17): a sandwiched gap has an extra charge

Assume \(a\ge2^{10000}\) and

\[
a^{169/250}\le r\le a^{357/500}.                       \tag{90}
\]

Define a *tame* three-step gap as in Section 4, with
\(K=a^{7/200}\), but choose \(S\) according to the range:

\[
 S=\begin{cases}
 a^{7/50},&r\le a^{713/1000},\\
 a^{143/1000},&r>a^{713/1000}.
 \end{cases}                                           \tag{91}
\]

All tame gaps share one rational parameter and one unordered
deficit pair and cannot be adjacent in the cyclic gap list,
provided \(\ell>6\). Every non-tame three-step gap contributes
at least \(a^{7/100}\) beyond the basic boundary inequality (13).
Every such non-tame gap whose **immediately preceding and
following** visit gaps are both tame contributes at least

\[
\boxed{a^{73/1000}}                                    \tag{92}
\]

instead. No claim is made that all non-tame gaps are sandwiched.

**Proof.** For either choice in (91), let
\[
\Delta=\frac{2aS^2}{r^2}+\frac{2S}{r}.
\]
In the lower range, \(\Delta<4a^{-9/125}\), and in the
upper range, \(\Delta<4a^{-7/50}\). Since
\(K=a^{7/200}\), these bounds give \(K^2\Delta<1\).
Also \(S^2<\sqrt a\le r\), so any gap with
both deficits at most \(S\) has

\[
\alpha'=\frac{2a-s'-v'}{r+s'v'}
      \ge\frac a{r+S^2}\ge\frac a{2r}.                  \tag{93}
\]

For the common tame parameter \(\alpha\), this implies
\(\alpha>2S\). Moreover
\[
\frac{\alpha^3}{Sr}\ge\frac{a^3}{8r^4S}.
\]
In the lower range the last expression is at least
\(a^{8/1000}/8>1\); in the upper range it is at least
\(a^{1/1000}/8>1\).
Thus Lemmas 4.1--4.2 apply. The large threshold
\(a\ge2^{10000}\) ensures every indicated strict inequality,
without a finite case check.

The ordinary extra charge is exactly the proof of (27):
a deficit above \(S\) contributes at least
\(\sqrt S\ge a^{7/100}\), while for two small
deficits \(k>K\) contributes \(k^2>K^2=a^{7/100}\).

Now take a non-tame three-step gap \(g\) lying between two
tame gaps. Let \(q'\) be its starting denominator and
\(u'\) its last interior denominator. The preceding tame
gap has end denominator \(q'=r/(dW)\), where
\(W=bv+c>\alpha\ge a/(2r)\), in the notation of Lemma
13.1. The following tame gap starts with a denominator
at least \(\alpha\). Since it is the ending visit of
\(g\), its incoming denominator is \(u'\) and their
product is \(r\). Therefore

\[
q',u'<\frac{2r^2}{a}.                                  \tag{94}
\]

Suppose that the first deficit \(s'\) of \(g\) exceeds
\(S\) but its second deficit \(v'\) is at most \(S\).
Its exact three-step equations give, with \(k'\ge1\),

\[
q'=k'\frac{r+s'(2a-s')}{r+s'v'}
 \ge\frac{as'}{r+s'v'}
 \ge\frac{aS}{r+S^2}
 \ge\frac{aS}{2r}.                                     \tag{95}
\]

The opposite strict inequality in (94) is impossible,
because \(a^2S>4r^3\). In both ranges this follows from

\[
\frac{a^2S}{r^3}\ge a^{1/1000}>4.
\]

The same argument, replacing \(q',s'\) by \(u',v'\),
excludes \(s'\le S<v'\). Therefore either **both**
deficits of \(g\) exceed \(S\), or **both** are at most
\(S\).

In the first case the unused factor \(\sqrt{s'v'}\)
from the proof of (27) exceeds \(S\), and hence exceeds
\(a^{73/1000}\).

In the second case, let \(\alpha'\) be the rational
parameter of \(g\). If \(\alpha'=\alpha\), the
identity
\(\alpha's'v'+s'+v'=2a-\alpha'r\), together with
\(\alpha>2S\), forces the same unordered deficit pair
as for the tame gaps (the second part of Lemma 4.1
does not depend on the size of \(k'\)).
The **proof** of Lemma 4.2 excludes adjacency for
these two gaps using their common parameter and
deficits; it never uses the bound \(k'\le K\) for
the second gap. Therefore \(\alpha'\ne\alpha\).

Both parameters lie in an interval of length \(\Delta\)
immediately below \(2a/r\). Since \(\alpha=A/k\)
with \(k\le K\) and \(\alpha'=A'/k'\), their
distinctness yields

\[
\frac1{Kk'}\le|\alpha-\alpha'|<\Delta,
\qquad k'>\frac1{K\Delta}.                             \tag{96}
\]

In the lower range,
\(k'>a^{37/1000}/4\), so
\(k'^2>a^{74/1000}/16>a^{73/1000}\).
The last inequality follows from
\(a^{1/1000}\ge2^{10}>16\).
In the upper range,
\(k'>a^{105/1000}/4\), giving an even stronger
inequality. The spare factor \(k'^2\) in (26) is
therefore at least (92). QED.

### Lemma 15.3 (A6.109-W18): a second-order gap-count inequality

Under Lemma 15.2, let \(T\) count tame three-step gaps,
\(B\) non-tame three-step gaps, and \(C\) **sandwiched**
non-tame three-step gaps. Use \(J,M,G,T_4,t,\ell\) as before.
Then

\[
T=G-T_4-B,\qquad t=J+M+G,\qquad T\le t/2,              \tag{97}
\]

and

\[
\boxed{C\ge
\max(0,\,2G-3B-2J-2M-4T_4).}                         \tag{98}
\]

Let \(\delta=7/100\), \(\epsilon=3/1000\), and
\(\widehat\delta=\delta+\epsilon=73/1000\).
Put

\[
B_0=\max\left(0,\frac{G-M}{2}-T_4\right).
\]

Then

\[
\boxed{\delta B+\epsilon C
 \ge\widehat\delta B_0-\frac{\widehat\delta}{2}J.}    \tag{99}
\]

**Proof.** The tame gaps are nonadjacent, so each tame
gap has two incidences with non-tame gaps. If \(U_0=t-T\)
counts all non-tame gaps, at least \(3T-t\) of these
gaps have two tame neighbors: otherwise the total
number of incidences would be less than \(2T\).
At most \(J+M+T_4\) of these are not three-step
gaps. This proves
\[
C\ge\max(0,3T-t-J-M-T_4),
\]
equivalent to (98).

The nonadjacency bound in (97) gives
\(B\ge B_0-J/2\). Put \(B'=B+J/2\ge B_0\).
For \(B_0>0\), (98) gives
\[
C\ge\max(0,4B_0-3B'-J/2).
\]
For \(B_0=0\), the same inequality is trivial
because its right side vanishes. Since
\(x\mapsto\max(0,x)\) is 1-Lipschitz,

\[
\delta B+\epsilon C\ge
\delta B'+\epsilon\max(0,4B_0-3B')
 -\frac{\delta+\epsilon}{2}J.
\]

For \(B'\ge B_0\), the function
\(\delta B'+\epsilon\max(0,4B_0-3B')\)
is nondecreasing: its slopes are
\(\delta-3\epsilon>0\) and \(\delta>0\).
Its value at \(B'=B_0\) is
\((\delta+\epsilon)B_0\). This proves
(99). QED.

### Proof of Theorem 15.1

First suppose \(a\ge2^{10000}\) and \(\ell>6\).
Outside the central residual range (90), the four-range
proof of Theorem 13.3 applies, now with the smaller
target coefficient \(\beta=429/4000\).

For \(r<a^{33/50}\), the excess is at most
\((8/75)\ell+O(1)\);
\[
8/75<429/4000.
\]

For \(a^{33/50}\le r<a^{169/250}\), the proof of
(53) gives at most
\((1283/12000)\ell+O(1)\);
\[
1283/12000<429/4000.
\]

For \(r>a^{357/500}\), set
\(\rho=\log r/\log U\).
Since \(U<4a\), the lower bound \(a\ge2^{10000}\)
gives

\[
\rho>\frac{3570}{5001}>\frac{3569}{5000}>\frac23.
\]

The decreasing rational expression from (57) is
therefore at most

\[
\frac{1529739}{14267500}<\frac{429}{4000}.          \tag{100}
\]

Indeed, the last strict inequality is the positive
integer comparison
\(6\,118\,956\,000<6\,120\,757\,500\).
The same power-of-two and \(J\) overheads
as in Section 11 fit (86).

It remains to prove the middle bound. Lemma 15.2
strengthens (27) to

\[
r^tH\ge (2a)^M
 \left(\frac a{r+\sqrt a}\right)^{2G}
 a^{\delta B+\epsilon C}.                             \tag{101}
\]

Arguing exactly as in (28)--(29), and using
\(\delta B+\epsilon C\le\widehat\delta G\), gives

\[
Z\le128^tU^E,\quad
E=\frac{t(J+G-\delta B-\epsilon C)}{t+2G}.             \tag{102}
\]

When \(G>0\), write \(t_0=M+G\) and
\(Q_0=G-\widehat\delta B_0\). Lemma 15.3 gives
\[
E\le\frac{tQ_0}{t+2G}
       +\left(1+\frac{\widehat\delta}{2}\right)J.
\]
Since \(0\le Q_0\le G\),
\[
\frac{d}{dz}\frac{zQ_0}{z+2G}
 =\frac{2GQ_0}{(z+2G)^2}\le\frac12.
\]
Consequently
\[
E\le
\frac{t_0(G-\widehat\delta B_0)}{t_0+2G}
+\left(\frac32+\frac{\widehat\delta}{2}\right)J.       \tag{103}
\]

Put \(x=M/G\), \(y=T_4/G\). The first term
divided by \(2M+3G+T_4\) is

\[
f(x,y)=
\frac{(x+1)[1-(73/2000)(1-x-2y)_+]}
     {(x+3)(2x+3+y)}.                                 \tag{104}
\]

For \(0\le x\le1\), the derivative in \(y\) is
negative before \(y=(1-x)/2\), and thereafter
the numerator is constant while the denominator
increases. Thus \(f(x,y)\le f(x,0)\).
When \(x\ge1\), \(f(x,y)\le1/10\).
For \(0\le x\le1\), we have

\[
f(x,0)=
\frac{73x^2+2000x+1927}
     {2000(2x^2+9x+9)}
<\frac{429}{4000},                                    \tag{105}
\]

since the last comparison is precisely
\[
712x^2-139x+7>0.
\]
Its discriminant is
\(139^2-4(712)(7)=-615<0\).
Therefore (103), \(J\le2\), and (10) imply

\[
E\le\frac{429}{4000}\ell+4.
\]

If \(G=0\) then \(E=J\le2\).
Since \(t\le\ell/2+1\), (102) implies (86),
with room in the additive \(+6\).

For \(\ell\le6\), the elementary inequality
\(\Lambda^2<U^{2\ell}\) is already stronger
than (86). Finally, for \(a<2^{10000}\),
\(U<2^{10002}\), and
\[
10002\left(2-\frac{4429}{4000}\right)
=\frac{10002\cdot3571}{4000}<9000.
\]
Thus (85) holds universally.

The Brown transfer uses
\(4n!<(m+\sqrt{n!})^2=\eta^{2h}
\le\Lambda^{2h}\)
and the factorial bounds (37)--(38), as before.
Only (89) invokes A6.94. QED.

### Why this is genuinely beyond Proposition 14.1

The relaxation of Section 14 requires the *same* penalty
\(\delta B\) for every non-tame gap. The new proof
uses **where those gaps occur** and the exact denominators
at either side. In the abstract alternating extremizer,
almost every non-tame three-step gap is sandwiched;
(92) therefore forces a strictly greater penalty.
The universal constant \(\beta=429/4000\) in
Theorem 15.1 is below the old scalar barrier (79).
For an exact comparison, note that
\(\sqrt{31390}<886/5\), because
\((886/5)^2=784996/25>31390\). Hence
\[
\beta_{\mathrm{relax}}
=\frac{451-2\sqrt{31390}}{900}
>\frac{451-1772/5}{900}
=\frac{483}{4500}
>\frac{429}{4000}.
\]
(The final inequality is
\(483\cdot4000>429\cdot4500\).)

The mechanism is not a pointwise exclusion of Brown
indices: it is a new **cycle-local** obstruction to
simultaneously saturating the scalar bound.

### Exact scope and next gap

The bounds (85)--(86) are unconditional cycle theorems,
the Brown formulas (87)--(88) retain their explicit \(h\),
and (89) inherits A6.94. No finite cutoff or further
Brown index is excluded. The first unproved arithmetic
step is to bound the density of longer chains in which
the non-tame gap is no longer sandwiched. The present
incidence estimate counts only length-three gaps with
tame neighbors on *both* sides; finer chains and
the divisor multipliers \(d\mid r/L\) remain available
for further structure. A proof of a uniform upper
period estimate incompatible with (89) is still missing.

This closes the pure-mathematical investigation at the
present evidence standard: formal or human verification
was not attempted, and every new assertion remains
an AI-written deduction pending review.


---

## 16. Final structural synthesis and research handoff

### Lemma 16.1 (A6.109-W19): reflected gap pairs and the divisor poset

For every nonsquare integer \(D>1\), the cycle reflection
(58) sends any gap between visits at indices \(i\) and
\(i+g\) to the reversed gap between visits at
\(1-i-g\) and \(1-i\). It reverses the ordered list
of interior deficits.

If \(\ell\) is even, every visit has a distinct
reflected visit, so \(t\) is even. The initial gap
from \(i=0\) to \(i=1\) has length one, and the other
reflection-invariant gap crosses the antipodal
axis. In particular \(J\ge1\), strengthening the
earlier \(J\le2\) to \(1\le J\le2\).

If a three-step gap is asymmetric (\(s\ne v\)),
its reflected gap is different, has the opposite
orientation, and has the **same multiplier** \(d\)
in the factorization \(q=d(bs+c)\),
\(u=d(bv+c)\). Thus, under the rational-rigidity
hypotheses of Lemma 13.1, the asymmetric tame
gap count is even and has the exact form

\[
T_{\mathrm{asym}}=2\#\{
d\mid r/L:\text{a tame oriented gap of multiplier }d
\text{ occurs}\}.                                    \tag{106}
\]

Here the set is over *distinct* positive integers
\(d\); for each \(d\), the reflected pair accounts
for exactly two occurrences.

Furthermore, if \(\ell>6\), there is no asymmetric
tame gap when \(r\) is either a prime power or a
squarefree integer with at most two distinct
prime factors.

**Proof.** From (58), the numerator at the
reflected index is unchanged, while the order
of the intervening positions reverses. When
\(\ell\) is even the equation
\(2i\equiv1\pmod\ell\) has no solution, so
no visit is fixed. The ordinary initial
quotients satisfy \(P_0=P_1=a\), whence
the gap \(0\to1\) is a length-one gap.
The elementary reflection of a cyclic ordered
set of an even number of vertices with no
fixed vertex has two fixed edges: to see this,
label its vertices modulo \(t\) so that
reflection is \(j\mapsto c-j\), with \(c\)
odd. It sends edge \(j\to j+1\) to
edge \(c-j-1\to c-j\), and
\(2j\equiv c-1\pmod t\) has exactly two
solutions. The initial edge is one of them.

For a three-step gap with
\(q=dV,\ u=dW\), where \(V=bs+c\),
\(W=bv+c\), the reflected starting
denominator is \(Q_{i+2}=u=dW\)
by (58). Its deficits are \((v,s)\),
so its multiplier equals the same \(d\).
Since \(s\ne v\), the gaps are distinct.
Conversely, for each multiplier and each
orientation there is at most one occurrence
in the least cycle (Lemma 13.1), proving
(106).

For the exclusion, \(\alpha=b/c>2S\)
and \(V,W>\alpha\); moreover
\[
\gcd(V,W)\mid(s-v),\qquad |s-v|<S.
\]
Thus \(V,W\) are **incomparable** proper
divisors of \(r\): if one divided the
other their gcd would be their smaller
member, greater than \(S\).
For a prime power, the positive divisors
form a chain, so no such pair exists.

Suppose instead that \(r\) is squarefree
with at most two distinct prime factors.
The one-prime case is again a chain.
In the two-prime case \(r=pq\), the only
incomparable proper positive divisors
are \(p\) and \(q\).
Consequently \(\{V,W\}=\{p,q\}\),
\(L=\operatorname{lcm}(V,W)=r\), and
the condition \(dL\mid r\) forces \(d=1\).
Thus
\[
Q_{i+3}=\frac r{dW}=V=Q_i,
\quad P_{i+3}=P_i=a.
\]
The reduced state repeats after three
steps, contradicting the least period
\(\ell>6\). QED.

The last assertion applies to asymmetric
**tame** gaps wherever their common
parameter is available; it is not a
classification of all three-step gaps
or of squarefree factorial residuals.

### What is actually proved

**Unconditional, pure continued-fraction mathematics:** Theorem
15.1 provides the universal bound (85), with the
stronger explicit version (86). Lemmas 15.2--15.3
give the exact transition obstruction, its
incidence count and the polynomial inequality
certifying the improved coefficient.
Lemma 16.1 additionally describes the
reflection-invariant divisor-lattice structure.

**Brocard-specific necessary conditions:**
For each hypothetical Brown solution,
the cycle bound implies (87).
The fixed-exponent form (88) follows
from the factorial/binomial estimates.
The uniform asymptotic (89) also uses
the existing A6.94 deduction that the
maximal-order exponent is eventually
one or two. In this range Proposition
12.1 identifies the maximal-order unit
with the actual period unit, and (67)--(68)
give exact factorial prime-power valuations
of its last continued-fraction denominator.

**Stronger results with explicit restrictions:**
The residual divisor results (39)--(40),
the central-range quotient budget
(69)--(72), and the prime-power or
small-squarefree-support exclusions
are only as strong as their stated
assumptions. They are not silently
converted into claims about all
factorial squarefree kernels.

### The first mathematical gap toward classification

A potential fourth Brown index can have an
isolated, very long continued-fraction period.
The present argument gives an increasingly
strong **lower** bound for that period.
It still supplies no conflicting upper bound.

To complete the Brocard conjecture along
this path one would need, for example,
a theorem proving that every sufficiently
large factorial squarefree kernel
\(D=\operatorname{sf}(n!)\) has a period
\[
\ell<
\left(\frac{4000}{4429\log2}-\varepsilon\right)\log n
\]
for some fixed \(\varepsilon>0\), **at any
Brown solution**, or another structural
contradiction that retains the exact
coefficient equations (67). This proposed
lemma is not proved; it is much stronger
than general known continued-fraction
period estimates and is not inferred
from density or probabilistic models.

A more local next lemma, with a plausible
route from the present work, would exclude
the sustained tame/non-tame chains in the
near-extremal residual range by combining
the denominator ratios of two consecutive
gaps with the divisor budget (69). The
sandwiched-gap argument has already
shown that their scalar cost cannot be
independent from one gap to the next.
The next step must control **longer
chains** and their global closure.

### Evidence, limitations and terminal state

This manuscript deliberately separates
the original A6.108--109 results,
the new pure-mathematical cycle lemmas,
the imported existing A6.94 eventual
exponent restriction, and unproved
next lemmas. All research claims here
are **AI-authored, pending independent
mathematical review**; no human review,
Lean verification, experimental
counterexample search, or numerical
enumeration is claimed for this
continuation. The standard Pell and
continued-fraction facts are supported
by [S1], [S3] and [S4]; the
\(3\bmod4\) prime interval input is
[S2]. The new inequalities and
return dynamics are proved in the
manuscript rather than attributed
to those external references.

The work remains on the reserved branch
research/web-A6.109, editing only
docs/research/web-A6.109.md. The main
branch, claim registry, and shared
indexes are untouched. No merge,
force-push, deletion, or additional
branch is intended. The final branch
tip, commit trailers, changed paths,
and competing reservations are checked
at handoff.

**Final scope:** a strengthened
necessary continued-fraction period
condition and a new obstruction
to scalar extremizers, not an
unconditional finiteness theorem
and not a solution of the
Brocard--Ramanujan conjecture.
