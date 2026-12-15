# Conditional bounds for arbitrary assignment targets

The only unproved hypothesis in each assertion is the stated integer abc bound.
No claim here verifies it. The setup is [A4.3](2026-12-11-assignment-lists.md) §1.
The argument below includes its own derivation of the collision conditions.

Use the hypothesis $\mathcal A(s,K)$ that positive coprime integers
$u+v=w$ satisfy

$$
w\le K\operatorname{rad}(uvw)^s,
$$

with $1<s\le2$, $K\ge1$, and put $\delta=(s-1)/s$.
Ordinary abc supplies such a $K$ for each fixed $s>1$ in this range,
without giving it numerically. For the numerical specializations we assume
the project's E1.43, exactly as stated in
[the hypothesis record](../../branches/E-conditional-abc.md), §E1.43.
This is the December 2026 announcement by Levent Alpöge and an unnamed
colleague, a hypothesis with no published proof in the project record.
Its parameter $j\ge0$ is an integer, and

$$
s=1+1/(j+1),\quad T_j=2^{12j+90},\quad M_j=2^{T_j},\quad K_j=2^{M_j}.
$$

## Maps and local conditions

Take $N=\prod_i F_i>1$, with integers $F_i>1$ pairwise coprime.
A binary word $y$ gives $b_y=\prod F_i^{y_i}$ and $a_y=N/b_y$.
Fix any positive $Q\mid N$, with $Q_i=\gcd(Q,F_i)$.
The difference map takes $b_y-a_y$ modulo $Q$.
The unit map $\Phi$ has coordinate $b_y$ on a zero bit and $-1/a_y$
on a one bit, modulo $Q_i$. Trivial coordinates are omitted. The extension to integer vectors is

$$
\Phi_i(y)=\prod_{j\ne i}F_j^{y_j}(-N/F_i)^{-y_i}\pmod{Q_i}.
$$

For any two distinct words in increasing $b$ order, let $G,B$ be the
gained and lost products. Let $U,V$ be the products where the words
are both one or both zero, respectively, and write $C=UV$.
Then $N=GBC$, $G>B$, and the two $(b,a)$ pairs are $(BU,GV)$
and $(GU,BV)$. Write $X'=\gcd(X,Q)$ for $X=G,B,C$.
In particular $G'B'C'=Q$.

* The difference collision is equivalent to
  $C'\mid G-B$ and $G'B'\mid U+V$.
  Indeed the signed difference of the two values is $(G-B)(U+V)$.
  The factors $C,G-B$ may share primes, but $C$ is coprime to $U+V$
  and $GB$ is coprime to $G-B$.
* The $\Phi$ collision is equivalent to

  $$C'\mid G-B,\quad G'\mid Y=1+CB^2,\quad B'\mid W=1+CG^2.$$

  On agreement rows the unit ratio gives $G/B\equiv1$. The gain
  rows compare $BU$ with $-1/(BV)$, and the loss rows compare
  $-1/(GV)$ with $GU$. Consequently

  $$G'B'\mid Z=1+C(G-B)^2.$$

Write $P=\operatorname{rad}(N)$ and $P_Q=\operatorname{rad}(Q)$.

## Every fixed positive power suffices under ordinary abc

Under $\mathcal A(s,K)$, any collision forces the appropriate inequality

$$
\begin{array}{ll}
 \text{difference:}& Q\le K^{2/s} P P_Q\thinspace(2N)^\delta,\\
 \Phi:& Q\le K^{3/s}P^2 P_Q\thinspace(4N^3)^\delta .
 \end{array}                                                     \tag{1}
$$

To see this, write $h=(G-B)/C'$. Apply $\mathcal A(s,K)$ to
$B+C'h=G$, using $\operatorname{rad}(B C'h G)\le \operatorname{rad}(B C' G) h$ and $h<G/C'$. This gives

$$
C'<K^{1/s}\operatorname{rad}(B C' G)G^\delta.
$$

