# An unconditional height bound with unrestricted opposite support

Let $X=2^i3^j$ with positive integer exponents, write $h=\log X$,
and let $Y=X\pm1$ be $n$-smooth. With $L=\log n$, along
any sequence with $n\to\infty$ the final bound in Section 5 is
**40 log 2**. First we prove the intermediate estimate

$$
                  \limsup \frac{hL^2}{n^2}\le 200\log 2.          \tag{1}
$$

There is **no restriction on the number of primes of $Y$**.
No prescribed lower depths are needed. This is an asymptotic result.
It supplies neither a numerical starting index nor a contradiction at
a height linear in $n$. The coefficient uses only an elementary
primorial upper bound and has not been optimized.

## 1. An individual prime estimate

It suffices to treat $h\ge1.24n$, since smaller heights contribute
a vanishing ratio in (1). Set
$$
             f=\min(h/n,n),\qquad w=h/f\ge n,\qquad b=1/100.
$$
We show that for all sufficiently large indices and every prime
$5\le p\le n$,
$$
                   W\log p<(h-1)/(bfL),\qquad W=v_p(Y).          \tag{2}
$$
Suppose (2) fails. Use the notation of the
[weighted argument, Section 3](T4-growing-support.md), with
$e=\lfloor L/\log p\rfloor$, $L/2<\lambda=e\log p\le L$,
and $A,B$ the logs of the two bases in the order used for that prime.
Remove the common power $p^a$ of the exponents, so the resulting
product $Z=u^I v^J$ is a signed unit congruent to $\pm1$
modulo $p^{W-a}$, with $p\nmid J$. Put

$$
 D_0=\left\lfloor\frac{(h-1)/(bfL)-\log(2h)}{\log p}\right\rfloor,
 \qquad P=D_0\log p,
 \qquad M=g\left\lceil\frac{w}{gL^2}\right\rceil ,
$$
where $g$ is the signed subgroup order from the
[local lemma](T4-pure-determinant.md). As there, $W-a\ge D_0\ge e$,
$P=(1+o(1))w/(bL)$, and $w/L^2\le M\le\max(2w/L^2,\exp(\lambda)/2)$.
These estimates remain uniform since $h=wf$ and $1\le f\le n$.
In particular
$$
            P\lambda/M\ge (1-o(1))\,2/b.
$$
When $M\le2w/L^2$ this ratio grows without bound. Otherwise use
$\lambda\exp(-\lambda)\ge L\exp(-L)$ and $w\ge n$.

## 2. Six families of rows

Use the signed lattice with $M\mid Jr-Is$ of index at most $M$.
Take
$$
       R=P/25,\qquad K=\lfloor P/(6\lambda)\rfloor,
       \qquad N=6K=(1+o(1))P/\lambda.
$$
Inside $\rho(r,s)=\max(|Ar|,|Bs|,|Ar+Bs|)\le R$ there are at
least $3(R-1)^2/(AB)$ integer points, by rounding. Some coset
contains at least $N$ of them because
$$
      \frac{3(R-1)^2}{ABMN}\ge (1-o(1))\frac{6}{625 b AB}>1
$$
using $AB<0.694\cdot1.099$. Choose $N$ of them as $E$.
There is a nonzero lattice vector $d$ of length $O(\sqrt M)$.
Take $F=\bigcup_{j=0}^5(E+jd)$, whose points have
$\rho\le R'=R+O(\sqrt M)=(1/25+o(1))P$.

Define $x,y$ on $F$ as in Section 3 of the local lemma, with
one common anchor minimizing $Jr-Is$. That argument applies because
$g\mid M$, $W-a\ge D_0$, and $2R'+\log2<P$. Thus the
$x$'s are distinct nonnegative integers, $U=\max_F x$ satisfies
$U\le 2R'h/(ABM)$, and
$y\equiv y_0(1+c)^x\pmod{p^{D_0}}$ with $p^e\mid c$.
Translation by $d$ adds a fixed integer to $x$ and multiplies
$y$ by a fixed signed rational $v_*$ of absolute value different
from 1, by unique factorization and the sign convention.

