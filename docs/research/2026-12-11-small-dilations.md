# Two small dilations and bounded multiplicative weights

Use the notation of [A7.21](2026-12-11-trajectory.md) and the strengthened abstract estimate in [A7.29](2026-12-11-trajectory-offsets.md). This proof uses only those notes and elementary estimates given below. Here

$$
L=\log n,\quad M=\log L,\quad l=\log P,\quad J=\lfloor L/l\rfloor,\qquad
 C L^{2/3}M^{2/3}\le l\le L/M.
$$

Write

$$
F_i(m)=n/m^i,\qquad g(t)=(-1)^{\lfloor t\rfloor},\qquad
 f(m)=\prod_{i=1}^{J}g(F_i(m)).
$$

The variable $m$ is an integer in $(P,2P]$. Choose sufficiently small positive absolute constants $\eta,\kappa$, and then sufficiently large absolute $C$, and put

$$
Q=\exp(\eta l/J^2),\qquad V=\kappa l/(J^2 M),\qquad Z=\exp(V).
$$

We take $V\ge 10M$ by making $C$ large. In particular $Q=P^{o(1)}$, $Q^{O(J)}=P^{o(1)}$ and $Z^{O(1)}=P^{o(1)}$.

## 1. Statements

For positive integers $v,w\le Q$, put $a=v/(v,w)$ and $b=w/(v,w)$, and

$$
B_r(a,b)=
 \begin{cases}
 (ab)^{-r(r+1)/2}&\text{if }a,b\text{ are odd},\\
 0&\text{otherwise}
 \end{cases}
 \qquad(r\ge 1).
$$

If $vx,wx\in(P,2P]$ throughout an interval $I'$ of $x$ values, then for every real $\theta$, uniformly,

