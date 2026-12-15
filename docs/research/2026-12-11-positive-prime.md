# Positive proportions of ordinary factorial witnesses at every prime

## Statement

For $p=2h+1$ an odd prime write $\lambda_p$ for the Legendre symbol modulo $p$. Let $W_p(S)$ count **odd** integers $n$ satisfying

$$
4\le n<p,\qquad 0<|n-h|\le S,\qquad
 \lambda_p(n!)=\lambda_p(1+n!)=-1.
$$

Write $\theta_0=1/(4\sqrt e)$, approximately $0.15163$, and $R=\sqrt{\log X\log\log X}$.

1. For every fixed $\epsilon>0$ and all sufficiently large primes $p$, uniformly for $p^{\theta_0+\epsilon}\le S\le p/4$,

$$
W_p(S)\gg_\epsilon S.                                         \tag{1}
$$

In particular this holds on both prime classes modulo four, with no hypothesis on the sign of the half-factorial.
2. Given fixed $A>1$ and $\xi>0$, there is $c=c(A,\xi)>0$ such that at $S=(\log X)^A$,

$$
\operatorname{card}\lbrace X\le p<2X: W_p(S)<c S\rbrace\ll_{A,\xi} X^{1/A+\xi}.            \tag{2}
$$

3. Given fixed $a>0$ and $\xi>0$, there is $c=c(a,\xi)>0$ such that at $S=\exp(aR)$, for sufficiently large $X$,

$$
\operatorname{card}\lbrace X\le p<2X: W_p(S)<c S\rbrace
 \le\exp\big((1/(4a)+\xi)R\big).                                \tag{3}
$$

The sets in (2) and (3) run over primes. All constants are qualitative. In particular these assertions supply no numerical onset. Every counted $n$ has an explicit local certificate against the ordinary Brown equation. Residues $1+n!\equiv0\bmod p$ never contribute. The uniformity prescribes a prime and finds many indices, leaving open the reverse question at a prescribed index. No comparison of these counts of **primes** with the much smaller known global bound on the number of possible Brown **indices** would be appropriate. No claims from other project drafts are needed as premises.

The key is a rigidity assertion for varying completely multiplicative signs that agree a distance two apart on almost all of one fixed progression. We give its proof in Sections 2–4. The only analytic inputs are listed in Section 8.

## 1. From factorial witnesses to sign agreements

Take $S\to\infty$ with $S\le p/4$. For $0\le s\le S$ with $h+s$ odd write $z_s=\lambda_p((h+s)!)$. Wilson's theorem gives $(h+s)!(h-s)!\equiv1\bmod p$ since $h+s$ is odd. For each $s>0$ with $z_s=-1$ and $r=(h+s)!\not\equiv-1\bmod p$, exactly one of $h+s,h-s$ is counted by $W_p(S)$, because $1+1/r=(1+r)/r$. Both indices are in range for large $p$ and distinct shifts give disjoint pairs.

At most $O(S^{2/3})$ shifts $s$ have $(h+s)!\equiv-1\bmod p$. Indeed if two consecutive occurrences are distance $j$ apart, the earlier $s$ satisfies

$$
\prod_{i=1}^{j}(h+s+i)\equiv1\bmod p.
$$

This has at most $j$ possible roots. The number of shifts is at most $1+\sum_{j\le D}j+S/D$ with $D=\lfloor S^{1/3}\rfloor$, by counting longer gaps separately.

Put $\ell=1$ for $p\equiv3\bmod4$, and $\ell=3$ for $p\equiv1\bmod4$. On odd integers write $\chi_8(t)=(2/t)$, $\chi_{-8}(t)=(-2/t)$ as Jacobi symbols. Define

$$
\mathcal T_1=\lbrace1,\chi_{-8}\rbrace,\qquad \mathcal T_3=\lbrace1,\chi_8\rbrace,
 \qquad r_1=5,\quad r_3=3.
$$

