# Additional numerical hypotheses and a Mordell height comparison

Let $F=n!$, $P_n=\prod_{p\le n}p$, and at a solution with $n\ge4$ let $a=(m-1)/2$ and $b=a+1$. Then $F=4ab$ and $\operatorname{rad}(ab)=P_n$. All the numerical inequalities in the product and Baker comparisons below are separate hypotheses. Ordinary abc gives an unspecified constant at the chosen exponent. The announced inequality [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality), which this project assumes, specifies a different, much larger constant, so none of the cutoffs in this file follows from it.

### E1.35 Baker’s explicit conjecture

**Plain statement:** Baker's explicit abc inequality gives $b<(6/5)P_n(\log P_n)^{\pi(n)}/\pi(n)!$. Chim, Nair and Shorey deduce $b<P_n^{17/10}$ in their Theorem 4.1. Thus a Brown index must satisfy $F^5<4^5 P_n^{17}$. For $n\ge512$, $F>(n/3)^n>2^{7n}$ while $P_n\le4^n$. Since $35n>34n+10$, the necessary inequality is impossible. Exact comparison at $4\le n\le511$ leaves 35 indices, the last being 47. Applying the unrelaxed Baker expression to those 35 still leaves all 35; direct integer square tests return $4,5,7$. The bound $n\le47$ is the last index permitted by this power comparison. The classification is conditional on the extra numerical hypothesis. [Chim, Nair and Shorey, formula (1.2) and Theorem 4.1](https://doi.org/10.46298/hrj.2019.5117)

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 recomputed the 35 survivors and the last index 47, and they agree. It did not open Chim, Nair and Shorey's Theorem 4.1, the source of the exponent $17/10$.

**Proof idea:** The finite calculation uses a rational enclosure for each logarithm in Baker's formula. For $1\le x\le2$ and $t=(x-1)/(x+1)$, truncate $2\sum_{k\ge0}t^{2k+1}/(2k+1)$ after 50 terms. The remaining positive tail is at most $2t^{101}/(101(1-t^2))$. For both rational endpoints $C$ of the resulting Baker bound, the signs of $4C(C-1)-F$ agree at every index checked. [Exact comparison](../scripts/geometry/literature_cutoffs.py)

### E1.36 The 2022 numerical Szpiro product inequality

**Plain statement:** Theorem B of Mochizuki, Fesenko, Hoshi, Minamide and Porowski displays, for $0<\varepsilon\le1$, a maximum of a constant and a radical term for the product of a coprime triple with sum zero. At $\varepsilon=1$, the triple $(1,a,-b)$ gives

$$
F\le64\max\lbrace\exp(1.7\cdot10^{30}),P_n^6\rbrace.
$$

When $n\ge24576$, $F>(n/3)^n\ge2^{13n}>64P_n^6$. The remaining necessary inequality is $\log F\le 1.7\cdot10^{30}+\log64$. Its last possible index is exactly

$$
26\thinspace380\thinspace143\thinspace507\thinspace842\thinspace888\thinspace441\thinspace252\thinspace793\thinspace716.
$$