$$
\sum_{x\in I'} \mathrm e(\theta x) f(vx) f(wx)
 {}=
 B_{J-1}(a,b)\sum_{x\in I'}\mathrm e(\theta x) g(F_J(vx))g(F_J(wx))
 {}+ O\left(\frac{P}{v Z}\right). \tag{1}
$$

Sums over $x$ are on integers. If $n/P^J>P^{9/10}$, the main term may instead be written $B_J(a,b)\sum_{x\in I'}\mathrm e(\theta x)$.

For an interval $I\subseteq(P,2P]$, any $1\le D$ with $2D\le Q$, arbitrary coefficients of modulus at most one and every real $\theta$, we have

$$
\left|\sum_{D<v\le 2D} c_v\sum_{vx\in I}d_x\mathrm e(\theta vx) f(vx)\right|
 \ll P(D^{-1/2}+Z^{-1/2}). \tag{2}
$$

In particular for **every** multiplicative function $h$ with $|h(m)|\le1$,

$$
\left|\sum_{m\in I} h(m)\mathrm e(\theta m) f(m)\right|
 \ll \frac{P}{\log Q}\ll \frac{P J^2}{l}. \tag{3}
$$

Multiplicativity is only required on coprime pairs. These statements allow the full parity product at the integer cutoff, even when $l/J^3\to0$. Estimate (3) allows functions whose restriction to $I$ is supported on primes near $P$, but the upper bound there is larger than $P/\log P$ by order $J^2$, so it gives no improvement to the prime cutoff.

## 2. Smooth sums with a common first digit

Assume $I'$ is nonempty, so $v/w\in(1/2,2)$. Put $X=P/v$, $l_X=\log X$, and $Y=n/P^J$. The abstract trajectory estimate applies with length parameter $X$, $l_X$ in place of $l$, keeping $J,L,M$ as above. Indeed its proof needs only $I'\subseteq(X,2X]$, $J\le L\le Z$, $l_X\le L$ and $l_X\ge C_0 J^2 M V$. We have $l_X=(1-o(1))l$ and choose $\kappa$ small enough. Choosing a dyadic block of integer length at least $X$ and less than $2X$ works for real $X$ as well.

Fix $1\le j<J$ and integers $k,k'$ of absolute value at most $2Z^{60}$, and write

$$
A_j=k/v^j+k'/w^j=K_j/(vw)^j,qquad K_j=k w^j+k'v^j.
$$

For now suppose $A_j\ne0$ and either $j=1$ or $\max(a,b)^{j-1}\le 2Z^{60}$. In particular $P^{-o(1)}\le |A_j|\le P^{o(1)}$. Consider

$$
G(x)=A_j n x^{-j},\qquad
 W(x)=\prod_{j<i\le J}\prod_{r\in\lbrace v,w\rbrace} g_{i,r}(F_i(rx)),
$$

where each later factor has period two in its argument, modulus one and Lipschitz constant $\le Z^{25}$. Two factors may be used for a repeated dilation. We claim

$$
\left|\sum_{x\in I'}\mathrm e(\theta x+G(x)/2)W(x)\right|\ll X Z^{-400} \tag{4}
$$

for $j\le J-2$, and for $j=J-1$ if $Y>P^{9/10}$.

Take $d=J+1-j$, $C_{j,s}=\binom{j+s-1}{s}$ and

$$
c_s(x)=(-1)^s C_{j,s} A_j n x^{-j-s},\qquad
 q_s=2 C_{j,s}|K_j|(vw)^s.
$$

These are the coefficients in (5) of the trajectory note and permissible positive even periods. For $|u|\le3X^{1/(3d)}$ the Taylor remainder is at most

$$
P^{o(1)} n X^{-J-2}|u|^{d+1}\le P^{-1+(d+1)/(3d)+o(1)}\le X^{-1/5}.
$$

The same bound holds for every $F_i(rx)$ with $i>j$, expanded to degree $J+1-i$, since the binomial factors and $v^{J+2}$ are $P^{o(1)}$. To check (7) of that note, use $s=d-1$ if $Y\le P^{9/10}$, so $d\ge3$. Then $|c_s|$ has size $YP^{o(1)}$ and derivative magnitude at least $YP^{-1-o(1)}$. Here and below a size $YP^{o(1)}$ permits both upper and lower factors $P^{\pm o(1)}$. The radius $(2d^3 X^{-1/(3d)})^{s-1}$ is $\le P^{-1/9+o(1)}$. Preimages of one residue class neighborhood modulo 2 contain at most

$$
P^{1-1/9+o(1)}+Y P^{o(1)}
$$

integers by monotonicity and the derivative lower bound. If $Y>P^{9/10}$ take $s=d$. The size is $(Y/P)P^{o(1)}$, the derivative magnitude at least $(Y/P)P^{-1-o(1)}$, and the radius $\le P^{-1/6+o(1)}$. The corresponding count is at most $P^{1+1/10-1/6+o(1)}+P^{o(1)}$. Both suffice with $c=1/25$ in (7).

The total log period satisfies

$$
\sum_{s\le d}\log q_s\ll J^2+JV+J^2\log Q.
$$

Thus $\eta$ can be chosen sufficiently small for this to be at most $c l_X/8$. The constant in this estimate is absolute. For the weight condition let $\mathcal Q$ be the polynomial inside the norm in (6) of the trajectory note. For $i=j+t>j$ and $r=v,w$, the same binomial identity as in §4.1 there gives, modulo 2,

$$
F_i(r(x+u))-F_i(r(x'+u))
 =\frac{r^{-i}}{A_j}\frac{(-1)^t}{t! C_{j,t}}\mathcal Q^{(t-1)}(u)+O(X^{-1/5}).
$$

Indeed, for $r=v$ a change in $c_s$ by a multiple of $q_s$ contributes, up to sign, an integer multiple of

$$
2\binom{j+s-1}{s-t} w^j (vw)^s v^{-t} u^{s-t}\qquad(s\ge t),
$$

which is an even integer for integer $u$. The case $r=w$ is symmetric. Moreover

$$
\left|\frac{v^{-i}}{A_j}\right|
 =\frac{b^j}{v^t |k b^j+k'a^j|}\le b^j/v^t,
$$

and similarly for $w$. When $j=1$ this bound is at most 2, using $b\le w\le2v$ and $t\ge1$. Otherwise it is at most $4 Z^{120}$ by the hypothesis on $a,b$. The polynomial norm estimate (2) of the trajectory note now gives its condition (6) with a fixed absolute exponent, say 200. This proves (4) by that note's (8) as strengthened in [A7.29](2026-12-11-trajectory-offsets.md), using harmonic multiplier 1 on $G$.

For $j=J-1$ and $Y\le P^{9/10}$ one may instead add arbitrary final frequencies $k_J F_J(vx)/2+k' _ J F_J(wx)/2$ to the phase in (4), with $|k_J|,|k' _ J|\le2Z^{60}$, and take $W=1$. The second derivative of the full phase has magnitude between $P^{-o(1)}\lambda$ and $P^{o(1)}\lambda$ with $\lambda=n/P^{j+2}\in[P^{-11/10},P^{-1/10}]$ and constant sign. The last terms change it by a relative $P^{-1+o(1)}$ at most. The elementary second derivative argument of §4.2 of the trajectory note gives $O(P^{0.97})\ll X Z^{-400}$. The same argument applies for $j=J$ and $Y>P^{9/10}$ if $A_J\ne0$, with integer leading frequencies as before and without any later terms. No bound on $a,b$ is needed for either second derivative argument.

In particular for any individual digit $i$ and either dilation, the smooth sum for that digit alone with nonzero integer frequency $\le2Z^{60}$ in absolute value satisfies the same bound, except for $i=J$, $Y\le P^{9/10}$. For the trajectory cases one simply takes $W=1$, $A_i=k/r^i$, and all periods equal to 2. The condition on $a,b$ was only needed for nontrivial $W$.

## 3. Constant frequencies and the two-dilation formula

Use $\zeta=Z^{-20}$. For each of the two dilations and each digit, there are $O(X Z^{-15})$ points where the digit argument is within $\zeta$ of an integer, with the following convention in the slow final case $Y\le P^{9/10}$. There, on the subinterval where the argument is below 1 replace the final sign by 1 and make no approximation. Split at the two possible endpoints, costing at most three subintervals. On the rest the exceptional count is $O(X\zeta(1+\log Y)+Y)$ by integrating $|dx/dF_J(rx)|=x/(J F_J(rx))$ and counting the intervals. In the other cases use the individual smooth estimate and the Fejér majorization of §4.2 of the trajectory note.

Let $T$ be the period-two Fejér approximation of §4.3 of that note, with the same $\zeta$ and degree below $\lceil Z^{60}\rceil$. Thus $|T|\le1$, its mean is zero, only odd frequencies occur, and outside the indicated neighborhoods $|T-g|\ll Z^{-30}$. Its normalized integral error over a period is $O(Z^{-20})$. For $i<J$ write

$$
T(F_i(vx)) T(F_i(wx))=b_i'+D_i(x),\qquad
 b_i'=\frac12\int_0^2 T(b^i u)T(a^i u)\thinspace du.
$$

The constant term collects precisely the pairs of frequencies satisfying $k b^i+k'a^i=0$. In particular $|b_i'|\le1$, and $b_i'\ne0$ implies $\max(a,b)^i\le2Z^{60}$ since $a,b$ are coprime and both frequencies nonzero. We have

$$
b_i'=b_i+O(Z^{-20}),\qquad
 b_i=\frac12\int_0^2 g(b^i u)g(a^i u)\thinspace du
 =\begin{cases}(ab)^{-i}&a,b\text{ odd},\cr0&\text{otherwise}.\end{cases}
$$

The error follows by the integral error for $T$, unchanged by integer dilations. For the exact integral the even case follows by translation by 1. For the odd case divide $[0,2)$ into $2a^i b^i$ equal intervals. At index $s$ starting with 0 the product is $(-1)^{\lfloor s/a^i\rfloor+\lfloor s/b^i\rfloor}$. Since both denominators are odd, this equals $(-1)^{(s\bmod a^i)+(s\bmod b^i)}$. Each residue pair occurs twice by coprimality, giving the stated mean.

Expand the pair product one digit at a time through $J-1$. At step $j$ replace just the current pair by $b_j'+D_j$, leaving later signs exact and continuing the expansion only in the constant term. The replacement errors on summing are $O(JX Z^{-15})$. A nonzero prefix $\prod_{i<j} b_i'$ ensures exactly the bound on $a,b$ needed for (4) if $j\ge2$. In the term with $D_j$ first replace all later signs by modulus-one Lipschitz approximants as in §4.3 of the trajectory note, at total cost $O(JX Z^{-15})$ per step since $|D_j|\le2$. Now expand $D_j$, using at most $O(Z^{120})$ terms with coefficients of modulus at most one. All have $A_j\ne0$, so apply (4). In the second derivative case with $j=J-1$ instead use $T$ for the final signs still present and expand them too, using $O(Z^{240})$ terms altogether. This proves (1), since $J\le Z$, and replacing the product of constants by its exact value costs $O(J X Z^{-20})$. If $Y>P^{9/10}$, expand the last digit likewise using the final second derivative bound to obtain the alternative main term.

## 4. Bilinear and multiplicative weights

For (2), Cauchy–Schwarz in $x$ and expansion reduce the squared modulus to at most

$$
O(P/D)\sum_{D<v,w\le2D}
 \left|\sum_{vx,wx\in I}\mathrm e(\theta (v-w)x) f(vx)f(wx)\right|.
$$

Use (1) on the intersection interval. The constants $B_{J-1}$ sum to $O(D)$ since a given reduced pair $a,b$ admits at most $2D/\max(a,b)$ common factors and $\sum_{a,b\ge1}(ab)^{-2}<\infty$. This proves (2). The bound remains true on restricting $v$ to any subset of the dyadic range.

For clarity we give an elementary upper sieve used to obtain (3). For $1\le W\le Q$ and $N\ge P/Q^3$, the count of positive integers $x\le N$ with no prime factor in $(W,Q]$ is

$$
\ll N\frac{\log(2W)}{\log Q}. \tag{5}
$$

Let $\mathcal D$ consist of squarefree $d\le Q$ supported on those primes, including 1, and put $H=\sum_{d\in\mathcal D}1/\varphi(d)$ with Euler's totient $\varphi$. For the Möbius function $\mu$ put $y_d=\mu(d)/(H\varphi(d))$ and $\lambda_d=d\sum_{k\in\mathcal D,\thinspace d\mid k}\mu(k/d)y_k$. Then $\lambda_1=1$, $|\lambda_d|\le d$, and $\sum_{d\in\mathcal D,\thinspace k\mid d}\lambda_d/d=y_k$ by inversion. Sum the majorant $(\sum_{d\mid x,\thinspace d\in\mathcal D}\lambda_d)^2$. Using $(d,e)=\sum_{k\mid d,\thinspace k\mid e}\varphi(k)$ gives an upper bound

$$
N\sum_{k\in\mathcal D}\varphi(k)y_k^2+O(Q^4)=N/H+O(Q^4).
$$

For the needed lower bound, $H$ dominates the harmonic sum over $r\le Q$ with all prime factors above $W$, by grouping by radical and extending each geometric series. Splitting any integer $\le Q$ into its part supported on primes $\le W$ and its remaining part gives

$$
\log Q\le H\prod_{p\le W}(1-1/p)^{-1}\ll H\log(2W).
$$

For the last bound $\sum_{p\le W}(\log p)/p\ll\log(2W)$ follows from the prime powers in $\lfloor W\rfloor!$, using $\lfloor W/p\rfloor\ge W/(2p)$. With $t=1/\log(2W)$, replacing $1/p$ by $1/p^{1+t}$ in the product changes its logarithm by $O(t\sum_{p\le W}(\log p)/p)=O(1)$. The modified product is bounded by $\sum_{m\ge1}m^{-1-t}\le1+1/t$. Since $Q=P^{o(1)}$ the error above is negligible, proving (5).

For (3) let $Q_0$ be the largest power of two below or equal to $Q^{1/3}$, so $\log Q_0\asymp\log Q$. In the rest of the proof use (5) also with $Q_0$ in place of $Q$. The terms with no prime divisor $\le Q_0$ cost $O(P/\log Q_0)$ by (5) with $W=1$. Split the rest by the dyadic interval $(D,2D]$ containing the largest prime divisor at most $Q_0$, where $D=1,2,4,\ldots,Q_0/2$. Write $\rho_D=\log(4D)/\log Q_0$. For each such interval let $r_D(m)$ count the distinct prime divisors there, and let $A_D(x)$ indicate avoidance of prime factors in $(2D,Q_0]$.

Write $m=p x$ in all ways with $D<p\le2D$ prime, weighting each by $1/r_D(m)$. If $p\nmid x$, then $h(m)=h(p)h(x)$ and $r_D(m)=1+r_D(x)$. Using the latter expressions also when $p\mid x$ costs at most

$$
O\left(\sum_{D<p\le2D}\sum_{y\le2P/p^2} A_D(y)\right)\ll P\rho_D/D
$$

by (5). Thus up to this error the dyadic contribution has the form in (2) with $c_p=h(p)$ on primes, zero otherwise, and $d_x=A_D(x)h(x)/(1+r_D(x))$.

We keep the sparsity in the Cauchy–Schwarz argument for (2). The first factor $\sum_{x\le2P/D}|d_x|^2$ is $O(P\rho_D/D)$ by (5). Restrict the second factor to $A_D(x)=1$, since $d_x$ vanishes elsewhere. Then majorize this indicator by a nonnegative upper sieve weight $\sigma_D(x)$ of the form just used to prove (5), with $W=2D$ and level $Q_0$, since the square of the inner prime sum is nonnegative. On the diagonal this gives in all

$$
\ll D\sum_{x\le2P/D}\sigma_D(x)\ll P\rho_D.
$$

For distinct primes $p,q\in(D,2D]$ the off-diagonal contribution is bounded using (1) after expanding $\sigma_D$. On each condition $r=[d,e]\mid x$, write $x=r y$. The two dilations $pr,qr$ are at most $Q_0^3\le Q$, their reduced pair still $p,q$. Thus (1) gives a term bounded by

$$
\ll \frac{P}{D r}\left((pq)^{-J(J-1)/2}+Z^{-1}\right).
$$

The main term here can be treated more efficiently by retaining it before taking absolute values. In (1) it is the same constant $B_{J-1}(p,q)$ times the sum on $r\mid x$ with the original linear phase and final signs. On summing the sieve coefficients this reconstructs the weight $\sigma_D(x)$ exactly, so the main term is $O((pq)^{-J(J-1)/2} P\rho_D/D)$ per pair. Its total is $O(P\rho_D)$.

For the errors, $|\lambda_d|\le d/\varphi(d)\ll\log(2Q_0)$ since the remaining sum over $k/d$ in its definition uses a subset of $\mathcal D$ and $\varphi(k)=\varphi(d)\varphi(k/d)$. The product estimate in (5) gives the last bound. Hence

$$
\sum_{d,e\in\mathcal D}\frac{|\lambda_d\lambda_e|}{[d,e]}
 \ll (\log(2Q_0))^5
$$

by writing $d=g u$, $e=g v$ with $g=(d,e)$ and summing $1/(g u v)$. The total error in the second Cauchy–Schwarz factor is $O(PD L^5/Z)$. After taking square roots the dyadic bound, including the repeated-prime error, is

$$
\ll P\left(\frac{\rho_D}{\sqrt D}+L^{5/2} Z^{-1/2}\right).
$$

Summing over powers of two gives $O(P/\log Q)$ as claimed, since $\sum_{D=1,2,4,\ldots}\log(4D)/\sqrt D<\infty$ and $Z\ge L^{10}$. This proves (3).

The terminal constant in (1) illustrates a limitation of a bound on each off-diagonal pair separately. For example take $n=P^J$ with $J\to\infty$, fixed odd $v=3,w=5$, $\theta=0$ and the whole common interval. The final signs are 1, so if $V/J^2\to\infty$ within the permitted range the correlation is asymptotic to $15^{-J(J-1)/2}$ times the length of that interval. One may take $P=2^{J^6}$ along this sequence. The summed formula (2) absorbs such pairs without any lower bound on $V/J^2$.