Each multiplier $\tau\in\mathcal T_\ell$ takes the same value at $t,t+2$ whenever $t\equiv\ell\bmod4$. Its nontrivial choice takes value $-1$ at $r_\ell$. For $p>5$ choose $\tau$ so that $\tau(r_\ell)\lambda_p(r_\ell)=1$. Define a completely multiplicative sign $f$ by $f(q)=\tau(q)\lambda_p(q)$ at odd primes $q\ne p$ and $f(2)=f(p)=1$.

For $1\le t\le x=\lfloor S\rfloor$ with $t\equiv\ell\bmod4$ take $s=(t-1)/2$. Then $h+s$ is odd and $s+2\le S$ for large $S$. We have

$$
z_s z_{s+2}=\lambda_p((2s+1)(2s+3))=f(t)f(t+2).
$$

A mismatch requires a negative sign at one of the two shifts. The shift zero is allowed as one exception. In particular if $W_p(S)=o(S)$ then

$$
\operatorname{card}\lbrace1\le t\le x:t\equiv\ell\bmod4,\ f(t)\ne f(t+2)\rbrace=o(x).     \tag{4}
$$

## 2. A rigidity lemma and the correlation input

**Lemma.** Let $x\to\infty$ along a sequence and let $f=f_x:\mathbb N\to\lbrace-1,1\rbrace$ be completely multiplicative with $f(2)=f(r_\ell)=1$ for fixed $\ell\in\lbrace1,3\rbrace$. Under (4) one has

$$
\sum_{\substack{q\le x,\ q\ {\rm prime}\cr f(q)=-1}}\frac1q=o(1). \tag{5}
$$

The functions may vary arbitrarily with $x$ subject to these hypotheses.

Suppose (5) fails. Pass to a strictly increasing subsequence with the sum bounded away from zero. By diagonal extraction assume that $f(n)\to f_\infty(n)$ at each fixed $n$, and that the following limits exist for every fixed modulus $d\ge1$ and residue $b$:

$$
L_d(b)=\lim_{x\to\infty}\frac1x
 \sum_{\substack{x\le n\le2x\cr n\equiv b\bmod d}} f(n),\qquad
 B=L_1(0).
$$

By [T, Lemma 2.2] the same limits hold if $x$ in the displayed average is replaced by $x/y$ for any fixed $y\ge1$, with the function still $f_x$. That lemma bounds the difference by $O(d(\log x)^{-1/400})$ for $1\le y\le(\log x)^{10}$. By partitioning into finitely many dyadic intervals and then letting the omitted tail shrink to zero, we also have

$$
\lim_{x\to\infty}\frac{y}{x}
 \sum_{\substack{n\le x/y\cr n\equiv b\bmod d}} f(n)=L_d(b).        \tag{6}
$$

Thus for $e=\gcd(b,d)$, complete multiplicativity gives

$$
L_d(b)=\frac{f_\infty(e)}e\thinspace L_{d/e}(b/e).
$$

Also by (4) and (6),

$$
L_d(b)=L_d(b+2)\quad\text{if }4\mid d,\ b\equiv\ell\bmod4.      \tag{7}
$$

We first show that if $L_d(b)=B/d$ for every $d,b$, then $B^2=1$. Let $E(x)$ denote the count in (4). On the subsequence choose

$$
\omega(x)=\min\left(\log(3x),\sqrt{x/(1+E(x))}\right)
$$

and extend by $\log(3x)$ elsewhere, changing finitely many values to keep $\omega\ge1$. This tends to infinity. Partial summation over the progression gives

$$
\frac1{\log\omega(x)}
 \sum_{\substack{x/\omega(x)\le t\le x\cr t\equiv\ell\bmod4}}
 \frac{f(t)f(t+2)}t=\frac14+o(1),                               \tag{8}
$$

since the unnormalized error from disagreements is at most $2\omega(x)E(x)/x=o(1)$.

Write $\psi_0,\psi_1$ for the principal and nonprincipal Dirichlet characters modulo four. The indicator in (8) equals

