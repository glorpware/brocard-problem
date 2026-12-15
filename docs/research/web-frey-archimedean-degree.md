# Archimedean periods and modular degree of a factorial Frey curve

> **[Integration, 15 December](2026-12-15-six-branches.md).**
> The original status notes below describe the source branch.
> [E3.52–65](../../branches/E-archimedean-degree.md) record AD1–14
> and separate the additional symmetric-square hypothesis.
> [E3.87](../../branches/E-minimal-models.md) gives a shorter
> minimality argument for both models.

## Reservation, scope and evidence status

- Date: 14 December 2026.
- Author/model: gpt-6-pro-web (AI).
- Branch: research/web-frey-archimedean-degree.
- Base: live main at [b8e880e8832e69f9c555d469284b6b92043a58f6](https://github.com/glorpware/brocard-problem/commit/b8e880e8832e69f9c555d469284b6b92043a58f6).
- Initial reservation: [f234642f6ab7e68d83513cdf50e2f61e070191b4](https://github.com/glorpware/brocard-problem/commit/f234642f6ab7e68d83513cdf50e2f61e070191b4).
- Owned file: docs/research/web-frey-archimedean-degree.md only.
- Primary question: new direction, **archimedean periods and modular-degree cost**.
- Evidence status: **written AI mathematical arguments, pending independent human review**. Parallel AI proof audits and source checks do not change that status. The labels AD1–AD14 below are local to this manuscript, not entries in the shared claims database.

The reserved question was to determine the period-lattice area of the semistable factorial Frey curve, deduce a modular-degree lower bound, and identify the missing upper bound needed for an exclusion. The original provisional lower bound used only the first Fourier coefficient. The completed argument retains that elementary result and strengthens it using established symmetric-square bounds. The related question of height change under a fixed-degree isogeny is also within the original reservation.

AD1–AD12 are unconditional consequences of a hypothetical solution. Neither ordinary abc, BSD, the announced standing hypotheses, nor a conjectural Manin-constant assertion is used. AD13–AD14 additionally assume GRH for the individual symmetric-square L-function, stated explicitly in Section 13. Modularity and the other external theorems actually used are specified below.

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

The completed continuation strengthens the unconditional lower bound to

$$
\boxed{
\delta(E_A)\ge
\left(\frac{e^{\gamma-4/99}}{2376}+o(1)\right)
\frac{P_n\sqrt{n!}}{n^2},
}
\tag{S3}
$$

where $\gamma$ is Euler's constant. The proof retains the forced coefficients at every integer supported on primes through $n$. It also gives a finite, explicit prime-product bound in AD11. Under the separate symmetric-square GRH hypothesis, AD14 proves
$\zeta(2)/2+o(1)\le L(1,\operatorname{Sym}^2 f)\le8\zeta(2)+o(1)$ and improves the error in (S1) to $O(1)$.

All asymptotic inequalities are uniform necessary statements about hypothetical solutions; their precise quantifiers are given below. We also give an exact period formula and the exact height change for the first degree-two quotient. These are structural necessities. **They do not prove that another Brown index is impossible, provide a new numerical exclusion range, or settle the conjecture.** The first unresolved step is a sufficiently small, independently proved upper bound for the minimum degree.

The model and finite conductor are existing E3.2 results; they are reproduced for completeness, not claimed anew. The general connection between periods, modular degree and height is classical, as explained by Pasten [P, Section 3]. The contribution here is its precise factorial specialization, explicit normalization and bounds, the resulting growth law, the refinement using forced bad-prime coefficients, and the separation of those necessities from the missing obstruction. The analytic refinements specialize the methods of Watkins [W] and Lumley [LM]; no priority claim for a general L-function method is made.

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
       =2\thinspace\frac{dx}{2y}.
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
V(E_A)=\frac{16}{b}\thinspace
 K(b^{-1/2})\thinspace K\negthinspace\left(\sqrt{1-b^{-1}}\right).
}
\tag{10}
$$

**Proof.** First take the positive-root equation $E_a$. Its three real roots are $a,0,-1$. For the raw differential $\omega_0=dx/(2y)$, cycles around the adjacent branch cuts $[-1,0]$ and $[0,a]$ form a primitive homology basis: after the usual small deformation their intersection number is one. Their periods, with orientations chosen suitably, are

$$
\Omega_1=\frac{2}{\sqrt b}K(b^{-1/2}),\qquad
\Omega_2=\frac{2i}{\sqrt b}K\negthinspace\left(\sqrt{1-b^{-1}}\right).
\tag{11}
$$

For the first cut, substitute $x=-1+\sin^2\theta$. The integral of $\omega_0$ along one side becomes
$\int_0^{\pi/2}(b-\sin^2\theta)^{-1/2}d\theta$; doubling it gives $\Omega_1$.
For the second cut, $x=a\sin^2\theta$, followed by $\theta\mapsto\pi/2-\theta$, gives the complementary integral. The periods are perpendicular, so the raw lattice area is $4K(k)K(k')/b$.

When $A=-b$, the complex isomorphism

$$
x_A=-x_a-1,\qquad y_A=i\thinspace y_a
\tag{12}
$$

takes $E_a$ to $E_{-b}$. Its multiplier on raw differentials has absolute value one. Equivalently, ordering the roots $0,-1,-b$ interchanges the two complementary periods. Thus the raw area is the same for either sign. Finally (7) multiplies every period by $2$, hence the area by $4$. This gives the factor $16$ in (10). $\square$

### AD3. Explicit two-sided bounds

For every $b\ge2$ the following bounds hold for $16K(k)K(k')/b$. Under (1)–(3) this equals the minimal area $V(E_A)$ by AD2.

$$
\boxed{
\frac{4\pi\log(16b)}b
\ \le\ V(E_A)\ \le\space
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
  \left(\frac{(1/2) _ r}{r!}\right)^2 k^{2r}
  \bigl(\log(1/k)+d_r\bigr),\qquad 0<k<1,
\tag{16}
$$

where $(1/2) _ r/r!=\binom{2r}{r}/4^r$ and

$$
d_r=\psi(r+1)-\psi(r+1/2)
    =2\int_0^1\frac{t^{2r}}{1+t}\thinspace dt.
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
\Vert f\Vert^2=
\int_{\Gamma_0(Q)\backslash\mathbb H}
             |f(x+iy)|^2\thinspace dx\thinspace dy.
\tag{22}
$$

Equivalently the integrand is $y^2|f(z)|^2$ against hyperbolic measure $dx\thinspace dy/y^2$.

### AD4. Degree and area identity

For every (19),

$$
\phi^\ast\omega=2\pi i\thinspace c_\phi f(z)\thinspace dz,
\qquad c_\phi\in\mathbb Z\setminus\lbrace0\rbrace,
\tag{23}
$$

and

$$
\boxed{
\deg\phi\mkern5mu V(E_A)=4\pi^2c_\phi^2\Vert f\Vert^2.
}
\tag{24}
$$

**Proof.** The integrality assertion in (23), including nonoptimal elliptic quotients, is the precise external input [MC, Lemma 6.5, printed p. 627]. It applies to the quotient induced by the translated map (19). The scalar is nonzero because a nonconstant morphism of smooth curves in characteristic zero has nonzero pullback on this differential. Pulling back the area form in (8), and using $(i/2)\thinspace dz\wedge d\bar z=dx\wedge dy$, gives the right side of (24). Integration of a pulled-back area form over a degree $d$ finite map multiplies its integral by $d$, giving the left side. $\square$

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
\Vert f\Vert^2=\frac{Q}{8\pi^3}\mathcal L(f).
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
$\Vert f\Vert^2/\operatorname{vol}(\Gamma_0(Q)\backslash\mathbb H)$, where the volume is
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

   $$\mathcal L(f)\ge\frac{57}{2000\log Q}. \tag{29}$$

2. **Uniform logarithmic upper and lower estimates.** There are absolute positive constants $u,v$ such that

   $$\frac{u}{\log(2Q)} \le\mathcal L(f)\le v\log(2Q). \tag{30}$$

   The precise squarefree-level formulation is [LW, equation (1.12), author-PDF p. 4], with weight $k=2$ and symmetric power $2$. It applies to every relevant newform, not just an average or a density-one subset. The classical analytic basis is the Hoffstein–Lockhart estimate and the Goldfeld–Hoffstein–Lieman zero-free result [HL, GHL]. No GRH is assumed.

The earlier arXiv version of [W] has $0.033$ in place of $0.057$. Equation (29) cites the author-hosted revision specifically. No publication or revision date for that file is inferred from a search engine's timestamp. The $2\pi$ in (28) is retained throughout.

## 4. Necessary modular-degree growth

### AD5. Explicit lower bound for every parametrization

The continuation in AD11–AD12 strengthens this valid initial bound.

Under (1)–(3), every rational parametrization (19) satisfies

$$
\boxed{
\deg\phi\ge
\mathfrak B(n):=
\frac{57Q\thinspace b(1-b^{-1})^{3/2}}
     {16000\pi^2\log Q\thinspace\log(16b)}.
}
\tag{31}
$$

Here $b=(1+\sqrt{F+1})/2$ at a hypothetical solution, so the expression is determined by $n$. It is not necessary to enumerate primes or evaluate this expression for the proof.

**Proof.** Equations (23), (28), (29) give

$$
\deg\phi\ge\frac{57Q}
                   {4000\pi\thinspace V(E_A)\log Q}.
$$

Insert the upper bound for $V(E_A)$ from (13). This proves (31), including its direction and constants. $\square$

In particular,

$$
\delta(E_A)\ge
\left(\frac{57}{16000\pi^2}+o(1)\right)
 \frac{Q\sqrt F}{\log Q\thinspace\log F}
\tag{32}
$$

along any hypothetical unbounded Brown sequence. The coefficient follows because
$b/\log(16b)\sim\sqrt F/\log F$.

### AD6. The minimum degree has a precise logarithmic scale

There are absolute constants $C_1,C_2>0$ such that every solution (1) satisfies

$$
\frac{C_1Q\sqrt F}{\log F\thinspace\log(2Q)}
\le\delta(E_A)\le
\frac{C_2Q\sqrt F\thinspace\log(2Q)}{\log F}.
\tag{33}
$$

Consequently (S1) holds, and (S2) holds along any hypothetical unbounded sequence of Brown indices.

**Proof.** The lower estimate follows from (28), (30), $c_\phi^2\ge1$ and (13).

For the upper estimate let $E_0$ be the optimal elliptic curve of the newform and let $\phi_0:X_0(Q)\to E_0$ be its optimal parametrization. Its conductor is $Q$, so the proved semistable Manin theorem [SC] gives $|c_{\phi_0}|=1$.

Choose a rational isogeny $\psi:E_0\to E_A$ of least degree $d$. Its geometric kernel is cyclic: a noncyclic kernel would contain $E_0[\ell]$ for some prime $\ell$, and factoring through $[\ell]$ would give a smaller-degree rational isogeny to $E_A$. The rational cyclic-isogeny classification of Mazur and Kenku gives $d\le163$. This standard consequence is also recorded in [P, Section 3, p. 15].

For global minimal differentials write

$$
\psi^\ast\omega=\alpha\omega_0,\qquad
\widehat\psi^{\thinspace\ast}\omega_0=\beta\omega.
$$

Extension to Néron models gives nonzero integers $\alpha,\beta$. Since
$\widehat\psi\circ\psi=[d]$, they satisfy $\alpha\beta=d$, so
$|\alpha|\le d\le163$. The composite $\psi\circ\phi_0$ therefore has
$|c_{\psi\circ\phi_0}|\le163$. Applying (28) and the upper bound in (30) to this particular map yields

$$
\delta(E_A)\le
\frac{163^2 v\thinspace Q\log(2Q)}{2\pi V(E_A)}.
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
=\left(\frac12+o(1)\right)\log Q\thinspace\log\log Q.
\tag{37}
$$

Thus a hypothetical unbounded Brown sequence would have minimum modular degrees eventually larger than every fixed power of their conductors. We do not assert a multiplicative asymptotic
$\delta(E_A)\sim C Q\sqrt F/\log F$: the adjoint $L$-value and the isogeny multiplier may vary.

## 5. Intrinsic height and fixed-degree isogenies

### AD7. Faltings height in a fixed normalization

Give invariant differentials the metric
$\Vert\omega\Vert^2=(i/2)\int\omega\wedge\bar\omega$.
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
$\psi^\ast\omega_{E'}=\alpha\omega_E$. Then

$$
\alpha\in\mathbb Z\setminus\lbrace0\rbrace,\qquad |\alpha|\mid d,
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
>
> $$\exp\negthinspace\left((1/2-\varepsilon)\log Q\thinspace\log\log Q\right). \tag{51}$$

Equivalently, the minimum degree satisfies that bound. No construction or proof of (51) is supplied in this manuscript. It is a restricted proposed lemma, not an assumed general theorem and not a claim of equivalence to abc.

**Why it would suffice for finiteness.** If Brown indices were unbounded, (37) would eventually give
$\log\delta(E_A)>(1/2-\varepsilon/2)\log Q\thinspace\log\log Q$.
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
\Vert f\Vert^2\ge\frac1{4\pi}
 \sum_{r\ge1}\frac{|a_r|^2}{r}\thinspace e^{-4\pi r/Q}
\ge\frac{e^{-4\pi/Q}}{4\pi}.
\tag{53}
$$

Consequently every (19) satisfies

$$
\deg\phi\ge
\frac{e^{-4\pi/Q}\thinspace b(1-b^{-1})^{3/2}}
     {4\log(16b)}.
\tag{54}
$$

**Proof.** The strip $0\le x<1$, $y>1/Q$ embeds in
$\Gamma_0(Q)\backslash\mathbb H$, apart from boundary identifications. Indeed, if
$\gamma=\begin{pmatrix}u&v\cr c&d\end{pmatrix}$ has $c\ne0$, then $|c|\ge Q$ and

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
M(Q,n)=\operatorname{card}\lbrace p:\ p\text{ prime},\ n<p\le R_Q\rbrace.
\tag{56}
$$

The count in (56) is a symbolic definition; no primes are enumerated. For each prime in that set the indices $p,p^2$ are at most $Q/(8\pi)$, so both exponential weights in (53) are at least $e^{-1/2}$. These pairs of indices are distinct for distinct primes. Retaining them in (53) gives

$$
\Vert f\Vert^2\ge\frac{3e^{-1/2}}{16\pi}M(Q,n),
\qquad
\deg\phi\ge
\frac{3e^{-1/2}b(1-b^{-1})^{3/2}}
     {16\log(16b)}\thinspace M(Q,n).
\tag{57}
$$

If the set is empty the second bound is simply zero. Along a hypothetical unbounded Brown sequence, the prime number theorem gives
$M(Q,n)\sim\sqrt Q/(\sqrt{2\pi}\log Q)$, since $\log Q\sim n$ and the excluded primes through $n$ are negligible on this scale. Thus (57) implies

$$
\deg\phi\ge
\left(\frac{3}{16\sqrt{2\pi e}}+o(1)\right)
\frac{\sqrt{FQ}}{\log F\thinspace\log Q}.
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

Separate AI reviews checked the primitive periods, both signs of the model, the factor from the minimal differential, the exact Petersson normalization, nonoptimal Manin integrality, squarefree bad-prime cancellation, the symmetric-square conductor at $2$, the degree $163$ isogeny argument, and the logical distinction between a lower bound and an exclusion. The author-hosted Watkins revision was checked separately from the earlier arXiv version. All numerical coefficients displayed here were obtained by symbolic algebra or quoted from a specified theorem; no value was obtained by an experiment.

A final review fetched the completed manuscript at [b414182c9cb1c928aa296e7cd2ba1ed4a93820fe](https://github.com/glorpware/brocard-problem/commit/b414182c9cb1c928aa296e7cd2ba1ed4a93820fe). Separate reviewers checked Sections 1–2 and 5, and Sections 3–4 and 6–7, against the actual committed text. They reported no necessary mathematical or scope corrections. A remote comparison against the recorded base confirmed that only this manuscript was changed; its fetched contents agreed with the submitted text. That initial closeout added only the review record and left the mathematical statements unchanged. Sections 10–15 record the subsequent continuation.

The reviewers identified two presentation risks that are resolved in the text: an upper estimate must concern the minimum degree, and the stronger Watkins constant must be attributed to its later author-hosted file. Mathematical peer review remains outstanding. The shared registry and indexes were left untouched for the integrator.

## 9. Verified references and exact uses

**[E3] Repository provenance.** [E-factorial-conductors.md at the base revision](https://github.com/glorpware/brocard-problem/blob/b8e880e8832e69f9c555d469284b6b92043a58f6/branches/E-factorial-conductors.md), E3.2. The signed model, exact conductor and first degree-two quotient are existing work. Their algebra and reduction checks are reproduced in Sections 1 and 5.

**[BS] Michael A. Bennett and Chris M. Skinner.** *Ternary Diophantine Equations via Galois Representations and Modular Forms*, Canadian Journal of Mathematics 56 (2004), 23–54. [Publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X0003162X). The proof of Corollary 2.2, printed p. 29, states and cites the standard fact that CM $j$-invariants are algebraic integers; that fact alone is used here.

**[K] NIST Digital Library of Mathematical Functions.** [Section 19.2](https://dlmf.nist.gov/19.2) fixes the complete elliptic integral convention; [Section 19.12, equations 19.12.1 and 19.12.3](https://dlmf.nist.gov/19.12) supplies the convergent complementary-modulus series and its coefficient function. The explicit estimates (13) are deductions from that stated series and the defining integral.

**[MC] Kęstutis Česnavičius, Michael Neururer and Abhishek Saha.** *The Manin constant and the modular degree*, Journal of the European Mathematical Society 26 (2024), 573–637, DOI [10.4171/JEMS/1367](https://doi.org/10.4171/JEMS/1367). [Publisher PDF](https://ems.press/content/serial-article-files/42577?nt=1). Lemma 6.5, printed p. 627, explicitly gives Manin integrality without a connected-kernel hypothesis. The introduction specifies the rational-parametrization setup.

**[SC] Kęstutis Česnavičius.** *The Manin constant in the semistable case*, Compositio Mathematica 154 (2018). [Author preprint](https://arxiv.org/pdf/1703.02951). Theorem 1.2 / 2.13 proves the optimal Manin assertion at primes whose square does not divide the level. Thus it applies at every prime, including $2$, for squarefree $Q$.

**[KS] Timo Keller and Michael Stoll.** *Complete verification of strong BSD for many modular abelian surfaces over* $\mathbb Q$, Forum of Mathematics, Sigma 13 (2025), e20, DOI [10.1017/fms.2024.133](https://doi.org/10.1017/fms.2024.133). [Publisher article](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/complete-verification-of-strong-bsd-for-many-modular-abelian-surfaces-over-mathbf-q/8154162660F5F225C45787570719D85D). Section 3.5, Proposition 3.8 and Corollary 3.9 verify the norm convention and exact symmetric-square formula. Only that unconditional analytic identity is used; no BSD assertion is used.

**[W] Mark Watkins.** *Explicit lower bounds on the modular degree of an elliptic curve*. [Author-hosted revised manuscript](https://magma.maths.usyd.edu.au/~watkins/papers/degphi.pdf), Section 1, Lemma 3.4 on printed p. 9, and the semistable specialization in Theorem 5.1. Lemma 3.4 gives $0.057/\log R$ in this version. For the continuation, the proof of that lemma on printed p. 9 supplies the Mellin inequality (62), including the absolute contour-error constant $5$; Lemma 3.1 supplies the real zero-free interval. Those proof inputs, not merely the final numerical lower bound, are used in AD10–AD12. Its relevant pages were verified through the primary PDF's indexed text when direct opening failed. The [2004 arXiv version](https://arxiv.org/pdf/math/0408126) instead gives $0.033/\log R$; it was checked for comparison and is not the source of $0.057$. No revision date is asserted.

**[LW] Yuk-Kam Lau and Jie Wu.** *A density theorem on automorphic L-functions and some applications*, Transactions of the American Mathematical Society 358 (2006), 441–472, DOI [10.1090/S0002-9947-05-03774-8](https://doi.org/10.1090/S0002-9947-05-03774-8). [Author PDF](https://hkumath.hku.hk/~yklau/p/28.pdf). Definitions on author-PDF pp. 2–3 and equation (1.12) on p. 4 give the normalized squarefree-level formulation of the uniform logarithmic bounds used in (30). Equations (1.7)–(1.9) also specify the gamma factors; at weight two and symmetric power two they are the factors in (76).

**[HL] Jeffrey Hoffstein and Paul Lockhart.** *Coefficients of Maass forms and the Siegel zero*, Annals of Mathematics 140 (1994), 161–176. [Author-hosted PDF](https://www.math.columbia.edu/~goldfeld/CoeffMaassForms.pdf). Theorem 0.1 and the holomorphic-form remark are part of the classical basis for the adjoint lower bound.

**[GHL] Dorian Goldfeld, Jeffrey Hoffstein and Daniel Lieman.** *An effective zero-free region*, Annals of Mathematics 140 (1994), 177–181. [Author-hosted PDF](https://www.math.columbia.edu/~goldfeld/EffectiveZeroFreeRegion.pdf). Main theorem and the holomorphic-form discussion remove the exceptional-zero obstruction in the non-dihedral case.

**[P] Hector Pasten.** *Shimura curves and the abc conjecture*, [arXiv:1705.09251](https://arxiv.org/pdf/1705.09251), Section 3, especially equations (5)–(6) and Remark 3.3; Section 18.1 for the height metric. This is the attribution for the classical degree–height mechanism and cusp argument. Section 3 also records the uniform degree $163$ isogeny transfer from Mazur–Kenku. Its discussion explains why a global polynomial modular-degree upper bound is substantial extra input.

**[PS] Classical asymptotics.** NIST DLMF [Section 5.11, equation 5.11.1](https://dlmf.nist.gov/5.11) for Stirling, and [Section 27.12](https://dlmf.nist.gov/27.12) for the prime number theorem. Only $\log(n!)=n\log n-n+O(\log n)$ and $\vartheta(n)=n+o(n)$ are used for (S2).

**[MT] Jared Duker Lichtman.** *Mertens' prime product formula, dissected*, Integers 21A (2021), #A17. [Publisher PDF](https://math.colgate.edu/~integers/graham17/graham17.pdf). Theorem 1.1 on printed p. 1 gives $\sum_{p\le x}(\log p)/p=\log x+O(1)$ and $\prod_{p\le x}(1-p^{-1})^{-1}\sim e^\gamma\log x$. These are the Mertens estimates used in (67)–(69) and (86). The weighted smooth-integer distribution in Section 12 is derived here from its exact Euler factors.

**[LM] Allysa Lumley.** *Explicit bounds for L-functions on the edge of the critical strip*, [arXiv:1804.09850](https://arxiv.org/pdf/1804.09850), version 1, 26 April 2018. Section 1.1 specifies the class of L-functions. Equations (3.1)–(3.2) give the Hadamard identities; Lemmas 3.1–3.2 on printed pp. 5–6 give the two GRH explicit formulas specialized in (82). The short Euler-product formula (78) is derived from those formulas with the fixed gamma parameters of this family. No later numerical optimization or assumption about zeros of $\zeta(s)$ is used.

All referenced inputs and their relevant statements were checked on 14 December 2026. All new deductions in this manuscript remain AI results pending independent human review.


## 10. Continuation: factorial ramification in the analytic factor

**Continuation scope, 14 December 2026.** Resume the same branch from 236750b83c3cd35789459d7888971fdfb5700a34; no new branch is created. The first nine sections remain the completed initial investigation. This continuation examines the symmetric-square factor in (28), using the fact that every prime through n is a multiplicative-reduction prime. The questions are whether its forced Euler coefficients strengthen the unconditional degree bound, whether their full smooth-number harmonic mass yields a sharper asymptotic constant, and what a separately stated GRH hypothesis would imply for the remaining Euler product. The completed continuation below distinguishes unconditional deductions, conditional deductions and the still missing exclusion.

The method refines the positive Dirichlet-series/Mellin argument in Watkins [W], followed by exact use of the bad-prime Euler factors. No coefficient sum or prime product was numerically evaluated. The GRH results state their own analytic assumption and do not infer it from the project's announced research hypotheses.

Live main remains at the original base. The existing branch tip and manuscript were read, as were current branch reservations and open PRs. The new research/web-full-unit-triple-descent reservation at a13bce1b720fc909f87de8527b0b56acc1540250 studies K125/K128 and explicitly leaves modular degree to its existing owner. No overlapping reservation or open PR was found. The manuscript-only and pure-mathematics boundaries continue to apply.


## 11. Forced positive coefficients and a finite product refinement

The conductor identity $Q=P_n$ has a second role besides its appearance in the degree formula: it fixes the local symmetric-square factors at every small prime. Write $L(s)=L(s,\operatorname{Sym}^2 f)$ and $\mathcal L(f)=L(1)$ in the unitary normalization already fixed in Section 3.

### AD10. Positivity and the coefficients forced by bad reduction

For $\Re s>1$, put

$$
Z(s)=\zeta(s)L(s)=\sum_{r\ge1}\frac{u_r}{r^s}.
\tag{59}
$$

Then $u_r\ge0$ for every $r$. If every prime divisor of $r$ divides $Q$, then

$$
u_r=\sigma_{-1}(r):=\sum_{d\mid r}\frac1d,
\qquad
u_{p^e}=1+p^{-1}+\cdots+p^{-e}\quad(p\mid Q).
\tag{60}
$$

Here $u_1=1$, and $1$ is included among integers supported on the indicated primes.

**Proof.** Rearranging (27) gives
$Z(s)=\zeta(2s)D(s)\prod_{p\mid Q}(1+p^{-s})$.
Each factor on the right has nonnegative Dirichlet coefficients, so their absolutely convergent product has nonnegative coefficients. At a multiplicative prime,

$$
Z_p(s)=\frac1{(1-p^{-s})(1-p^{-s-1})}.
$$

Expanding the two geometric series gives (60) at prime powers. Multiplicativity then gives the divisor sum for every integer with that prime support. $\square$

### The external contour estimate, with its sign specified

Set

$$
R=Q^2,\qquad c_0=\frac4{99},\qquad
\eta=\frac{c_0}{\log R},\qquad \sigma=1-\eta.
\tag{61}
$$

For $R\ge210^2$ and every real $X>0$, the proof of [W, Lemma 3.4, printed p. 9] gives

$$
\boxed{
S_X:=\sum_{r\ge1}u_r r^{-\sigma}e^{-r/X}
\le
\mathcal L(f)\Gamma(\eta)X^\eta
+5\sqrt R\thinspace X^{-1/2+\eta}.
}
\tag{62}
$$

The curve is non-CM by AD1, and the required analytic and zero-free inputs apply. In (62), $R$ always denotes the symmetric-square conductor; the letter used for the residue in part of Watkins's proof is not reused here.

For completeness, the direction of (62) is important. Mellin inversion and the contour shift in that proof give the residues

$$
S_X=\mathcal L(f)\Gamma(\eta)X^\eta+Z(\sigma)+E(X),
\qquad
|E(X)|\le5\sqrt R\thinspace X^{-1/2+\eta}.
$$

The stated real zero-free interval implies $L(\sigma)>0$: it is positive to the right of $1$ and has no zero between $\sigma$ and $1$. Also $\zeta(\sigma)<0$ for $0<\sigma<1$. Thus $Z(\sigma)<0$, and discarding this residue gives an upper bound for $S_X$. Here $Z(\sigma)$ denotes analytic continuation; the unsmoothed Dirichlet series is not evaluated to the left of its convergence half-plane. This is why a lower estimate for selected positive coefficients in $S_X$ gives a lower estimate for $\mathcal L(f)$. The coefficient $5$ is the published contour bound, not a numerical estimate made in this investigation. No GRH enters (62).

### AD11. Explicit lower bound retaining all divisors of the conductor squared

Define the finite product

$$
\begin{aligned}
\mathcal P(Q)
&=\sum_{r\mid Q^2}\frac{\sigma_{-1}(r)}r\\
&=\prod_{p\mid Q}
 \left(1+p^{-1}+2p^{-2}+p^{-3}+p^{-4}\right)\\
&=\prod_{p\mid Q}
 \frac{(1-p^{-3})(1-p^{-4})}
      {(1-p^{-1})(1-p^{-2})}.
\end{aligned}
\tag{63}
$$

Then

$$
\boxed{\mathcal L(f)\ge\frac{\mathcal P(Q)}{60\log Q}.}
\tag{64}
$$

Consequently, every parametrization (19) satisfies the unconditional pointwise bound

$$
\boxed{
\deg\phi\ge\mathfrak B_{\mathrm{bad}}(n):=
\frac{Q\mathcal P(Q)\thinspace b(1-b^{-1})^{3/2}}
     {480\pi^2\log Q\thinspace\log(16b)}.
}
\tag{65}
$$

In fact (64) holds for any semistable rational elliptic curve of conductor $Q\ge210$. Such a curve has multiplicative reduction at a bad prime, hence nonintegral $j$, so the same non-CM argument applies.

**Proof.** The three formulas in (63) follow by expanding the possibilities $e=0,1,2$ at each prime. For the last equality, with $t=p^{-1}$,
$(1-t^3)(1-t^4)/((1-t)(1-t^2))=(1+t+t^2)(1+t^2)$.

Choose
$X=(10^5R)^{50/49}$. Since $R\ge210^2$, we have
$\eta\le1/100$, $\log(10^5)/\log R<5/4$, and

$$
\begin{aligned}
\eta\log X
&<\frac4{99}\frac{50}{49}\frac94<\frac1{10},\\
\Gamma(\eta)X^\eta
&\le\frac1\eta e^{1/10}
 \le\frac{55}{2}\log R<28\log R,\\
5\sqrt R\thinspace X^{-1/2+\eta}
&\le5\sqrt R\thinspace X^{-49/100}
 =\frac5{\sqrt{10^5}}<\frac1{50}.
\end{aligned}
\tag{66}
$$

The gamma bound follows from log-convexity:
$\Gamma(1+\eta)\le1$ between $\Gamma(1)=\Gamma(2)=1$.
The elementary inequality $e^{1/10}\le(1-1/10)^{-1}=10/9$
gives the displayed constant.

Each divisor of $Q^2=R$ is at most $R$, and $X\ge10^5R$. Therefore
$e^{-r/X}\ge1-10^{-5}\ge99/100$ on these indices.
Also $r^{-\sigma}\ge r^{-1}$. Positivity and AD10 now give

$$
\frac{99}{100}\mathcal P(Q)
\le S_X
\le28(\log R)\mathcal L(f)+\frac1{50}.
$$

Since $\mathcal P(Q)\ge1$,

$$
\mathcal L(f)\ge
\frac{97\mathcal P(Q)}{2800\log R}
\ge\frac{\mathcal P(Q)}{30\log R}
=\frac{\mathcal P(Q)}{60\log Q}.
$$

Equations (28) and (13), and $c_\phi^2\ge1$, give (65). $\square$

This strictly strengthens (31) throughout its stated range: since $2,3\mid Q$,
$\mathcal P(Q)\ge(1+1/2)(1+1/3)=2>171/100$, and the ratio of (65) to (31) is $100\mathcal P(Q)/171$.

For the primorial conductor, Mertens's theorem [MT, Theorem 1.1] and the absolutely convergent Euler products at $2,3,4$ give

$$
\mathcal P(P_n)\sim
\frac{e^\gamma\zeta(2)}{\zeta(3)\zeta(4)}\log n.
\tag{67}
$$

Thus the refinement gains a factor of order $\log n$ over AD5. No product has been numerically evaluated. This is a specialization of the positivity method in [W], not a claimed new general analytic method.

## 12. Full smooth-integer mass and the asymptotic constant

The finite divisor set in (63) is not the full set whose coefficients are fixed. Call a positive integer $n$-smooth if all its prime divisors are at most $n$, and include $1$. On this entire set, (60) is exact.

### AD12. Stronger unconditional asymptotic lower bound

Define its convergent harmonic mass by

$$
T_n=\sum_{\substack{r\ge1\cr r\ n\text{-smooth}}}
        \frac{\sigma_{-1}(r)}r
=\prod_{p\le n}\frac1{(1-p^{-1})(1-p^{-2})}.
\tag{68}
$$

The total logarithmic moment, divided by the mass, is

$$
\begin{aligned}
\mu_n
&=\frac1{T_n}
 \sum_{\substack{r\ge1\cr r\ n\text{-smooth}}}
 \frac{\sigma_{-1}(r)\log r}{r}\\
&=\sum_{p\le n}
  \left(\frac{\log p}{p-1}+
        \frac{\log p}{p^2-1}\right)
=\log n+O(1).
\end{aligned}
\tag{69}
$$

In particular $T_n\sim e^\gamma\zeta(2)\log n$.

**Proof of the mass and moment formulas.** For fixed $n$ the product in (68) has finitely many primes, and each geometric series converges absolutely, even after a factor equal to the exponent is inserted. Multiplication gives (68). Taking the negative logarithmic derivative of
$\prod_{p\le n}(1-p^{-s})^{-1}(1-p^{-s-1})^{-1}$
at $s=1$, or termwise multiplication of the differentiated geometric series, gives the exact sum in (69). Its difference from
$\sum_{p\le n}(\log p)/p$ is bounded by absolutely convergent series.
The first Mertens estimate in [MT, Theorem 1.1] proves the last equality.
The prime-product estimate there, and the Euler product for $\zeta(2)$, prove the asymptotic for $T_n$. $\square$

The normalized weights $\sigma_{-1}(r)/(rT_n)$ can be regarded as a probability distribution on the $n$-smooth integers. Formula (69) states that its expected value of $\log r$ is $\log n+O(1)$. This permits a cutoff far smaller than the analytic conductor without losing a fixed proportion of its harmonic mass. Only the following elementary first-moment estimate is needed: for $Y>1$,

$$
\sum_{\substack{r>Y\cr r\ n\text{-smooth}}}
 \frac{\sigma_{-1}(r)}r
\le \frac{T_n\mu_n}{\log Y}.
\tag{70}
$$

It follows from $\log r>\log Y$ term by term. Combining (62), (70), and $r^{-\sigma}\ge r^{-1}$ gives, for all $X>0,Y>1$,

$$
\boxed{
\mathcal L(f)\ge
\frac{
 e^{-Y/X}T_n(1-\mu_n/\log Y)
 -5\sqrt R\thinspace X^{-1/2+\eta}}
 {\Gamma(\eta)X^\eta}.
}
\tag{71}
$$

This inequality is valid even when its displayed right side is negative. Its usefulness requires a suitable choice of parameters.

Take

$$
Y=\exp((\log n)^2),\qquad
X=R(\log R)^4.
\tag{72}
$$

The prime number theorem gives $\log R=2\log Q\sim2n$.
Hence $Y/X\to0$ and $\mu_n/\log Y=O(1/\log n)\to0$.
With $c_0=4/99$ as in (61),

$$
\begin{aligned}
\Gamma(\eta)X^\eta
 &=\left(1+o(1)\right)
    \frac{\log R}{c_0}e^{c_0},\\
5\sqrt R\thinspace X^{-1/2+\eta}
 &=5e^{c_0}(\log R)^{-2}
   \exp\negthinspace\left(\frac{4c_0\log\log R}{\log R}\right)
 =o(1).
\end{aligned}
\tag{73}
$$

Indeed $\Gamma(\eta)\sim1/\eta$ and
$X^\eta=\exp(c_0+4c_0\log\log R/\log R)$.
Substitution in (71) yields

$$
\boxed{
\mathcal L(f)\ge
\left(C_{\mathrm{sm}}+o(1)\right)
\frac{\log n}{\log Q},
\qquad
C_{\mathrm{sm}}=
\frac{2e^{\gamma-4/99}\zeta(2)}{99}.
}
\tag{74}
$$

Using (28), $c_\phi^2\ge1$, (14), and
$\log Q\sim n$, $\log F\sim n\log n$, we obtain

$$
\boxed{
\deg\phi\ge
\left(\frac{e^{\gamma-4/99}}{2376}+o(1)\right)
\frac{Q\sqrt F}{n^2}.
}
\tag{75}
$$

This proves (S3) for the minimum degree as well.
The constant is
$C_{\mathrm{sm}}/(8\pi^2)=e^{\gamma-4/99}/2376$,
using $\zeta(2)=\pi^2/6$.

**Quantifiers and uniformity.** For every $\varepsilon>0$ there is an $n_0$ such that every hypothetical solution (1) with $n\ge n_0$ and every rational parametrization (19) satisfy (75) with the coefficient replaced by
$e^{\gamma-4/99}/2376-\varepsilon$.
The analogous statement holds for (74) with $C_{\mathrm{sm}}-\varepsilon$.
All errors are bounded in terms of $n$ alone: the mass, moment, conductor, cutoffs and period bounds are fixed by $n$, and (62) has an absolute error bound. No existence of arbitrarily large Brown indices is asserted.

The additional $\log n$ comes from a forced positive harmonic mass. It is not an assumption about random traces or the density of solutions. The cutoff argument also explains why retaining only a bounded amount of harmonic mass loses this factor. Watkins's general proof retains the squares, whose harmonic mass tends to $\zeta(2)$; the additional bad-prime information available here supplies mass of order $\log n$.

## 13. A separate GRH hypothesis and a short Euler product

Everything through AD12 is unconditional. This section introduces the following additional hypothesis for the individual curve under consideration:

> **H_GRH.** Every nontrivial zero of the unitary function
> $L(s,\operatorname{Sym}^2 f)$ has real part $1/2$.

For a uniform statement about a family of hypothetical Brown curves, H_GRH is assumed for each member of that family. It is not inferred from the announced research hypotheses in AGENTS.md. No RH assumption for $\zeta(s)$, BSD hypothesis or conjectural Ramanujan assertion is required below.

The relevant standard analytic data are explicit. The symmetric square of this non-CM weight-two form is a cuspidal degree-three L-function. Its conductor is $R=Q^2$, and its completed function, up to a nonzero constant independent of $s$, is

$$
\Xi(s)=R^{s/2}
 \Gamma_{\mathbb R}(s+1)^2
 \Gamma_{\mathbb R}(s+2)L(s),
\qquad
\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2).
\tag{76}
$$

It is entire of order one with the usual functional equation; these are the analytic properties used in [W, LW]. In the notation of [LM], its fixed gamma parameters are $(1,1,2)$, as also follows from [LW, equations (1.7)–(1.9)].

At a good prime the inverse roots are $\alpha_p^2,1,\beta_p^2$, all of absolute value one by Hasse's bound. At a multiplicative prime they are $p^{-1},0,0$. Therefore, if

$$
-\frac{L'}L(s)=\sum_{r\ge2}\frac{\Lambda_L(r)}{r^s},
\tag{77}
$$

then $\Lambda_L(r)$ is real, is zero away from prime powers, and satisfies
$|\Lambda_L(r)|\le3\Lambda(r)$, where $\Lambda$ is the von Mangoldt function. These proved local facts give the Ramanujan condition needed by [LM].

### AD13. Uniform Euler-product approximation under H_GRH

Under H_GRH, for $x\ge2$,

$$
\boxed{
\log\mathcal L(f)
=\sum_{p\le x}\log L_p(1)
+O\negthinspace\left(
 \frac{\log R}{\sqrt x\log x}+\frac1{\log x}
\right).
}
\tag{78}
$$

The implied constant is absolute for this family. In particular,
$x=(\log Q)^2$ makes the error $O(1/\log\log Q)=o(1)$ as $Q\to\infty$.

**Proof.** Write the nontrivial zeros, with multiplicity, as
$\rho=1/2+i\gamma_\rho$, and put

$$
B=\sum_\rho\Re\frac1\rho
 =\sum_\rho\frac{1/2}{1/4+\gamma_\rho^2}\ge0.
\tag{79}
$$

The series converges. The real part of the Hadamard identity in [LM, equations (3.1)–(3.2)] gives

$$
B\le
3\sum_\rho\Re\frac1{2-\rho}
=3\Re\frac{\Xi'}{\Xi}(2)
\ll\log R.
\tag{80}
$$

The inequality is termwise:
$(1/2)/(1/4+t^2)\le3(3/2)/(9/4+t^2)$.
For the final estimate, the gamma parameters are fixed and
$L'/L(2)=O(1)$ by the absolutely convergent Euler product and (77).
No correction for poles of $\Xi$ is present because $\Xi$ is entire.
Our $B$ is the negative real part of the Hadamard constant denoted $B(f)$ in [LM]; it is not that signed constant.

Define

$$
H_R=\frac12\left(
 \log(R/\pi^3)
 +\sum_{\kappa\in(1,1,2)}
      \psi((1+\kappa)/2)\right)
=\frac12\log R+O(1),
\tag{81}
$$

where $\psi=\Gamma'/\Gamma$. Put
$T_x=\sum_{2\le r\le x}\Lambda_L(r)r^{-1}(1-r/x)$.
The two precise external formulas are [LM, Lemmas 3.1–3.2].
Specializing their gamma terms to the fixed positive parameters above gives

$$
\begin{aligned}
\log\mathcal L(f)
&=\sum_{2\le r\le x}
 \frac{\Lambda_L(r)}{r\log r}
 \frac{\log(x/r)}{\log x}
 +\frac{H_R-B}{\log x}
 +O\negthinspace\left(\frac{B}{\sqrt x\log^2x}
           +\frac1{x\log^2x}\right),\\
(1+1/x+O(x^{-1/2}))B
&=H_R(1-1/x)-T_x+O(1/x).
\end{aligned}
\tag{82}
$$

There is no zero gamma parameter; the residual gamma expressions in the second line of [LM, Lemma 3.2] are consequently $O(1/x)$. The positive fixed parameters also keep every implied constant independent of the curve.

By (80), the second line gives
$H_R-B=T_x+O(\log R/\sqrt x)$.
Substitute this into the first line. Expanding the two finite sums cancels their logarithmic weights, leaving

$$
\log\mathcal L(f)
=\sum_{2\le r\le x}\frac{\Lambda_L(r)}{r\log r}
 -\frac1{x\log x}\sum_{2\le r\le x}\Lambda_L(r)
 +O\negthinspace\left(\frac{\log R}{\sqrt x\log x}\right).
\tag{83}
$$

The classical Chebyshev bound and (77) give
$|\sum_{2\le r\le x}\Lambda_L(r)|\le3\sum_{2\le r\le x}\Lambda(r)\ll x$;
thus the middle term is $O(1/\log x)$.
Alternatively the needed bound follows immediately from the prime number theorem already used above, enlarging the constant on a bounded interval.

It remains to replace the first sum in (83) by complete local factors.
At a prime $p\le x$ its omitted terms have absolute sum at most
$3\sum_{k:\thinspace p^k>x}1/(kp^k)$.
For $\sqrt x<p\le x$, these terms start at $k=2$, whose total over all such primes is $O(x^{-1/2})$ by comparison with the sum over integers.
For $p\le\sqrt x$, the geometric tail is $O(1/x)$ per prime, and there are at most $\sqrt x$ such primes.
The total error is therefore $O(x^{-1/2})$, which is absorbed by the error in (78).
Since $\mathcal L(f)>0$ and every $L_p(1)>0$, the real logarithms are well defined.
This proves (78). $\square$

The cancellation in (82) is essential. Bounding the two occurrences of $H_R$ separately would lose the small error needed at the cutoff $(\log Q)^2$.

## 14. Bounded analytic factor under symmetric-square GRH

### AD14. Fixed bounds and the sharper degree law

Under H_GRH, uniformly over hypothetical Brown solutions,

$$
\boxed{
\frac{\zeta(2)}2+o(1)
\le\mathcal L(f)\le
8\zeta(2)+o(1)
}
\tag{84}
$$

as $n\to\infty$. This is a pair of bounds, not a claim that $\mathcal L(f)$ has a limit.

**Proof.** Take $x=(\log Q)^2$ in (78). Since $\log Q\sim n$,
eventually $x>n$ and $\log x/\log n\to2$.
For every $p\le n$ the factor is
$L_p(1)=(1-p^{-2})^{-1}$, so their product tends to $\zeta(2)$.

All primes in $n<p\le x$ are good. Write
$\alpha_p=e^{i\theta_p}$ and $\beta_p=e^{-i\theta_p}$.
The exact local formula gives

$$
\frac{1-p^{-1}}{(1-p^{-2})^2}
\le
L_p(1)
=\frac1{(1-p^{-1})
 (1-2\cos(2\theta_p)p^{-1}+p^{-2})}
\le(1-p^{-1})^{-3}.
\tag{85}
$$

The left endpoint uses $\cos(2\theta_p)=-1$, and the right endpoint uses $\cos(2\theta_p)=1$; no distribution assertion about $\theta_p$ is made.

Mertens's theorem gives

$$
\prod_{n<p\le x}(1-p^{-1})
\sim\frac{\log n}{\log x}\longrightarrow\frac12,
\qquad
\prod_{n<p\le x}(1-p^{-2})^{-2}\longrightarrow1.
\tag{86}
$$

The product over this interval is therefore bounded below by
$1/2+o(1)$ and above by $8+o(1)$.
Multiplying by the bad-prime product and by the $\exp(o(1))$ error from (78) proves (84). All bounds on the good factors are independent of the individual traces, giving uniformity. $\square$

Equations (28) and (14), Manin integrality, and the particular parametrization with multiplier at most $163$ constructed in AD6 imply

$$
\boxed{
\left(\frac1{96}+o(1)\right)
 \frac{Q\sqrt F}{\log F}
\le\delta(E_A)\le
\left(\frac{163^2}{6}+o(1)\right)
 \frac{Q\sqrt F}{\log F}.
}
\tag{87}
$$

For the lower bound apply $c_\phi^2\ge1$ to every map.
For the upper bound use the particular bounded-multiplier map, not an assertion about arbitrary maps.
The constants follow from
$(\zeta(2)/2)/(8\pi^2)=1/96$ and
$8\zeta(2)/(8\pi^2)=1/6$.
Thus, under the explicitly stated hypothesis,

$$
\boxed{
\log\delta(E_A)
=\frac12\log F+\log Q-\log\log F+O(1).
}
\tag{88}
$$

More formally, for every $\varepsilon>0$, all sufficiently large hypothetical Brown indices satisfying H_GRH obey (84) with lower endpoint $\zeta(2)/2-\varepsilon$ and upper endpoint $8\zeta(2)+\varepsilon$, and obey (87) with the analogous $\varepsilon$ changes to its two constants.
The threshold is uniform; this does not assert existence of an unbounded family.

There is a structural reason the general logarithmic uncertainty can be removed under this hypothesis. The small primes, which normally contribute terms of order $p^{-1}$ to the logarithm of an Euler product, are all multiplicative here and contribute only factors $(1-p^{-2})^{-1}$. The remaining good primes up to the GRH cutoff have harmonic mass
$\sum_{n<p\le x}p^{-1}\to\log2$.
Their possible local logarithmic coefficients lie in $[-1,3]$, giving the constants $1/2$ and $8$.
This uses no equidistribution assumption.

## 15. Final assessment, first gap and handoff

### Proven results and their limits

The continuation is complete within its reserved scope. AD10–AD12 prove an unconditional improvement by a factor of order $\log n$ over the initial explicit degree lower bound. AD11 is pointwise and explicit. AD12 retains all available smooth-integer mass and gives the leading coefficient in (75). AD13–AD14 give a separate conditional refinement: symmetric-square GRH makes the remaining analytic factor lie between fixed positive constants and reduces the logarithmic error in the degree formula to $O(1)$.

These statements sharpen necessary conditions on any further Brown solution. They do not exclude a new index, prove unconditional finiteness, or establish that $4,5,7$ are the only indices. No numerical exclusion range or complete classification is claimed. Every new result remains **AI-derived, pending independent human review**.

### The first unresolved inequality

The initial gap in Section 6 remains the first gap toward an exclusion by this degree method. The stronger finite comparison now available is

$$
U(n)<\mathfrak B_{\mathrm{bad}}(n)
{}=
\frac{P_n\mathcal P(P_n)\thinspace b(1-b^{-1})^{3/2}}
 {480\pi^2\log P_n\thinspace\log(16b)},
\qquad b=\frac{1+\sqrt{n!+1}}2,
\tag{89}
$$

where $U(n)$ would have to be an **independently proved upper bound for the minimum degree at every hypothetical solution** in the claimed range. No such conflicting upper bound has been established here. The upper half of (87) is compatible with its lower half and therefore cannot supply the missing contradiction.

A precise next sufficient lemma remains U($\varepsilon$), equation (51): construct or bound a rational parametrization at hypothetical Brown solutions by
$\exp((1/2-\varepsilon)\log Q\log\log Q)$
for some fixed $0<\varepsilon<1/2$ and all sufficiently large indices.
Together with the unconditional growth law (37), that lemma would prove finiteness. It is **unproved**, and obtaining an effective threshold and treating every residual index would be additional work required for the conjectured classification.

The finite comparison (89) is the more precise target if an explicit construction emerges. There is no claim that upper-degree methods are the only possible route to Brocard's problem, or that a general polynomial bound is an established theorem.

### Challenges applied to the continuation

- The positive series is $\zeta(s)L(s)$, whose coefficients are nonnegative. The coefficients of $L(s)$ itself can be negative and were never used in a positivity argument.
- The real residue $Z(1-\eta)$ in the Mellin shift is negative. Discarding it in the opposite direction would invalidate the lower bound; the sign is fixed explicitly above.
- The finite set $r\mid Q^2$ and the full smooth-integer set are distinguished. The latter's tail is controlled by (70) before it is inserted into a smoothed sum.
- The symmetric-square conductor is $R=Q^2$, while $F=n!$ and the earlier $N=F/4$ have different roles. The factor $2$ between $\log R$ and $\log Q$ is retained in (64) and (74).
- The gamma parameters, completion, positivity of logarithms, zero multiplicities and Hadamard sign in the GRH argument are specified. The short product is proved by cancellation of two sourced formulas rather than assumed without an error term.
- H_GRH is an additional assumption. The unconditional coefficient and smooth-mass bounds do not depend on it.
- Neither a small finite discriminant nor the existence of some modular map provides the missing small-degree upper bound. The minimum, not an arbitrary parametrization, is the upper-bound object.
- Asymptotic statements have uniform conditional-on-existence quantifiers. No hypothetical unbounded sequence is treated as an observed sequence, and no external theorem is described as a solution to Brocard's conjecture.

### Continuation coordination and review

The continuation scope was committed and pushed at [fd762cf6e80267db43ec5ba6020d8e8931b5afe4](https://github.com/glorpware/brocard-problem/commit/fd762cf6e80267db43ec5ba6020d8e8931b5afe4); its remote tip and the reservations were then rechecked. Main remained at the original base. Before the mathematical update, all 24 live branches and the open-PR list were checked again. The only new reservation since the initial closeout was full-unit-triple-descent, whose scope is disjoint. The advanced joint-valuation-residue-support and odd-division-field-maximality manuscripts were also reviewed for scope at [4d8f1d6b5cbae665df86b83c4ea5e1729aa14acb](https://github.com/glorpware/brocard-problem/commit/4d8f1d6b5cbae665df86b83c4ea5e1729aa14acb) and [9f28c36b41beaf0db28f895c93b84f9c85a85285](https://github.com/glorpware/brocard-problem/commit/9f28c36b41beaf0db28f895c93b84f9c85a85285), respectively. Both expressly acknowledge this reservation and retain distinct scopes. No open PR was present.

Three parallel AI audits separately checked the contour/coefficient refinement, the full smooth-mass argument and its asymptotic constant, and the GRH truncation and local-factor bounds. The author checked the primary source passages and every conversion of constants. These are mathematical text reviews; no research code, experiment, prime enumeration, counterexample search or formal proof assistant was used.

The manuscript is the sole changed repository file. Shared claims and indexes are left for the integrator, and the branch is left unmerged.


**Final committed-text review.** The three reviewers fetched the actual manuscript at [54ee098f0bbb01ea9804186440678e3e67cf6fac](https://github.com/glorpware/brocard-problem/commit/54ee098f0bbb01ea9804186440678e3e67cf6fac). Their separate reviews covered AD10–AD11, AD12, and AD13–AD14, together with the opening and the final gap statement. They found no necessary mathematical correction. The closeout repairs the two display delimiters around (S3), explicitly identifies the analytically continued value in the Mellin residue, and clarifies the comparison with the squares retained in Watkins's general proof. None of these changes alters a theorem or a constant.

The remote file at that mathematical commit matched the submitted text exactly. A comparison against the live main base showed only this manuscript, and a subsequent branch inventory showed no changes to other research tips. The final result remains written mathematics pending independent human review, with H_GRH confined to AD13–AD14.
