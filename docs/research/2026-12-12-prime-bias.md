# Positive prime traces from the exceptional fourth power

**PRO-11.** AI deductions with independent AI review, 12 December 2026.
No use of abc or of the announcement hypotheses. Dirichlet GRH is explicitly indicated.
The fourth-power case remains open under Dirichlet GRH alone.

## 1. Statements

Fix a real $A>1$. Let $n,R$ be integers satisfying

$$
n+1\le R\le n^A,\qquad x^2=1+n!,\quad y^2=1+R n!,\qquad x,y\in\mathbb Z_{>0}. \tag{1}
$$

All conclusions concern sufficiently large $n$, with uniformity in $R,x,y$ and dependence on $A$ and any further fixed parameters.
Write $L=\log n$, $B=\log R$, $D=\operatorname{sf}(R)$, $K=\mathbb Q(\sqrt R)$,
$\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$.
For a number field $J$ let $b_J(p)$ count its prime ideals of norm $p$ and let $\Delta_J$ be its discriminant.

**Under Dirichlet GRH (B3.15).** Take the exceptional sign $e$ of C5.71 and write $o$ for the other sign. Set

$$
w=\gamma_e^{1/5}>0,\qquad J=\mathbb Q(w+w^{-1}).
$$

The fifth root is taken in the positive real numbers. It lies **outside** $K$ by C5.75. Then $J$ is a quintic field with one real place and normal closure of affine group of order 20. Write $H^4=k$ if $e=+$ and $H^4=\ell$ if $e=-$ in the four-cell notation of C5.52. Thus $H^4\mid R-1$. We obtain

$$
\log|\Delta_J|\le 2\log D+4\log\operatorname{rad}(H)+O(1)\le 3B+O(1). \tag{2}
$$

For each fixed $0<a<b\le1$,

$$
\frac1L\sum_{n^a<p\le n^b}(b_J(p)-1)\frac{\log p}p
 \ \ge\ \frac{b-a}{16}-o(1). \tag{3}
$$

This singles out **one** field, determined by the exceptional sign. In it, writing $z_\rho=L(1-\rho)$ for nontrivial zeros of $\zeta_J$, uniformly over $r_0(A)\le r\le L/4$,

$$
\operatorname{card}\lbrace\rho: |z_\rho|<r\rbrace\gg_A r\quad\text{counting multiplicity},\qquad
 \operatorname{card}\lbrace\rho: |z_\rho|<r,\ \Im\rho\ne0\rbrace_{\rm distinct}\gg_A (\log r)^2. \tag{4}
$$

One can additionally restrict the distinct nonreal count in (4) to
$0<\Re z_\rho\le\eta|\Im z_\rho|$ for any fixed $\eta>0$, increasing the onset and allowing dependence on $\eta$.
This differs from C5.94, which gets a linear count of distinct positions over a list of quartics.

**Growth criterion.** As in C5.95, suppose for some fixed $0<\delta<1/2$ and $\theta\ge0$, uniformly for fields in the stated family and all $\epsilon>0$,

$$
|(s-1)\zeta_J(s)|\ll_{\delta,\theta,\epsilon}
 |\Delta_J|^{\theta(1-\Re s) _ ++\epsilon}\qquad(|s-1|\le\delta). \tag{5}
$$

The value at 1 is the continuous extension. This is an extra unproved hypothesis at the exponents below.

* With B3.15, (5) for the indicated quintics with $\theta<1/(3A)$ excludes (1) eventually. If $H=1$ the threshold is $1/(2A)$. At gap three take $A>3$ sufficiently close to three to get respectively $\theta<1/9$ and $\theta<1/6$. At gap five the corresponding thresholds are $1/15$ and $1/10$.
* **Without any zero hypothesis**, (5) with $\theta<3/(40A)$ for the affine fields of degrees $3,5,7,11$ constructed in §6 excludes (1) eventually. This gives $\theta<1/40$ at gap three. In particular no growth assumption on varying cyclic fields is needed here. There are sharper case distinctions in §6.

The growth-only criterion uses positivity for two fields of the same degree. Neither version gives a numerical onset or rules out an isolated Brown index.

