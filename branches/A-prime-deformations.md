# A12 · How far can a small change of the primes move a factorial split?

**Precise link.** Write $N=n!/4=ab$, $1<a<b$, $\gcd(a,b)=1$, $m=a+b$, $R=\operatorname{rad}(N)$ and $d=\pi(n)$. Every Brown solution gives such a split with $b-a=1$. No adjacency is required unless explicitly stated. All logarithms are natural. At each prime $p\le n$ put $e_p=v_p(N)$ and replace $p$ by $G_p(t)=p+\sum_{j\ge1}w_{p,j}t^j$ with integer coefficients. Let $F_x=\prod_{p\mid x}G_p^{e_p}$ for $x=a,b,N$. Preserving the gap through order $k$ means $F_b-F_a=b-a+O(t^{k+1})$ in formal series.

The first derivative is $D_w(x)=x\sum_{p\mid x} e_p w_p/p$ with $w_p=w_{p,1}$. Let $S_x=\sum_{p\mid x} e_p/p$, $g_x=\gcd_{p\mid x}(x e_p/p)$, $L_0=\operatorname{lcm}(g_a,g_b)$ and $M_0=\min(aS_a,bS_b)$. Write $\Vert\cdot\Vert$ for the maximum absolute coordinate. [Proofs and sources](../docs/research/2026-12-11-jet.md).

### A12.1 The last minimum of the derivative equation

**Plain statement:** The minimum $\mu$ of $\Vert w\Vert$ with $D_w(a)=D_w(b)\ne0$ lies between $L_0/M_0$ and $L_0/M_0+n^2/2$, and $L_0/M_0\ge b/(nR)$. For $n\ge63$ a minimizer has common value $\pm L_0$.

**Proof idea:** The possible values form $L_0\mathbb Z$ by Bézout on disjoint supports. A real solution uses constant weights separately on each side. Round its difference from an integral solution in a basis of pair relations, controlling the coordinate common to all these relations by the smallest prime of the side. The lower bound exceeds $n^2$ from 63 on, so a larger multiple cannot realize the minimum.

### A12.2 What short derivatives forget

**Plain statement:** For $n\ge63$ set $H=\sqrt N/(nR)$. Below norm $2H$ the solutions to $m\mid D_w(N)$ generate the split-independent kernel of rank $d-1$, while below $H$ the solutions of $D_w(a)=D_w(b)$ generate the joint zero kernel of rank $d-2$. The last successive minimum of the exact derivative equation is $\mu$.

**Proof idea:** The Leibniz rule gives $D_w(N)=mD_w(a)$ under the exact equation. Even with only the congruence, after division by $N/R$ the size is too small for a nonzero multiple of $m$. A12.1 handles the exact equation. Reducing the kernel equations modulo one prime at a time gives explicit pair generators of norm at most $n^2$. A pair crossing the split satisfies the congruence and fails the exact equation.

### A12.3 An exact semigroup test for the last minimum

**Plain statement:** For $n\ge63$ and integral $T\ge L_0/M_0$, feasibility of $\mu\le T$ reduces to two nonnegative integer semigroup tests with generators $e_p/\gcd(p,e_p)$ on the sides.

**Proof idea:** Solve for the minimum nonzero value $L_0$ and write each allowed prime coordinate in its unique residue class within the box. Complementing the resulting variables lets the target stay in the lower half of the total capacity. A representation with an overfull coordinate can transfer mass to a coordinate at most half full, reducing the excess. This removes the caps and ordinary shortest paths decide membership.

### A12.4 Divisibility at the first common change

**Plain statement:** If both products are constant through degree $j-1$ and have the same nonzero coefficient $Y$ at $j$, then $N/R\mid jY$. Equality at an isolated later coefficient is insufficient.

**Proof idea:** Multiply the formal logarithmic derivative on each side by one copy of each substituted prime. Extracting degree $j-1$ shows $x/\operatorname{rad}(x)\mid jY$. The two divisors are coprime. At $n=6$, $a=5,b=36$, take $G_2=2,G_3=3+t,G_5=5+4t^2$. The quadratic coefficients agree at 4 but $6\nmid8$ because the linear coefficients differ.

### A12.5 Height and order of movement of both products

**Plain statement:** Under A12.4 let $B\ge1$ bound all coefficients of positive degree through $j$, and put $L=\log n$. Uniformly over all such series, $\log(jB)\ge L^2-2L-\log L-\log2-o(1)$.

