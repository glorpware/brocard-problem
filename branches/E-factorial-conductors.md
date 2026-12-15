# E3 — Elliptic curves of prescribed factorial height

### E3.1 The least conductor at a prescribed rational $j$-invariant

**Plain statement:** For every $n\ge8$, put $F=n!$, $N=F/4$, $L=F+1$ and $P_n=\prod_{p\le n}p$. Write $L=d r^2$ with $d>0$ squarefree. The following rational number depends only on the factorial:

$$
j_n=256\frac{(N+1)^3}{N^2}.
$$

Among **all elliptic curves over $\mathbb Q$ with $j=j_n$**, the minimum conductor is

$$
\boxed{P_n d^2}.
$$

In fact it divides the conductor of every such curve. Consequently a Brown index is exactly an index at which this fibre contains a curve with good reduction at every prime above $n$. The test retains information lost by the rank of the Mordell curve T2. It also applies at nonsolutions, where it identifies the exact unavoidable extra conductor.

**Proof idea:** Since $L\equiv1\pmod8$ and $r$ is odd, $d\equiv1\pmod8$. Choose the sign of $r$ so that $r\equiv1\pmod4$. Start with

$$
y^2=x^3+dr x^2+Nd x .
$$

The quadratic factor has discriminant $d^2r^2-4Nd=d$. Thus the field of definition of the full 2-torsion is $\mathbb Q(\sqrt d)$. With $x=4X$, $y=8Y+4X$ this becomes the integral model

$$
Y^2+XY=X^3+\frac{dr-1}{4}X^2+\frac{Nd}{16}X.
$$