$$
\frac12\big(\psi_0(t+2)+\psi_1(\ell+2)\psi_1(t+2)\big).
$$

Apply [T, Theorem 1.4] twice, with $g_1=f$, $g_2=f\psi_i$, $h=2$. Both are real multiplicative functions taking values in $[-1,1]$. The assumed progression limits imply $g_1\in U(x,\eta^{-1},\eta)$ in [T, Definition 1.1] for every fixed sufficiently small $\eta>0$ along our sequence once $x$ is sufficiently large, by checking finitely many moduli. For each correlation [T] therefore gives the product of the two dyadic means plus $o(1)$, by taking the upper limit for fixed $\eta$ and then letting $\eta\downarrow0$. This uses the uniform quantifiers for changing functions in that theorem. The limiting means are $B$ for $f$, $B/2$ for $f\psi_0$ and $0$ for $f\psi_1$. Thus (8) also equals $B^2/4+o(1)$, proving the assertion. In particular the $L_d(b)$ cannot all vanish.

## 3. Proving uniformity in residue classes

For a fixed Dirichlet character $\psi$ modulo $d$ set

$$
M_\psi=\lim_{x\to\infty}\frac1x\sum_{n\le x} f(n)\overline{\psi(n)}.
$$

These limits exist by (6). At least one is nonzero, by reducing any residue with nonzero limit to a unit class via the gcd formula and using Fourier inversion on the finite group of units. Modulus one is included.

If $M_\psi\ne0$, then

$$
\sum_{\substack{q\ {\rm prime}\cr q\nmid d}}
 \frac{|f_\infty(q)\overline{\psi(q)}-1|^2}{q-1}
 \le |M_\psi|^{-2}.                                            \tag{9}
$$

Indeed, for any finite list of such primes, the functions $1_{q\mid n}-1/q$ on the integers $n\le x$ become mutually orthogonal in the normalized inner product as $x\to\infty$, with squared norms tending to $(q-1)/q^2$. Their correlations with $f(n)\overline{\psi(n)}$ tend by (6) to

$$
M_\psi\big(f_\infty(q)\overline{\psi(q)}-1\big)/q.
$$

Projection on their span, or expanding the squared error of the limiting orthogonal projection coefficients, gives (9) first on every finite list, hence on the full sum.

Every character with nonzero coefficient is induced by the same primitive real character $\chi$ of some conductor $D$. To see this, for two such coefficients apply (9) and the triangle inequality squared away from both moduli. Their character quotient $\zeta$ then has $\sum_q(1-\operatorname{Re}\zeta(q))/q<\infty$. This forces it to be principal. Otherwise bounded partial sums give $L(v,\zeta)=O(1)$ as real $v\downarrow1$, whereas the absolute Euler product for $v>1$ gives

$$
\log|L(v,\zeta)|=\sum_q\operatorname{Re}\zeta(q)/q^v+O(1)
                  =\log(1/(v-1))+O(1)
$$

by comparison with the zeta function. Applying the same argument to a character and its conjugate, whose coefficients are conjugate because $f$ is real, shows its square is principal. Uniqueness of induction here also follows directly by CRT, taking the least exponent at each prime power through which the unit character factors. The conductor $D$ divides eight times an odd squarefree number. Indeed all units congruent to one modulo an odd prime are squares modulo every power of that prime by successive lifting. The same holds for units congruent to one modulo eight at powers of two, lifting an odd root from $2^j$ to $2^{j+1}$ by adding $2^{j-1}$ if necessary for $j\ge3$.

When $D\mid d$, the coefficient of the induced character at $d$ is

$$
M_d=M_\chi\prod_{\substack{q\mid d\cr q\nmid D}}
 \left(1-\frac{f_\infty(q)\overline{\chi(q)}}q\right),             \tag{10}
$$

by inclusion-exclusion and (6). Existence of one nonzero coefficient and (10) imply $M_\chi\ne0$ and all $M_d\ne0$. Fourier inversion gives for unit $b$ modulo $d$

