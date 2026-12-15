# Spacing from the primes forced onto the opposite neighbor

Let $N_j=j!/4$ at any index $j\ge4$. For a Brown index choose either
neighbor $D_j$ of the consecutive split of $N_j$, and call its partner
$E_j$. Count the primes of $D_j$ satisfying

$$
p\equiv3,5,7\bmod8,\qquad 4\nmid v_p(N_j). \tag{S}
$$

Call this count $k_j$. Consider pairs $n<m$ tending to infinity with
$k_j\le j^{s+o(1)}$ for both $j=n,m$ and a common $1/9\le s<1$.
The orientations need not agree. Use natural logarithms. We improve
[the joint-support manuscript](../docs/research/web-joint-valuation-residue-support.md)
§25 by counting the common **opposite** blocks directly. The analytic
input for the strongest bounds is JVR.20 in §§22–23.
These are AI-written deductions, with no numerical onset or assertion
that further solutions exist.

### B8.101 A common prime budget

**Plain statement:** Suppose $m/n\to r<\infty$. The primes common
to $E_n,E_m$ have total weight at most $r/4+o(1)$ when each prime
weighs $\log p/(p\log n)$. The same bound holds for $D_n,D_m$.

**Proof idea:** Each side has weight close to half on the earlier
prime range. Hence the weights of the two common parts differ
by little. The two parts together divide one nonzero difference
of signed roots.

**Proof.** Write $w(T)=\sum_{p\in T}\log p/(p\log n)$ on $p\le n$.
Uniformly in subsets, the weight differs from the sum of
$v_p(N_j)\log p/(j\log n)$ by $O(1/\log n)$ for $j=n,m$.
Indeed the first Legendre floor costs at most one per prime,
higher powers at most $j/(p(p-1))$, and normalization at two
costs two more. Use $\sum_{p\le n}\log p=O(n)$ and convergence
of $\sum_{h\ge2}\log h/(h(h-1))$. At $m$ the omitted primes
above $n$ cost $O(m)$ before division since their valuations are
bounded and $\sum_{p\le m}\log p=O(m)$. Thus each support has
weight $1/2+o(1)$ and the whole range has weight $1+o(1)$.
The identity

$$
w(D_n\cap D_m)-w(E_n\cap E_m)=w(D_n)+w(D_m)-w(\text{all})
$$

uses factors as shorthand for their supports through $n$.

Take $x_j=D_j$ if it is smaller, and $x_j=-D_j$ otherwise.
Then $x_j(x_j+1)=N_j$. On either common part, the earlier
full power divides $x_n-x_m$ since both roots agree at zero
or at minus one. Their product divides this difference by
coprimality, also at two. This is [C5.20](../ai/C5.20.md).
The difference is nonzero and its logarithmic absolute value
is at most $\tfrac12\log N_m+O(1)=(r/2+o(1))n\log n$.
Hence twice either common weight is at most $r/2+o(1)$.

For fixed $\delta>0$, selected primes above $n^{s+\delta}$
in either $D_j$ cost $O(n^{-\delta+o(1)})$ in weight.
Thus almost all the weight of jointly selected primes there goes
to $E_n\cap E_m$. Even [B8.23](B-modular.md) alone gives
$r\ge(3/2)(1-s)$. In the three allowed progressions each
index misses one quarter of the mass, so at least half the mass
there is jointly selected. Use fixed bands up to $1$, translate
between $n,m$ by shrinking the bands slightly, and let $\delta$
decrease to zero. This weaker estimate requires no joint limit law.

### B8.102 A lower bound integrated over rational resonances

**Plain statement:** Under the moving law JVR.20, primes in
$(n^s,n]$ satisfying (S) at both indices have limiting lower weight
at least $27(1-s)/64$ if $1\le r\le3/2$. For a reduced
$r=A/B>1$ in this interval with $4\nmid A$ and $4\nmid B$,
the inequality is strict on any subsequence where
$\chi=\lim\log(1+|Bm-An|)/\log n<1$.

**Proof idea:** Joint nonzero probability equals one half plus joint
zero probability because both marginals are uniform. A rational
ratio can reduce the latter probability on some bands with several
active floors. Its gain on the wider one-floor band covers the loss.

**Proof.** Use the power coordinate $x=\log p/\log n$.
After passing to subsequences where necessary, JVR.20 gives
independent uniform residues for irrational $r$ or $x<\chi$.
For rational $r$ and $x>\chi$ it gives the $J$-fold convolution of
the rational-line law, $J=\lfloor1/x\rfloor$. For $r=1$ the line
is diagonal, so the joint zero probability is $1/4$. The uniform
value is $1/16$. The three progressions contribute a factor $3/4$.
Endpoints have zero limiting mass as in §22.2.

