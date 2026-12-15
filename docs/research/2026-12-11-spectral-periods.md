# A spectral bound for near returns on the modular surface

Let $n\ge4$, $F_n=n!$, $N_n=F_n/4$, and use natural logarithms. We will count **individual** near returns of the oriented semicircle joining $-\sqrt{F_n}$ and $\sqrt{F_n}$ in the modular surface. The bound also applies to the distinct rational roots and primitive splits that give rise to it. It is unconditional and does not assume equidistribution of these orbits.

## 1. Statement

For fixed real $b,\nu$ put, for large $n$,

$$
B(n)=\log\log n+\nu\log\log\log n+b,\qquad
 R(X)=\log X\thinspace(\log\log X)^{\nu-1}.
$$

Take any fixed finite caps at the omitted initial indices. Let $D(X)$ count the **distinct positive rational numbers** $u/v$ with $u<v$ coprime positive integers that occur for some $4\le n\le X$ with

$$
N_n\mid uv,\qquad
 \frac{uv}{N_n}(v-u)^2\le\exp(n B(n)).
 \tag{1}
$$

With $\gamma$ Euler's constant, we have

$$
\limsup_{X\to\infty}\frac{\log(1+D(X))}{R(X)}
 \le .612\thinspace e^{\gamma+b}.
 \tag{2}
$$

There is a second version. If the right side in (1) is $N_n^\theta$ for a fixed $0<\theta<1$, the corresponding upper bound on $\log(1+D(X))/(X^\theta/\log X)$ is $.612\thinspace e^{\gamma-\theta}/\theta$ in the limsup.

Consequences of (2) with the **same coefficients** are as follows.