$$
L_d(b)=
 \begin{cases}
  \chi(b)M_d/\varphi(d),&D\mid d,\\
  0,&D\nmid d.
 \end{cases}                                                    \tag{11}
$$

Suppose an odd prime $r$ divides $D$. Take $d=\operatorname{lcm}(8,D)$ and choose $b\equiv\ell\bmod4$, $b\equiv-2\bmod r$, with both $b,b+2$ units at all other odd primes dividing $d$. Such a choice exists by CRT, including when another prime is three. Then $L_d(b)\ne0$, while

$$
L_d(b+2)=\frac{f_\infty(r)}r L_{d/r}((b+2)/r)=0
$$

by (11) since $r$ occurs just once in $d$ and $D\nmid d/r$. This contradicts (7), so $D\mid8$. Now (7) for $d=8$ shows $\chi(b)=\chi(b+2)$ for $b\equiv\ell\bmod4$. Inspecting the four real characters on the units modulo eight gives exactly the choices $\mathcal T_\ell$ there.

For any odd prime $r$, take $d=8r^2$ and $b\equiv\ell\bmod4$ with $b+2\equiv r\bmod r^2$. Then

$$
\frac{\chi(b) M_{8r^2}}{\varphi(8r^2)}
 =L_{8r^2}(b)=L_{8r^2}(b+2)
 =\frac{f_\infty(r)}r\thinspace\frac{\chi((b+2)/r) M_{8r}}{\varphi(8r)} .
$$

The two $M$'s coincide by (10), and the ratio of the totients is $r$. Hence $f_\infty(r)=\chi(r)$ for every odd prime. Since $f_\infty(r_\ell)=1$, the nontrivial choice is excluded and $D=1$. Thus $f_\infty$ is identically one, including at two. Formulas (10) and (11) give $L_d(b)=B/d$ for all unit classes and the gcd formula gives this for all classes. Section 2 yields $B^2=1$.

## 4. A mean of absolute value near one

Write $M(y)=y^{-1}\sum_{n\le y}f(n)$ for the current function $f_x$. By (6), $M(x)=B+o(1)$. The identity $\log n=\sum_{q^j\mid n,\ j\ge1}\log q$, with $q$ prime, gives

$$
M(x)=\sum_{q\le x}\frac{\log q}{q\log x} f(q)\thinspace M(x/q)+o(1).    \tag{12}
$$

Indeed replacing $\log n$ by $\log x$ costs $O(1/\log x)$ after division by $x\log x$, and powers $j\ge2$ cost $O(1/\log x)$ by absolute summation. The weights on the right sum to $1+o(1)$ by the prime number theorem and partial summation. As $|B|=1$, the weighted average of $1-|M(x/q)|$ tends to zero.

For every fixed $0<\sigma<1$, [GS, Corollary 3] gives asymptotic equicontinuity of $|M(x^u)|$ for $\sigma\le u\le1$. We use only the restricted range $1\le w\le\sqrt y$ justified in the proof on pp. 1216–1217. In this range the difference between $|M(y)|$ and $|M(y/w)|$ in absolute value is

$$
\ll z^{1-2/\pi}\log(1/z)+\frac{\log\log y}{(\log y)^{2-\sqrt3}},
 \qquad z=\frac{\log(2w)}{\log y}.
$$

Use $y=x^u$, $w=x^{u-v}$ for $\sigma\le v\le u\le1$ with $u-v\le\sigma/2$. This suffices for equicontinuity. It follows that $|M(x^u)|\to1$ uniformly on this interval. If this failed, a subsequence and a fixed subinterval of positive length would have a fixed positive deficit throughout by equicontinuity and compactness. The corresponding primes $q$ with $1-\log q/\log x$ in that subinterval have weight tending to its length in (12), which is impossible. The means are real and their jumps on this range have magnitude at most $2x^{-\sigma}$. Thus the sign cannot change for large $x$, and

