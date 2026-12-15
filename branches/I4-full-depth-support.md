# I4 continuation III — Exact prefix reconstruction and full dyadic support

Date: 2026-12-09. Parent: 4a7d405a7986fe7c894add49d95132517f1d2008.
Extends [the joint residue law](I4-joint-residue-law.md). All mathematics
here is unconditional. No abc, RH, or randomness hypothesis is assumed.
This is a written-proof draft and exact finite computational report, not
an independent referee pass or a new global Brocard search bound.

## 1. Cube-root full-prime-prefix reconstruction

Let $n\ge4$, $N=n!/4$, and let $M>1$ be a unitary divisor of $N$
(a product of entire prime-power blocks). Put $P=N/M$; thus
$\gcd(M,P)=1$. Let $g$ be a unit modulo $M$. A coprime ordered
factorization $uv=N$ satisfying $v-u\equiv g\pmod M$ can be written
uniquely as

$$
M=UV,\quad P=ZW,\quad u=UZ,\quad v=VW,
$$

with both pairs coprime and with $U,V$ the prescribed allocation of
the blocks in $M$. In particular both $Z,W$ are units modulo $M$.

**Reconstruction theorem.** If $M^3>N$, each fixed allocation $U,V$
of the blocks of $M$ has at most two completions satisfying
$v-u\equiv g\pmod M$. Hence there are at most $2^{\omega(M)+1}$
such ordered coprime splits. They can all be reconstructed by at
most two integer-divisibility tests per allocation, following CRT
calculations. No enumeration of the remaining block subsets is needed.

**Proof.** Reduction modulo $U$ and $V$, and the identity $WZ=P$,
give the necessary and sufficient residues

$$
W\equiv
 \begin{cases}gV^{-1}\pmod U,\cr-UPg^{-1}\pmod V,\end{cases}
 \qquad
 Z\equiv
 \begin{cases}PVg^{-1}\pmod U,\cr-gU^{-1}\pmod V.\end{cases}
 \tag{1}
$$

Here each displayed pair means two simultaneous congruences. A
congruence modulo 1 imposes no condition. The coprime CRT moduli
give unique residues $w_0,z_0$ in $[1,M-1]$, and
$w_0z_0\equiv P\pmod M$. Conversely if $WZ=P$ and either of the
two residues in (1) holds, both hold and so does the gap congruence.

Now $M^3>N$ means $M>\sqrt P$. At least one of $W,Z$ is at
most $\lfloor\sqrt P\rfloor<M$. If it is $W$, it must equal $w_0$;
if it is $Z$, it must equal $z_0$. In either case test the bound,
divisibility by $P$ and coprimality of the proposed two tail
factors. Reconstruct $u,v$ and deduplicate. These tests are necessary
and sufficient. The two possibilities prove the bound. The
hypothesis that $M$ is a unitary divisor, not merely any divisor
of $N$, is essential to the invertibility in this argument.

### Prime cutoff and its asymptotic

Write $M(n,y)=\prod_{p\le y}p^{v_p(N)}$, with $2\le y\le n$,
and let $y_\ast(n)$ be the least prime cutoff satisfying $M(n,y)^3>N$.
The weighted Mertens estimate

$$
\sum_{p\le y}\frac{\log p}{p-1}=\log y-\gamma+o(1)
$$