Use rows $\binom{x}{k} y^l$ with $0\le k<K, 0\le l<6$.
They have rank $N$. Indeed a dependence gives polynomials
$Q_l$ of degrees below $K$, not all zero, with
$\sum_l Q_l(x)y^l=0$ on $F$. For the nonzero polynomials select
as many translations $j$ as there are such polynomials so that the
matrix $(v_*^{jl})_{j,l}$ is nonsingular. Such a selection exists
by the six distinct powers of $v_*$ and Vandermonde invertibility.
If the shift in $x$ is $s$, the polynomial determinant of
$(v_*^{jl}Q_l(X'+js))_{j,l}$ has nonzero leading coefficient
and degree at most $6(K-1)<N$. It vanishes at the $N$ abscissae
of $E$, since each corresponding vector $(y^l)_l$ is in its
kernel. This contradiction proves the rank claim.

## 3. Two bounds on the same minor

Choose a nonzero minor of order $N$. For a point $(r,s)$ use
$q=u^{\max(-r,0)}v^{\max(-s,0)}$ and multiply its column by
$q^5$. Both $q$ and $|qy|$ are at most $\exp R'$, and
$q$ is prime to $p$. The resulting determinant $\Delta$
is a nonzero integer.

For the valuation use the original rows. A main row equals
$\binom{x}{k}((1+c)^l)^x y_0^l$ and the error row has valuation
at least $D_0$. As in the [mixed determinant proof](T4-mixed-determinant.md),
the coefficients after binomial expansion with index $m$ have
valuation at least $em$, and the resulting binomial rows have
indices at most $k+m$. In a nonzero term with $t$ errors the
remaining $N-t$ binomial rows have distinct indices. Consequently
$$
 \begin{aligned}
 \log|\Delta|
 &\ge \min_{0\le t\le N}\left[tP+\frac\lambda2\{(N-t)(N-t-1)-N(K-1)\}\right]\\
 &\ge NP-P^2/(2\lambda)-\lambda NK/2
   =(5/12+o(1))NP .
 \end{aligned}
$$
The first bound holds termwise for the logarithm of the corresponding
power of $p$, with the minimum over $t$ understood for the sum.
The second drops $\lambda t/2$ and completes the square in $N-t$.

For the upper bound every cleared column power has size at most
$\exp(5R')$. The inequality
$\log\binom{x}{k}\le k\log(U/K)+K$ for nonzero entries follows
from $k!\ge(k/\exp(1))^k$, as in the mixed proof. Now
$U/K=O(h\lambda/M)=O(fL^3)$, so $\log(U/K)\le L+O(\log L)$.
Also $\log N=o(P)$ uniformly since $P\asymp w/L$ and $w\ge n$.
Therefore
$$
 \begin{aligned}
 \log|\Delta|
 &\le N\log N+5NR'+NK+N(K-1)\log(U/K)/2\\
 &\le (1/5+1/6+o(1))NP .
 \end{aligned}
$$
Here $K/P\le1/(6\lambda)$ and $L/\lambda<2$.
The gap is $5/12-1/5-1/6=1/20>0$, proving (2).

## 4. From individual primes to a height bound

Since $Y$ is coprime to 6 and $\log Y>h-1$, (2) implies
$bfL<\omega(Y)\le\pi(n)$. The elementary primorial inequality
$\prod_{p\le n}p\le4^n$, proved in
[the logarithm note](T4-logarithm-bounds.md), gives
$$
 \pi(n)\le n/L^2 + n\log4/(L-2\log L)
          =(2\log 2+o(1))n/L
$$
by separating primes through $n/L^2$. Thus $f=n$ is impossible
for large indices, leaving $f=h/n$. Substitution gives (1).
The argument is unconditional and still permits heights considerably
above the factorial-depth minimum. In particular it does not rule
out all smooth neighbours of $2^i3^j$.

## 5. Sharpening the constant for the primes that dominate the count

The preceding proof gives an improved conclusion with one further
choice of parameters. For $p>n/L^2$, $\lambda=\log p$ and
$\lambda/L\to1$ uniformly. Repeat Sections 1–3 for these primes
with $b=1/20$ and the following changes.

* Use $R=0.081P$, $K=\lfloor P/(3\lambda)\rfloor$, $N=3K$.
  The ratio of available points to required points after averaging is
  at least $(1-o(1))6(0.081)^2/(bAB)>1$, since
  $6(0.081)^2>0.05\cdot0.694\cdot1.099$.
* Use the three translates numbered 0, 1, 2, the three families
  $l=0,1,2$ and the clearing power $q^2$. Separation holds
  because $2R'/P\to0.162<1$. The same polynomial argument has
  degree at most $3(K-1)<N$.
* The lower bound now has coefficient $1-1/2-1/6=1/3$ on
  $NP$. The upper coefficient is $0.162+1/6$, since
  $K/P\sim1/(3L)$ and the column powers cost at most
  $2R'$ per column. The strict gap is $7/1500$.

Consequently each such prime contributes less than
$20(h-1)/(fL)$ to $\log Y$. For the at most $n/L^2$
smaller primes use the bound $100(h-1)/(fL)$ of Section 1.
Summing and applying the same elementary prime count yields
$$
 fL<100n/L^2+20\pi(n)\le(40\log2+o(1))n/L.
$$
Thus our final bound is
$$
             \boxed{\displaystyle\limsup
                    \frac{h(\log n)^2}{n^2}\le40\log 2}.
$$
The two constants in this note differ because the first argument
bounds the contribution of every prime uniformly, while this last
step only needs the improved bound for the larger primes.