For the difference, apply it also to $U+V=G'B'l$, with $l$ a positive
integer. The radical is at most $\operatorname{rad}(C G' B')l$, so

$$
G'B'\le K^{1/s}\operatorname{rad}(C G' B')(U+V)^\delta.
$$

Multiply and use $G(U+V)\le2GC\le2N$. The product of the radicals is
$P P_Q$ by coprimality of $G,B,C$.

For $\Phi$, apply it separately to $1+CB^2=Y$ and $1+CG^2=W$.
Bounding the radicals of $Y/G'$ and $W/B'$ by the quotients gives

$$
G'\le K^{1/s}\operatorname{rad}(C B G')Y^\delta,\qquad
 B'\le K^{1/s}\operatorname{rad}(C G B')W^\delta.
$$

Now the three radicals multiply to $P^2 P_Q$, and $G Y W\le4N^3$.

Thus on any sequence with $N\to\infty$ and $P=N^{o(1)}$, ordinary abc
implies that both maps are injective for all divisors $Q\ge N^\epsilon$
for all sufficiently large $N$, for any fixed $\epsilon>0$. Choose $s$
so that $3\delta<\epsilon$ and keep its constant fixed.

For $N=n!/4$, $n\ge4$, use $P\le4^n$ and $n!\ge(n/4)^n$ as in
the project's E1.22. The first bound also follows by induction on $n$.
For $n=2m$ every prime in $(m,2m]$ divides $\binom{2m}{m}\le4^m$.
For $n=2m+1$ every prime in $(m+1,2m+1]$ divides
$\binom{2m+1}{m}\le 4^m$, since the two equal central terms have
sum at most $2^{2m+1}$. These steps start at $n=1,2$.
The factorial bound follows by integrating $\log x$ from 1 to $n$.
In particular $P=N^{o(1)}$.

This includes checking only the full prime powers through $y=\lfloor n^\alpha\rfloor$ for any fixed $0<\alpha\le1$. In fact partition $n$
into $k=\lceil n/y\rceil\le3n^{1-\alpha}$ positive summands of size at
most $y$. Their factorial product divides $n!$ and is at least $n!/k^n$
since the multinomial coefficient is at most $k^n$. The product has
no prime above $y$, so it is at most $4Q$. Hence

$$
\log_2 Q\ge \log_2 N-n\log_2 k
 \ge \alpha n\log_2 n-4n-2.
$$

With E1.43 at any fixed $j$ satisfying $3/(j+2)<\alpha$, a collision
of either kind for this choice of $Q$ therefore requires

$$
n\big((\alpha-3/(j+2))\log_2 n-10\big)\le3M_j+3.                \tag{2}
$$

Indeed $P_Q\le P\le4^n$, $N\le n^n$, $\delta=1/(j+2)\le1/2$ and
the second bound in (1) dominates the first. The case $y=1$ allows
$Q=1$ and the same estimates.

## A sharper bound for any full unit collision

For $Q=N$ under $\mathcal A(s,K)$, a $\Phi$ collision requires

$$
N^{2-s}<(K P^s)^2.                                           \tag{3}
$$

In particular $s=3/2$ gives $N<K^4 P^6$, an obstruction to every
nonzero ternary kernel vector. A ternary vector is a difference of two
binary words and $\Phi$ extends multiplicatively to integer vectors.

Indeed write $Y=G E$ and $Z=G B t$, and now $h=(G-B)/C$.
The radical for $1+CB^2=Y$ is at most $P E$, and that for
$1+C^3 h^2=Z$ is at most $P h t$. Applying $\mathcal A(s,K)$ gives

$$
G^s\le K P^s Y^{s-1},\qquad (GB)^s\le K P^s h^s Z^{s-1}.
$$