**Proof idea:** In [the coefficient estimate](../docs/research/2026-12-11-flat-jets.md), each side's logarithmic derivative numerator must be divisible at the indicated order by the reduced divisor on the opposite side. Its monomials use a given prime just once. Bound its coefficients by evaluating an absolute majorant at $z/(1+z)$ with $z=2j/d$. Multiply the two estimates and expand the prime number theorem through the required terms.

### A12.6 When finite polynomial contact gives an exact identity

**Plain statement:** Let $G_p$ be polynomials with $D=\sum_{p\le n}\deg G_p$. If both products are nonconstant, preserving the gap through $2D-1$ forces the full polynomial identity. A product constant through $D$ is identically constant.

**Proof idea:** The numerator in A12.4 has degree less than the sum of the prime degrees on that side. This proves the second assertion and bounds the first motion. In the first assertion the Wronskian of the product derivatives has order at least $2D-2$. Removing known factors leaves a polynomial of degree at most $2D-3$ with that same order, so the derivatives coincide by [the leading term comparison](../docs/research/2026-12-11-flat-jets.md). Exact nonconstant substitutions are possible without small coefficients whenever some exponent is one.

### A12.7 Linear substitutions through order two

**Plain statement:** For $n\ge100000$ with at least twenty primes on each side, the minimum $\mu_2$ of $\Vert w\Vert$ for a nonzero linear substitution $G_p=p+w_pt$ preserving the gap through degree two satisfies $\sqrt{b/(nR_1)}\le\mu_2\le n[3(20n^3+1)]^{16}\sqrt b$, where $R_1=\prod_{v_p(e_p)=1}p$. Adjacent splits have the required support.

**Proof idea:** A nonzero common first derivative already costs more than the lower bound. If it vanishes, the second derivative on each side is a negative sum of squares times the side, and its denominators divide the indicated product. For the upper bound split twenty primes per side into four sets of five. In each, Meyer and Cassels give a bounded zero of an indefinite form encoding zero first derivative and a square for the second. Lagrange's four-square theorem then matches the two quadratic coefficients after clearing common factors.

### A12.8 Exceptional primes in the second derivative

**Plain statement:** The product of **all** primes $p\le n$ with $p\mid e_p$ has logarithm $O(n^{3/13}\log n)$. For adjacent splits, $\log\mu_2=\tfrac14\log(n!)+O(n^{3/13}\log n)$.

**Proof idea:** Above $n^{1/5}$ a counted prime makes $n/(p(p-1))$ within $O(1/p)$ of an integer. In [the proof](../docs/research/2026-12-11-sparse-slopes.md) majorize these short intervals by a Fejér kernel. Use one differencing step and a second derivative estimate up to scale $n^{4/13}$, dropping the differencing step thereafter. At the largest scales count the preimages directly. This sharpens the elementary $O((n\log n)^{1/3})$ bound on $\log R_1$ in [§4](../docs/research/2026-12-11-jet.md).

## Moving the primes while the products stay fixed

For $k\ge2$ let $\mu_k^\ast$ be the least maximum absolute coefficient of positive degree through $k$ preserving the gap through $k$ with **some prime** moving by order $\lfloor k/2\rfloor$. Higher coefficients are allowed here, unlike A12.7. Write $B_\ast=\log\log n\cdot\log\log\log n$ and $I=\sum_{r\ge1}\log(2r+1)/(r(r+1))$. See [the typical-cost proof](../docs/research/2026-12-11-typical-jets.md).

### A12.9 A small motion at every index

**Plain statement:** For every sufficiently large $n$, all coprime splits and all $k\ge2$, $\mu_k^\ast\ll B_\ast$. The motion may fix both products through $k$.

**Proof idea:** Among primes through $z=C B_\ast$ discard those with a factor of $p-1$ exceeding $z/(\log z)^3$. A short inclusion-exclusion sieve retains almost all these primes and keeps the least common multiple of the remaining $p-1$ small. The factorial valuations therefore admit two equal subset sums on one side. Use the signed relation in the exponents of truncated exponential series to attain the height bound.

### A12.10 Controlling one exact value of a valuation sum

**Plain statement:** For $s$ distinct primes $p\le V$ with arbitrary nonzero integral weights $A_p$, the probability on integers $n\in[X,2X)$ of any given value of $\sum A_p v_p(n!)$ is $O(\sqrt{(s+V)s\log(2V)/\log X})$, with an absolute constant.

