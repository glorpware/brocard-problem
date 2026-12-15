# Residual conductors and a simultaneous trace obstruction

**Precise statements and proofs.** [PRO-06](../docs/research/2026-12-12-pro-06-automorphic.md),
especially §§2–7 and 11. For $n\ge8$ set $F=n!$, $e_p=v_p(F)$,
$\nu_2=2e_2-12$, $\nu_p=2e_p$ at odd $p\le n$. For odd prime
$\ell$ let $C_\ell$ multiply the primes $p\le n$ with $p\ne\ell$
and $\ell\nmid\nu_p$, and let $R_\ell$ be its odd part. At a Brown
index take even signed $A$ with $A(A+1)=F/4$ and let
$V_\ell=E_A[\ell]$ for $E_A:y^2=x(x-A)(x+1)$.
Use actual representations and Artin conductors away from $\ell$
throughout. Scalar twists mean continuous characters over
$\overline{\mathbb F} _ \ell$. The products and limiting estimates
make sense at nonsolutions. No numerical onset follows from a limit.

### E3.37 The surviving inertia including two

**Plain statement:** At a solution the conductor of $V_\ell$ is $C_\ell$. Every prime in $(n/3,n]$ other than $\ell$ remains.

**Proof idea:** At two normalize the model by the change in §2.2, valid because $32\mid A(A+1)$. The minimal discriminant valuations are $\nu_p$. Tate uniformization gives a transvection scaled by $\nu_p$ at $p\ne\ell$. It has a one-dimensional fixed space unless $\ell\mid\nu_p$, in which case it vanishes. The indicated band has valuations one or two for odd primes. The known solutions lie below this normalization and have conductors $96,480,840$.

### E3.38 The minimum logarithmic conductor rate

**Plain statement:** Uniformly in odd primes $\ell$, $\log R_\ell=(c_\ell+o(1))n$ with $c_\ell=1-\sum_{j\ge1}1/(\ell j(\ell j+1))$. Eventually three uniquely minimizes, with $c_3=(\log3)/2+\pi/(6\sqrt3)$.

**Proof idea:** On finitely many bands $p\in(n/(k+1),n/k]$ the valuation is eventually $k$. The prime number theorem estimates every subset of these finitely many bands with a common error. Bound the remaining tail by its whole prime sum and lose at most $\log n$ at the characteristic. Summing the resulting series gives the constants. The gap from three to five is positive. At nine $R_7=15<R_3=35$.

### E3.39 Lower bounds surviving scalar twists and symmetric powers

**Plain statement:** At a Brown index, for every rationally isogenous representative and $1\le d<\ell$, every scalar twist of its residual symmetric power has conductor at least $R_\ell^d$.

**Proof idea:** The rational isogenies preserve odd torsion by E7.3. On the symmetric power a nontrivial transvection fixes one line by the translation action on degree at most $d$. A scalar can only retain or shrink this fixed space. The codimension bounds the conductor exponent. Locally semisimplifying first would lose this argument.

### E3.40 Cost of killing the conductor over arbitrary fields

**Plain statement:** Over a number field $K$ of degree $D$ with absolute discriminant $d_K$, a scalar twist of the restricted $V_\ell$ with conductor ideal $\mathfrak f$ satisfies $(d_K\mathrm N\mathfrak f)^{1/D}\ge C_\ell^{1-1/\ell}$ and $(d_K^2\mathrm N\mathfrak f)^{1/D}\ge C_\ell$.

**Proof idea:** At each retained prime the local ramification index $e$ multiplies the Tate valuation. If $\ell\nmid e$, inertia still costs at least one. In either case the different costs at least $e-1$. Sum the two inequalities over the residue degrees, using $e\ge\ell$ when $\ell\mid e$. For fixed $\ell$, the pure field construction of §6 achieves the first exponential rate along any unbounded sequence of solutions.

### E3.41 Optimal quadratic twists of the companion with j zero