We have $Y\ge G$, so $Y(G-B)\le (Y-1)G=CB^2 G$.
Also $Z<CG^2$ since $CB(2G-B)>1$.
Consequently

$$
h^s(YZ)^{s-1}
 = C^{-s}(G-B)\big((G-B)YZ\big)^{s-1}
 < G^{3s-2}B^{2s-2} C^{s-2}.
$$

Substitution in the product gives (3).

## Slope two already bounds triples

Suppose $\mathcal A(2,K)$ and write $R=K P^2$. If three distinct
words collide for $\Phi$, let $D$ be the product on blocks where all
three agree. Then

$$
\begin{array}{ll}
 Q=N:& N^8 D^{45}< R^{34},\\
 Q\mid N:& N^8<2^5 R^{34}(N/Q)^{28}.
 \end{array}                                                     \tag{4}
$$

Thus the full system has fibers of size at most two once $N^{4/17}\ge R$.
Even the partial system has size at most two once
$Q\ge 2^{5/28}R^{17/14} N^{5/7}$.

Order the words by increasing $b$ and index pair quantities by $ij$.
For a single pair put

$$
H=C^2/G,\quad L=G^2/(CB^2),\quad
 \gamma=C/C',\quad \lambda=G/G'.
$$

The preceding abc applications to $G=B+C'h$ and $Y=1+CB^2$ yield

$$
H\le R\gamma^2(1-B/G)^2,\qquad
 L\le R\lambda^2\frac{Y}{Y-1}.
$$

The last ratio is at most two, and in the full case at most
$(1-B/G)^{-1}$ since $Y\ge G$.

Counting the eight possible binary columns gives

$$
C_{12} C_{23}=ND^2/C_{13},\qquad
 G_{12}G_{23}=G_{13}C_{13}/D.
$$

For the first identity an all-equal column appears twice, a column
with opposite endpoints once, and a column with equal endpoints but
different middle bit zero times. For the second, a rise from first
to last or a middle bit different from equal endpoints gives one rise
in the two adjacent comparisons. The other columns give none.
Substitution yields

$$
H_{13}^{11}(H_{12}H_{23})^9 L_{13}^5=N^8 D^{45}.
$$

For $Q=N$ the endpoint ratio in the $L$ bound is absorbed by the
factor $(1-B_{13}/G_{13})^{22}$ from $H_{13}$, proving the first
line of (4) with strict inequality.

In general $H<R\gamma^2$ and $L\le2R\lambda^2$. Thus

$$
N^8 D^{45}<2^5 R^{34}
 \gamma_{13}^{22}(\gamma_{12}\gamma_{23})^{18}\lambda_{13}^{10}.
$$

For each block $F_i$, its omitted factor $F_i/Q_i$ has exponent
58 on the right in an all-equal column, 28 in 001 or 011, 18 in 100
or 110, and 22 in 010 or 101. Dividing by $D^{45}$ reduces the
all-equal exponent to at most 13, proving the second line of (4).

## Explicit factorial specializations

For $n\ge4$, $N=n!/4$, (3) and (4) give the following bounds for
full $\Phi$ fibers.

* Under E1.43 at $j=1$, any pair requires

  $$n<(4M_1+2)/(T_1-114).$$

  In fact $N<K_1^4 P^6$ gives $n(\log_2 n-14)<4M_1+2$.
  If $n\ge4M_1/T_1$ use $\log_2 n\ge T_1-100$. Otherwise the
  claimed bound is automatic.
* Under E1.43 at $j=0$, any triple requires

  $$n<(17M_0/4+2)/(T_0-107).$$

  Indeed $N^8<R^{34}$ gives $n(\log_2 n-19)<17M_0/4+2$.
  If $n\ge4M_0/T_0$ use $\log_2 n\ge T_0-88$. Smaller $n$
  already satisfy the bound.

These constants are very large. In particular the $j=1$ pair estimate
does not improve the project's $j=0$ cutoff for Brocard indices.
