# Which assumptions on zeta functions separate two squares?

**Precise connection.** For integers $n\ge10^9$ and $R\ge n+1$ put $L=\log n$ and suppose

$$
x^2=1+n!,\quad y^2=1+R n!,\qquad x,y\in\mathbb Z_{>0}.
$$

At distance $j$ the multiplier $R$ is $(n+j)!/n!$. Write
$\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$ for the two norm-one ratios. In the small ranges below a square $R$ fails immediately by the distance between two squares. For nonsquare $R$ we obtain concrete requirements on how primes split.

Each GRH hypothesis below is open. None of the arguments assumes abc or a proof announcement. The three routes have different fields. For a stronger gap with a fourth hypothesis see [C5.70](C-exponent-tests.md). All derivations have independent AI review and no Lean declarations.

### C5.56 · A strict deficit at one quarter

**Plain statement:** For every n≥10⁹ the sum of v_p(n!) log p over primes p≡±1 modulo 16 is strictly less than (log n!)/4−0.045n. This is unconditional.

**Proof idea:** Expand the two residue classes using a quartic character modulo 16 and its powers. Convolution of a character with its logarithmically weighted prime powers expresses the weighted factorial sum in terms of two convergent series and a controlled remainder. Keep the small prime powers exact and use partial summation with the explicit progression estimates of Ramaré and Rumely on the rest. The missing factor at two pays for the errors with room to spare. The leading prime density alone would predict equality.

[Details](../docs/research/2026-12-12-quarter.md).

### C5.57 · Two radical extensions

**Plain statement:** If $\log R\le1.00001\sqrt n/(12L)$ a pair forces two cyclic extensions $E_\pm$ of a common field $F$, each of some odd prime degree $\ell\le2L$. Every prime of $F$ of norm at most $n$ outside $\ell(R-1)$ splits completely in at least one of them. The sum of their three logarithmic root discriminants is below $2.67\sqrt n/(12L)$.

**Proof idea:** The quotient of the two ratios has nonintegral trace. Bound the exponents possible for a nonunit by its denominator and those for a unit by its real size. A prime-product estimate gives $\ell$ avoiding both sets. Adjoin the $\ell$-th roots of unity and $\sqrt R$ to get $F$, then one $\ell$-th root of each ratio separately. At a small prime the two square roots reduce to signs, so one ratio is itself a sign, hence an $\ell$-th power. The numerator and denominator norms control both relative discriminants at once.

[Details](../docs/research/2026-12-12-two-radicals.md).

### C5.58 · Hypothesis for the two radical extensions

For nonsquare integers R>1, positive integers x,y with y²−Rx²=1−R and odd prime ℓ, let F=Q(√R,ζ_ℓ) and E_±=F(((y+x√R)/(√R±1))^(1/ℓ)). Every zero in the open critical strip of the Dedekind zeta function of any of F,E_+,E_- has real part 1/2. Unproved hypothesis.

This hypothesis applies to the actual fields in C5.57. The degrees can grow with the start.

[Details](../docs/research/2026-12-12-two-radicals.md).

### C5.59 · A first conditional gap

**Plain statement:** Under C5.58 the simultaneous squares in C5.57 cannot occur. Brown indices n,n+j with n≥10⁹ have j>√n/(12 log²n), so P2.1 gives only the three known pairs at distances through six. Without this GRH a counterexample requires failure of the stated smoothed estimate for at least one of the three fields.

**Proof idea:** Use the weighted prime-ideal theorem of Grenié and Molteni, separately for the two extensions and their base. A prime splitting completely contributes $\ell$ times as much upstairs, including its powers. Covering almost every prime thus forces two main terms divided by $\ell$ to cover a full main term. The discriminant sum makes the errors too small for that. The gap conclusion uses $\log R\le j\log(n+j)$ and the published small-index check.

[Details](../docs/research/2026-12-12-two-radicals.md).

### C5.60 · Avoiding global eighth powers

**Plain statement:** When $\log R\le\sqrt n/107$, neither ratio is an eighth power in the norm-one group of $M/F$, where $M=\mathbb Q(\sqrt R,\zeta_{16})$ and $F$ is fixed by simultaneous conjugation of the quadratic field and inversion of roots of unity. The signs force splitting in one of two quadratic extensions of $F$ outside $2R(R-1)$ up to norm $n$.

**Proof idea:** If an eighth root existed, the odd primes of a whole cell of [C5.52](C-multiplier-regulator.md) would see order 16 in the residue group. A valuation argument forbids two in the same cell. The cell needs almost one quarter of the factorial, contradicting C5.56. Extract as many square roots as possible from each ratio in the norm-one group. For the last root $z$, adjoining $\sqrt{2+z+1/z}$ to $F$ gives the quadratic test. Locally the sixteenth roots of unity supply the required further square root whenever the ratio reduces to a sign.

[Details](../docs/research/2026-12-12-bounded-fields.md).

### C5.61 · Hypothesis for Galois fields of degree a power of two

For every Galois extension of Q with degree in {1,2,4,8,16,32}, each zero of its Dedekind zeta function with real part strictly between 0 and 1 has real part 1/2. Unproved hypothesis.

This version avoids all unbounded degrees.

[Details](../docs/research/2026-12-12-bounded-fields.md).

### C5.62 · Counting the two quadratic extensions