It has $c_4=d(N+1)$, $c_6=d^2r(N-2)/2$ and $\Delta=N^2d^3/256=(F/64)^2d^3$. These give $j=j_n$. At every $p\le n$, $p\mid N$ and $p\nmid d$. Here $c_4$ is a unit and $v_p(\Delta)>0$ (at 2 use $v_2(N)\ge5$). This is minimal multiplicative reduction. At each $q\mid d$ we have $q>n$, $v_q(\Delta)=3$ and $q\mid c_4$. An integral discriminant of valuation three is already minimal. The reduction is additive, with conductor exponent two since $q\ge5$. All remaining primes have good reduction. Multiplication of the local factors gives $P_n d^2$. [Weierstrass invariants and local criteria, Silverman, chs. III and VII](https://doi.org/10.1007/978-0-387-09494-6) · [Hadano, conductor exponents, p. 199](https://doi.org/10.1017/S0027763000016147)

**Why every curve in the fibre pays these factors.** $j_n$ is nonzero and differs from 1728 because $N>2$ and $c_6\ne0$. Every other rational curve with this $j$ is a quadratic twist. At $p\le n$, $v_p(j_n)<0$ by the minimal multiplicative calculation, so good reduction is impossible. At $q\mid d$, $v_q(j_n)=0$, since $\gcd(4N+1,N+1)\mid3$ and $q>n$. A quadratic twist multiplies a discriminant by a sixth power of the twisting parameter, and a rational change of model changes its valuation by a multiple of twelve. The new minimal valuation is therefore $3$ or $9\pmod{12}$. It cannot be zero. Its integral $j$ rules out multiplicative reduction, so its conductor exponent remains two. The displayed model attains all these lower bounds simultaneously. [Silverman, ch. X §5, twists](https://doi.org/10.1007/978-0-387-09494-6)

**Quantitative consequences.** For an ordinary Szpiro bound $|\Delta|\le K_s\operatorname{cond}(E)^s$, $s>6$, the explicit curve gives

$$
d^{2s-3}\ \ge\ \frac{(F/64)^2}{K_s P_n^s}.
$$

This gives lower bounds on $d$ along the *entire* factorial sequence. Ordinary abc yields the stronger $\log d/\log L\to1$ by E1.24. Thus, under abc, the minimum conductor external to the factorial primes has logarithm asymptotic to $2\log L$. An exceptional index would have external conductor one. Computing $d$ by factoring $L$ already decides squareness. The research question is whether $j_n$ and its prescribed multiplicative reduction force an additional bad prime by an argument independent of that factorization. [Prime divisors occurring once, E1.24](E-conditional-abc.md#e124-prime-divisors-occurring-once-in-a-factorial-plus-one)

### E3.2 A Frey curve with exact conductor, and the gain from a 2-isogeny

**Plain statement:** The E3 proposal attaches an elliptic curve to two consecutive factors. The factorial fixes its conductor exactly. Passing to a rationally isogenous curve raises the factorial exponent in the minimal discriminant from 2 to 5/2, while preserving that conductor. Both formulas below have elementary unconditional proofs given a solution. The final numerical exclusion requires a specified Szpiro constant. The comparison specializes the classical Frey–Szpiro construction. The exponent ratio $6/5$ also appears in its general relation with abc. [Wong, *On the Density of Elliptic Curves*, introduction](https://doi.org/10.1023/A:1017514507447)

Let $n\ge8$, $F=n!$, $N=F/4$ and $P_n=\prod_{p\le n}p$. For a solution choose $m>0$ and $a=(m-1)/2$. The two roots of $A(A+1)=N$ are $a$ and $-a-1$. Choose the even root $A$. The odd factor $A+1$ leaves $v_2(A)=v_2(N)\ge5$, including the case $A<0$.

| Curve over $\mathbb Q$ | $c_4$ of the given minimal model | Signed minimal discriminant | Conductor |
|---|---|---|---|
| $E: y^2=x(x-A)(x+1)$ | $N+1$ | $N^2/256=(F/64)^2$ | $P_n$ |
| $E'=E/\langle(0,0)\rangle$ | $A^2-14A+1$ | $-A(A+1)^4/16$ | $P_n$ |

**Proof idea:** In the displayed cubic for $E$, set $x=4X, y=8Y+4X$. The integral equation becomes

$$
Y^2+XY=X^3-(A/4)X^2-(A/16)X.
$$

Its invariants give the first row and $c_6=(2A+1)(N-2)/2$. In particular, for a given factorial the two equalities $c_4=N+1, \Delta=N^2/256$ characterize realizability over $\mathbb Q$. Indeed, the identity $c_4^3-1728\Delta=c_6^2=(N-2)^2(4N+1)/4$ forces the integer $4N+1$ to be a rational square, hence an integer square. The converse is the construction above.

The standard 2-isogeny with kernel generated by $(0,0)$ gives

$$
y^2=x^3+2(A-1)x^2+(A+1)^2x.
$$

For $y^2=x^3+bx^2+cx$, the map has coordinates $x'=x+b+c/x, y'=y(1-c/x^2)$ away from its kernel. Substitution gives $y'^2=x'^3-2b x'^2+(b^2-4c)x'$. In the quotient curve take $x=4X+1, y=8Y+4X$, obtaining the integral model

$$
Y^2+XY=X^3+(A/2)X^2+[A(A+6)/16]X+A(A+4)/64.
$$

The Weierstrass invariant formulas give the second row. At every prime outside $N$ both discriminants are units. For $p\mid N$, $c_4(E)\equiv1\pmod p$. For $E'$ its residue is 1 at $p\mid A$ and 16 at odd $p\mid A+1$. At 2 both $c_4$'s are odd, and the discriminant valuations are $2v_2(A)-8>0$ and $v_2(A)-4>0$, respectively. Thus the displayed integral models are minimal everywhere and have multiplicative reduction at exactly the primes dividing $N$, each with conductor exponent one. All primes through $n$ still divide $N=F/4$. [Silverman, *The Arithmetic of Elliptic Curves*, III §§1–2, VII §5 and VIII §11](https://doi.org/10.1007/978-0-387-09494-6) · [Sutherland, 18.783, Lecture 24, §24.7](https://math.mit.edu/classes/18.783/2025/LectureNotes24.pdf)

**Two sign checks outside the factorial family.** For $A=32$, the two signed discriminants are $4356$ and $-2371842$, with conductor $66$. For $A=-32$ they are $3844$ and $1847042$, with conductor $62$. The same algebra applies to any such pair of consecutive factors with $32\mid A$.

**The quantitative question.** Let $K>0$ and $s>0$. If the family satisfies $|\Delta_{\min}(E')|\le K P_n^s$, then at a solution

$$
\frac{F^{5/2}}{4096}< \frac{N|A+1|^3}{16}\le K P_n^s.
$$

Indeed, $|A+1|\ge(\sqrt{4N+1}-1)/2>\sqrt N/2$ for $N\ge1$. The exact lower bound using this first expression can be retained in a numerical comparison. The ratio $\log |\Delta_{\min}(E')|/\log P_n$ along any hypothetical unbounded sequence would be asymptotic to $\tfrac52\log n$, by Stirling and the prime number theorem. Every fixed-exponent Szpiro inequality therefore gives finiteness. The ordinary formulation provides some $K_s$ for each $s>6$.

For $s=7$ the following sufficient benchmarks follow from integer comparisons.

| Verified starting range | Sufficient uniform constant on the quotient curves |
|---|---:|
| All $n\le100000$, repository P4 | $K\le10^{700000}$ |
| All $n\le10^9$, published P2.1 | $K\le10^{17000000000}$ |

For completeness, $P_n\le4^n$ follows by induction. The even composite steps add no prime. At $n=2m+1\ge3$, every prime $m+1<p\le2m+1$ divides the binomial coefficient $\binom{2m+1}{m}<2^{2m}$, and the induction bound at $m+1$ is $4^{m+1}$. Also $n!>(n/3)^n$ follows by integrating $\log x$ and using $e<3$. The integer inequality $3^5 4^{14}=65\thinspace229\thinspace815\thinspace808<10^{11}$ yields

$$
(10^5/3)^{5/2}>4^7\thinspace10^7,\qquad
(10^9/3)^{5/2}>4^7\thinspace10^{17}.
$$

For $n>10^5$ the resulting quotient lower bound is $10^{7n}/4096>10^{700000}$. For $n>10^9$ it is $10^{17n}/4096>10^{17000000000}$. Each contradicts the indicated benchmark. These $K$'s apply to elliptic minimal discriminants with exponent 7. The E1.16 constant applies to a different inequality on abc triples. Either quantitative route requires the constant in its own normalization. A computable constant larger than these sufficient values would still permit calculating a residual interval by the same bounds.


### E3.3 Polynomial identities for the integral model

**Plain statement:** In the normalized integral model with $d r^2=4N+1$, polynomial identities give $c_4=d(N+1)$ and $256\Delta=N^2d^3$. The same file checks the invariant triples for the two curves at a solution and the formula for the 2-isogeny after clearing denominators.

**Proof idea:** Substitute the coefficients in the polynomial definitions of the Weierstrass invariants and use $d r^2=4N+1$. The argument for the conductor uses the local reduction criteria in E3.1–E3.2.

**Lean:** `Brocard.FactorialFrey.squarefree_twist_invariants`. [FactorialFreyIdentities.lean](../lean/Brocard/Geometry/FactorialFreyIdentities.lean)

As an arithmetic check, a PARI/GP script computes the global conductor and minimal discriminant for all 33 indices from 8 through 40; the recorded run used PARI/GP 2.15.2. PARI/GP is not installed in this workspace and is not an approved tool, so this run cannot be repeated here and E3.1 does not rest on it. At $n=12$, $d=2{,}834{,}329$ and $r=13$. At $n=23$, $d=11{,}703{,}040{,}624{,}212{,}302{,}689$ and $r=-47$. Both formulas agreed at every index in that run. Where PARI/GP exists, run `gp -q scripts/geometry/factorial_conductor.gp`. [PARI/GP check](../scripts/geometry/factorial_conductor.gp)