$$
M(x/q)=B+o(1)\qquad(q\le x^{1-\sigma})                         \tag{13}
$$

uniformly.

If the negative primes up to $x^{1-\sigma}$ have reciprocal sum at least a fixed $\delta>0$ along a subsequence, select a subset with sum between $\delta$ and $\delta+1$. Let $C(n)$ count the selected primes dividing $n$. By counting multiples,

$$
\frac1x\sum_{n\le x}C(n)^2\le\delta+1+(\delta+1)^2 .
$$

Only $o(x)$ of the integers $n\le x$ have $f(n)\ne B$, so Cauchy–Schwarz gives $x^{-1}\sum_{n\le x} C(n)(1-B f(n))=o(1)$. But expansion over the selected primes and (13) give the lower bound

$$
\sum_{q\ {\rm selected}}\frac{1+B M(x/q)+O(q/x)}q
 \ge 2\delta-o(1).
$$

Hence the reciprocal sum of the negative primes up to $x^{1-\sigma}$ tends to zero. The remaining primes have reciprocal sum $-\log(1-\sigma)+o(1)$ by the prime number theorem. Sending $\sigma\downarrow0$ proves (5), contradicting our subsequence. This completes the rigidity lemma.

## 5. All primes at power radii

If (1) fails, there is a sequence with $W_p(S)=o(S)$. Fix $\ell$ and $\tau$ by passing to a subsequence. Sections 1–4 give (5). Choose

$$
\theta_0<\gamma<\min(1/4,\theta_0+\epsilon),\qquad
 1/4<1/4+\nu<\sqrt e\thinspace\gamma
$$

with fixed $\nu>0$. Set $Y=p^\gamma\le x$ eventually and $U=p^{1/4+\nu}<p$. On odd integers $n\le U$ we have $f(n)=\tau(n)\lambda_p(n)$. Its mean there tends to zero by [HB] applied to the four odd classes modulo eight. On $n=8j+b$ use $\lambda_p(8j+b)=\lambda_p(8)\lambda_p(j+8^{-1}b)$ with the inverse taken modulo $p$. The sum on each interval of length $\asymp U$ is $o(U)$ by taking the Burgess integer $r\ge2$ with $r>1/(4\nu)$ and $0<\beta<\nu/r-1/(4r^2)$.

Therefore a proportion $1/2+o(1)$ of odd $n\le U$ have $f(n)=-1$. Each is divisible by some odd prime $q$ with $f(q)=-1$. Counting odd multiples, primes $q\le Y$ contribute proportion $o(1)$ by (5), while all $Y<q\le U$ together contribute at most

$$
\sum_{Y<q\le U}\frac1q+O(\pi(U)/U)
 =\log((1/4+\nu)/\gamma)+o(1)<1/2
$$

with a fixed gap for large $p$. This contradiction proves (1).

## 6. Exceptional primes at logarithmic powers

One uniform consequence of Sections 1–4 is useful in both estimates. Given any fixed $\eta>0$, some $c>0$ has the property that for all large $S\le p/4$, if $W_p(S)<cS$ then for some $\tau\in\lbrace1,\chi_8,\chi_{-8}\rbrace$,

$$
\sum_{\substack{3\le q\le S,\ q\ {\rm prime}\\
      \tau(q)\lambda_p(q)=-1}}\frac1q <\eta .                  \tag{14}
$$

Otherwise choose $c\downarrow0$, $S\to\infty$, fix the progression by a subsequence, and apply (5).