**Plain statement:** Under C5.61 no pair of simultaneous squares occurs in the range of C5.60. For Brown indices n,n+j with n≥10⁹ this gives j>√n/(108 log n) and only the known pairs at distances through 14 using P2.1. Without this GRH a pair would force a failure of estimate (7) for at least one of the four fields.

**Proof idea:** The main terms for two quadratic extensions could just add up to the main term downstairs. Include their compositum and subtract the overlap with its correct weight. The resulting identity counts the missing Frobenius pattern even when the extensions coincide. C5.61 gives the smoothed estimates for all four fields, contradicting this identity after accounting for the excluded primes.

[Details](../docs/research/2026-12-12-bounded-fields.md).

### C5.63 · One missing character over a fixed base

**Plain statement:** For $\log R\le1.00001\sqrt n/35$ a pair misses a character of a group of at most 16 squareclasses over $T=\mathbb Q(\sqrt2)$ at all prime ideals of norm at most $n$ outside $2R(R-1)$. The smoothed estimate in the proof must fail for $T$ or one of its specified quadratic extensions.

**Proof idea:** In C5.60 the fixed field is obtained from $T$ by adjoining square roots of $2+\sqrt2$ and $-R$. The two further radicands already belong to $T$. A character positive on the first two classes and negative on the last two is consistent by nonsquareness over the fixed field. The local argument misses it, even on prime powers. Character orthogonality turns this fact into an identity involving only quadratic extensions of $T$. At each odd prime at most half the classes have odd valuation, limiting the total discriminant enough to force the failure.

[Details](../docs/research/2026-12-12-cubic-exception.md).

### C5.64 · Hypothesis for quartic fields

For every number field H of degree four over Q containing √2, all zeros of its Dedekind zeta function in 0<Re s<1 have Re s=1/2. This includes non-Galois quartics and is unproved.

This covers some fields that are non-Galois over the rationals. A cyclotomic quartic gives the required base-field hypothesis as well.

[Details](../docs/research/2026-12-12-cubic-exception.md).

### C5.65 · Quartic fields suffice for a gap through 43

**Plain statement:** Under C5.64 the pairs in C5.63 are impossible. For Brown indices n,n+j with n≥10⁹ this yields j>√n/(35 log n) and only known pairs at distances through 43 using P2.1. Alternatively Dirichlet GRH together with GRH for at most four mixed-signature dihedral quartic isomorphism classes per putative pair suffices.

**Proof idea:** Apply the smoothed prime-ideal theorem to C5.63. Counting all the errors at the lower endpoint gives less than $0.499n$ against a main term of $n/2$. For the alternative formulation, split the radicands by their rational norm class. Positive classes give abelian fields. Negative ones come in conjugate pairs with two real embeddings, one complex pair and a dihedral normal closure of degree eight. The additional quartic fields in this version can depend on the pair.

[Details](../docs/research/2026-12-12-cubic-exception.md).


### C5.79 · An unconditional zero rectangle for the cubic gap

**Plain statement:** Let n≥10⁹, R≥n+1 be integers, L=log n and both n!+1 and Rn!+1 squares. For any integer 1≤k≤L/20 with log R≤4.01 L·2700^(k−1)/k, at least one of the C5.63 quartic fields has a Dedekind zeta zero with 1−10k/L<Re ρ<1, |Im ρ|<170k/L. For k=1 this includes a Brown pair at distance three and gives Re ρ>1/2, |Im ρ|<8.21.

**Proof idea:** Average the prime sum against an eightfold convolution supported on logarithms between 3L/5 and L. In the signed zeta identity the pole has mass one while small prime ideals cancel. Outside the stated rectangle the unsigned zero sum is too small. Average k copies to enlarge the allowed multiplier.

[Details](../docs/research/2026-12-12-cubic-exception.md).

### C5.80 · A height restriction on the zero needed for a growing gap

**Plain statement:** For C5.63 and L=log n, D>0 with L−D≥150 and log R≤exp((L−D)/2)/33, some indicated quartic zeta function has a nontrivial zero with Re ρ>1/2 and |Im ρ|<3L/D. Thus for fixed 0<ε<1/2 the critical-line hypothesis below height 2/ε for quartics containing √2 suffices for j>n^(1/2−ε)/log n for sufficiently large Brown pairs n,n+j.

**Proof idea:** Use two truncated exponential variables and a sum of short uniform variables. D controls the height where their transforms suppress all off-line zeros.

[Details](../docs/research/2026-12-12-cubic-exception.md).

### C5.81 · A concentration of distinct mixed-signature zeros under Dirichlet GRH

**Plain statement:** Assume Dirichlet GRH. For every fixed integer q≥1 there is C(q)>1 such that, for all sufficiently large n with n+1≤R≤n^4.01 an integer and both n!+1 and Rn!+1 squares, the at most four mixed-signature quartics of §4 together have at least q distinct zero positions with |1−ρ|≤C(q)/log n and |Im ρ|≥1/(C(q)log n). No explicit C(q) or onset.

**Proof idea:** Scale zeros by log n and pass to a limit. Conjugate fields give even masses of each sign. Finitely many nonreal positions would give a Laplace transform whose mean requires mass one at the origin, contradicting the parity.

[Details](../docs/research/2026-12-12-cubic-exception.md).
