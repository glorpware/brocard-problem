# Local witnesses from an arbitrary global Pell unit

For $n\ge4$, write $F=n!=Ds^2$ with $D$ squarefree. A prime in $(n/2,n]$ occurs once, so $D>1$. Set $c=\lceil\sqrt{D+1}\rceil$ and $T_0(X)=1$, $T_1(X)=X$, $T_{j+2}(X)=2XT_{j+1}(X)-T_j(X)$. Put

$$
K=\max\lbrace j\ge0:T_j(c)^2\le F+1\rbrace.
$$

This is a height bound computable with integer arithmetic. A candidate Brown unit is $\varepsilon^k=m+s\sqrt D$, where $\varepsilon=x_1+y_1\sqrt D>1$ generates the positive norm-one units of $\mathbb Z[\sqrt D]$. Since $x_1\ge c$ and $T_j$ increases on $[1,\infty)$ for $j\ge1$, $k\le K$.

### A6.37 Scalar orders of global units

**Plain statement:** A global unit whose local scalar order exceeds the height bound excludes the index.

**Proof idea:** Write both units as powers of the positive norm-one generator.

Let $\gamma=x+y\sqrt D>1$ be **any integral norm-one unit**. For $d\mid s$, write $t_d(\gamma)$ for the least $j\ge1$ for which the coefficient of $\sqrt D$ in $\gamma^j$ is zero modulo $d$. This is the multiplicative order in the finite unit group of $(\mathbb Z/d)[X]/(X^2-D)$ modulo its subgroup of scalar units. The definition works at ramified primes too. The class of $\gamma$ is a unit since its norm is one.

If $n$ is Brown then $t_d(\gamma)\mid k$. Indeed $\gamma=\varepsilon^b$ for some positive $b$, and $\gamma^k=(m+s\sqrt D)^b$ is scalar modulo $d$. Thus the lcm of any tested orders, even from different global units, must be at most $K$. It suffices to exhibit orders whose lcm exceeds $K$. The witness itself can be specified as a power or product of verified global units. Supplying an arbitrary unit **only modulo $d$** loses the identity $\gamma=\varepsilon^b$.

A uniform one-power test sets $A=\operatorname{lcm}(1,\ldots,K)$ (empty lcm one). Then $\gamma^A$ must be scalar modulo $s$. Computing the exact order can be stronger since an integer greater than $K$ can divide $A$. As $n\to\infty$ one has $K\le(1/\log 2+o(1))\log n$, so $A\le n^{1/\log 2+o(1)}$. To see the first bound, $\log D=(\log2+o(1))n$. Primes $p\le\sqrt n$ contribute $O(\sqrt n)$ in Chebyshev weight. For larger $p$, $v_p(F)=\lfloor n/p\rfloor$; the odd bands have limiting weights $1/(2a+1)-1/(2a+2)$, $a\ge0$, by the prime number theorem. After the first $J$ bands the remaining primes have total weight $O(n/J)$, and the alternating harmonic sum is $\log2$. Now $T_j(c)\ge (c+\sqrt{c^2-1})^j/2$, $\log F\sim n\log n$ and $\log(c+\sqrt{c^2-1})\ge\frac12\log D$. Finally $\log\operatorname{lcm}(1,\ldots,K)=\psi(K)\sim K$ if $K$ tends to infinity; bounded $K$ also satisfies the asserted upper bound.

### A sixth-power test for two prime powers

Let $W=2^{v_2(s)}3^{v_3(s)}$ and write $\gamma^6=C+B\sqrt D$. At a Brown index

$$
\frac W{\gcd(W,B)}\mid k.
$$

For $\gamma=x+y\sqrt D$, $B=2xy(4x^2-1)(4x^2-3)$ is divisible by 6. For $p=2,3$ and every positive $u$,