Let $L=\log X$, $S=L^A$, and choose $1<A'<A$. Use consecutive dyadic bands $(P,2P]$ starting at $P=L^{A'}$ and stopping before their upper endpoints exceed $S$. Over these bands the reciprocal sum of primes tends to $\log(A/A')>0$, since the final incomplete band has reciprocal mass $o(1)$. For sufficiently small fixed $\eta$ in (14) at least one band satisfies

$$
\sum_{P<q\le2P}s_q\ge D/2,\qquad
 s_q=\tau(q)\lambda_p(q),\qquad D=\operatorname{card}\lbrace P<q\le2P:q\ {\rm prime}\rbrace.
$$

Indeed if every band failed, negative primes would be more than one fourth by number in each, hence at least one eighth by reciprocal mass.

Fix a band and twist and let $J$ count such primes $p\in[X,2X)$. Put $k=\lfloor L/\log(2P)\rfloor$. The prime number theorem gives $k=o(D)$ uniformly since $A'>1$. For the elementary symmetric sums $e_j$ in the $D$ signs, with $e_0=1$, differentiation of $\prod_q(1+s_q z)$ gives

$$
j e_j = \left(\sum_q s_q\right)e_{j-1}-(D-j+2)e_{j-2}
 \quad (2\le j\le k).
$$

Induction gives $e_j\ge D e_{j-1}/(3j)$ for $1\le j\le k$, since the subtraction costs at most $3(j-1)e_{j-1}$ using the preceding step. In particular $e_k\ge(D/3)^k/k!$.

Set $a_m=\tau(m)$ for products $m$ of $k$ distinct primes in the band and zero otherwise. Such $m$ are odd squarefree with $m\le X$. Then $\sum_m a_m\lambda_p(m)=e_k$ and $\sum_m|a_m|^2=\binom Dk\le D^k/k!$. By [HB95, Theorem 1] with integer parts at $2X,X$, for every fixed $\delta>0$,

$$
J\big((D/3)^k/k!\big)^2\ll_\delta X^{1+2\delta}D^k/k!,
 \qquad J\ll_\delta X^{1+2\delta}(9k/D)^k.
$$

Uniformly over the bands,

$$
k\log(9k/D)
 =-L+\frac{L\log L}{\log(2P)}+o(L)
 \le -(1-1/A')L+o(L),
$$

using $\log D=\log(2P)+O(\log\log P)$. Choose $A'$ close enough to $A$ and then $\delta$ small enough to leave $1/A'+2\delta<1/A+\xi$. Summing over three twists and $O(\log L)$ bands proves (2).

## 7. Exceptional primes at subpower radii

For $Y=S=\exp(aR)$, choose small fixed $0<\kappa,\delta<1/10$ and let $\mathcal Q$ consist of primes $Y^{1-\kappa}<q\le Y$. Their reciprocal sum $H$ tends to $-\log(1-\kappa)>0$. Taking $\eta$ sufficiently small in (14), each exceptional prime has a twist with

$$
\sum_{q\in\mathcal Q}\tau(q)\lambda_p(q)/q\ge h_\kappa>0
$$

for a fixed constant $h_\kappa$. Take

$$
k=\left\lceil\frac{(1/2+\delta)L}{(1-\kappa)\log Y}\right\rceil .
$$

Expand the $k$-th power as $\sum_m a_m\lambda_p(m)$. The coefficients depend on $\tau$ and the band, with

$$
X^{1/2+\delta}\le m\le Y^k,\qquad
 |a_m|\le k!/m,\qquad \sum_m|a_m|\le H^k.
$$

The first two inequalities refer to the support. For each exceptional prime $p$, there is a dyadic slice $N\le m<2N$ on which the absolute value of the signed sum $\left|\sum_{N\le m<2N}a_m\lambda_p(m)\right|$ is at least $h_\kappa^k/(C L)$, since $\log(Y^k)=O(L)$.

Group these primes by a choice of slice $N$ and twist $\tau$. Fix such a group of size $J$. For distinct $p,p'$ in this set, [HB] bounds the inner product of the corresponding rows $(\lambda_p(m)) _ {N\le m<2N}$ by $O_\delta(NX^{-b_\delta})$ for some $b_\delta>0$. Indeed the product is the nonprincipal character of cubefree modulus $pp'\le4X^2$ and $N\ge X^{1/2+\delta}/2$. Take $r\ge2$ with $r>1/(2\delta)$ and $0<2\beta<\delta/r-1/(2r^2)$ in [HB]. Each diagonal is at most $N$ for integral dyadic $N$. The Gram matrix thus has operator norm $O_\delta(N(1+J X^{-b_\delta}))$ by the absolute row sums. Applying the corresponding squared operator bound to the sliced coefficients gives

$$
J h_\kappa^{2k}/(C L)^2
 \ll_\delta (1+J X^{-b_\delta}) N\sum_{N\le m<2N}|a_m|^2
 \le (1+J X^{-b_\delta})k! H^k .
$$

Here

$$
\log\big((C L)^2 k! (H/h_\kappa^2)^k\big)
 =\left(\frac{1/2+\delta}{2a(1-\kappa)}+o(1)\right)R,
$$

since $\log k=(1/2+o(1))\log L$. This is $o(L)$, so the term proportional to $J X^{-b_\delta}$ is absorbed. Summing over $O(L)$ slices and three twists, then choosing $\delta,\kappa$ sufficiently small in terms of $a,\xi$, proves (3). This step avoids an $X^\delta$ loss from the quadratic large sieve at the smaller exceptional scale.

## 8. Sources and hypotheses checked

- [T] J. Teräväinen, [On binary correlations of multiplicative functions](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BF5B3E00B641B08FE535146B82585AA6/S2050509418000105a.pdf/on_binary_correlations_of_multiplicative_functions.pdf), Forum Math. Sigma 6 (2018), [DOI](https://doi.org/10.1017/fms.2018.10), Definition 1.1 and Theorem 1.4, pp. 3–4, Lemma 2.2, p. 14. The progression uniformity in Theorem 1.4 is required of the first factor only. The changing functions and the interval $[x/\omega(x),x]$ are important here.
- [GS] A. Granville and K. Soundararajan, [Decay of mean-values of multiplicative functions](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9BE47DD2587F7A1078B1D9219B5B3F82/S0008414X00031552a.pdf/decay-of-mean-values-of-multiplicative-functions.pdf#page=6), Canad. J. Math. 55 (2003), [DOI](https://doi.org/10.4153/CJM-2003-047-0), Corollary 3, p. 1196 and proof, pp. 1216–1217. We use only $w\le\sqrt y$ in §4. A literal extension to $w=y/10$ would fail for a nonprincipal character modulo three, whose mean at ten is $1/10$ but whose mean at $y$ tends to zero.
- [HB] D. R. Heath-Brown, [Burgess's Bounds for Character Sums](https://arxiv.org/pdf/1203.5219v2#page=1), in *Number Theory and Related Fields*, Springer Proc. Math. Stat. 43 (2013), [DOI](https://doi.org/10.1007/978-1-4614-6642-0_10), Section 1, (1). For a nonprincipal character of cubefree modulus $D$, on any interval of length $N$, we use $\ll_{r,\beta} N^{1-1/r}D^{(r+1)/(4r^2)+\beta}$ for fixed integer $r\ge2$ and fixed $\beta>0$.
- [HB95] D. R. Heath-Brown, [A mean value estimate for real character sums](https://doi.org/10.4064/aa-72-3-235-275), Acta Arith. 72 (1995), Theorem 1, p. 237. Checked in the local journal PDF L057. For odd squarefree $m,n$ the theorem bounds $\sum_{m\le M}^\ast|\sum_{n\le N}^\ast a_n(n/m)|^2$ by $O_\delta((MN)^\delta(M+N)\sum_{n\le N}^\ast|a_n|^2)$. Only Section 6 uses this theorem.
- The [prime number theorem](https://dlmf.nist.gov/27.2.E3) and partial summation give all estimates here concerning unrestricted prime counts and reciprocal masses. In particular the reciprocal mass from $y^u$ to $y^v$ is $\log(v/u)+o(1)$ for fixed $0<u<v$, and the sum of $(\log q)/q$ up to $y$ is $(1+o(1))\log y$.