This number is a cutoff conditional on the displayed product inequality. The source derives that inequality using IUT, whose proof of the required comparison has been publicly disputed. Assuming the standing abc statement does not by itself supply the 2022 absolute constant. [Mochizuki et al., Theorem B](https://www.kurims.kyoto-u.ac.jp/~motizuki/Explicit%20estimates%20in%20IUTeich.pdf#page=5) · [Scholze and Stix, discussion of the comparison](https://www.math.uni-bonn.de/people/scholze/WhyABCisStillaConjecture.pdf)

**Proof idea:** For a rational-arithmetic endpoint check set $H=1.7\cdot10^{30}+\log64$. The elementary bounds $(n+1/2)\log n-n<\log(n!)\le(n+1/2)\log n-n+1$ suffice. Indeed the integral of $\log x$ from 1 to $n$ exceeds its composite trapezoid approximation by between zero and $\sum_{k=1}^{n-1}1/(12k^2)<1/6$. The log series above encloses $\log(n!)-H$ in $(-45,-42)$ at the stated index and $(20,24)$ at its successor. Monotonicity then gives the integer bound. [Verifier](../scripts/geometry/literature_cutoffs.py)

### E1.37 Why the archived effective Mordell estimate fails on all diagonal power-free twists

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 did not open the archive. The constant $(15q)^{2\cdot10^9}(1+\eta)$ used below agrees with the description page's account of file 14, which was read only through an automated summary. The archive's plane-curve Mordell estimate is an announced statement with a proof placeholder, like E1.43. It is not a hypothesis of any claim: the conclusion here is that it would not help, even if assumed.

**Plain statement:** The plane-curve estimate in the cited archive leaves the full residual range open on this family. For any integer $q\ge5$, write $F=d u^q$ with $d$ positive and $q$-power-free. A solution supplies an integral point of $y^2=d x^q+1$, a curve of genus $\lfloor(q-1)/2\rfloor\ge2$. Every prime in $(n/2,n]$ divides $d$ exactly once. For $n\ge100000$, Rosser–Schoenfeld's estimates give $\vartheta(n)-\vartheta(n/2)>n/3$ (use $\vartheta(n)>(1-1/\log n)n$ and $\vartheta(n/2)<1.02n/2$). [Rosser and Schoenfeld (1962), (3.16), (3.32)](https://doi.org/10.1215/ijm/1255631807)

**Proof idea:** Permit rational nonzero rescalings $x=A X$, $y=B Y$, and multiplication of the equation by any $c\in\mathbb Q^\times$. Let $\eta$ be the maximum logarithmic height of its coefficients. The ratios $dA^q$ and $B^2$ of coefficients up to sign have heights at most $2\eta$. Every top-band prime has valuation $1\bmod q$ in $dA^q$. For any nonzero rational $t=v/w$ in lowest terms, the product of all primes with nonzero valuation in $t$ is at most $|v|w\le e^{2h(t)}$. Thus $n/3<2h(dA^q)\le4\eta$. At the point $(u/A,m/B)$,

$$
q h(u/A)\le q\log u+q h(A)\le\log F+2\eta,\qquad
h(m/B)\le\log F+\eta.
$$

The first bound uses $qh(A)\le h(dA^q)+\log d$. Throughout the residual interval $100000\le n<2^{2^{90}}$ left by E1.22 (itself conditional on E1.43), both point heights are below $(12\cdot2^{90}+1)\eta$. Over $\mathbb Q$ the archive's effective Mordell bound has first summand $(15q)^{2\cdot10^9}(1+\eta)$, already larger than that upper estimate. Consequently this application cannot exclude a single index from the residual interval, even if $q$ and the diagonal scalings are chosen separately at each index. A successful use of Mordell here would need a different model or a much smaller family-specific coefficient. [Alpöge archive, MordellPlaneCurves.lean](https://alpo.ge/statements_only.tar.gz) · [Description page, file 14](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

### E1.38 A product-error bound for the factorial triples

**Plain statement:** For $L=\log(n!/4)$, the last $n\ge4$ permitted by the comparison

$$
L\ge700 \ \Longrightarrow\ L\le3\vartheta(n)+8\sqrt L\thinspace\log L
$$

is **2721**. Zhou's 2025 preprint states this inequality for all primitive triples with $L=\log|abc|$ and $\vartheta(n)$ replaced by $\log\operatorname{rad}(abc)$. Its application here is a separate numerical hypothesis. The preprint uses an IUT-dependent argument. The extra factor $\log L$ multiplies the square root. [Zhou, Theorem 3.2(i), p. 27](https://arxiv.org/pdf/2503.14510#page=27) · [Discussion of the underlying IUT comparison](https://www.math.uni-bonn.de/people/scholze/WhyABCisStillaConjecture.pdf)

A weaker target suffices on the factorial triples alone. Above the local frontier a coefficient **55** in place of 8 suffices, and above the published $10^9$ frontier a coefficient **5023** suffices. Proving either estimate on the corresponding tail would give the full classification using the corresponding prefix.

**Proof idea:** At a solution the triple $(1,a,b)$ has product $n!/4$ and radical $P_n$. Let $c_0=1.00000075$ and $\ell_n=n(\log n-1)+1-\log4\le L$. Where $\ell_n>3c_0 n$ and $\ell_n>e^2$, the residual coefficient satisfies

$$
\frac{L-3\vartheta(n)}{\sqrt L\thinspace\log L}
\ \ge\ \left(1-\frac{3c_0 n}{\ell_n}\right)
              \frac{\sqrt{\ell_n}}{\log\ell_n}.
$$

Indeed $\vartheta(n)<c_0 n$. Both factors on the right increase with $n$ on this range, since $\ell_n/n$ and $\ell_n$ increase and $\sqrt x/\log x$ increases for $x>e^2$. Both factors increase also when $\ell_n$ is replaced by $L$ at fixed $n$. The right side exceeds $8.3290$ at $3000$, $55.4585$ at $110001$, and $5023.3157$ at $10^9+1$. [Platt–Trudgian, Corollary 2](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf#page=2)

For $4\le n<3000$ the verifier encloses the logarithms in two ways. The first uses exact factorial and primorial products and correctly rounded decimal logarithms. The second uses a series for each integer logarithm and accumulates sums with trial division for prime detection. Integer square roots and outward rounding bound the residual in both comparisons. The residual $L-3\vartheta(n)-8\sqrt L\log L$ is between $-3.28$ and $-3.27$ at 2721 and between $1.90$ and $1.91$ at 2722. Every subsequent index through 2999 fails. The previously certified search covers all remaining candidates. [Verifier](../scripts/geometry/factorial_product_error.py) · [Local finite proof](P-problem.md)

### E1.42 Two further encodings of the same height obstruction

**Review state:** `heuristic`. The written argument awaits a completed referee pass. The pass of 2026-12-09 did not open the archive files `EffectiveSubspace.lean` and `AbcInequalityRelative.lean`. The subspace threshold $2^{96^{76}}$ agrees with the description page's account of file 13, read only through an automated summary; the all-fields abc constant was not seen at all. Both are announced statements with proof placeholders, like E1.43. Neither is a hypothesis of any claim: the conclusion here is that these two encodings would not help, even if the statements are assumed.

**Plain statement:** The direct two-dimensional application of the archive's explicit subspace theorem to $(a,b)$ meets its approximation exponent exactly. Its height threshold exceeds every candidate height below the upper bound of E1.22. In the quadratic Pell encoding, every odd-prime saving in the normalized radical from ramification reappears in the normalized field discriminant. These statements concern the specified choices of vectors and fields.

**Proof idea:** In the subspace theorem take the forms $X,Y,X-Y$, the archimedean frame $X,X-Y$ and the frame $X,Y$ at each finite prime dividing $ab$. At infinity the normalized product is $a/b^2$, at the finite places it is $1/(ab)$ since $\gcd(a,b)=1$. The product is $b^{-3}$, exactly the required bound at rank two and parameter zero. The height is $\log b$ and the list of forms has height zero. The theorem requires $\log b>C(1+\log R)$, with $R=\operatorname{rad}(ab)$ and $C=\mathrm{singleBound}(2,3,1,0)\ge2^{96^{76}}>MT$. On the whole residual interval $n<M$, $b\le n!\le n^n$ gives $\log b<MT$. If the threshold were met, the output rational hyperplane would have normal vector proportional to $(b,-a)$, so its height would be $\log b\le144$. The obstruction is precisely the threshold. [Source archive, EffectiveSubspace.lean](https://alpo.ge/statements_only.tar.gz)

Write $n!=d u^2$ with $d$ squarefree. For $n\ge4$ a prime of $(n/2,n]$ shows $d>1$. In $K=\mathbb Q(\sqrt d)$, the unit $\eta=m+u\sqrt d$ has norm one and $\eta^2-1=2u\sqrt d\thinspace\eta$. Thus $x=\eta^2$ has absolute logarithmic height $\log\eta$. At each odd unramified $p\mid n!$, every prime above $p$ divides $x-1$ and their normalized log norms sum to $\log p$. At an odd ramified $p\mid d$ the one prime contributes $(\log p)/2$ to the normalized radical, and $|\Delta_K|$ contributes the other $(\log p)/2$ to $(\log|\Delta_K|)/2$. No other odd primes enter. At 2, the same computation using the quadratic discriminant gives

$$
\operatorname{lograd} _ K(x)+\tfrac12\log|\Delta_K|
 = \vartheta(n)+\kappa\log2,\qquad
 \kappa=\begin{cases}
 0& d\equiv1\pmod4,\\
 1/2& d\equiv3\pmod4,\\
 1&2\mid d .
 \end{cases}
$$

In the archive's equal-coefficient all-fields form, the smallest additive constant is already at least $2^{4096^{864}}$, before its degree factor. The Pell encoding therefore keeps the odd-prime cost and raises the available constant. [Source archive, AbcInequalityRelative.lean](https://alpo.ge/statements_only.tar.gz) · [Earlier rational comparison](E-conditional-abc.md)

### E1.44 The abc inequality at exponent two with constant one

**Plain statement:** This is a hypothesis: for all coprime positive integers $u,v,w$ with $u+v=w$, one has $w<\operatorname{rad}(uvw)^2$. Its status is `conjecture`. Ordinary abc gives exponent two only with an unspecified constant, and E1.43 gives it with the constant $K_0=2^{2^{2^{90}}}$, so neither implies it. Only its case $v=1$ is used below: $a+1\le\operatorname{rad}(a(a+1))^2$ for every positive integer $a$. In Lean that case is `Brocard.UnitAbcAtTwo 1`. No source was opened for this inequality, so it is recorded without attribution. It is weaker than the bound $b<P_n^{17/10}$ which E1.35 takes from Baker's explicit conjecture. [Lean definition](../lean/Brocard/Geometry/AnnouncedAbcCutoff.lean)

### E1.45 Exponent two with constant one would settle the classification

**Review state:** `heuristic`. This short argument was written on 2026-12-09 and awaits a hostile-referee pass.

**Plain statement:** Assume E1.44 for consecutive pairs. Then every solution of $n!+1=m^2$ has $n\le148$. Together with the Lean-checked search P4 through $100000$, the solutions are exactly $n=4,5,7$.

**Proof idea:**
1. At a solution with $n\ge4$ the consecutive integers $a,b$ satisfy $4ab=n!$ and $\operatorname{rad}(ab)=P_n$. The hypothesis gives $b\le P_n^2$.
2. Apply E1.31 with $C=1$ and $s=2$. Then $H=\log4-1<0.3863$, and a solution needs $n(\log n-1-4c_0)<H$ with $c_0=1.00000075$.
3. The left side is nonpositive up to $e^{1+4c_0}<148.42$ and increases afterwards. It is below $-0.41$ at $n=148$ and above $0.58$ at $n=149$. Hence $n\le148$.
4. P4 lists every solution with $n\le100000$.

This is the case $C=1$ of E1.23, which allows any constant up to $10^{141698}$ at exponent two. A single exact integer computation (one method only) finds that $n!<4P_n^4$ holds at 85 indices $n\ge4$, the last being 114. [E1.31](E-abc-cutoffs.md#e131-translating-a-proposed-abc-constant-into-an-index) · [E1.23](E-conditional-abc.md#e123-the-numerical-target-at-exponent-two) · [P4](P-problem.md#p4-proof)
