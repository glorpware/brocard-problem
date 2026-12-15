# Explicit next-prime witnesses at prime indices

Implicit constants may depend on the fixed tuples and moduli. Neither abc nor any part of the 2026 announcement is needed.

## Result

Write $A_n=n!+1$ and let $q$ denote the next prime after a prime $p$. Given the finite checks in B3.31, each row below holds for at least $X^{1-o(1)}$ different prime nonsolutions $p\in[X,2X)$ as $X\to\infty$.

| Bound on $q-p$ | Legendre symbol $(A_p/q)$ | Consequence |
| --- | --- | --- |
| $358$ | $-1$ | The very next prime certifies $A_p$ nonsquare. |
| $352$ | $+1$ | $A_p$ is square modulo every prime power based at any prime through $q$. |

In the second row, only the removal of actual Brown indices uses the project's formalized count C5.17. Both sign constructions are independent of any estimate for the number of Brown indices.

The two diameters are **optimal for the simultaneous 50-offset congruence construction defined below**. The optimization concerns the full tuple before the sieve chooses the prime locations. It places no lower bound on the gaps of the pairs actually obtained. No assertion about a particular input $n$ or about every large prime index is made.

## 1. Congruence certificates

For an even gap $g\ge2$ write $d=g-1$, $f_d=d!+1$ and $W_d=d!f_d$. If $q=n+g$ is prime and $n>0$, Wilson gives $n!d!\equiv1\bmod q$, hence

$$
(d!)^2 A_n\equiv W_d\pmod q.
 \tag{1}
$$

This is the odd $d$ case of project B3. For each fixed $W_d$, Jacobi reciprocity makes $(W_d/y)$ periodic modulo $8W_d$ for positive odd $y$ coprime to $W_d$. The modulus $8\prod_{\ell\mid W_d,\ \ell>2}\ell$ with $\ell$ prime suffices.

Fix a sign $e$. A certificate has 50 strictly increasing integer offsets $h_1,\ldots,h_{50}$ forming an admissible tuple, meaning they omit some residue at every prime. Put $D=h_{50}-h_1$. Admissibility at two makes all gaps even. Define the fixed master modulus

$$
L=8 D!\prod_{1\le d<D,\ d\text{ odd}} f_d .
$$

A shift $b$ certifies the tuple if every $b+h_i$ is positive and coprime to $L$, and

$$
\left(\frac{W_{h_j-h_i-1}}{b+h_j}\right)=e
 \quad\text{for all }1\le i<j\le50 .
 \tag{2}
$$

The denominator in (2) need not be prime. Every $8W_d$ divides $L$. Thus (2) and (1) give the prescribed sign whenever $N+h_j$ is prime, $N+h_i>0$ and $N\equiv b\bmod L$. We can use the reduced modulus $L'=8\prod_{\ell\mid L,\ \ell>2}\ell$ by the same periodicity.

Requiring coprimality with the additional factors of $L$ costs no generality for a simultaneous construction by allowed residue classes. For an admissible tuple one can always impose an allowed residue at each unused prime by CRT. At a used prime all candidates must be units for a progression on which each of them remains eligible to be prime. One may equivalently use only the factors occurring in the selected $W_d$, together with $8$, and then extend the residue class.

The certificates are [cluster_data.py](../../scripts/modular/cluster_data.py). Each row lists $e$, the offsets, a base residue $b_0$, and one small integer $t_g$ for every even $g\le D$. For $d=g-1$ let $R_g$ be the largest divisor of $f_d$ coprime to $L/f_d$. This is computable by successively dividing out the gcd with $L/f_d$ until the gcd is one. The $R_g$ are mutually coprime, and each is coprime to $L_0=L/\prod_g R_g$. Recover $b$ by CRT from

$$
b\equiv b_0\pmod{L_0},\qquad b\equiv t_g\pmod{R_g}.
 \tag{3}
$$

These are compact certificates even though $L$ itself has about 200,000 bits. To find the data we used the four small-gap constraints of Section 2, the factorization $f_9=19\cdot71\cdot269$, and a separate search modulo $R_g$ for the signs with gap $g$ simultaneously. Verification needs only the supplied integers, without reconstructing the search.

The two checks in Section 4 show that every candidate is a unit modulo $L$ and all 1225 Jacobi symbols have the listed sign. This already implies admissibility. Every prime at most 50 divides $D!$ in both examples, and larger primes have more than 50 classes.

## 2. Sharp obstruction for this construction

Use only the small gaps $g=2,4,6,8$. The squarefree parts of $W_{g-1}$ are respectively

$$
c_2=2,\qquad c_4=42,\qquad c_6=30,\qquad c_8=35.
$$

For instance $5!+1=11^2$ and $7!+1=71^2$. Coprimality in (2) justifies removing the squares. The four symbols $(c_g/y)$ depend only on $y\bmod840$, since $840=8\cdot3\cdot5\cdot7$.

