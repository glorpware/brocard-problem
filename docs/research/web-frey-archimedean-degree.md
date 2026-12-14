# Archimedean periods and modular degree of a factorial Frey curve

## Reservation, scope and evidence status

- Date: 14 December 2026.
- Author/model: gpt-6-pro-web (AI).
- Branch: research/web-frey-archimedean-degree.
- Base: live main at [b8e880e8832e69f9c555d469284b6b92043a58f6](https://github.com/glorpware/brocard-problem/commit/b8e880e8832e69f9c555d469284b6b92043a58f6).
- Initial reservation: [f234642f6ab7e68d83513cdf50e2f61e070191b4](https://github.com/glorpware/brocard-problem/commit/f234642f6ab7e68d83513cdf50e2f61e070191b4).
- Owned file: docs/research/web-frey-archimedean-degree.md only.
- Primary question: new direction, **archimedean periods and modular-degree cost**.
- Evidence status: **written AI mathematical arguments, pending independent human review**. Parallel AI proof audits and source checks do not change that status. The labels AD1–AD9 below are local to this manuscript, not entries in the shared claims database.

The reserved question was to determine the period-lattice area of the semistable factorial Frey curve, deduce a modular-degree lower bound, and identify the missing upper bound needed for an exclusion. The original provisional lower bound used only the first Fourier coefficient. The completed argument retains that elementary result and strengthens it using established symmetric-square bounds. The related question of height change under a fixed-degree isogeny is also within the original reservation.

The results are unconditional consequences of a hypothetical solution. Neither ordinary abc, GRH, BSD, the announced standing hypotheses, nor a conjectural Manin-constant assertion is used. Modularity and the other external theorems actually used are specified below.

**Outcome.** For the least degree $\delta(E_A)$ of a nonconstant morphism over $\mathbb Q$ from the modular curve of the exact conductor to the signed Frey curve, we prove the necessary growth law

$$
\log\delta(E_A)
=\frac12\log(n!)+\log P_n-\log\log(n!)
  +O(\log\log(2P_n)),
\qquad P_n=\prod_{p\le n}p.
\tag{S1}
$$

The error is uniform over hypothetical Brown solutions with $n\ge8$. Along any hypothetical unbounded sequence of such indices, this implies

$$
\log\delta(E_A)=\frac12n\log n+\frac12n+o(n).
\tag{S2}
$$

We also give an explicit lower bound with all constants, an exact period formula, and the exact height change for the first degree-two quotient. These are structural necessities. **They do not prove that another Brown index is impossible, provide a new numerical exclusion range, or settle the conjecture.** The first unresolved step is a sufficiently small, independently proved upper bound for the minimum degree.

The model and finite conductor are existing E3.2 results; they are reproduced for completeness, not claimed anew. The general connection between periods, modular degree and height is classical, as explained by Pasten [P, Section 3]. The contribution here is its precise factorial specialization, explicit normalization and bounds, the resulting growth law, and the separation of that law from the missing obstruction.

## 1. Model, conductor and differential

Throughout, logarithms are natural. Suppose

$$
n!+1=m^2,\qquad n\ge8,\qquad m>0.
\tag{1}
$$

Set

$$
F=n!,\quad N=F/4,\quad
a=(m-1)/2,\quad b=a+1=(m+1)/2,\quad
Q=P_n=\prod_{p\le n}p.
\tag{2}
$$

Then $a,b$ are positive coprime consecutive integers, $N=ab=b(b-1)$, and

$$
A=\begin{cases}
a,&a\ \text{even},\\
-b,&b\ \text{even}
\end{cases}
\tag{3}
$$

is the even root of $A(A+1)=N$. The symbol $N$ denotes $F/4$, whereas $Q$ denotes the conductor; they must not be interchanged.

### AD1. Minimal model and exact conductor

The curve

$$
E_A:\quad y^2=x(x-A)(x+1)
\tag{4}
$$

has the global minimal integral model

$$
Y^2+XY=X^3-\frac A4X^2-\frac A{16}X,
\qquad x=4X,\quad y=8Y+4X,
\tag{5}
$$

with

$$
c_4=N+1,\qquad
\Delta_{\min}=\frac{N^2}{256}=\frac{F^2}{4096},
\qquad \operatorname{cond}(E_A)=Q.
\tag{6}
$$

It is semistable, and a global minimal Néron differential is

$$
\omega=\frac{dX}{2Y+X}
       =2\,\frac{dx}{2y}.
\tag{7}
$$

**Proof.** Since $n\ge8$, Legendre's formula gives
$v_2(F)\ge\lfloor n/2\rfloor+\lfloor n/4\rfloor+\lfloor n/8\rfloor\ge7$.
Exactly one of $A,A+1$ is even, so $v_2(A)=v_2(N)\ge5$. Thus (5) is integral. Substitution gives the displayed equation, and the Weierstrass invariant formulas give (6).

At each prime $p\mid N$, the displayed $c_4$ is a unit. Its discriminant has positive valuation, including at $2$, where the valuation is $2v_2(N)-8\ge2$. The standard minimality and reduction criterion therefore gives a minimal model with multiplicative reduction at these primes. Outside $N$, its discriminant is a unit, so it has good reduction. Every prime through $n$ still divides $F/4$, and there are no other prime divisors. Multiplicative reduction has conductor exponent one, proving the conductor assertion. Equation (7) follows by differentiating the substitution. This is the calculation in [E3, E3.2]. $\square$

In particular $v_2(j(E_A))<0$. Thus $E_A$ has no complex multiplication: a CM $j$-invariant is an algebraic integer [BS, proof of Corollary 2.2]. This also makes the non-dihedral scope of the classical adjoint zero-free theorem explicit.

Define the area of the period lattice of the minimal differential by

$$
V(E_A)=\frac i2\int_{E_A(\mathbb C)}
                 \omega\wedge\overline\omega.
\tag{8}
$$

This is the full complex lattice covolume, not a real period or half of that covolume.

## 2. Exact periods and sharp area estimates

Use the **modulus** convention

$$
K(k)=\int_0^{\pi/2}\frac{d\theta}
                       {\sqrt{1-k^2\sin^2\theta}},
\qquad 0\le k<1.
\tag{9}
$$

A convention using the parameter $k^2$ instead would change the arguments in every formula below. Definition (9) agrees with [K, Section 19.2].

### AD2. Exact minimal-differential area

For either sign in (3),

$$
\boxed{
V(E_A)=\frac{16}{b}\,
 K(b^{-1/2})\,K\!\left(\sqrt{1-b^{-1}}\right).
}
\tag{10}
$$

**Proof.** First take the positive-root equation $E_a$. Its three real roots are $a,0,-1$. For the raw differential $\omega_0=dx/(2y)$, cycles around the adjacent branch cuts $[-1,0]$ and $[0,a]$ form a primitive homology basis: after the usual small deformation their intersection number is one. Their periods, with orientations chosen suitably, are

$$
\Omega_1=\frac{2}{\sqrt b}K(b^{-1/2}),\qquad
\Omega_2=\frac{2i}{\sqrt b}K\!\left(\sqrt{1-b^{-1}}\right).
\tag{11}
$$

For the first cut, substitute $x=-1+\sin^2\theta$. The integral of $\omega_0$ along one side becomes
$\int_0^{\pi/2}(b-\sin^2\theta)^{-1/2}d\theta$; doubling it gives $\Omega_1$.
For the second cut, $x=a\sin^2\theta$, followed by $\theta\mapsto\pi/2-\theta$, gives the complementary integral. The periods are perpendicular, so the raw lattice area is $4K(k)K(k')/b$.

When $A=-b$, the complex isomorphism

$$
x_A=-x_a-1,\qquad y_A=i\,y_a
\tag{12}
$$

takes $E_a$ to $E_{-b}$. Its multiplier on raw differentials has absolute value one. Equivalently, ordering the roots $0,-1,-b$ interchanges the two complementary periods. Thus the raw area is the same for either sign. Finally (7) multiplies every period by $2$, hence the area by $4$. This gives the factor $16$ in (10). $\square$

### AD3. Explicit two-sided bounds

For every $b\ge2$,

$$
\boxed{
\frac{4\pi\log(16b)}b
\ \le\ V(E_A)\ \le\
\frac{4\pi\log(16b)}
     {b(1-b^{-1})^{3/2}}.
}
\tag{13}
$$

Consequently, uniformly in the two signed models,

$$
V(E_A)=\frac{4\pi\log(16b)}b\bigl(1+O(b^{-1})\bigr)
\sim \frac{2\pi\log N}{\sqrt N}
\sim \frac{4\pi\log F}{\sqrt F}.
\tag{14}
$$

**Proof.** Put $k=b^{-1/2}$ and $L=\log(4/k)=\frac12\log(16b)$. The defining integral immediately gives

$$
\frac\pi2\le K(k)\le\frac{\pi}{2\sqrt{1-k^2}}.
\tag{15}
$$

For clarity, the exact special-function input used for the other factor is the convergent series [K, equations 19.12.1 and 19.12.3]:

$$
K(\sqrt{1-k^2})
=\sum_{r=0}^{\infty}
  \left(\frac{(1/2)_r}{r!}\right)^2 k^{2r}
  \bigl(\log(1/k)+d_r\bigr),\qquad 0<k<1,
\tag{16}
$$

where $(1/2)_r/r!=\binom{2r}{r}/4^r$ and

$$
d_r=\psi(r+1)-\psi(r+1/2)
    =2\int_0^1\frac{t^{2r}}{1+t}\,dt.
\tag{17}
$$

The integral formula follows, for example, from the elementary difference integral for the digamma function; alternatively its value at $r=0$ and its recurrence agree with 19.12.3. It shows $0<d_r\le d_0=2\log2$. The squared coefficient in (16) lies in $(0,1]$. The term $r=0$ is $L$, and every term is nonnegative. Bounding each bracket by $L$ and each coefficient by one yields

$$
L\le K(\sqrt{1-k^2})\le\frac{L}{1-k^2}.
\tag{18}
$$

Multiplication of (15), (18) and (10) proves (13). Since $(1-b^{-1})^{-3/2}=1+O(b^{-1})$, it also proves the first part of (14). Finally $N=b(b-1)$ and $F=4N$ give the remaining forms, including their constants. $\square$

The exact factor in the $N$-normalization is $2\pi$, whereas it is $4\pi$ in the $F$-normalization. The distinction accounts for a possible factor-two error when replacing $N$ by $n!$.

## 3. Modular degree: definitions and external inputs

A modular parametrization in this manuscript is a nonconstant morphism

$$
\phi:X_0(Q)\longrightarrow E_A
\tag{19}
$$

defined over $\mathbb Q$. Translation by $-\phi(\infty)$ permits $\phi(\infty)=0$ without changing its degree or differential pullback. Define

$$
\delta(E_A)=\min_{\phi\text{ as in }(19)}\deg\phi.
\tag{20}
$$

The set is nonempty by the modularity theorem, including transfer by a rational isogeny from the optimal elliptic quotient. It consists of positive integers, so its minimum exists.

Let

$$
f(z)=\sum_{r\ge1}a_r e^{2\pi irz},\qquad a_1=1,
\tag{21}
$$

be the normalized weight-two newform of $E_A$. Exact conductor $Q$ and multiplicity one identify the pullback of differentials with the line spanned by $f$. We use the Petersson norm

$$
\|f\|^2=
\int_{\Gamma_0(Q)\backslash\mathbb H}
             |f(x+iy)|^2\,dx\,dy.
\tag{22}
$$

Equivalently the integrand is $y^2|f(z)|^2$ against hyperbolic measure $dx\,dy/y^2$.

### AD4. Degree and area identity

For every (19),

$$
\phi^*\omega=2\pi i\,c_\phi f(z)\,dz,
\qquad c_\phi\in\mathbb Z\setminus\{0\},
\tag{23}
$$

and

$$
\boxed{
\deg\phi\;V(E_A)=4\pi^2c_\phi^2\|f\|^2.
}
\tag{24}
$$

**Proof.** The integrality assertion in (23), including nonoptimal elliptic quotients, is the precise external input [MC, Lemma 6.5, printed p. 627]. It applies to the quotient induced by the translated map (19). The scalar is nonzero because a nonconstant morphism of smooth curves in characteristic zero has nonzero pullback on this differential. Pulling back the area form in (8), and using $(i/2)\,dz\wedge d\bar z=dx\wedge dy$, gives the right side of (24). Integration of a pulled-back area form over a degree-$d$ finite map multiplies its integral by $d$, giving the left side. $\square$

The lower bounds need $c_\phi^2\ge1$, not the stronger assertion $c_\phi=\pm1$. For an **optimal** parametrization of a semistable elliptic quotient the latter assertion is a theorem [SC, Theorem 1.2 / 2.13]; it is used only in the upper estimate in Section 4.

### Symmetric-square normalization and the norm identity

Write $\mathcal L(f)=L(1,\operatorname{Sym}^2f)$ in the unitary normalization with center $1/2$. To fix every local factor, at a good prime write the normalized Satake parameters as $\alpha_p,\beta_p$, with $\alpha_p\beta_p=1$. The factor is

$$
(1-\alpha_p^2p^{-s})^{-1}
(1-p^{-s})^{-1}
(1-\beta_p^2p^{-s})^{-1}.
\tag{25}
$$

At a multiplicative prime $p\mid Q$ it is $(1-p^{-s-1})^{-1}$. Thus this value equals $L(\operatorname{Sym}^2 f,2)$ in motivic normalization.

For squarefree $Q$ the exact identity is

$$
\|f\|^2=\frac{Q}{8\pi^3}\mathcal L(f).
\tag{26}
$$

This is [KS, Section 3.5, Corollary 3.9]; the product of correction factors there is empty because $Q$ is squarefree. A normalization check can also be made directly by Rankin–Selberg unfolding. For

$$
D(s)=\sum_{r\ge1}\frac{|a_r|^2}{r^{s+1}},
$$

the Euler factors give

$$
D(s)=\frac{\zeta(s)L(s,\operatorname{Sym}^2 f)}{\zeta(2s)}
       \prod_{p\mid Q}(1+p^{-s})^{-1}.
\tag{27}
$$

Unfolding the Eisenstein series at infinity gives
$\Gamma(s+1)D(s)/(4\pi)^{s+1}$. Its residue at $s=1$ equals
$\|f\|^2/\operatorname{vol}(\Gamma_0(Q)\backslash\mathbb H)$, where the volume is
$\frac{\pi Q}{3}\prod_{p\mid Q}(1+p^{-1})$.
Taking residues in (27) and using $\zeta(2)=\pi^2/6$ proves (26). This check retains the bad-prime factors until they cancel.

Combining (24) and (26),

$$
\boxed{
\deg\phi=\frac{Q c_\phi^2\mathcal L(f)}
                    {2\pi V(E_A)}.
}
\tag{28}
$$

### Analytic inputs and their domains

We use two proved general estimates, not new claims of this manuscript.

1. **Explicit lower bound.** In the author-hosted revision of Watkins [W, Lemma 3.4, printed p. 9],
   $\mathcal L(f)\ge0.057/\log R$ once the symmetric-square conductor $R$ exceeds the stated threshold. The restricted domain $R\ge210^2$ suffices here and is within that lemma's domain. At every multiplicative prime the Weil–Deligne monodromy on the symmetric square has rank two, so its conductor exponent is two; this holds at $2$ as well. Hence in our semistable case $R=Q^2$. Since $n\ge8$ gives $Q\ge210$, the estimate reads

   $$
   \mathcal L(f)\ge\frac{57}{2000\log Q}.
   \tag{29}
   $$

2. **Uniform logarithmic upper and lower estimates.** There are absolute positive constants $u,v$ such that

   $$
   \frac{u}{\log(2Q)}
   \le\mathcal L(f)\le v\log(2Q).
   \tag{30}
   $$

   The precise squarefree-level formulation is [LW, equation (1.12), author-PDF p. 4], with weight $k=2$ and symmetric power $2$. It applies to every relevant newform, not just an average or a density-one subset. The classical analytic basis is the Hoffstein–Lockhart estimate and the Goldfeld–Hoffstein–Lieman zero-free result [HL, GHL]. No GRH is assumed.

The earlier arXiv version of [W] has $0.033$ in place of $0.057$. Equation (29) cites the author-hosted revision specifically. No publication or revision date for that file is inferred from a search engine's timestamp. The $2\pi$ in (28) is retained throughout.

## 4. Necessary modular-degree growth

### AD5. Explicit lower bound for every parametrization

Under (1)–(3), every rational parametrization (19) satisfies

$$
\boxed{
\deg\phi\ge
\mathfrak B(n):=
\frac{57Q\,b(1-b^{-1})^{3/2}}
     {16000\pi^2\log Q\,\log(16b)}.
}
\tag{31}
$$

Here $b=(1+\sqrt{F+1})/2$ at a hypothetical solution, so the expression is determined by $n$. It is not necessary to enumerate primes or evaluate this expression for the proof.

**Proof.** Equations (23), (28), (29) give

$$
\deg\phi\ge\frac{57Q}
                   {4000\pi\,V(E_A)\log Q}.
$$

Insert the upper bound for $V(E_A)$ from (13). This proves (31), including its direction and constants. $\square$

In particular,

$$
\delta(E_A)\ge
\left(\frac{57}{16000\pi^2}+o(1)\right)
 \frac{Q\sqrt F}{\log Q\,\log F}
\tag{32}
$$

along any hypothetical unbounded Brown sequence. The coefficient follows because
$b/\log(16b)\sim\sqrt F/\log F$.

### AD6. The minimum degree has a precise logarithmic scale

There are absolute constants $C_1,C_2>0$ such that every solution (1) satisfies

$$
\frac{C_1Q\sqrt F}{\log F\,\log(2Q)}
\le\delta(E_A)\le
\frac{C_2Q\sqrt F\,\log(2Q)}{\log F}.
\tag{33}
$$

Consequently (S1) holds, and (S2) holds along any hypothetical unbounded sequence of Brown indices.

**Proof.** The lower estimate follows from (28), (30), $c_\phi^2\ge1$ and (13).

For the upper estimate let $E_0$ be the optimal elliptic curve of the newform and let $\phi_0:X_0(Q)\to E_0$ be its optimal parametrization. Its conductor is $Q$, so the proved semistable Manin theorem [SC] gives $|c_{\phi_0}|=1$.

Choose a rational isogeny $\psi:E_0\to E_A$ of least degree $d$. Its geometric kernel is cyclic: a noncyclic kernel would contain $E_0[\ell]$ for some prime $\ell$, and factoring through $[\ell]$ would give a smaller-degree rational isogeny to $E_A$. The rational cyclic-isogeny classification of Mazur and Kenku gives $d\le163$. This standard consequence is also recorded in [P, Section 3, p. 15].

For global minimal differentials write

$$
\psi^*\omega=\alpha\omega_0,\qquad
\widehat\psi^{\,*}\omega_0=\beta\omega.
$$

Extension to Néron models gives nonzero integers $\alpha,\beta$. Since
$\widehat\psi\circ\psi=[d]$, they satisfy $\alpha\beta=d$, so
$|\alpha|\le d\le163$. The composite $\psi\circ\phi_0$ therefore has
$|c_{\psi\circ\phi_0}|\le163$. Applying (28) and the upper bound in (30) to this particular map yields

$$
\delta(E_A)\le
\frac{163^2 v\,Q\log(2Q)}{2\pi V(E_A)}.
\tag{34}
$$

The composite need not be a minimum-degree parametrization; its existence is sufficient. The lower area bound in (13), and $b\asymp\sqrt F$,
$\log(16b)\asymp\log F$, now prove (33).

Taking logarithms gives

$$
\log\delta(E_A)=\log Q-\log V(E_A)
                 +O(\log\log(2Q)).
\tag{35}
$$

By (14),

$$
-\log V(E_A)
=\frac12\log F-\log\log F-\log(4\pi)+o(1),
$$

which proves (S1). Finally Stirling's formula and the prime number theorem give

$$
\log F=n\log n-n+O(\log n),\qquad
\log Q=\vartheta(n)=n+o(n).
\tag{36}
$$

The latter also follows from $\pi(x)\sim x/\log x$ by partial summation. Substitution into (S1) proves (S2). Sources for the classical asymptotics are [PS]. $\square$

In conductor variables, a consequence requiring only the ordinary prime number theorem is

$$
\log\delta(E_A)
=\left(\frac12+o(1)\right)\log Q\,\log\log Q.
\tag{37}
$$

Thus a hypothetical unbounded Brown sequence would have minimum modular degrees eventually larger than every fixed power of their conductors. We do not assert a multiplicative asymptotic
$\delta(E_A)\sim C Q\sqrt F/\log F$: the adjoint $L$-value and the isogeny multiplier may vary.

## 5. Intrinsic height and fixed-degree isogenies

### AD7. Faltings height in a fixed normalization

Give invariant differentials the metric
$\|\omega\|^2=(i/2)\int\omega\wedge\bar\omega$.
For a semistable elliptic curve over $\mathbb Q$ a global minimal differential generates its integral differential module. Its finite module-index term in the Arakelov degree is zero. In this convention the stable Faltings height therefore is

$$
h_F(E_A)=-\frac12\log V(E_A).
\tag{38}
$$

The definition and normalization are recorded in [P, Sections 3 and 18.1]. The relative height there agrees with the stable height here because the curve is semistable. Good or multiplicative reduction remains semistable under finite extension, with a minimal invariant differential still a generator; thus the normalized degree is unchanged by such an extension.

Equations (13)–(14) give

$$
h_F(E_A)=
\frac12\log b-\frac12\log\log(16b)-\frac12\log(4\pi)
+O(b^{-1}),
\tag{39}
$$

and hence

$$
\boxed{
h_F(E_A)=
\frac14\log F-\frac12\log\log F-\frac12\log(4\pi)+o(1).
}
\tag{40}
$$

Changing the convention for the archimedean metric adds a universal constant to the height; (38) fixes the convention used for the constant in (40).

### AD8. Exact isogeny compensation

Let $\psi:E\to E'$ be a rational isogeny of degree $d$ between semistable elliptic curves over $\mathbb Q$. For their global minimal differentials let
$\psi^*\omega_{E'}=\alpha\omega_E$. Then

$$
\alpha\in\mathbb Z\setminus\{0\},\qquad |\alpha|\mid d,
\qquad \alpha^2V(E)=dV(E'),
\tag{41}
$$

and

$$
\boxed{
h_F(E')-h_F(E)=\frac12\log d-\log|\alpha|,
\qquad
|h_F(E')-h_F(E)|\le\frac12\log d.
}
\tag{42}
$$

**Proof.** Both the isogeny and its dual extend to Néron models, so their differential multipliers are integers. Their product is $d$ by the identity with multiplication by $d$. Pulling back the area form gives the middle equality in (41). Apply (38) and use $1\le|\alpha|\le d$. $\square$

For the specific quotient by $(0,0)$ in (4), this becomes an exact constant.

Write the raw model as
$y^2=x^3+B x^2+C x$ with $B=1-A$, $C=-A$.
The degree-two map away from its kernel is

$$
x'=x+B+C/x,\qquad y'=y(1-C/x^2).
\tag{43}
$$

Its target is

$$
E_A':\quad y'^2=x'^3+2(A-1)x'^2+(A+1)^2x'.
\tag{44}
$$

Direct differentiation of (43) gives
$dx'/(2y')=dx/(2y)$. On the target, set
$x'=4X'+1$, $y'=8Y'+4X'$. The resulting model is

$$
Y'^2+X'Y'=X'^3+\frac A2X'^2
 +\frac{A(A+6)}{16}X'+\frac{A(A+4)}{64}.
\tag{45}
$$

Its coefficients are integral since $32\mid A$, and

$$
c_4(E_A')=A^2-14A+1,\qquad
\Delta_{\min}(E_A')=-\frac{A(A+1)^4}{16}.
\tag{46}
$$

At primes dividing $A$, this $c_4$ is $1$ modulo the prime. At odd primes dividing $A+1$, it is $16$ modulo the prime. At $2$ it is odd, with discriminant valuation $v_2(A)-4>0$. These verify minimal multiplicative reduction at the same support as before; the model is good elsewhere. This reproduces the relevant quotient calculation from [E3, E3.2].

Both source and target changes of model multiply the raw differential by $2$. Thus the multiplier $\alpha$ on **minimal** differentials is exactly $1$ (up to sign), and (41)–(42) give

$$
\boxed{
V(E_A')=\frac12V(E_A),\qquad
h_F(E_A')=h_F(E_A)+\frac12\log2.
}
\tag{47}
$$

Nevertheless,

$$
\log|\Delta_{\min}(E_A)|=2\log F-\log4096,
\qquad
\log|\Delta_{\min}(E_A')|=\frac52\log F+O(1).
\tag{48}
$$

The second equality follows from $|A|\sim |A+1|\sim\sqrt F/2$.
Thus the larger finite-discriminant exponent does not give a larger leading coefficient in the intrinsic height. The exact constant change in (47) explains the distinction. This observation does not invalidate the existing use of the larger discriminant in a specified Szpiro inequality; it identifies which invariant that improvement affects.

The same bounded-degree argument used in AD6 gives, for any rationally isogenous representative $E'$,

$$
|h_F(E')-h_F(E_A)|\le\frac12\log163.
\tag{49}
$$

Moreover, composing a minimum-degree parametrization with an isogeny in either direction proves

$$
163^{-1}\delta(E_A)\le\delta(E')\le163\delta(E_A).
\tag{50}
$$

Consequently the logarithmic growth law is a property of the rational isogeny class up to a bounded additive change. This uses only the uniform isogeny bound; it does not determine or reserve the rational isogeny graph or its finite-discriminant envelope.

## 6. First gap and the next sufficient lemma

### What has been established

The implications from (1) to the minimal model, period bounds, explicit modular-degree inequality and height identities are proved above. The analytic estimates in Section 3 are external theorems with their normalizations specified. The assertion (1) itself remains a hypothesis; no new solution is asserted.

The first missing step toward an exclusion is an independent upper bound for $\delta(E_A)$ which conflicts with (31). The upper half of (33) has the same leading scale as the lower half and supplies no such conflict.

### A precise next lemma, not proved here

Fix $0<\varepsilon<1/2$. The following is a sufficient target:

> **Upper-degree target U($\varepsilon$).** There is an integer $n_0$ such that every positive integer solution of (1) with $n\ge n_0$ has a rational modular parametrization to $E_A$ of degree at most
> $$
> \exp\!\left((1/2-\varepsilon)\log Q\,\log\log Q\right).
> \tag{51}
> $$

Equivalently, the minimum degree satisfies that bound. No construction or proof of (51) is supplied in this manuscript. It is a restricted proposed lemma, not an assumed general theorem and not a claim of equivalence to abc.

**Why it would suffice for finiteness.** If Brown indices were unbounded, (37) would eventually give
$\log\delta(E_A)>(1/2-\varepsilon/2)\log Q\,\log\log Q$.
That is incompatible with (51). Hence U($\varepsilon$) would imply that only finitely many Brown indices exist. A fixed-power bound $\delta(E_A)\le C Q^\kappa$, with fixed $C,\kappa$, is a stronger sufficient target.

Finiteness alone would not prove that the known three indices are the only ones. To obtain a fully specified classification from this route, one would need an explicit upper function $U(n)$, an explicit threshold, and a rigorous proof that

$$
U(n)<\mathfrak B(n)
\tag{52}
$$

for every index beyond that threshold, together with a justified treatment of the residual range. No residual-range computation is performed here.

Ordinary abc is a standing hypothesis in the repository and already supplies a conditional finiteness route. The present theorem neither strengthens that assumption nor turns its unspecified constants into a numerical cutoff. Its value is the exact archimedean and modular-degree constraint, and the identification of what an alternative obstruction must overcome.

### Why several tempting shortcuts fail

- **An elliptic quotient need not have small degree.** Riemann–Hurwitz for a target of genus one reads $2g(X_0(Q))-2=\sum_P(e_P-1)$. The degree term vanishes. This formula does not furnish the missing degree upper bound.
- **Existence and minimum degree differ.** Composing any parametrization with $[r]:E_A\to E_A$ multiplies its degree by $r^2$. A useful upper estimate must exhibit a suitably small map or bound the minimum. Lower estimates apply to every map.
- **The Manin multiplier is handled, not assumed away.** Integrality suffices for AD5. The assertion $c=1$ is used only on the optimal semistable quotient in AD6.
- **Large discriminant and intrinsic height differ.** Equations (47)–(48) show exactly why a finite-discriminant improvement under a small isogeny does not multiply the leading height exponent.
- **A logarithmic asymptotic is not a pointwise cutoff.** The $o(n)$ expression refers only to a hypothetical unbounded sequence. It neither asserts the existence of that sequence nor excludes a particular index.
- **The special-function convention matters.** Formula (10) uses modulus $k$, not parameter $k^2$, and the minimal differential doubles the raw periods.
- **Small known indices are outside the dyadic model hypothesis.** The present minimal-model statements are asserted for $n\ge8$. No calculation for $n=4,5,7$ is silently imported into them.

These checks also delimit the contribution: there is a written structural theorem and a stated open obstruction, not a proof of the Brocard–Ramanujan conjecture.

## 7. An elementary alternative to the analytic $L$-value input

The provisional reservation can be completed without the estimates (29)–(30). The following argument also gives an independent normalization check for (24).

### AD9. Cusp strip and Hecke-pair bounds

For any normalized weight-two newform as in (21),

$$
\|f\|^2\ge\frac1{4\pi}
 \sum_{r\ge1}\frac{|a_r|^2}{r}\,e^{-4\pi r/Q}
\ge\frac{e^{-4\pi/Q}}{4\pi}.
\tag{53}
$$

Consequently every (19) satisfies

$$
\deg\phi\ge
\frac{e^{-4\pi/Q}\,b(1-b^{-1})^{3/2}}
     {4\log(16b)}.
\tag{54}
$$

**Proof.** The strip $0\le x<1$, $y>1/Q$ embeds in
$\Gamma_0(Q)\backslash\mathbb H$, apart from boundary identifications. Indeed, if
$\gamma=\begin{pmatrix}u&v\\c&d\end{pmatrix}$ has $c\ne0$, then $|c|\ge Q$ and

$$
\operatorname{Im}(\gamma z)
=\frac{y}{|cz+d|^2}\le\frac1{Q^2y}<\frac1Q.
$$

If $c=0$, the transformation is a translation, already removed by the width-one choice. Fourier orthogonality in $x$, followed by integration over $y>1/Q$, proves (53); interchanging the sum and integrals is justified by nonnegativity. The second inequality retains $a_1=1$. Apply (24), $c_\phi^2\ge1$, and the upper bound in (13) to obtain (54). $\square$

There is a further purely algebraic enhancement of (53). At every prime $p\nmid Q$, the Hecke relation is
$a_{p^2}=a_p^2-p$. Therefore, with $u=a_p^2/p\ge0$,

$$
\frac{a_p^2}{p}+\frac{a_{p^2}^2}{p^2}
=u+(u-1)^2=(u-\tfrac12)^2+\frac34\ge\frac34.
\tag{55}
$$

Let

$$
R_Q=\sqrt{\frac{Q}{8\pi}},\qquad
M(Q,n)=\#\{p:\ p\text{ prime},\ n<p\le R_Q\}.
\tag{56}
$$

The count in (56) is a symbolic definition; no primes are enumerated. For each prime in that set the indices $p,p^2$ are at most $Q/(8\pi)$, so both exponential weights in (53) are at least $e^{-1/2}$. These pairs of indices are distinct for distinct primes. Retaining them in (53) gives

$$
\|f\|^2\ge\frac{3e^{-1/2}}{16\pi}M(Q,n),
\qquad
\deg\phi\ge
\frac{3e^{-1/2}b(1-b^{-1})^{3/2}}
     {16\log(16b)}\,M(Q,n).
\tag{57}
$$

If the set is empty the second bound is simply zero. Along a hypothetical unbounded Brown sequence, the prime number theorem gives
$M(Q,n)\sim\sqrt Q/(\sqrt{2\pi}\log Q)$, since $\log Q\sim n$ and the excluded primes through $n$ are negligible on this scale. Thus (57) implies

$$
\deg\phi\ge
\left(\frac{3}{16\sqrt{2\pi e}}+o(1)\right)
\frac{\sqrt{FQ}}{\log F\,\log Q}.
\tag{58}
$$

This is weaker than AD5. It is retained because the proof uses only the cusp embedding, Fourier orthogonality and the Hecke identity after modularity and Manin integrality. It explains why a hypothetical attempt to make many $a_p$ small cannot also make the corresponding $a_{p^2}$ small. No distributional assumption on Frobenius traces is needed.

The basic cusp mechanism is classical; [P, Section 3] gives the familiar strip $y>1$ version. No claim of a new general modular-degree method is made.

## 8. Coordination and review record

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md at the base revision. The parent workspace AGENTS.md and rules/mathematics.md referenced by the repository were unavailable in this environment. The user's pure-mathematics, single-branch and manuscript-only instructions govern this work. No Lean, research code, mathematical experiment, numerical enumeration, counterexample search or shared-index modification was performed.

All 20 research branches in the initial inventory and their topic notes were inspected through parallel read-only audits. The eight PRO branches and the Wilson branch were already ancestors of main, but their substantive topics were still checked. The remaining live web reservations concerned quadratic orders, Pell coefficients, Bernoulli-class towers, residue/valuation support, character templates, prefix carries, factorial-polynomial Kummer theory, cubic collisions, intersection determinants and odd division fields. None reserved periods or modular degree.

Before this reservation, a new branch research/web-frey-two-selmer-growth appeared. Its manuscript was read in full. The initially considered Selmer candidate was abandoned **before** creating a branch. The present reservation expressly excludes Selmer groups, Mordell–Weil rank and Tate–Shafarevich groups. No second branch was created.

Neighboring integrated notes read include E-factorial-conductors, E-frey-two-isogeny-optimality, E-frey-isogeny-towers, E-frey-odd-neutrality, E-geometry, and the PRO-06 automorphic manuscript. Existing rational-isogeny graphs, finite-discriminant optimization and residual level-lowering results are not re-reserved here. The use of their already stated models is attributed and proved locally where needed.

The initial reservation was committed immediately after creating this branch from live main, and its remote tip was verified. Reservations were rechecked immediately afterward and before the completed manuscript update; no new overlapping scope was found. There were no open PRs at the recorded checks. Before completion, the changed Selmer-growth, joint-valuation-residue-support and odd-division-field-maximality manuscripts were reread at their newer tips. They acknowledge this reservation and retain distinct scopes; the latter explicitly excludes modular degree. The following branch tips were the live pre-completion coordination inventory; this is a snapshot, not an assertion that other workers cannot subsequently advance them.

| Research branch | Observed tip |
|---|---|
| research/pro-01-quadratic-rank | 553b5ece14e23777eb871a7c791df1fd4b11b567 |
| research/pro-02-fundamental-unit | 2f09db31d93503e42b484c2c4c549a220fb8d81a |
| research/pro-03-binomial-pell | 86563c9bc61abb24707e19b854f8bba318ad4ba6 |
| research/pro-06-automorphic | f4c8ae28f55edc1e357f8ceb7036b62422e40005 |
| research/pro-07-factoradic | 0a582f3d0dab4173364fe01b678fceea7d5f3540 |
| research/pro-08-integral-points | 14456a609827b90588f3b6c201368c79dcaf9ce1 |
| research/pro-09-exact-structures | fe6ed2633bc1d615d390c3946448c468749f6d7f |
| research/pro-10-independent | 20060103507436b14841997f5016ba41585faf02 |
| research/web-A6.109 | a31dceefe3d1c5fc3bea7d8d1cae3db2dbab146e |
| research/web-E2.12 | b09ec500d770ed0b7f44f1f6fed21c8ddcc1a46b |
| research/web-R3.83 | 2bb8077173bdd3632d940066120ec9694bc27c92 |
| research/web-character-template-distance | f9acde88d7f4f5de7668bb1c078df53f72b1413c |
| research/web-even-reflection-norm-descent | ad6db590027a7a8a8ba4a474698d946e0ffd2ef6 |
| research/web-factorial-order-exponent | 0b779604b91d496b91f31d256df5a022c6b6ea11 |
| research/web-frey-archimedean-degree | f234642f6ab7e68d83513cdf50e2f61e070191b4 |
| research/web-frey-two-selmer-growth | 0ec9c0b85c23a384408aee8d1269867e5973fb4b |
| research/web-gap-three-cubic-collision | fd1f039a26e4cafc00b6ed991882ab83c15e3367 |
| research/web-higher-intersection-determinants | 9c43dfa6bb0bdfc238daf7d87d34d97fb49fb5fb |
| research/web-joint-valuation-residue-support | 8f1bcc26a253f70ccb7b9c249f57e40602ed6c88 |
| research/web-odd-division-field-maximality | 08ea1940ea30e3d6da31b9240def2f5af25dcbcd |
| research/web-odd-kummer-rigidity | 85c0a8f375b8dc2983d483407f83a3327fd5b9d7 |
| research/wilson-smooth-density-2026-12-13 | 676d8b7ddd47574fadcc39843405777c69a8714c |

### Proof review performed

Separate AI reviews checked the primitive periods, both signs of the model, the factor from the minimal differential, the exact Petersson normalization, nonoptimal Manin integrality, squarefree bad-prime cancellation, the symmetric-square conductor at $2$, the degree-$163$ isogeny argument, and the logical distinction between a lower bound and an exclusion. The author-hosted Watkins revision was checked separately from the earlier arXiv version. All numerical coefficients displayed here were obtained by symbolic algebra or quoted from a specified theorem; no value was obtained by an experiment.

A final review fetched the completed manuscript at [b414182c9cb1c928aa296e7cd2ba1ed4a93820fe](https://github.com/glorpware/brocard-problem/commit/b414182c9cb1c928aa296e7cd2ba1ed4a93820fe). Separate reviewers checked Sections 1–2 and 5, and Sections 3–4 and 6–7, against the actual committed text. They reported no necessary mathematical or scope corrections. A remote comparison against the recorded base confirmed that only this manuscript was changed; its fetched contents agreed with the submitted text. This closeout adds only the review record and leaves all mathematical statements unchanged.

The reviewers identified two presentation risks that are resolved in the text: an upper estimate must concern the minimum degree, and the stronger Watkins constant must be attributed to its later author-hosted file. Mathematical peer review remains outstanding. The shared registry and indexes were left untouched for the integrator.

## 9. Verified references and exact uses

**[E3] Repository provenance.** [E-factorial-conductors.md at the base revision](https://github.com/glorpware/brocard-problem/blob/b8e880e8832e69f9c555d469284b6b92043a58f6/branches/E-factorial-conductors.md), E3.2. The signed model, exact conductor and first degree-two quotient are existing work. Their algebra and reduction checks are reproduced in Sections 1 and 5.

**[BS] Michael A. Bennett and Chris M. Skinner.** *Ternary Diophantine Equations via Galois Representations and Modular Forms*, Canadian Journal of Mathematics 56 (2004), 23–54. [Publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X0003162X). The proof of Corollary 2.2, printed p. 29, states and cites the standard fact that CM $j$-invariants are algebraic integers; that fact alone is used here.

**[K] NIST Digital Library of Mathematical Functions.** [Section 19.2](https://dlmf.nist.gov/19.2) fixes the complete elliptic integral convention; [Section 19.12, equations 19.12.1 and 19.12.3](https://dlmf.nist.gov/19.12) supplies the convergent complementary-modulus series and its coefficient function. The explicit estimates (13) are deductions from that stated series and the defining integral.

**[MC] Kęstutis Česnavičius, Michael Neururer and Abhishek Saha.** *The Manin constant and the modular degree*, Journal of the European Mathematical Society 26 (2024), 573–637, DOI [10.4171/JEMS/1367](https://doi.org/10.4171/JEMS/1367). [Publisher PDF](https://ems.press/content/serial-article-files/42577?nt=1). Lemma 6.5, printed p. 627, explicitly gives Manin integrality without a connected-kernel hypothesis. The introduction specifies the rational-parametrization setup.

**[SC] Kęstutis Česnavičius.** *The Manin constant in the semistable case*, Compositio Mathematica 154 (2018). [Author preprint](https://arxiv.org/pdf/1703.02951). Theorem 1.2 / 2.13 proves the optimal Manin assertion at primes whose square does not divide the level. Thus it applies at every prime, including $2$, for squarefree $Q$.

**[KS] Timo Keller and Michael Stoll.** *Complete verification of strong BSD for many modular abelian surfaces over $\mathbb Q$*, Forum of Mathematics, Sigma 13 (2025), e20, DOI [10.1017/fms.2024.133](https://doi.org/10.1017/fms.2024.133). [Publisher article](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/complete-verification-of-strong-bsd-for-many-modular-abelian-surfaces-over-mathbf-q/8154162660F5F225C45787570719D85D). Section 3.5, Proposition 3.8 and Corollary 3.9 verify the norm convention and exact symmetric-square formula. Only that unconditional analytic identity is used; no BSD assertion is used.

**[W] Mark Watkins.** *Explicit lower bounds on the modular degree of an elliptic curve*. [Author-hosted revised manuscript](https://magma.maths.usyd.edu.au/~watkins/papers/degphi.pdf), Section 1, Lemma 3.4 on printed p. 9, and the semistable specialization in Theorem 5.1. Lemma 3.4 gives $0.057/\log R$ in this version. Its relevant pages were verified through the primary PDF's indexed text when direct opening failed. The [2004 arXiv version](https://arxiv.org/pdf/math/0408126) instead gives $0.033/\log R$; it was checked for comparison and is not the source of $0.057$. No revision date is asserted.

**[LW] Yuk-Kam Lau and Jie Wu.** *A density theorem on automorphic L-functions and some applications*, Transactions of the American Mathematical Society 358 (2006), 441–472, DOI [10.1090/S0002-9947-05-03774-8](https://doi.org/10.1090/S0002-9947-05-03774-8). [Author PDF](https://hkumath.hku.hk/~yklau/p/28.pdf). Definitions on author-PDF pp. 2–3 and equation (1.12) on p. 4 give the normalized squarefree-level formulation of the uniform logarithmic bounds used in (30).

**[HL] Jeffrey Hoffstein and Paul Lockhart.** *Coefficients of Maass forms and the Siegel zero*, Annals of Mathematics 140 (1994), 161–176. [Author-hosted PDF](https://www.math.columbia.edu/~goldfeld/CoeffMaassForms.pdf). Theorem 0.1 and the holomorphic-form remark are part of the classical basis for the adjoint lower bound.

**[GHL] Dorian Goldfeld, Jeffrey Hoffstein and Daniel Lieman.** *An effective zero-free region*, Annals of Mathematics 140 (1994), 177–181. [Author-hosted PDF](https://www.math.columbia.edu/~goldfeld/EffectiveZeroFreeRegion.pdf). Main theorem and the holomorphic-form discussion remove the exceptional-zero obstruction in the non-dihedral case.

**[P] Hector Pasten.** *Shimura curves and the abc conjecture*, [arXiv:1705.09251](https://arxiv.org/pdf/1705.09251), Section 3, especially equations (5)–(6) and Remark 3.3; Section 18.1 for the height metric. This is the attribution for the classical degree–height mechanism and cusp argument. Section 3 also records the uniform degree-$163$ isogeny transfer from Mazur–Kenku. Its discussion explains why a global polynomial modular-degree upper bound is substantial extra input.

**[PS] Classical asymptotics.** NIST DLMF [Section 5.11, equation 5.11.1](https://dlmf.nist.gov/5.11) for Stirling, and [Section 27.12](https://dlmf.nist.gov/27.12) for the prime number theorem. Only $\log(n!)=n\log n-n+O(\log n)$ and $\vartheta(n)=n+o(n)$ are used for (S2).

All referenced inputs and their relevant statements were checked on 14 December 2026. All new deductions in this manuscript remain AI results pending independent human review.


## 10. Continuation: factorial ramification in the analytic factor

**Continuation scope, 14 December 2026.** Resume the same branch from 236750b83c3cd35789459d7888971fdfb5700a34; no new branch is created. The first nine sections remain the completed initial investigation. This continuation examines the symmetric-square factor in (28), using the fact that every prime through n is a multiplicative-reduction prime. The questions are whether its forced Euler coefficients strengthen the unconditional degree bound, whether their full smooth-number harmonic mass yields a sharper asymptotic constant, and what a separately stated GRH hypothesis would imply for the remaining Euler product. A proof review will distinguish unconditional deductions, conditional deductions and the still missing exclusion.

The intended method is a refinement of the positive Dirichlet-series/Mellin argument in Watkins [W], followed by exact use of the bad-prime Euler factors. No coefficient sums or prime products will be numerically evaluated. Any GRH result will state its own analytic assumption and will not infer that assumption from the project's announced research hypotheses.

Live main remains at the original base. The existing branch tip and manuscript were read, as were current branch reservations and open PRs. The new research/web-full-unit-triple-descent reservation at a13bce1b720fc909f87de8527b0b56acc1540250 studies K125/K128 and explicitly leaves modular degree to its existing owner. No overlapping reservation or open PR was found. The manuscript-only and pure-mathematics boundaries continue to apply.