follows by adding the convergent series
$\sum_p\log p/[p(p-1)]$ to Landau's constant-term estimate for
$\sum_{p\le y}\log p/p$. See Axler, *Effective estimates for some
functions defined over primes*, INTEGERS 24 (2024), p. 5,
equations (18)-(19), [DOI 10.5281/zenodo.10943995](https://doi.org/10.5281/zenodo.10943995),
[author PDF](https://math.colgate.edu/~integers/y34/y34.pdf#page=5).
The preceding I4 continuation also derives this estimate from the
classical PNT error term and the Laurent expansion of zeta.

By Legendre's formula and the digit bound I4.6.3,

$$
\log M(n,y)
=n\sum_{p\le y}\frac{\log p}{p-1}+O(\pi(y)\log(n+1)+1).
$$

For each fixed $c>0$ and $y=cn^{1/3}$, the error is $o(n)$.
Stirling gives $\log N=n\log n-n+o(n)$. Thus

$$
\frac{3\log M(n,cn^{1/3})-\log N}{n}
=3\log c-3\gamma+1+o(1).
$$

The expression is eventually strictly negative for
$c<\exp(\gamma-1/3)$ and positive for $c>\exp(\gamma-1/3)$.
Monotonicity squeezes the first successful prime cutoff to

$$
y_\ast(n)\sim c_3 n^{1/3},\qquad c_3=e^{\gamma-1/3}
=1.276194153889\ldots.
$$

No explicit eventual cutoff is extracted. By the PNT the
bound on the number of reconstructed splits becomes

$$
2^{\pi(y_\ast)+1}
=\exp\left((3c_3\log2+o(1))\frac{n^{1/3}}{\log n}\right),
$$

with $3c_3\log2=2.653771138846\ldots$.
This is a bound on candidates, not a lower bound or a sharp
estimate of the actual number. It applies to each fixed unit
target $g$ separately, in fact uniformly in that target.

This is a different threshold from R3.20's square-root prefix:
that result permits arbitrary integer factors of a multiple
of a prefix. Here the *entire* factorization of $N$ is fixed up to
block assignment. The reconstruction theorem constrains the
remaining factors by their exact product $P$, not just a bound
on their height. It therefore does not contradict the earlier
threshold.

### Exact finite checks

[prefix_reconstruct.py](../scripts/probability/prefix_reconstruct.py)
compares two integer implementations for every $4\le n\le1000$.
Method A builds prime-power blocks using a sieve and Legendre
floor sums, uses the cube inequality for the cutoff, and computes
both tail residues with the two-modulus CRT formulas (1).
Method B factors the actual factorial by trial primes, uses
$\lfloor\sqrt P\rfloor<M$ for the cutoff, computes the first residue
with individual CRT idempotents, and the second via a modular inverse.
A third direct subset enumeration checks every index through 64.
Both reconstruction methods agreed on all full candidate sets,
with 13,844 prefix assignments checked per method.

For target $g=1$ the complete nontrivial rows (values of the
full factor $v$, excluding $v=1,N$) are

| n | Cutoff prime | Number of ordered candidates, including trivial | Nontrivial values of v |
|---:|---:|---:|---|
| 4 | 2 | 4 | 2, 3 |
| 5 | 3 | 4 | 6, 10, 15 |
| 7 | 3 | 2 | 36 |
| 8 | 2 | 2 | 160 |

There are no nontrivial candidates at 6 or any $9\le n\le1000$.
The trivial orientation $(N,1)$ always has gap $1-N\equiv1\pmod M$,
and when $M=2$ the reverse trivial orientation is also admitted.
Exactly $n=4,5,7$ have an actual signed gap of 1 in this range.
At $n=8$, $v=160$, $u=63$, giving gap 97.
The complete finite results were regenerated byte-for-byte.
This does not establish eventual absence of nontrivial candidates.
Indeed the congruence still allows gaps other than 1.

[Certificate](../docs/certificates/i4-prefix-reconstruction.json):
canonical row digest d50a7ef7e117f0651a107fa0a5f90314253e0563505d11b3319ede7047cee2ef.
The JSON stores this digest, all nontrivial rows, and selected rows.
Script SHA-256 c4997f6aed565f16cdb12d343ada02de83591dadb5682cb5a02f93154509594a;
certificate SHA-256 41c6fe9e244c7c6fda69798a591795d1c9a102402adec29ec4741fea8fd75839.

## 2. Full dyadic condition and the exponent-box relaxation

Put $e_n=v_2(N)=v_2(n!)-2$. For $n\ge8$ we have $e_n\ge3$.
If $uv=N$, $\gcd(u,v)=1$, exactly one factor is odd, say $d$.
The even factor is divisible by $2^{e_n}$. A consecutive-factor
solution thus requires

$$
d\equiv 1\ \text{or}\ -1\pmod{2^{e_n}}.
$$

The value $d=1$ is trivial and cannot be part of a consecutive
pair at these indices. We first drop the unitary-divisor
restriction and ask for *any* odd divisor $d>1$ of $n!$
meeting that congruence. Absence in this larger set is a
stronger certificate of exclusion.

**Interval transfer.** For integers $8\le a\le b$, put
$e=e_a$, $q=2^e$, and list all odd primes $p_i\le b$.
Let $C_i=v_{p_i}(b!)$. Every odd factor of a possible Brown
pair at *any* $a\le n\le b$ belongs to

$$
\mathcal D(a,b)=\left\lbrace\prod_i p_i^{z_i}:
0\le z_i\le C_i,\ z_i\in\mathbb Z,\space
\prod_i p_i^{z_i}\equiv\pm1\pmod q\right\rbrace.
$$

This follows from $n!\mid b!$ and monotonicity of $e_n$.
If $\mathcal D(a,b)=\lbrace1\rbrace$, the entire interval is excluded.
If the relaxed set has nontrivial elements, they must be
filtered by divisibility, the actual dyadic modulus at $n$,
and coprimality with the complementary factor of $n!/4$.
Failure of the relaxed exclusion is not a Brown pair.

### Exact discrete logarithms

For $e\ge3$, every odd residue is uniquely a sign times
an element of the subgroup of residues $1\bmod4$.
That subgroup is generated by 5 and has order $m=2^{e-2}$.
Indeed $5^{2^j}\equiv 1+2^{j+2}\pmod{2^{j+3}}$ for $j\ge0$
by repeated squaring. It follows that 5 has exact order $m$
modulo $2^e$; the subgroup has $m$ elements, so this is
the entire subgroup. Thus for each odd prime $p_i$ there is a
unique $l_i\in[0,m-1]$ with

$$
5^{l_i}\equiv p_i\ \text{or}\ -p_i\pmod{2^e},\qquad
5^{l_i}\equiv1\pmod4.
$$

The algorithm removes the low binary digits successively using
the displayed repeated-squaring relation; every returned log
is checked again by modular powering. Because $-3\equiv5\bmod8$,
the log of 3 is odd. In particular the map
$z\mapsto\sum_i l_i z_i\pmod m$ is surjective.

The desired congruence is now exactly

$$
\sum_i l_i z_i\equiv0\pmod m. \tag{2}
$$

The kernel lattice in exponent coordinates has index $m$ in
$\mathbb Z^d$, where $d$ is the number of odd primes through $b$.
Here $d$ denotes dimension, distinct from the odd divisor above.

### Scaling, exact lattice identity, and complete enumeration

Set $C=\max_i C_i$, $s_i=\lceil C/C_i\rceil$, and use
coordinates $x_i=s_i z_i$. Scaling the kernel of (2) gives
a lattice $\Lambda$ of covolume $m\prod_i s_i$.
The box $0\le x_i\le s_i C_i$ is contained in the closed ball
with center $c=(s_i C_i/2) _ i$ and squared radius
$R_0=\sum_i(s_i C_i)^2/4$. Thus it suffices to enumerate all
lattice points in this ball and retain only those in the box.

An initial triangular basis has first row $ms_1 e_1$
and for $i>1$ a row $s_i e_i+s_1 t_i e_1$, with
$t_i\equiv-l_i l_1^{-1}\pmod m$ and $l_1$ the odd log of 3.
These rows are in the lattice and have determinant of absolute
value $m\prod_i s_i$, so span the full lattice.
LLL reduction (Lenstra, Lenstra and Lovasz, Math. Ann. 261
(1982), section 1, pp. 516-517,
[author PDF](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf))
is used only to discover a more convenient row basis.
The algorithm uses exact rational updates, not floating point.
It checks the incremental Gram-Schmidt state against a fresh
fraction-free calculation and checks the reduction inequalities.

The verifier does not need the LLL conditions: it accepts
any proposed square integer basis whose rows are in $\Lambda$
and whose Gram determinant equals $(m\prod_i s_i)^2$.
To see sufficiency, membership gives an inclusion of
full-rank lattices; the equal covolumes force index one.
The Gram determinant is evaluated by exact symmetric
fraction-free elimination, checking every division.

For completeness let $B_i^\ast$ be the Gram-Schmidt rows of a
verified basis $B$, $D_i=\Vert B_i^\ast\Vert^2>0$,
$\mu_{ji}=\langle B_j,B_i^\ast\rangle/D_i$ for $j>i$,
and $t_i=\langle c,B_i^\ast\rangle/D_i$.
For integer coefficients $k_i$, orthogonality gives

$$
\left\Vert\sum_i k_iB_i-c\right\Vert^2
=\sum_i D_i\left(k_i+\sum_{j>i}k_j\mu_{ji}-t_i\right)^2.
\tag{3}
$$

All data in (3) are rational. The verifier computes them
from the Gram matrix augmented by inner products with $2c$.
At each symmetric elimination step with previous pivot $p_0$
and current pivot $p$, the trailing entries are replaced by
$(pG_{jk}-G_{ji}G_{ik})/p_0$; the current orthogonal squared
norm is $p/p_0$, the corresponding $\mu_{ji}=G_{ji}/p$ and
$t_i=G_{c,i}/(2p)$. This is fraction-free Schur elimination.
The final Gram pivot is the determinant of the original
unaugmented Gram matrix. The center is in the full real span,
so the final augmented trailing entry is zero.

Enumerate $k_i$ in descending order of $i$.
With all later coefficients fixed and remaining squared
radius $R\ge0$, (3) imposes the exact inequality

$$
D_i(k_i-h)^2\le R,\qquad
h=t_i-\sum_{j>i}k_j\mu_{ji}.
$$

Write $h=A/B$ with positive denominator, and $r=R/D_i$.
The possible integer coefficients are exactly those with

$$
A-\left\lfloor\sqrt{\lfloor r B^2\rfloor}\right\rfloor
\ \le Bk_i\le\space
A+\left\lfloor\sqrt{\lfloor r B^2\rfloor}\right\rfloor .
$$

Enumerate every integer in that closed interval, subtract
its exact squared contribution from $R$, and recurse.
The identity (3) proves completeness by induction; no floating
point comparison or search heuristic can prune a valid point.
At a leaf recover the scaled coordinates and check the
original exponent box and modular product. A node cap raises
an error, not a negative conclusion. The LLL basis quality
affects cost but not validity.

## 3. Finite results for dyadic support

[dyadic_divisor_box.py](../scripts/probability/dyadic_divisor_box.py)
implements the preceding method with the Python standard library.
It computes 25 interval boxes and, for every box with upper
endpoint at most 32, independently enumerates all odd divisors
by factoring the actual factorial and multiplying prime powers.
Those independent lists agree with the exact lattice search.
All lattice bases were generated, their membership and
covolume checked, and the entire rational enumeration replayed
from the saved bases without running LLL again. The replay
reproduced the JSON byte-for-byte. There were 55,841 visited
coefficient nodes and 47 enclosing-ball leaves, with largest
dimension 54. Nodes are not counts of divisor candidates.

Selected intervals with $\mathcal D(a,b)=\lbrace1\rbrace$:

| Interval | Dyadic exponent at left endpoint | Dimension |
|---|---:|---:|
| 32-50 | 29 | 14 |
| 50-70 | 45 | 18 |
| 70-100 | 65 | 24 |
| 100-130 | 95 | 30 |
| 130-150 | 126 | 34 |
| 150-180 | 144 | 40 |
| 180-200 | 174 | 45 |
| 200-220 | 195 | 46 |
| 220-240 | 213 | 51 |
| 240-260 | 234 | 54 |

Together with the smaller boxes in the certificate, these
prove $\mathcal D(n,n)=\lbrace1\rbrace$ at all 244 indices
$16\le n\le260$, $n\ne25$.
At $n=25$ the relaxed solution set consists of 1 and

$$
385822490625=3^5\thinspace5^5\thinspace11^2\thinspace13\thinspace17\thinspace19
\equiv1\pmod{2^{20}}.
$$

This is not a unitary divisor of $25!/4$, for instance because
$v_3(25!)=10$ and $v_5(25!)=6$.
The earlier singleton boxes at 8 through 15 also contain
nontrivial relaxed divisors. Filtering all reported box
solutions at each covered index by the actual modulus,
divisibility and $\gcd(d,(n!/4)/d)=1$ was run separately.
The only nontrivial survivor anywhere in $8\le n\le260$
is $d=63$ at 8, with complement 160 and gap 97.
Thus for every $9\le n\le260$ the full dyadic condition
alone excludes nontrivial unitary splits. This is not a new
global Brocard exclusion range; it certifies a stronger
local obstruction in an already-excluded range.

[Certificate](../docs/certificates/i4-dyadic-divisor-box.json):
script SHA-256 fea39a7c9e213a66b2a489868e8406cda1124ef12c10274e99ea80a94494f79d;
certificate SHA-256 48fbb69d1cf35d3053c96133d39fe8bf0b44244c16d52d70aa2651b6b399e7d6.
The JSON includes the full solution list, interval parameters,
search counts and individual exact basis digests. The full
generated basis JSON has SHA-256
8b3b2f854e2e98869e85ccf57c6ec5ddeb05b607a7bb5ccb16f244c78a4e0309.
The exact original basis archive is now committed as
[i4-dyadic-box-bases.json.gz](../docs/certificates/i4-dyadic-box-bases.json.gz).
Its compressed SHA-256 is
171af2d40797face67532fa64f418682b1f643782d752e2eb04918456dd731df.
The finalization pass independently replayed every box using direct rational
Gram-Schmidt rather than fraction-free elimination, reproducing the entire
certificate byte for byte. See [final replay](../docs/certificates/i4-dyadic-final-replay.json)
and [research handoff](../docs/research-I4-final.md).

## 4. Reproduction and limitations

From the repository root (Python 3 standard library only):

~~~sh
python3 scripts/probability/prefix_reconstruct.py --limit 1000 --output /tmp/i4-prefix.json
cmp /tmp/i4-prefix.json docs/certificates/i4-prefix-reconstruction.json
python3 scripts/probability/dyadic_divisor_box.py --output /tmp/i4-box.json --basis-output /tmp/i4-bases.json
cmp /tmp/i4-box.json docs/certificates/i4-dyadic-divisor-box.json
python3 scripts/probability/dyadic_divisor_box.py --basis-input /tmp/i4-bases.json --output /tmp/i4-replay.json
cmp /tmp/i4-box.json /tmp/i4-replay.json
~~~

The prefix methods and the saved-basis enumeration were replayed
successfully, and both scripts passed Python compilation.
The boxes were generated in batches due to execution time limits;
the complete saved-basis replay ran with the default interval
list. Standard-library LLL uses delta 3/4 below left endpoint
200 and 99/100 thereafter; these choices affect efficiency,
not the correctness of the enumeration. The final implementation
does not depend on SymPy or an external lattice library.
No extrapolation to $n>260$ is certified by the box computation.
No extrapolation to $n>1000$ is certified by the prefix computation.
In particular the sparsity of residue support does not imply that
a specific residue is missing, and a large covolume alone does
not exclude a short vector. The shifted search region is
essential; even a short nonzero lattice vector need not
correspond to nonnegative bounded exponents. The exception at
25 illustrates why the unitary restriction must be restored.

**Next theoretical target.** For the cube-root prefix, try to
prove that the CRT-reconstructed residues cannot divide the
complementary factorial product, uniformly over all nontrivial
prefix assignments. This is an exact multiplicative obstruction
with a much smaller assignment space, but not a proof that
the obstruction always holds. For the dyadic approach, seek
uniform structural exclusion of the bounded nonnegative
exponent lattice, rather than relying on a generic short-vector
bound or the behavior of finite reductions. A successful
uniform theorem would need additional arithmetic input.

**Integration and review state.** The I4 head was unchanged at
the start and main was inspected at 560e24a4f789da5a76ce2b73696b039e8d1effcf.
The distinctions from the existing R3 prefix and T-depth
sparse-support work are given above; no general absence of
overlap or priority is claimed. No main merge or rebase is
performed. The mathematical argument is self-checked, not
independently refereed. Native Git access, an independent
subagent, the full project checkout and pinned Lean toolchain
were not available in this session. Neither the entire project
suite nor its registry generation, lint and type checks were
run. The previous registry statuses are retained.
The standalone [auxiliary Lean draft](../lean/PrefixReconstructionDraft.lean)
states the small-factor reconstruction step only; it is
unbuilt, outside generated imports, and not axiom-audited.
No claim of formalization or novel global classification is made.