**Proof idea:** Invert the Fourier transform on the unit interval. In the digit estimate of A7.17 use the distance $\rho$ of one weighted frequency from an integer. This gives geometric contraction with exponent proportional to $\rho^2$ in the number of digits. The carry and differencing estimates remain uniform, and integrating the resulting Gaussian bound proves the assertion.

### A12.11 A matching order of magnitude at typical indices

**Plain statement:** For every fixed $0<c<1/(2I)$, at a density-one set of indices $\mu_k^\ast>cB_\ast$ for all splits and $k\ge2$. At these indices preserving the gap with coefficients bounded by $cB_\ast$ fixes both products through $k$ for every $k$.

**Proof idea:** Through twice the first movement of any prime, the size and divisibility bounds force both products to remain constant. If that first movement is early, the first two detectable coefficients force $p$ to divide the moving weight unless $p^2\mid e_p$. Large exceptional primes of this kind occur on a density-zero set after a growing cutoff. Count all remaining short vectors and apply A12.10 to the necessary relation. This does not control an arbitrary sparse sequence of Brown indices.


### A12.12 Delay forced at a prime above the height bound

**Plain statement:** Under A12.4–5, a prime $p>B$ first moving at order $s\le j$ must satisfy $s\ge j/(1+v_p(e_p))\ge j\log p/\log(2n)$.

**Proof idea:** In the localization at $p$ all other normalized prime factors are invertible integral series. Expand the factor at $p$ and take the first index $\ell$ with $\ell+v_p(\ell)>v_p(e_p)$. The binomial coefficient divided by $p^\ell$ has a denominator there and all preceding terms are integral. Its contribution to order $\ell s$ cannot cancel, so that order must reach $j$. See [the support proof, §1](../docs/research/2026-12-11-fast-flat.md).

### A12.13 A much longer delay for bounded coefficients

**Plain statement:** Put $b_n=\max\lbrace r:(r+1)!\le2n\rbrace$ and $d_B=\pi(\min(B,n))$. Under A12.4–5 we have $\log(jB)\ge(n\log n-O(n))/(d_B+2b_n)$. For $B=o(\log n)$ this forces $\log j\ge(1/2-o(1))n\log\log n$.

**Proof idea:** In each side's logarithmic derivative numerator a term of total order $j$ can involve moving primes above $B$ of product at most $2n$, by A12.12. This limits their number to $b_n$ on each side. Count compositions on the remaining support and bound the differentiated coefficient by $nj$. Multiply the two estimates and use the cross divisibility from [the support proof, §2](../docs/research/2026-12-11-fast-flat.md). The bound concerns a common change of the two products and is consistent with the cheap motion of individual primes in A12.9.

## Only two primes may move

Keep the definition of $\mu_k^\ast$ but now allow only the primes 2 and 3 to move, and call the resulting minimum $\nu_k$, equal to infinity for an empty set. Denote the base $b$ digit sum by $s_b(n)$. Let $\theta=\log3/\log4$. Define

$$
F(t)=\frac{\log(1+e^t)}{\log2}+\frac{\log(1+e^{-t}+e^{-2t})}{\log3}-1,\qquad
 \sigma=\min_{t\in\mathbb R}F(t).
$$

### A12.14 A sharp dichotomy at height six

**Plain statement:** Uniformly in the coprime split and $k\ge2$ for all large $n$, if 2 and 3 belong to the same side and $s_3(n)-s_2(n)=2$, then $\nu_k=6$. Otherwise $\nu_k\gg n/\log n$. The cheap motions can leave both full products unchanged through every requested order.

**Proof idea:** Up to twice the first moving degree, small height forces both products constant by a denominator bound. At the first motion, Legendre's formula forces $e_2=2e_3$ and the leading coefficients in ratio $1:-3$. At twice that degree integrality forces the first coefficient even. A truncated geometric series and a quadratic polynomial attain six. See [the calculation](../docs/research/2026-12-11-cheap-jets.md).

### A12.15 Binary carries preserve a point probability under small translations

**Plain statement:** For $m$ uniform on $0,\ldots,M-1$, $T\le\sqrt M$ a positive odd integer, set $D_u=s_3(m)-s_2(Tm+u)$. Given fixed $C,\eta>0$, there is $\rho>0$ such that for all large $M$, $0\le u\le M^C$ and $0\le w\le M^\rho$ integers, every point probability changes by at most $\eta/\sqrt{\log M}$ from $D_u$ to $D_{u+w}$.