## 2. Affine trace and ramification

Use any $m\in\lbrace3,5,7,11\rbrace$ for which a chosen $\gamma=\gamma_\pm$ is not an $m$-th power in $K$. Write $J_{\gamma,m}=\mathbb Q(w+w^{-1})$ where $w=\gamma^{1/m}>0$. By C5.50 and the size bound on $R$, $R$ is nonsquare and $K\ne\mathbb Q(\sqrt5)$ for sufficiently large $n$. More generally $D\to\infty$ uniformly, by the class-number bound and the regulator lower bound there. The square case also follows directly by comparing the gap below $(x\sqrt R)^2$ to $R-1$.

We recall the affine action from [the zero-count proof, §3](2026-12-12-zero-counts.md). The quadratic field $K$ is disjoint from $\mathbb Q(\zeta_m)$ by the preceding exclusions and the imaginary quadratic subfield at $m=3,7,11$. The nonpower persists in $M=K(\zeta_m)$ by taking norms to $K$ and using $\gcd(m,m-1)=1$. Thus $M(w)/M$ is cyclic of degree $m$. An automorphism acting on $\zeta_m$ by the power $a$ and on $\sqrt R$ by multiplication by $b=\pm1$ sends $w$ to $\zeta_m^d w^b$ for some $d$. This permutes the $m$ distinct conjugates $\zeta_m^i w+\zeta_m^{-i}w^{-1}$ by $i\mapsto ab\thinspace i+bd$. All slopes and translations occur. Only the conjugate with $i=0$ is real because $w>1$ and $m$ is odd.

At $p\nmid 2mR(R-1)$ the slope of Frobenius is $p(R/p)\bmod m$, with the Legendre symbol in parentheses. Slope one is complete splitting in the cyclic field $F_m\subseteq M$ fixed by simultaneous conjugation in $K$ and inversion on the cyclotomic factor. It has degree $m-1$. Counting the fixed points gives

$$
b_{J_{\gamma,m}}(p)-1 =
 \begin{cases}
 0&\text{if the slope is different from one},\\
 m-1&\text{if the slope is one and the translation is zero},\\
 -1&\text{otherwise}.
 \end{cases} \tag{6}
$$

When the slope is one and $\gamma$ reduces to a sign in the quadratic algebra at $p$, the translation is zero. Indeed $X^m-\gamma$ then splits with simple roots at every prime of $M$ above $p$, and the square of Frobenius acts trivially upstairs. A translation of odd order whose square is trivial must itself be trivial. If $p\le n$, at least one ratio reduces to a sign since $x,y$ are signs modulo $p$.

Let $T_\gamma$ be the product of odd rational primes other than $m$ at which $\gamma$ has some nonzero finite valuation. These primes divide $R-1$ by the norms of the numerator and denominator. Then

$$
\log|\Delta_{J_{\gamma,m}}|
 \ \le\ \frac{m-1}{2}\log D+(m-1)\log T_\gamma+O_m(1). \tag{7}
$$