A smaller certificate would have diameter at most $U=356$ for $e=-1$ or $U=350$ for $e=1$. Translate $b+h_1$ to its representative $a\in[1,840]$ by subtracting a multiple of 840 from every candidate. This leaves all small signs and the omission of a class at each prime unchanged. The resulting 50 locations lie among the units modulo 840 in $[a,a+U]$ and include $a$. Two locations $x<y$ are incompatible when $g=y-x\le8$ and $(c_g/y)\ne e$. Remove locations incompatible with $a$.

For each of the 192 choices of $a$ compute the largest number of pairwise compatible remaining locations. For a finite set $S$, write $I(\varnothing)=0$ and, with $x=\min S$ and $T$ the members of $S\setminus\lbrace x\rbrace$ compatible with $x$, use

$$
I(S)=\max\lbrace I(S\setminus\lbrace x\rbrace),1+I(T)\rbrace.
$$

After the initial removal, $a$ is compatible with every other location so a maximum can include it. Discard a branch as soon as $I(S)<50$. At each subsequent prime $\ell$ branch over all $\ell-1$ omitted classes other than $a\bmod\ell$, deleting every location in that class. Count surviving choices, including repeated sets if different omitted classes give the same set. The exact counts are

| $e$ | $U$ | Before omissions | After 11 | After 13 | After 17 | After 19 |
| --- | --- | --- | --- | --- | --- | --- |
| $-1$ | 356 | 55 | 4 | 0 | – | – |
| $1$ | 350 | 28 | 14 | 6 | 6 | 0 |

Admissibility requires a surviving branch for every certificate. The lower bounds follow if these counts are correct. B3.31 records the finite check as computed. This obstruction also applies if one demands the same signs on all pairs of 50 actual sufficiently large primes, without any conclusion here on their existence.

## 3. From an allowed progression to consecutive primes

We use a small modification of the proof of Polymath's unconditional $\mathrm{DHL}[50,2]$. Here is the precise version required.

**Fixed congruence lemma.** Let 50 distinct positive offsets be admissible, let $Q$ be eight times a fixed odd squarefree number, and let $\beta\bmod Q$ satisfy $(\beta+h_i,Q)=1$ for every $i$. For $X\to\infty$ at least $X^{1-o(1)}$ values $N\in[X,2X]$ satisfy $N\equiv\beta\bmod Q$ with at least two of $N+h_i$ prime.