**Proof idea:** Difference the Fourier average, truncate both bases and separate the residues by CRT. The two-state binary carry matrices contract on a fixed three-bit pattern. Odd multiplication makes that pattern sufficiently frequent on average, yielding a Gaussian bound. At small frequencies control the change in the low binary digits by their variance, allowing rare longer carries. Fourier inversion gives [the uniform estimate](../docs/research/2026-12-11-exact-carries.md).

### A12.16 An intermediate lower bound using one biased base

**Plain statement:** For each integer shift $h=o(\log X)$ the lower limit of the logarithm of the number of $n\in[X,2X)$ with $s_3(n)-s_2(n)=h$, divided by $\log X$, is at least $H/\log3>0.9703592$. Here $H$ is the largest entropy in nats on digits $0,1,2$ with mean $\theta$.

**Proof idea:** Bias a high ternary block while keeping its binary digit sum typical by irrational rotation and a second moment. A uniform middle block puts a point mass of order at least $1/\sqrt{\log X}$ near the needed shift. Choose a low ternary block to correct the difference, using A12.15 to preserve that mass. Let the proportions of the last two blocks decrease to zero. See [§§3–5](../docs/research/2026-12-11-exact-carries.md).

For A12.17–19 let $U,V\in[0,1]$ have independent binary and ternary fractional digits. The digit probabilities in the two bases are proportional to $z_2^{-i}$ and $z_3^j$, respectively, for fixed $4/5<z_2,z_3<1$. The [joint argument](../docs/research/2026-12-11-sliced-digits.md) uses two independently adjustable parameters.

### A12.17 Strictly positive interior densities at almost every slope

**Plain statement:** For almost every $1\le r<3$ the projection $U-rV$ has a Hölder continuous density strictly positive at every interior point of $[-r,1]$.

**Proof idea:** Bound the integrals of the absolute Fourier transforms through $R$ by powers with exponents summing to less than one. Averaging over slopes gives a continuous density with a positive Hölder exponent. Under changes of digit length the log slope rotates irrationally. Recurrence supplies a subsequence approaching the original slope with bounded Hölder constants. One interior zero would force arbitrarily dense sets of zeros in these rescaled densities, contradicting their integral one.

### A12.18 Uniform thin strips even at exceptional slopes

**Plain statement:** Fix the slope $r$ in a compact subinterval of $(0,\infty)$, let $k$ increase, and put $m=\lfloor\log_3(2^k r)\rfloor$. For integer prefixes $i,j$ of $U,V$ of lengths $k,m$, the probability of $|2^k t-i+(2^kr/3^m)j|\le 4$ is at most $2^{-k+o(k)}$ uniformly in $t,r$. It equals $2^{-k+o(k)}$ when $t$ stays a fixed positive distance inside $[-r,1]$.

**Proof idea:** Use the refinement identity at slopes with bounded densities, a common interior lower bound and a common Hölder constant. Discard the boundary part of a step and reserve a fixed number of digits to return to the center by rounding. At every sufficiently long fixed step length these estimates persist on a finite union of intervals of arbitrarily high logarithmic measure. Uniform rotation averages handle every initial slope. A fixed exponential cost suffices at the small fraction of remaining steps.

### A12.19 Exact power for the exceptional indices

**Plain statement:** For every integer $h=h(X)=o(\log X)$ the number of $n\in[X,2X)$ with $s_3(n)-s_2(n)=h$ is $X^{\sigma+o(1)}$. In particular this counts the possible indices for the cheap two-prime motion of A12.14, taking $h=2$ and allowing all coprime splits.

**Proof idea:** Weight the binary and ternary words with opposite digit biases at the minimizing parameter. A12.18 bounds the mass of simultaneous representations, giving the upper estimate. For the lower estimate perturb each bias separately to obtain concentration on both desired high digit sums in a thin strip. Long carries from bounded rounding errors are exponentially rare by applying the strip bound to shorter prefixes. Adjust the tilt for the free middle block and use A12.15 for the final exact equality. No adjacency of the two factors follows.

### A12.20 Exact controls for the exponent and digit identities

**Plain statement:** Two rational calculations give $0.981512763473977611<\sigma<0.981512763473977612$. Carry histograms agree on every shift through ten bits, and exactly 244,290 indices in $[16,2^{21})$ have $s_3(n)-s_2(n)=2$.

**Replay.** Run `python3 -I scripts/arithmetic/tilted_digits.py`. Bracketing the stationary root and bounding a convex tangent use different logarithm series with rational remainder bounds. Direct modular popcounts agree with the carry matrices on 2,046 shifts and 1,398,100 input pairs. Direct digit differences match factorial valuations accumulated by trial division at each index.