For $p\nmid2m$ dividing $D$, all ramification indices in $M(w)$ divide two. The cyclotomic extension is unramified there, the quadratic adjunction has degree two and the final adjunction is unramified by the unit polynomial discriminant. Thus in $J_{\gamma,m}$ the indices are one or two. Tame ramification costs at most $(m-1)/2$ in $v_p(\Delta_{J_{\gamma,m}})$ since the sum of the products of indices and residue degrees is the odd number $m$. At $p\mid T_\gamma$, the base $M$ is unramified, the indices divide $m$, and the tame cost is at most $m-1$. Other primes away from $2m$ cost zero. Here the tame different exponent is $e-1$ for ramification index $e$, by [Sutherland, Theorems 12.17 and 12.26](https://math.mit.edu/classes/18.785/2019fa/LectureNotes12.pdf) on the different and discriminant. The cost at $2,m$ is bounded independently of $R$ by the local lattice calculation in [the two-radical proof, §3](2026-12-12-two-radicals.md). Indeed the base discriminant cost at these primes is bounded using $X^2-D$ over the fixed cyclotomic field. A valuation $c$ of $\gamma$ on $M$ costs at most $m v(m)+(m-1){\bf1} _ {m\nmid c}$ in the relative discriminant, independently of $c$. The tower formula then bounds the contributions in every subfield.

For the exceptional ratio of C5.71, the trace has denominator dividing $H^4$, by $\operatorname{Tr}\gamma_+=4qD_{\rm cell}^2/k-2$ and $\operatorname{Tr}\gamma_-=4pC_{\rm cell}^2/\ell-2$ from §2 of the Dirichlet-gap proof. The subscript distinguishes the fourth cell from the squarefree kernel $D$. An integral local trace and norm one make $\gamma$ a local unit. Thus $T_{\gamma_e}\mid\operatorname{rad}H$, giving (2) from (7).


## 3. The lower bound on every band

We give details of the analytic normalization, to cover both moving and fixed abelian fields. Put $Z_E=-\zeta' _ E/\zeta_E$ and $z_\rho=L(1-\rho)$ for zeros of $\zeta_E$. For bounded degree, $\log|\Delta_E|\ll_A L$, and real $1\le u\le L/4$, [Grenié and Molteni, §3, (3.1)–(3.7)](https://arxiv.org/pdf/1312.4465#page=7) give

$$
\frac{Z_E(1+u/L)}L=\frac1u+\frac{\log|\Delta_E|}{2L}
 -\sum_\rho\Re\frac1{u+z_\rho}+O(1/L),\qquad
 0\le \frac{Z_E(1+u/L)}L\ll 1/u. \tag{8}
$$

This uses only bounded gamma derivatives on a compact positive interval. In particular
$\sum_\rho\Re(1/(u+z_\rho))\ll_A1$. These formulas do not assume GRH.

For the bounded-degree abelian fields used below, Dirichlet GRH gives GRH by the cyclotomic factorization in [the Dirichlet-gap proof, §1](2026-12-12-dirichlet-gap.md). Hence $\Re z_\rho=L/2$ and $\sum_\rho |z_\rho|^{-2}\ll_A1/L$ by (8) at $u=1$. Subtract (8) at $v=\sqrt L$ from (8) at fixed $u\ge1$. The sum of differences is $O_A(v/L)$ by this last bound, and the term at $v$ on the left is $O(1/v)$. Thus $Z_E(1+u/L)/L\to1/u$. For **fixed** fields the same limit holds unconditionally by the pole at one.

It follows that in either case the measures

$$
\sum_p b_E(p)\frac{\log p}{pL}\thinspace\delta_{\log p/L}
$$

converge on compact intervals to Lebesgue measure. Indeed the Laplace transforms at all integers $u\ge1$ converge to $1/u$, as prime powers cost $O(1/L)$ by absolute summation. Weight by $e^{-t}$, set $x=e^{-t}$ and approximate continuous functions on $[0,1]$ by polynomials to get weak convergence of these finite measures, then remove the weight on compact intervals. For Galois $E$, complete splitting therefore has limiting band density $1/[E:\mathbb Q]$. Primes dividing any integer of log size $O_A(L)$ have negligible weight on the fixed bands used here, by $n^{-a}\log M/L$ for an excluded product $M$.

Assume B3.15. C5.71 and C5.75 both apply eventually for every fixed $A$. For norm-one $\lambda\in K$, let $d(\lambda)=2+\lambda+\lambda^{-1}$. By the squareclass argument of C5.71,

$$
d(\gamma_o)\sim R(R-1),\qquad d(-\gamma_o)\sim -R\cdot R(R-1)
 \quad\text{in }\mathbb Q^\times/\mathbb Q^{\times2}.
$$

Indeed the exceptional ratio is already a square of a norm-one element of $K$. Their quotient up to inversion is $(\sqrt R+1)/(\sqrt R-1)$, with $d$ equal to $4R/(R-1)$, and $d(\lambda)d(-\lambda)=-(\lambda-\lambda^{-1})^2$.

At any $p\le n$, $p\nmid 10R(R-1)$ with

$$
(-R/p)=1,\qquad (R(R-1)/p)=-1, \tag{9}
$$

the other ratio $\gamma_o$ cannot reduce to either sign. Otherwise one of these two $d$ values would reduce to 4, although its class forces a nonsquare whenever it is a unit. Therefore $\gamma_e$ reduces to a sign. Restricting also to slope one at $m=5$ forces the middle row of (6).

Slope one has density $1/4$. The joint event of slope one and (9) has density $1/8-1/16=1/16$. Indeed take splitting in $F_5(\sqrt{-R})$ and remove splitting in $F_5(\sqrt{-R},\sqrt{R(R-1)})$. The cyclic quartic $F_5$ has unique quadratic field $\mathbb Q(\sqrt5)$ by the slope map, since squaring a character of order four removes the sign from $K$. Neither negative class $-R,1-R$ gives that field, and the positive class has kernel $D\operatorname{sf}(R-1)\ge D>5$ by coprimality. Thus the degrees are eight and sixteen. The fields are abelian subfields of composita of quadratic fields and the fifth cyclotomic field. Their log discriminants are $O_A(L)$ by the quadratic polynomial discriminants and the tower formula. Consequently on every fixed band the lower bound from (6) is

$$
5\cdot\frac1{16}-\frac14=\frac1{16},
$$

proving (3). The two tests in (9) are important. Positive splitting at density $1/16$ by itself would be too small to beat a negative contribution of $-1$ on all remaining primes.

## 4. A single field with many zeros

Continue to assume B3.15 but make no zero assumption on the quintic field. With $J$ from §1, write

$$
U(u)=\frac{Z_J(1+u/L)-Z_{\mathbb Q}(1+u/L)}L.
$$

For each fixed $u\ge1$, (3) and partial summation, or integration of the limiting band measures, give

$$
U(u)\ge \frac{1-e^{-u}}{16u}-\frac{e^{-u}}u-o(1).
$$

Indeed prime powers are negligible and the coefficient $b_J(p)-1$ is at least $-1$ for $p>n$. Small initial bands can be omitted at arbitrarily small cost by the measure convergence for $\mathbb Q$ and $|b_J(p)-1|\le4$. The exponential tail beyond any fixed log band is uniformly small by the same Laplace bound at $u/2$ or a Chebyshev bound. Thus $U(6)>1/120$ eventually.

Let $N(r)$ count the zeros in $|z_\rho|<r$ with multiplicities. Apply (8) at $u=r$. Each such zero contributes $\gg 1/r$ and for the others $\Re(1/(r+z_\rho))\ge r/(4|z_\rho|^2)$. Hence

$$
N(r)\ll_A r,\qquad \sum_{|z_\rho|\ge r}|z_\rho|^{-2}\ll_A1/r,
 \qquad 1\le r\le L/4.
$$

Using the Laurent expansion of $Z_{\mathbb Q}$ in (8) for $J$ removes $1/u$ with error $O(1/L)$. For $6\le v\le r$ subtract the resulting formulas at 6 and $v$. An inner zero contributes at most $1/v$ to $U(6)-U(v)$ since $\Re(1/(6+z_\rho))\ge0$. An outer zero costs at most $v/|z_\rho|^2$ by taking the difference. Consequently

$$
1/120\le U(6)\le O(1/v)+N(r)/v+O_A(v/r)+O(1/L).
$$

First take $v=\alpha r$ for a sufficiently small fixed $\alpha>0$ depending on $A$, then take $r\ge r_0(A)$ sufficiently large. This proves $N(r)\gg_A r$.

For a zero at $z$ with $|z|\le L/4$ let $m_z$ be its multiplicity. Applying the real-part identity (3.7) of Grenié and Molteni at $s=1+1/L-i\thinspace\Im z/L$ gives

$$
m_z\ll_A 1+\Re z,\qquad
 \sum_{1\le |z|\le L/4}\frac{m_z(1+\Re z)}{|z|^2}\ll_A1. \tag{10}
$$

For the first bound, the selected position contributes $m_z/(1+\Re z)$ after dividing by $2L$, and all the other zero terms are nonnegative. The log derivative is bounded in absolute value by the real Euler sum at $1+1/L$, and the gamma terms are bounded on the relevant compact set. For the second bound use (8) at $u=1$. It follows that
$\sum_{1\le |z|\le L/4}m_z^2/|z|^2\ll_A1$.

Choose a fixed large $Q=Q(A)$. The upper and lower bounds on $N$ show that each annulus $s/Q\le |z|<s$ with $s$ sufficiently large and $s\le L/4$ contains $\gg_A s$ zeros counted with multiplicity. Summing $m_z/|z|$ over the disjoint annuli with $s=r,r/Q,r/Q^2,\ldots$ down to this threshold gives $\gg_A\log r$. The part with $\Re z>\eta|\Im z|$ costs only $O_{A,\eta}(1)$ by (10), since $\Re z\gg_\eta|z|$ there. Cauchy–Schwarz with the squared bound proves the distinct-position assertion in (4). In particular all these distinct positions may be taken nonreal. The argument does not prove linear growth of the number of distinct positions in this one field.


## 5. Converting positive prime traces to a growth test

We record a general form of the argument so it applies to the growth-only criterion too. Along a sequence with $L=\log n\to\infty$ let $\mathcal J$ be a list of boundedly many fields of bounded degree with

$$
\sum_{J\in\mathcal J}\log|\Delta_J|\le C L+O(1).
$$

Allow repetitions. Write $a(p)=\sum_{J\in\mathcal J}(b_J(p)-1)$ and suppose along this sequence

$$
\rho_n=\sum_p a(p)\frac{\log p}{pL}\delta_{\log p/L}\ \longrightarrow\ g(t)\thinspace dt
$$

against continuous compactly supported tests on $[0,\infty)$. Subsequences of this kind always exist. The unsigned weight for $\mathbb Q$ converges to $dt$, $|a(p)|$ is bounded, and one can select on rational intervals diagonally. This gives a bounded density, as in [A5.8, §2](2026-12-11-positive-jumps.md). Suppose

$$
g\ge0\ \text{almost everywhere on }(0,1),\qquad
 \int_0^h g(t)\thinspace dt>0\quad(0<h<1). \tag{11}
$$

Then the uniform bound (5) for these fields implies $\theta C\ge1$.

To prove this put

$$
P(s)=\prod_{J\in\mathcal J}\frac{\zeta_J(s)}{\zeta_{\mathbb Q}(s)},\qquad
 B_n(\xi)=\frac{P(1+(1+i\xi)/L)}{P(1+1/L)}.
$$

For real $\xi$ this is an absolutely convergent Euler product ratio. As in A5.8, §2,

$$
B_n(\xi)\to B_\infty(\xi)=
 \exp\left(\int_0^\infty(e^{-i\xi t}-1)g(t)e^{-t}\frac{dt}t\right),
 \qquad |B_n(\xi)|\ll (2+|\xi|)^{C_1}. \tag{12}
$$

Indeed in the logarithm the terms for $p^k$, $k\ge2$ are bounded by a constant times $1/(k p^k)$ and converge termwise to zero. The first-power term has the same integral with $d\rho_n(t)$ replacing $g(t)dt$. Its kernel is continuous at zero. The bound $|\rho_n|([0,h])\ll h$ follows by partial summation from $\sum_{p\le x}\log p\ll x$. This controls the exponential tail, and splitting at $(2+|\xi|)^{-1}$ and then at 1 gives $O(\log(2+|\xi|))$ for the log modulus by dyadic summation.

For any $0<a<b<1$ there is a nonnegative smooth $f$, compactly supported in $(a,b)$, for which

$$
\frac1{2\pi}\int_{\mathbb R}\widehat f(-\xi) B_\infty(\xi)\thinspace d\xi>0,
 \qquad \widehat f(\xi)=\int f(t)e^{-i\xi t}\thinspace dt. \tag{13}
$$

Here small positive jumps suffice, even when $g$ vanishes near $(a,b)$. Pick $t_0\in(0,b-a)$ in the support of $g(t)dt$ restricted to $(0,1)$, using (11). Some integer $k\ge1$ has $kt_0\in(a,b)$. Choose a small closed interval $I$ about $t_0$ and $d>0$ with $kI+[0,d]\subset(a,b)$, and take $f$ equal to one there. For $\nu(dt)=g(t)e^{-t}dt/t$, first truncate to $t\ge\tau>0$. By Fourier inversion and the exponential series, (13) with the truncated transform integrates $f$ against

$$
e^{-\nu([\tau,\infty))}\sum_{j\ge0}(\nu| _ {[\tau,\infty)})^{\ast j}/j!.
$$

The zeroth convolution is unit mass at zero. By the binomial theorem this expression factors by convolution on disjoint subintervals. A jump on $[1,\infty)$ cannot contribute within the support, hence this possibly signed factor contributes just its positive mass at zero. Fix $0<r<\inf I$ small enough that $\Vert g\Vert_\infty r<d/2$. For the jumps on $[r,1)$ retain exactly $k$ jumps, all in $I$, with mass $e^{-\nu([r,1))}\nu(I)^k/k!>0$. The law of jumps on $[\tau,r)$ is a probability measure with mean at most $\Vert g\Vert_\infty r$, so at least half the mass has sum at most $d$. This proves a positive lower bound independent of $\tau<r$. The polynomial estimate in (12) also holds for the truncated limiting transforms, so one may pass to zero cutoff by rapid decay of $\widehat f$. This proves (13).

Now suppose $\theta C<1$, choose $\theta C<a<b<1$, and take this $f$. Apply (12) and dominated convergence to obtain a strictly positive limit for

$$
I_n=\frac1{2\pi}\int_{\mathbb R}\widehat f(-\xi)\thinspace B_n(\xi)\thinspace e^{-\xi^2/L}\thinspace d\xi .
$$

We show it tends to zero under (5). In the complex variable $\xi=u+iv$ the interval $|u|\le c L$ may be moved up to $v=hL$ for fixed sufficiently small $c,h>0$. Indeed $s=1+(1+i\xi)/L$ stays in $|s-1|\le\min(\delta,1/4)$ for $0\le v\le hL$ on the rectangle. The function $(s-1)\zeta_{\mathbb Q}(s)$ has no zero there by the argument in §3 of the zero-count proof. Thus $P$ is holomorphic there, with the poles removed by the ratios. Also $P(1+1/L)^{-1}\ll L^{|\mathcal J|}$ by the positive Euler series for each numerator. In the rectangle

$$
|\widehat f(-\xi)|\ll_f e^{-av},\qquad
 |B_n(\xi)|\ll_\epsilon L^{|\mathcal J|}\exp(\theta C v+C\epsilon L),
 \qquad |e^{-\xi^2/L}|=\exp((v^2-u^2)/L).
$$

Choose $0<h<(a-\theta C)/2$ obeying the disk constraint, then choose $\epsilon>0$ so $C\epsilon<\min(c^2/2,h(a-\theta C)/4)$. On the upper segment and both vertical sides the resulting integrand is exponentially small in $L$, up to a polynomial. The original tails $|\xi|>cL$ are negligible by (12) and the Gaussian. Cauchy's theorem now contradicts the positive limit, proving the growth test.

For $J$ from §1, (3) gives $g\ge1/16$ almost everywhere on $(0,1)$ along every convergent subsequence. Apply the test with $C=3A$, or $C=2A$ if $H=1$, by (2). This proves the claimed consequences for a single quintic field.

## 6. A growth-only criterion using two odd exponents

No Dirichlet GRH is assumed here. Call an exponent $m$ available when neither ratio is an $m$-th power in $K$. C5.66 makes 7 and 11 available. Choose the first two available exponents $a,b$ in $3,5,7,11$ in increasing order. For each of these exponents $m$ take the two-field list

$$
\mathcal J_m=(J_{\gamma_+,m},J_{\gamma_-,m}),\qquad
 a_m(p)=b_{J_{\gamma_+,m}}(p)+b_{J_{\gamma_-,m}}(p)-2.
$$

By (6) at every $p\le n$ outside $2abR(R-1)$,

$$
a_m(p)\ \ge\ (m-2){\bf1} _ {p(R/p)\equiv1\bmod m}\ \ge\ 0. \tag{14}
$$

If the slope is one, one translation is zero because one ratio reduces to a sign. The trace of the other is at least $-1$.

The slopes for $a,b$ together cover all primes in the **fixed** progression $p\equiv1\bmod a$, $p\equiv-1\bmod b$ away from the listed exclusions. Indeed either sign of $(R/p)$ gives slope one for one of the two exponents. The progression has positive limiting density $1/((a-1)(b-1))$ on every fixed log band by the fixed-field argument in §3. Use splitting in the field fixed by $\langle(1,-1)\rangle$ in $\mathbb Q(\zeta_{ab})$ and remove complete splitting in the whole cyclotomic field. This argument uses no prime distribution theorem in a varying progression.

If (1) holds along an unbounded sequence, pass to a subsequence with the same chosen $a,b$ and with the two measures of §5 converging to $g_a(t)\thinspace dt$ and $g_b(t)\thinspace dt$ respectively. Then both are nonnegative on $(0,1)$ and their sum is bounded below there almost everywhere by a positive constant. At least one of the two must have positive mass arbitrarily close to zero. Otherwise the smaller of two empty initial intervals contradicts the lower bound. Thus for **one** exponent the two-field product satisfies (11). The subsequence selection is why no specific one of $a,b$ is promised at every pair.

For odd $p\mid R-1$, put $s=v_p(R-1)$. At a place of $K$ over $p$, the two denominator valuations of $\sqrt R\pm1$ are 0 and $s$ because the prime splits and the difference is 2. The numerator valuation is between 0 and $s$ by the norm. The sum of the two absolute valuations of $\gamma_\pm$ is therefore $s$. At the other place each valuation is negated. It follows that

$$
\log T_{\gamma_+}+\log T_{\gamma_-}\le \log(R-1).
$$

If both 3 and 5 are unavailable, one ratio is a cube and the other a fifth power by C5.66 and Bézout's identity. Every nonzero valuation then has magnitude at least three, so the right side may be divided by three. By (7) the summed log discriminants are at most

$$
(m-1)(1+\delta_\ast)B+O(1),\qquad
 \delta_\ast=\begin{cases}1/3 &a=7,\cr1 &a<7.\end{cases}
$$

Taking the worst of the two choices $m=a,b$ gives the following thresholds in (5).

| Available exponents chosen | Coefficient of $B$ | Exclusion for $\theta$ |
| --- | ---: | ---: |
| 3 and 5 | 8 | $<1/(8A)$ |
| 3 and 7, or 5 and 7 | 12 | $<1/(12A)$ |
| 7 and 11 | $40/3$ | $<3/(40A)$ |

The last bound suffices uniformly. For fixed gap $j$, the log multiplier is $jL+O_j(1/n)$, so take $A>j$ as close as needed to $j$. For any fixed finite range of gaps one may take the maximum of the finitely many onsets.

## Evidence and sources

* Conditional inputs B3.15, C5.71, C5.75. Algebraic and unconditional inputs C5.50, C5.52, C5.66, C5.68 and the affine action of [C5.91, §3](2026-12-12-zero-counts.md). The positivity argument generalizes [A5.8, §2](2026-12-11-positive-jumps.md).
* A. V. Sutherland, [The different and the discriminant](https://math.mit.edu/classes/18.785/2019fa/LectureNotes12.pdf), MIT 18.785 (2019), Lecture 12, Theorems 12.17 and 12.26, pp. 6 and 9.
* L. Grenié and G. Molteni (2016), [Explicit smoothed prime ideals theorems under GRH](https://doi.org/10.1090/mcom3039), *Mathematics of Computation* 85, 1875–1899, [arXiv:1312.4465v5, §2 before Corollary 2.2](https://arxiv.org/pdf/1312.4465#page=4) and [§3, (3.1)–(3.7)](https://arxiv.org/pdf/1312.4465#page=7). Those statements were checked. Only the unconditional formulas are used here. Every reliance on GRH, including through earlier project claims, is specified above.
* Equations (3) and (4) are necessary consequences of a hypothetical pair under B3.15. Neither the single quintic nor the two-field argument proves (5) for the required exponents.