**Plain statement:** For $\ell\ge5$ the minimum residual conductor of $y^2=x^3+F$ over quadratic twists, ignoring $2,3,\ell$, is $\prod_{5\le p\le n,\ p\ne\ell,\ 3\nmid e_p}p^2$. Its logarithm is $(2c_3+o(1))n$ uniformly.

**Proof idea:** At $p\ge5$ away from $\ell$, adjoining the sixth root of the coefficient gives inertia of order $6/\gcd(6,e_p)$. Any nonidentity subgroup here has no fixed vector on the two-dimensional module. A quadratic twist changes $e_p$ by three modulo six, enabling good reduction exactly when $3\mid e_p$. Combine the local choices in one squarefree integer. This optimization ignores the marked point.

### E3.42 One explicit level-lowering application

**Plain statement:** At a solution $V_5$ is modular of weight two with trivial character at level $\prod_{p\le n,\ 5\nmid\nu_p}p$. Exact newness or rational coefficients at this lowered level are not asserted.

**Proof idea:** Semistability gives modularity and the absence of a rational five-isogeny gives irreducibility. Retain a prime in $(n/2,n]$ different from five. If the chosen prime is five, use three with $0<e_3<5$. This supplies Ribet's nonfinite prime throughout the induction. Remove each remaining finite prime, using the finite-flat condition at five and the transvection criterion elsewhere.

### E3.43 What abelian extensions can remove

**Plain statement:** Over all finite abelian extensions and scalar twists the least rational prime support product is $B_\ell=\prod_{p\mid C_\ell,\ p\not\equiv1\bmod\ell}p$. Its fixed $\ell$ logarithmic rate is $c_\ell(\ell-2)/(\ell-1)$ and the limiting minimum rate even for varying $\ell$ is $c_3/2$.

**Proof idea:** The tame ramification index in a local abelian extension divides $p-1$. Cyclotomic fields attain the permitted removals simultaneously. Use the prime number theorem in fixed progressions on the same bands as E3.38. For $11\le\ell\le\sqrt n$ Brun–Titchmarsh bounds the additional loss and leaves a rate at least $28/55$. For larger $\ell$ a direct count suffices. Compare the three remaining fixed primes.

### E3.44 Simultaneous cost and minimum degree

**Plain statement:** For a finite nonempty set $L$ of odd residual primes put $M=\prod_{\ell\in L}\ell$, $r_p=\prod_{\ell\in L,\ p\mid C_\ell}\ell$, $\mathcal B=\prod_{p\le n}p^{1-1/r_p}$. Then $(d_K\prod_{\ell\in L}\mathrm N\mathfrak f_\ell)^{1/D}\ge\mathcal B$. Killing all the conductors requires $M\mid D$, and degree $M$ suffices with root discriminant at most $M^{|L|}\mathcal B$.

**Proof idea:** Each local index must be divisible by $r_p$ or a conductor still pays at least one. Add the different as in E3.40. Every $C_\ell$ is nonempty so total removal forces each $\ell$ into the degree. Take the compositum of the pure fields generated by $C_\ell^{1/\ell}$. Away from $L$ the exact tame contribution is $1-1/r_p$. At residual primes use the discriminant of the product order.

### E3.45 Coupled logarithmic rates up to the whole prime product

**Plain statement:** For fixed $M$, $\log\mathcal B/n\to\kappa(M)=\sum_{k\ge1}(1-\gcd(M,k)/M)/(k(k+1))$. This increases strictly on adding a prime. For varying $M(n)\to\infty$ the ratio tends to one.

**Proof idea:** On each fixed large-prime band the local product off $L$ is $M/\gcd(M,k)$. The limiting sum follows by bounding the omitted tail. Adding a factor increases the first summand strictly. For $M>n^2$ bound each omitted factor directly. Otherwise fixed bands lose at most $2\log n$ to primes of $L$, and $k/M$ bounds the fractional loss in each. The constructed root discriminants attain the moving rate if $|L|\log M=o(n)$.

### E3.46 Two distinct minima in the rational j fiber