* Take $uv=N_n$. The bound counts all unordered coprime splits with gap at most $\exp(nB(n)/2)$ with their indices, since the reduced fraction determines the index.
* Take $v-u=1$. The bound counts the distinct $m>1$ with $m^2-1=Qn!$ for positive integers $m,Q$ and $1\le Q\le\exp(nB(n))$ by $m=u+v$. It counts pairs $(n,m)$ as well if $\gcd(Q,n!)=1$, or if $Q$ is a square. Indeed a given $m$ occurs at most twice in either restricted set. For the first, $i<j$ with $j\ge i+2$ would give an even multiplier at $i$. For the second, $j!/i!$ would be a rational square and hence an integer square. This contradicts P. Erdős and J. L. Selfridge, [*The product of consecutive integers is never a power*](https://users.renyi.hu/~p_erdos/1975-46.pdf#page=1), Illinois J. Math. 19 (1975), 292–301, Theorem 1, [DOI](https://doi.org/10.1215/ijm/1256050816). No bounded multiplicity for general multipliers is asserted.
* In particular it counts indices whose **primitive period** $\ell_n$ in §2 satisfies $\ell_n\le\log(4n!)+nB(n)$. For $\nu=1$ and $.612 e^{\gamma+b}<1$ the count is $O(X^{1-\eta})$ for some $\eta>0$. Thus at density one the first period exceeds the hypothetical coefficient-one reference length $2\operatorname{arsinh}\sqrt{F_n}$ by at least $nB(n)-o(1)$ for those fixed parameters. This neither removes an exceptional index nor decides the Brown equation.

For comparison, W4.13 and the earlier proposed estimates W4.15–16 and H5 variable-gap manuscript GP4 use $\log 2$ in place of $.612$ for the separate problems by fixing all signs up to a prime cutoff. This improves that constant, allows the two costs to be combined, and resolves multiplicity for the square-multiplier family. It gives no improvement to the cubic-log Brown count.

## 2. A primitive excursion

Here $F=F_n$ is nonsquare, for example by a prime strictly between $n/2$ and $n$ inclusive at the upper end by Bertrand's postulate. The oriented stabilizer in $\operatorname{PSL} _ 2(\mathbb Z)$ of the two indicated endpoints consists of matrices

$$
\begin{pmatrix}a&Fc\cr c&a\end{pmatrix},
 \qquad a^2-Fc^2=1,
$$

by substituting both fixed points. Choose the sign and direction with $a>0$, $c>0$ for nontrivial positive translation. A solution exists by the elementary Pell argument. The pigeonhole principle gives infinitely many $x,y>0$ with $|x-y\sqrt F|\le1/y$ by approximating the irrational number $\sqrt F$ to error $1/K$ in $y\sqrt F$ with $1\le y\le K$. Pass to infinitely many with the same nonzero bounded $d=x^2-Fy^2$ and residues of both coordinates modulo $|d|$. The ratio of any two corresponding $x+y\sqrt F$ is integral in $\mathbb Z[\sqrt F]$ by conjugate multiplication and has norm one. Choose the ratio greater than one.

The eigenvalues are $a\pm c\sqrt F$. Conjugate the oriented axis to the vertical line, where the translation acts by dilation by $(a+c\sqrt F)^2$ in the positive direction. In the metric $|dz|/\operatorname{Im}z$ its length is

$$
2\log(a+c\sqrt F)=2\operatorname{arsinh}(c\sqrt F).
$$

The least positive length is a primitive period of the lifted unit tangent in the quotient and generates all periods by division with remainder. The axis has primitive quadratic form $[1,0,-F]$ of discriminant $4F$ and the order $\mathbb Z[\sqrt F]$ has this discriminant. One must not replace its generator by the generator in the maximal order. If $F+1$ is square, $c=1$ realizes that least length, and conversely. Every other index has $c\ge2$. The period is at least $\log(4Fc^2)$, proving the application of (2).

At fixed height $Y>1$ the interval of the original lift above $Y$ has length $2\operatorname{arcosh}(\sqrt F/Y)$ for $F>Y^2$, by parametrizing the semicircle by $\sqrt F(\tanh t+i/\cosh t)$. This interval is shorter than one period and stays in the cusp. At a Brown index its complement in the period has length $2\log Y+o(1)$. Therefore a sequence of such indices would spend asymptotically all its time above any fixed $Y$. No conclusion about a particular orbit follows from a full-packet average.

## 3. A weighted binary bound

Use the following version of the first linear programming method for codes, adapted to a weighted cube and preceded by a restriction of some signs. For the ordinary unweighted spectral comparison at relative distance at most one half see M. Navon and A. Samorodnitsky, [*Linear programming bounds for codes via a covering argument*](https://arxiv.org/pdf/math/0702425#page=2), Discrete Comput. Geom. 41 (2009), 199–207, Proposition 1.1 and Lemma 1.4. We give the argument needed here.

Let $w_p>0$ be finitely many weights, $W=\sum w_p$ and $x$ range over a set $C$ of sign vectors with

$$
\ell(xy)=\sum_p w_p x_p y_p\le D<W\qquad(x\ne y).
$$

Products of vectors are coordinatewise. Suppose that on a subset of coordinates $I$, some unit vector $e$ satisfies

$$
\left\langle (\sqrt{w_p} x_p) _ {p\in I},e\right\rangle\ge\sqrt A\ge0
 \quad(x\in C).
$$

On the complementary coordinates consider a nonempty family $\mathcal B$ of subsets. Let $\lambda$ be the greatest eigenvalue of the induced adjacency matrix, with weight $w_p$ for toggling membership of $p$. Then

$$
(A+\lambda-D)|C|\le (W-D)|\mathcal B|.
 \tag{3}
$$

To prove this choose a nonnegative unit eigenvector $f$ for $\lambda$ by maximizing the Rayleigh quotient and taking absolute values. Extend by zero to the full complementary cube. Put $K(z)=(\sum_S f(S)\prod_{p\in S}z_p)^2$. In the multilinear expansion on signs the coefficients of $K$ are nonnegative and its constant coefficient is 1. For the weighted sum $\ell_{I^c}$ over complementary coordinates, the polynomial $(\ell_{I^c}-\lambda)K$ has nonnegative coefficients as well. Indeed multiplying the unsquared sum by $\ell_{I^c}$ toggles a coordinate in each monomial, so after subtracting $\lambda$ times that sum every coefficient is zero on $\mathcal B$ and nonnegative elsewhere. Multiply by the unsquared sum one more time. Summing any monomial at $xy$ over pairs gives a square. Consequently

$$
\sum_{x,y\in C}\ell_{I^c}(xy)K(xy)\ge\lambda\sum_{x,y\in C} K(xy),\qquad
 \sum_{x,y\in C}K(xy)\ge |C|^2.
$$

The corresponding bound for $I$ with $A$ in place of $\lambda$ follows by splitting the vectors into their projection on $e$ and the orthogonal remainder. The remainder contributes nonnegatively to the sum by the same squares argument, while the projections contribute at least $A$ times the sum since $K\ge0$ pointwise. Only diagonal pairs can contribute positively to $(\ell-D)K$, with $K(1)\le|\mathcal B|$. This proves (3) when $A+\lambda>D$, the other case being automatic.

## 4. Paying different prices for different bands

Fix a large anchor $N$. Put $w_p=v_p(N!/4)\log p/N$ and $W=\sum_{p\le N}w_p\sim\log N$. Take $Y\to\infty$ with $Y\le N^{1-\xi}$ for fixed $\xi>0$. For fixed $0<a<c$,

$$
\sum_{p\le aY} w_p=\log Y+\log a-\gamma+o(1),\qquad
 d_{a,c}:=\operatorname{card}\lbrace p:aY<p\le cY\rbrace\sim(c-a)Y/\log Y.
 \tag{4}
$$

Use Legendre's formula with total error $O((1+\pi(aY)\log N)/N)=o(1)$, then add $\sum_{p\le aY}\log p/(p(p-1))$ to the weighted prime sum. See C. Axler, [*Effective estimates for some functions defined over primes*](https://math.colgate.edu/~integers/y34/y34.pdf#page=5), Integers 24 (2024), A34, [DOI](https://doi.org/10.5281/zenodo.10943995), equations (18), (19) and the intervening Landau estimate, and [DLMF 27.2.3](https://dlmf.nist.gov/27.2.E3) for the prime number theorem. Thus a band $(aY,cY]$ has weight $\log(c/a)+o(1)$, maximum individual weight $o(1)$.

Use $H(t)=-t\log t-(1-t)\log(1-t)$, with $H(0)=0$. Start by making all signs through $.75Y$ agree by restriction, costing at most $\exp((.75\log2+o(1))Y/\log Y)$ in lost count. For each of the following fixed bands, take the indicated operation with $0<t<1/2$.

* **Restriction.** Choose a fixed target word on that band. Keep the rows differing from it in exactly $\lfloor td_{a,c}\rfloor$ coordinates with total differing weight at most $t\log(c/a)+o(1)$. For a uniform random target and any one row the conditional differing set at the indicated size is a uniform subset. The weight variance is at most the sum of the squared weights by nonpositive correlations of sampling without replacement. This tends to zero, so a tolerance tending to zero sufficiently slowly retains proportion $1-o(1)$ conditionally. By averaging, a target retains at least $\exp(-((c-a)(\log2-H(t))+o(1))Y/\log Y)$ of the rows by the binomial coefficient estimate. The scalar projection on the normalized target with entries proportional to $\sqrt{w_p}$ is at least $(1-2t)\sqrt{\log(c/a)}-o(1)$. The contribution to $A$ is $(1-2t)^2\log(c/a)+o(1)$.
* **Spectral.** Use subsets in a shell of cardinalities within $d_{a,c}^{2/3}$ of $td_{a,c}$. Its size is at most $\exp(((c-a)H(t)+o(1))Y/\log Y)$. For the product unit vector with entries $\sqrt{1-t}$ for absence and $\sqrt t$ for presence in each coordinate, the full Rayleigh quotient is $2\sqrt{t(1-t)}$ times the band weight. Restricting to the shell loses $o(1)$ in this quotient since the squared vector is a Bernoulli product with $o(1)$ mass outside by the variance bound, and the adjacency norm is at most the bounded band weight. Thus this band gives at least $2\sqrt{t(1-t)}\log(c/a)+o(1)$ toward $\lambda$.

Combine the lower scalar bounds on the disjoint restricted groups, including the fixed prefix, by choosing the unit vector proportional to their concatenated unit directions weighted by their respective bounds. Then the squared bounds add. Take the Cartesian product of the spectral shells, with the remaining coordinates fixed absent. Using a product test vector adds the Rayleigh quotients. The binomial estimates used above follow by $\log(k!)=k\log k-k+O(\log(k+1))$.

Write $a_0=.75$, and for each row below let $a$ be the preceding endpoint and $c$ the indicated endpoint. Write $(b_i,r_i)=((1-2t)^2,\log2-H(t))$ for a restriction and $(2\sqrt{t(1-t)},H(t))$ for a spectral band. Then

$$
J=\log a_0+\sum b_i\log(c/a),\quad
 E=a_0\log2+\sum(c-a)r_i,\qquad
 A+\lambda\ge\log Y-\gamma+J+o(1).
$$

The total loss from restriction multiplied by $|\mathcal B|$ is at most $\exp((E+o(1))Y/\log Y)$.

| Operation | Successive right endpoints | Corresponding parameters $t$ |
|---|---|---|
| Restriction | 1, 1.25 | .011, .035 |
| Spectral | 1.5, 1.75, 2, 2.5, 3 | .056, .028, .016, .0085, .0045 |
| Spectral | 4, 5, 7, 10, 15 | .002, .001, .0005, .0002, .000079 |
| Spectral | 20, 30, 50, 100, 200 | .000032, .000013, .000004, .000001, .0000002 |

These rational parameters give $J>.4964$, $E<1.0051$, $E e^{-J}<.612$. For a rational check of these loose inequalities, bound roots by flooring at 12 decimal places and adding $10^{-12}$ for the upper bound. Scale every logarithm argument by powers of two to $[1,2]$, then use 20 terms in $2\sum_{j\ge0} z^{2j+1}/(2j+1)$ for $z=(x-1)/(x+1)$ and bound the tail by $2z^{41}/(41(1-z^2))$. For the last comparison use $e^{.4964}>\sum_{j=0}^6 .4964^j/j!$.

## 5. From fractions to periods

In the integer window $N\le n\le N+\lfloor\epsilon N/\log N\rfloor$, $\epsilon>0$ fixed, assign one witnessing $n$ in the window to each distinct reduced fraction. For the blocks of $N!/4$, put a positive sign when the block divides $u$, negative when it divides $v$. The product of agreeing blocks divides the nonzero integer $uv'-u'v$ for any distinct fractions. To avoid combining a large height in one row with a large gap in another, first partition rows by $\lfloor\log(g)/(\epsilon N)\rfloor$, $g=v-u$. This costs $O_\epsilon(1+\log N)$ groups even for the larger power cap. Within a group,

$$
|uv'-u'v|\le \max(ug',u'g)
 \le e^{\epsilon N}\max(ug,u'g').
$$

Here $u g\le\sqrt{uv}\thinspace g\le\sqrt{N_n}\exp(nB(n)/2)$ by (1). Thus the signed inner product of distinct rows, twice the weight of agreeing blocks minus $W$, is at most

$$
D=B(N)+3\epsilon+o(1).
$$

Indeed $\log(N_n/N_N)/N\le\epsilon+o(1)$ and $nB(n)/N=B(N)+o(1)$ throughout this window. This also ensures distinct sign vectors within each group since $D<W$.

Take $Y=\exp(B(N)+\gamma-J+4\epsilon)$. By (3) and (4), $A+\lambda-D\ge\epsilon/2$ eventually. Thus each group before restrictions has size at most

$$
O_\epsilon(\log N)\exp((E+o(1))Y/\log Y).
$$

Now $Y/\log Y\sim e^{b+\gamma-J+4\epsilon}R(N)$. Cover each dyadic shell by $O_\epsilon(\log N)$ such windows, yielding $O_\epsilon((1+\log X)^2)$ windows up to $X$ by using the lower endpoint of the shell for comparison. The normalization $R(X)$ eventually increases and dominates $\log\log X$, so polynomial factors in $\log X$ disappear on taking logarithms and dividing by $R(X)$. Taking the limsup then letting $\epsilon\downarrow0$ proves (2).

In the power-cap case use $B(n)=\theta\log N_n/n$. Then $B(N)=\theta(\log N-1)+o(1)$, and $nB(n)/N\le B(N)+\theta\epsilon+o(1)$. Take $D=B(N)+4\epsilon+o(1)$ and replace $4\epsilon$ by $5\epsilon$ in $Y$. Now $Y\asymp N^\theta$, in the range of (4), and $Y/\log Y\sim e^{\gamma-\theta-J+5\epsilon}N^\theta/(\theta\log N)$. This proves the second version.