Use D. H. J. Polymath (2014), [Variants of the Selberg sieve, and bounded intervals containing many primes](https://doi.org/10.1186/s40687-014-0012-7), Research in the Mathematical Sciences 1, article 12. All numbering here is from [the 80-page arXiv version](https://arxiv.org/pdf/1407.4897), especially equations (1)–(4) and (11)–(29), Lemma 3.4, Theorems 2.3, 3.5(i), 3.6(i), 3.12(i), 3.13(i), and [Section 5.3](https://arxiv.org/pdf/1407.4897#page=36). Those statements and the proof steps cited below were opened. The [2015 erratum](https://doi.org/10.1186/s40687-015-0033-x) adds reference identifiers.

Take $\vartheta=4999/10000$, $\epsilon=1/25$, $m=1$. Theorem 2.3 gives $\mathrm{EH}[\vartheta]$ by Bombieri–Vinogradov. Theorem 3.13(i) gives $M_{50,\epsilon}>4.0043>2/\vartheta$, and $(1+\epsilon)\vartheta<1$. These are the unconditional inputs for Theorem 3.12(i).

Write $w=\log\log\log X$, $W=\prod_{\ell\le w}\ell$ over primes, as there. Use $W'=4W$, so $Q\mid W'$ for all sufficiently large $X$. Choose $b'\bmod W'$ extending $\beta$ and avoiding all $-h_i$ at every further prime, by admissibility. Write $b=b'\bmod W$. The published argument covers each allowed $b$. We verify that it survives the added factor four. The normalizer $B=(\phi(W)/W)\log X$ is unchanged. For the two sums used in Section 5.3 it suffices to show that restricting from $b\bmod W$ to $b'\bmod W'$ scales the main term by $1/4$.

* For Theorem 3.6(i), expand the divisor sums (16) in (19). Their total support exponent $\sigma$ is fixed below one by (27). The number of possible divisor tuples is $O(X^\sigma)$ by the separate support bounds. Surviving divisors are coprime to $W$. Their congruences combine to a single residue modulo their lcm $v$ or are inconsistent in both sums. For each consistent tuple the new count is a quarter of the old one up to $O(1)$ by CRT. Coefficients are bounded, so the total error $O(X^\sigma)$ is negligible.
* For Theorem 3.5(i), expand (21), omitting the prime coordinate $i_0$. Here the total exponent $\sigma<\vartheta$ by (23). For large $X$, $w$ exceeds every nonzero fixed difference of offsets in absolute value. Thus for every consistent divisor tuple the tested prime $N+h_{i_0}$ lies in a primitive class modulo $Wv$ and modulo $4Wv$. The associated Euler totients have ratio four. Both moduli are at most $X^\vartheta$ for sufficiently large $X$.

For the second assertion let $E(r)$ be the maximum absolute discrepancy (3) for the prime-log weight on $[X+h_{i_0},2X+h_{i_0}]$ over primitive classes of modulus $r$. Then for each fixed $A>0$,

$$
\sum_{r\le X^\vartheta} E(r)\ll_A X(\log X)^{-A}.
$$

Indeed Theorem 2.3 gives this for the von Mangoldt function on $[X,2X]$. The fixed shift and deleting proper prime powers cost at most $O(X^{1/2}\log^2 X)$ per modulus, sufficient since $\vartheta<1/2$. The trivial pointwise estimate is $E(r)\ll X\log X/r$, bounding both a class and the average by the maximum class count times $\log(3X)$. Each modulus occurs with multiplicity at most $2\tau(r)^{100}$ across the two expansions since every divisor divides $r$. Cauchy–Schwarz and equation (2) of Polymath give

$$
\sum_{r\le X^\vartheta}\tau(r)^{100}E(r)
 \le \Big(\sum_r E(r)\Big)^{1/2}
 \Big(O(X\log X)\sum_{r\le X^\vartheta}\tau(r)^{200}/r\Big)^{1/2}
 \ll_A X(\log X)^{-A},
$$

where the first sum in parentheses has the same cutoff and one uses a sufficiently large exponent in Bombieri–Vinogradov. The average terms are in the exact ratio $1/4$ because $Wv$ and $4Wv$ have the same prime support. This proves the claimed scaling, including the prime sum.

Here is a direct choice of weights to keep all support inequalities strict. It uses the two divisor-sum estimates just transferred and the variational lower bound in Theorem 3.13(i). Write $A=(1+\epsilon)\vartheta/2$, $B_0=(1-\epsilon)\vartheta/2$, and $t_{\ne i}=\sum_{\ell\ne i} t_\ell$. Work on the nonnegative orthant with $k=50$. By the definition in Theorem 3.12 and the strict variational bound, there is a real $L^2$ function $G$ supported on $\sum t_\ell\le A$ with

$$
\sum_i \int_{t_{\ne i}< B_0} \left(\int_0^\infty G(t)\thinspace dt_i\right)^2\thinspace dt_{\widehat i}
 \gt \int G(t)^2\thinspace dt.                                                 \tag{4}
$$

Here $dt_{\widehat i}$ integrates over the other coordinates. Indeed scaling the variables of a witness by $\vartheta/2$ multiplies the quotient of the two sides by $\vartheta/2$.

We may take $G=\sum_j c_j\prod_\ell g_{j\ell}(t_\ell)$ a finite sum of real smooth tensor products. Each product is supported in a box with closure strictly inside the open positive orthant and $\sum t_\ell<A$, and entirely on one strict side of each hyperplane $t_{\ne i}=B_0$. To see this, approximate in $L^2$ by step functions on small boxes, dropping a shrinking neighborhood of the finitely many boundary hyperplanes and smoothing each interval indicator inside a slightly larger box still satisfying the strict constraints. Box approximation follows for example by first approximating by continuous functions on a bounded cube and using uniform continuity. The hyperplanes have measure zero, and each integration in one coordinate is bounded on these $L^2$ spaces by Cauchy–Schwarz since the interval of integration has length at most $A$. Thus the strict margin in (4) persists.

Use (18) of Polymath with $f_{j\ell}(t)=\int_t^\infty g_{j\ell}(v)\thinspace dv$ as the divisor-sum functions, forming the square $\nu$ of the resulting sum. Each total of upper support endpoints in one product is below $A$, so all pairs obey (27) because $2A<1$. The non-prime main constant from Theorem 3.6(i) is $\int G^2$ by (30). For the prime in coordinate $i$ split the unsquared expression into $U_i+V_i$, according as the box for the **$g$ factors** is inside or outside $t_{\ne i}<B_0$. On a prime hit its $i$-th divisor factor is simply $f_{ji}(0)$ by (20). Use $\nu\ge U_i^2+2U_iV_i$, retaining only pairs with at least one inside box. The support sums off $i$ are then strictly below $B_0+A=\vartheta$, as required by (23). The prime main constant from Theorem 3.5(i) pairs the products of derivatives in the remaining coordinates with the factors $f_{ji}(0)$. Every inside-outside cross integral vanishes since those projected derivative supports are disjoint. The inside-inside integrals sum to exactly the $i$-th term on the left of (4). This argument requires no bound based on the volume of an overlap of derivative supports. Thus (13)–(15) of Polymath hold with $W'$ in place of $W$, with the prime estimates understood as lower bounds.

By the strict margin in (15) of Polymath the sum of

$$
\nu(N)\left(\sum_i\theta(N+h_i)-\log(3X)\right),
 \quad N\equiv b'\bmod W',\quad X\le N\le 2X
$$

is $\gg B^{-50}(X/W')\log X=X^{1-o(1)}$, where $\theta$ is the prime-log weight. A positive summand requires at least two primes. Each summand is bounded in absolute value by $X^{o(1)}$ by the fixed divisor-sum representation (16), (18) and the elementary divisor bound (1) there. This proves the lemma.

Apply the lemma with $L'$ from Section 1. To guarantee consecutiveness, for every integer $u$ between $h_1$ and $h_{50}$ outside the tuple choose distinct primes $r_u>D$ avoiding $L'$. Add $N\equiv-u\bmod r_u$ to the class $b\bmod L'$ by CRT. This gives the required $Q=L'\prod r_u$ and $\beta$. All candidates remain units since $0<|u-h_i|\le D$ whenever a new modulus is imposed. All other locations are composite for $X$ sufficiently large. The first two hits $p<q$ are consecutive primes and (1)–(3) give the sign $e$. There are at most 50 possible starts $N$ for a fixed first hit $p$. Losing $O(1)$ starts at the right boundary gives the asserted count in $[X,2X)$.

For $e=-1$, $A_p$ is certainly nonsquare. For $e=1$, its nonzero square root modulo $q$ lifts to all powers of $q$. At odd primes through $p$ use the root $1$ and simple-root lifting. At two, $A_p\equiv1\bmod8$ for $p\ge4$ and one can lift from $2^j$ to $2^{j+1}$ for $j\ge3$ by retaining an odd root $x$ or replacing it by $x+2^{j-1}$. Finally remove the $O((1+\log X)^3)$ possible Brown indices using C5.17. This last step still leaves $X^{1-o(1)}$ prime nonsolutions.

## 4. Reproduction and checks

From the repository root run these standard-library commands on [the certificates](../../scripts/modular/cluster_data.py). They agree on the sign, diameter, number of pairs, bit length of $L$, and list of survivors at each stage of the lower bound.

~~~text
python3 -I scripts/modular/check_clusters.py
python3 -I scripts/modular/crosscheck_clusters.py

-1 358 1225 205890 [55, 4, 0]
1 352 1225 198337 [28, 14, 6, 6, 0]
~~~

[The first program](../../scripts/modular/check_clusters.py) reconstructs the full CRT representative, checks Jacobi symbols directly by reciprocity and counts compatible locations by the include-or-omit recurrence. [The independent program](../../scripts/modular/crosscheck_clusters.py) computes every private part by pairwise gcds, reconstructs the needed residue separately modulo each $8W_d$, and checks symbols by lattice-point parity. For the obstruction it computes the four small signs at prime representatives by Euler's criterion, then scans left to right with the last eight positions as memory. Retaining only the largest cardinality per recent subset is valid since no future compatibility test looks further back.

For completeness, the lattice check uses the identity

$$
\left(\frac{a}{n}\right)=(-1)^{\sum_{j=1}^{(n-1)/2}\lfloor aj/n\rfloor}
$$

for coprime positive odd $a,n$. Replace an even numerator by $a+n$. To see the identity, the exponent is unchanged modulo two under $a\mapsto a+2n$. Under $a\mapsto 2n-a$ for $0<a<2n$ it changes by $(n-1)/2$ modulo two, matching the sign of $-1$. Thus reduce to $a<n$ when $n>1$. The two exponents for $(a,n)$ and $(n,a)$ sum to $(a-1)(n-1)/4$ by counting lattice points in the rectangle on either side of the line, with no points on it. Jacobi reciprocity and induction on $n$ finish. The floor-sum code removes integral parts and interchanges the lattice axes at each step. After reducing $0\le a,b<n$ in $\sum_{i=0}^{k-1}\lfloor(ai+b)/n\rfloor$, put $ak+b=tn+u$ with $0\le u<n$. Counting by horizontal lines gives $\sum_{j=0}^{t-1}\lfloor(nj+u)/a\rfloor$ if $t>0$, and zero otherwise.

As small hand checks, $(5!+1)/11$ as a Legendre symbol is zero and the square factor $11^2$ in $W_5$ must be retained for that test. For consecutive primes $167,173$ the residue $167!+1\bmod173$ is $63$, a nonresidue. For $139,149$ it is $95$, a residue. At $4,5,7$ every prime test is zero or positive. These are checks of the Wilson reduction, outside any claimed numerical range for the sieve.