**Plain statement:** For every $n\ge8$ write $F+1=dr^2$ with $d$ squarefree and $r\equiv1\bmod4$. Split the $\text{prime-to-}\ell$ part of $d$ into $d_+,d_-$ by residues $\pm1\bmod4$. At $j=64(F+4)^3/F^2$ the least residual conductor among elliptic curves is $C_\ell(d_+d_-)^2$, versus $C_\ell d_+d_-^2$ for arbitrary scalar twists.

**Proof idea:** Use $B:y^2=x^3+drx^2+dFx/4$. The internal minimal discriminant valuations yield $C_\ell$. At each external prime of $d$ other than $\ell$, inertia has order four with inverse eigencharacters. A scalar can save one dimension only at $1\bmod4$, and products of quartic characters attain the savings. Fixing the cyclotomic determinant forces a quadratic or trivial twist and restores the elliptic minimum.

### E3.47 Squaring the good-prime traces loses the sign

**Plain statement:** At a prime $q>n$ with $q\nmid F+1$ and $(d/q)=1$, every trace from $4a(a+1)=F$ has square $a_q(B)^2$. For $q\equiv1\bmod4$ its sign relative to $B$ is $d^{(q-1)/4}\bmod q$, and for $q\equiv3\bmod4$ both signs occur.

**Proof idea:** The two parameters are $a,-a-1$ and their traces differ by $(-1/q)$. Choose $t^2=d$ modulo $q$ and translate $x$ by the parameter associated to $rt$. Twisting the translated curve by $t$ gives $B$. Applying this for both square roots gives the formula, which holds even at nonsolutions. At $q\mid F+1$ the parameter can exist with no such $t$.

### E3.48 A polynomial identity on the exact newspace at level 210

**Plain statement:** On the integral image of the Hecke algebra of weight two, trivial character and new level $210$, $(T_{23}+8)(T_{37}+10)(T_{37}-2)=0$. This excludes $n=8$ although each local parameter set is nonempty.

**Proof idea:** The genus formula and oldspace subtraction give dimension five. The five explicit semistable curves in §11.4 have conductor 210. By modularity their five distinct trace pairs exhaust this newspace and kill the polynomial integrally. At eight the required pair $(0,6)$ gives $512$ instead. For nine and ten the further trace checks at 17 and 37 also exclude the listed possibilities. The conductor assumption is essential, since $A=416$ realizes $(0,6)$ at conductor 10842.

### E3.49 Three exact support profile comparisons

**Plain statement:** On $8\le n\le500$ the two arithmetic implementations agree for all 26044 residual choices including one prime above each $n$, on the abelian tests, and on 130220 coupled rows for five sets.

**Computation:** Compare sieve and Legendre sums with trial primes and division of the constructed factorial. Form $r_p$ by retained primes and independently by a gcd. Check the five fixed partial sums by rearrangement. At $n=11$ the abelian product for five beats that for three. The $A=224$ control has the formal conductor profile at eight although $5\cdot8!+1=449^2$. No field discriminants were computed.

### E3.50 Trace sets on the rational companion

**Plain statement:** For $4\le n\le16$ and primes $n<q\le151$, the 731 tested trace counts agree. They include 493 parameter-involution checks and 238 companion comparisons.

**Computation:** Count by multiplicative characters and by square-root multiplicities. Use trial factors and exhaustive square-divisor search for $F+1$. The conductor-formula checks begin only at eight. At eleven $d=\ell=39916801$ shows why external ramification at the characteristic is absent from the stated product.

### E3.51 The five level-210 trace pairs

**Plain statement:** The five pairs at $23,37$ in manuscript order are $(-8,2),(0,-10),(-8,-2),(0,2),(-8,6)$. All 62 point-count comparisons agree.

**Computation:** Check all sixteen divisors of 210 by formulas and projective-coset permutations. Subtract oldspaces recursively and by inversion. Compare enumeration of pairs with discriminant sums. The classical modularity and exact-level arguments are separate from this arithmetic check.