For $1<A/B\le3/2$, put $d=AB\ge6$. By §23.2 the joint zero
probability on a line band is one fourth the probability of zero
modulo four in the sum of $J$ independent copies of $b-a$, where
$a,b$ are independent uniforms on $0,\ldots,A-1$ and $0,\ldots,B-1$.
If either length is divisible by four this gives $1/16$ exactly.
Otherwise put $u=A\bmod4$, $v=B\bmod4$ in $\lbrace1,2,3\rbrace$.
For $J=1$, counting equal residues gives

$$
\Pr(0,0)-1/16=(4\min(u,v)-uv)/(16d)\ge1/(16d).
$$

For $J\ge2$, write $\lambda_j=\mathbb E[i^{j(b-a)}]$ for
$j=1,2,3$. Fourier inversion gives excess
$(\lambda_1^J+\lambda_2^J+\lambda_3^J)/16$.
At $i$ and $-i$ each geometric sum has magnitude one for an odd
length and $\sqrt2$ for remainder two. At $-1$ the sum has magnitude
one or zero. Since $A,B$ are coprime at most one length is even,
so $\sum_j|\lambda_j|^2\le4/d^2$. The loss is at most $1/(4d^2)$
on every such band.

If $\chi\le1/2$ and $s<1/2$, the whole upper half gains at least
$1/(16d)$ per unit length, more than the maximum loss per unit
length on the shorter lower part. Otherwise, when $\chi<1$,
only one-floor line bands remain above $\max(s,\chi)\ge1/2$,
of positive total length. When $\chi=1$ the uniform law holds
almost everywhere. Therefore the integrated joint nonzero
probability is at least $(1-s)9/16$ before the progression factor,
with the asserted strictness.

### B8.103 Multiplicative spacing and counting

**Plain statement:** For $1/9\le s<11/27$, the lower limit of
$m/n$ is at least $R_s=27(1-s)/16$. For any fixed vanishing
error in the support envelope, the number of qualifying indices
up to $Y$ is at most $(1/\log R_s+o(1))\log Y$.

**Proof idea:** A smaller limiting ratio would lie in $[1,3/2]$.
Joint selection forces common weight on the opposite sides beyond
what B8.101 allows. Multiply the resulting lower bounds on successive
ratios.

**Proof.** Apply B8.102 with $s+\delta<1$ and then let $\delta$
decrease to zero. Equivalently, on $(n^s,n^{s+\delta}]$ even the
whole prime mass is just $\delta+o(1)$, so exceptions throughout
$(n^s,n]$ have weight $o(1)$. Thus $r/4\ge27(1-s)/64$ for every
subsequential limit at most $3/2$. As $R_s\le3/2$, this proves the
claim. For each fixed $1<R<R_s$, all sufficiently late consecutive
qualifying indices have ratio at least $R$ by compactness, giving
the count after letting $R\uparrow R_s$. In particular $s=1/9$
gives $3/2$ in place of $7/5$. At this endpoint a sequence with
$m/n\to3/2$ must have $\log(1+|2m-3n|)/\log n\to1$ by the strict
part of B8.102 with $(A,B)=(3,2)$.

### B8.104 The small-gap tradeoff

**Plain statement:** When $m/n\to1$, every subsequential limit
$\chi$ of $\log(1+m-n)/\log n$ satisfies
$3s+\max(s,\chi)\ge20/9$. For $11/27\le s<5/9$ this forces
$m-n\ge n^{20/9-3s-\epsilon}$ eventually for every fixed
$\epsilon>0$ within a specified support envelope.

**Proof idea:** Above the exponent of the gap the two valuation
residues agree. This forces additional primes onto both opposite
neighbors. Their common weight must fit the budget $1/4$.

**Proof.** The line for $r=1$ gives joint nonzero probability
$3/4$ instead of $9/16$ above $\chi$. Thus

$$
\frac{27}{64}(1-s)+\frac9{64}(1-\max(s,\chi))\le\frac14.
$$

This rearranges to the claimed inequality. Since $4s<20/9$,
$\chi>s$ is necessary. A sequence violating the stated gap bound
would have $m/n\to1$ and a subsequence contradicting this inequality.
Nothing here excludes an isolated index or gives an improved count
for unrestricted Brown indices.