$$
v_p\bigl([\sqrt D\rbrack(C+B\sqrt D)^u\bigr)=v_p(B)+v_p(u).
$$

Here $[\sqrt D]$ extracts the integral coefficient. Indeed $p\nmid C$ by the norm equation. For $u$ coprime to $p$, the binomial expansion after division by $B$ is $uC^{u-1}\bmod p$. Doubling adds one to the 2-adic valuation by $Y_2=2CB$. Tripling adds one to the 3-adic valuation by $Y_3=B(3C^2+DB^2)$. Iteration gives the formula, and $\gamma^{6k}$ is scalar modulo $s$ at a solution. In particular one fixed power and one gcd can supply a contradiction. The open step is to exhibit a global unit or a proved combination of units with a sufficiently small gcd at each remaining index.

### Worked certificates

- At $n=10$, $F=7\cdot720^2$, $c=3$ and $K=4$ because $T_4(3)=577$ and $T_5(3)=3363$. Take the explicitly nonfundamental unit $\gamma=(8+3\sqrt7)^5$. For its base the square has coefficient 48 and the cube has coefficient 765. Its scalar orders modulo 16 and 9 are respectively 2 and 3. Raising to the fifth power preserves both orders. Their lcm is 6, exceeding $K$, although neither order alone does. Both divide $\operatorname{lcm}(1,2,3,4)$.
- At $n=12$, $F=231\cdot1440^2$, $c=16$ and $K=3$. Choose $\gamma=(76+5\sqrt{231})^5$. For the sixth power of the base the displayed factorization gives $v_2=3$ and $v_3=2$, and taking its fifth power preserves both. Thus $W=288$ and $W/\gcd(W,B)=4$, exceeding $K$. Neither example requires a claim that the displayed base generates the whole group.

Put $F=n!=Ds^2$ with $D$ squarefree, $n\ge8$. In the integer order $\mathbb Z[\sqrt D]$, take **any** positive norm-one unit $\gamma=x+y\sqrt D$ with $x,y>0$. Write $\gamma^t=x_t+y_t\sqrt D$. For a modulus $a\ge1$, let $t_a$ be the least positive $t$ with $a\mid y_t$. This is the order of $\gamma$ in the unit group of the residue ring modulo its subgroup of invertible scalars, so $a\mid y_j$ precisely when $t_a\mid j$.

### A6.38 Two fixed-prime depths forced by a solution

**Plain statement:** A solution forces deep 2- and 3-adic divisibility in coefficients of the first three powers of every positive integral norm-one unit.

**Proof idea:** Determine the first scalar rank modulo the prime and lift it through the required prime powers.

For $p\in\lbrace2,3\rbrace$ let $r_p=t_p$ and $b_p=v_p(y_{r_p})$. Both are recovered from the first three powers.

| Condition | $r_p$ | $y_{r_p}$ |
|---|---:|---:|
| $p\mid y$ | 1 | $y$ |
| $p=2$, $2\nmid y$ | 2 | $2xy$ |
| $p=3$, $3\nmid y$, $3\mid x$ | 2 | $2xy$ |
| $p=3$, $3\nmid xy$ | 3 | $(4x^2-1)y$ |

In the last row $3\mid D$ by the norm equation. This case can contribute more than a single power of three: $5+2\sqrt6$ gives $y_3=198$ and $b_3=2$. The first-rank assertion follows by reducing the displayed coefficients. If $p\mid y_j$, then

$$
v_p(y_{jm})=v_p(y_j)+v_p(m).
$$

Indeed $x_j$ is a unit modulo $p$. For $p\nmid m$, binomial expansion yields $y_{jm}/y_j\equiv m x_j^{m-1}\pmod p$. In the doubling step $y_{2j}=2x_jy_j$. In the tripling step $y_{3j}=(3x_j^2+D y_j^2)y_j$, whose factor in parentheses has 3-adic valuation exactly one when $3\mid y_j$. Iterating gives the formula. Thus $t_{p^w}=r_p p^{(w-b_p) _ +}$ for $w\ge1$.

For $u=v_2(s)=\lfloor v_2(F)/2\rfloor$ and $v=v_3(s)=\lfloor v_3(F)/2\rfloor$, both positive here, the Chinese remainder theorem gives

$$
t_{2^u3^v}=\operatorname{lcm}\left(r_2 2^{(u-b_2) _ +},\ r_3 3^{(v-b_3) _ +}\right).
$$

## The depth a solution forces

If $n$ is Brown, $m+s\sqrt D=\varepsilon^k$ for the fundamental positive norm-one unit of this integer order. Writing $\gamma=\varepsilon^j$, one sees that $\gamma^k$ is scalar modulo $s$. Hence $t_{2^u3^v}\mid k$. In particular **every** such integral global unit satisfies

$$
2^{(u-b_2) _ +}3^{(v-b_3) _ +}\mid k.
$$

The elementary bound $k<\log_2 F$ suffices since $\varepsilon>2$, while $m+\sqrt F=\sqrt{F+1}+\sqrt F<F$ for $n\ge8$. Thus the sum of the two logarithmic deficits is less than $\log\log_2 F$. One may replace $\log_2 F$ by any sharper verified upper bound for $k$. If the displayed divisor exceeds that bound for **one** global unit, $n$ is excluded. Under the Brown hypothesis, Legendre's digit formula consequently forces

$$
b_2\ge n/2-O(\log n),\qquad b_3\ge n/4-O(\log n).
$$

Here $b_2,b_3$ concern possibly different powers of the same unit, of index at most three. This necessary condition and the exact divisibility require no abc or GRH. A unit in a local ring alone cannot witness the condition. Powers of a global unit divisible by high powers of 2 and 3 can erase the obstruction; a failed test has no converse.

### A6.39 Class-number plateaus measure the depth

**Plain statement:** For the fundamental unit the first plateau determines the valuation.

**Proof idea:** Compare successive ring class number formulas.

Take $\gamma=\varepsilon$ fundamental in the integer order and put $\delta=4D$. Let $h_j^+=h^+(\delta p^{2j})$, the narrow class number of $\mathbb Z[p^j\sqrt D]$. Its least totally positive unit is $\varepsilon^{t_{p^j}}$. For $j\ge1$ the quadratic-order class number formula gives

$$
\frac{h_j^+}{h_0^+}=\frac{p^j}{t_{p^j}}\left(1-\frac{\chi_\delta(p)}p\right).
$$

Indeed the discriminant square root gains $p^j$, the regulator gains $t_{p^j}$, and the Euler product loses the local factor at $p$ once. This includes the case $p\mid\delta$ with $\chi_\delta(p)=0$. The narrow normalization $h^+R^+=\sqrt\delta L(1,\chi_\delta)$ applies whether or not the smaller order has a unit of norm $-1$.

Consequently, for $j\ge1$, the ratio $h_{j+1}^+/h_j^+$ is $p$ when $j<b_p$ and is 1 when $j\ge b_p$. The depth $b_p$ is exactly the first level $j\ge1$ at which the class number stays the same. At a Brown index **both** sequences must continue increasing to within a logarithmic loss of the respective factorial depths. This supplies a class-group target independent of computing a fundamental unit: prove that at least one sequence stops growing sufficiently early for the joint deficit to exceed the bound on $k$. A uniform sublinear bound on $b_2$ or on $b_3$ along the factorial discriminants would suffice for finiteness. The formula alone supplies no such bound. [Kaneko, Sakata and Takeuchi, Proposition 2](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf)

**Finite arithmetic check.** For each $2\le x\le150$ take the unique squarefree $D$ and positive $y$ with $x^2-1=Dy^2$. For each of the 149 resulting units and every $0\le u,v\le4$, direct multiplication in the finite quadratic ring gives the same scalar order as the lifting formula (a zero exponent omits its prime). This is 3,725 comparisons and realizes all three possible ranks at 3. The check includes nonfundamental units. Run `python scripts/arithmetic/pell_local_ranks.py` from the repository root.

A second experiment directly counts narrow form classes for $D=2,3,6,7,10,13,21,30,35,70,77$ and levels $j=1,2,3,4$ for each of 2 and 3. Enumerate the reduced primitive quadratic irrationals of a given discriminant and count cycles of two successive ordinary continued-fraction steps. A single step has determinant $-1$, so the even shifts give proper equivalence. All 66 adjacent class-number ratios agree with the formula from the least positive Pell unit. For $D=6$ the levels at 3 have narrow class numbers $2,6,6,6$; for $D=7$ the levels at 2 give $2,4,8,16$ and those at 3 give $4,4,4,4$. Run `python scripts/arithmetic/pell_class_towers.py`. [Reduction theory and period parity, §2](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf)

[Exact order check](../scripts/arithmetic/pell_local_ranks.py) · [Class-tower check](../scripts/arithmetic/pell_class_towers.py) · [Standalone Lean divisibility step](../lean/DependencyArithmetic.lean)

**Continuation, A6.40–44.**
[Independent early-plateau families](A-pell-class-number-plateaus.md) give
unconditional sufficient conditions from an initial class-number equality and
$D\equiv3\pmod8$ or $D\equiv3\pmod9$. The latter treats ramification at three
explicitly. Complete reduced-form certificates supply examples without first
calculating a Pell unit or regulator. The initial equality alone is not the
plateau: $n=12$, $D=231$ gives the triadic sequence $8,8,24,24$.

**Expansion, A6.45–56.** An
[imaginary mirror class-number condition](A-pell-structural-plateaus.md)
forces a triadic plateau by level two, with the maximal-order conductor and
ramified exception checked. The
[exact valuation signature and additional towers](A-pell-multiprime-plateaus.md)
also detect excessive depth and cross-prime rank conflicts, resolving the old
finite survivors `n=11,15`. The latter extension requires fundamental-generator
data from class numbers; it cannot use an arbitrary uncalibrated global unit.
