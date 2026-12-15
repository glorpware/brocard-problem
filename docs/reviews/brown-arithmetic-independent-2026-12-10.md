# Independent arithmetic review: common factorial prime-power assignments

## Provenance and scope

This report was derived independently from the elementary identity

$$
n!+1=m_n^2,\qquad a_n=(m_n-1)/2,\qquad a_n(a_n+1)=n!/4.
$$

The specified baseline is `glorpware/brocard-problem` commit
`1b9187c444631a7887f18b80a284ffe490832830`, tree
`28983856e8e79864e2f0d87906ee303d082375ba`. I read its `AGENTS.md` with
`git show` at that SHA. The referenced owner-workspace `AGENTS.md` and
`rules/mathematics.md` were unavailable on this host, as confirmed by the lead.
`branches/A-factorization.md` does not occur in the baseline tree.
`branches/C-analytic.md` occurs in the tree, but its blob was unavailable in the
local sparse materialization. Neither was used. No candidate counting
manuscript, another worker's report, or surrounding research brief was read.

Every result below is unconditional. No abc hypothesis or announced theorem is
used. These are mathematical proofs and finite arithmetic replays, not a Lean
formalization or a claim of project build verification.

Let `N >= 4`, let `H >= 0` be an integer, and put `K=N+H`. The indices under
consideration lie in `[N,K]`. Set

$$
M=N!/4,\qquad W=\log M,\qquad
 q_p=p^{v_p(M)}\quad(p\le N).
$$

Thus

$$
q_2=2^{v_2(N!)-2},\qquad
q_p=p^{v_p(N!)}\quad(p\text{ odd}),\qquad
\prod_{p\le N}q_p=M.
$$

Here and below logarithms are natural. The lower-endpoint condition is
essential: if an interval "about N" contains an index `i<N`, its split is not a
root modulo `N!/4`, since `N!/4` cannot divide the smaller positive integer
`i!/4`. For a symmetric interval, use its lower endpoint as the common
factorial anchor.

## 1. Both integer roots and their binary assignments

For each Brown index `i>=N`, choose the positive square root `m_i` and define
the two signed roots

$$
x_{i,\varepsilon}=\frac{\varepsilon m_i-1}{2},
\qquad\varepsilon\in\lbrace+1,-1\rbrace.
$$

They are `a_i` and `-a_i-1`. Each satisfies

$$
x_{i,\varepsilon}(x_{i,\varepsilon}+1)=i!/4.
$$

Because consecutive integers are coprime, exactly one of

$$
x_{i,\varepsilon}\equiv0\pmod{q_p},\qquad
x_{i,\varepsilon}\equiv-1\pmod{q_p}
$$

holds for every `p<=N`. Encode this by a sign `sigma_p(x)=+1` in the first case
and `sigma_p(x)=-1` in the second. Passing from `x` to `-x-1` reverses every
sign. A Brown index therefore supplies an antipodal pair of assignment rows.

The prime-power block must be the full `q_p`; treating the individual powers
of one prime as freely assignable is incorrect.

## 2. Exact agreement and disagreement identities

For any two integer roots `x,y` of `z(z+1)=0 (mod M)`, define

$$
A(x,y)=\prod_{\sigma_p(x)=\sigma_p(y)}q_p,
\qquad
D(x,y)=\prod_{\sigma_p(x)\ne\sigma_p(y)}q_p.
$$

Then the following identities are exact, including all zero-difference and
zero-sum cases:

$$
\boxed{A(x,y)=\gcd(M,x-y)},\qquad
\boxed{D(x,y)=\gcd(M,x+y+1)},
$$

$$
\boxed{A(x,y)D(x,y)=M},\qquad
\boxed{\gcd(A(x,y),D(x,y))=1}.
$$

The gcd is positive and `gcd(M,0)=M`.

**Proof.** Work separately at a full block `q=p^e || M`. If the assignments
agree, `q | x-y`, whereas `x+y+1` is congruent to `1` or `-1` modulo `q`; in
particular, its gcd with `q` is 1. If the assignments disagree, `x-y` is
congruent to `1` or `-1` modulo `q`, and `q | x+y+1`. Multiplication over the
pairwise coprime prime-power blocks proves all four identities. This proof
also covers `p=2` without an exception.

Consequently, for any specified subset `S` of blocks on which the two rows
agree,

$$
\prod_{p\in S}q_p\le A(x,y).
$$

Thus each upper bound on `A` below immediately restricts arbitrary common
partial assignments, not merely complete coincidence of the rows.

## 3. Pair-specific bounds, with every sign

Take distinct indices `N<=i<j<=K`, and abbreviate

$$
d_{ij}=\frac{m_j-m_i}{2}>0,
\qquad s_{ij}=\frac{m_j+m_i}{2}>0.
$$

Both are integers, and `d_ij<s_ij`. Define

$$
A_{ij}=\gcd(M,d_{ij}),\qquad D_{ij}=\gcd(M,s_{ij}).
$$

For equally signed roots, the agreement product is `A_ij` and the
disagreement product is `D_ij`. For oppositely signed roots, these two
products exchange places. In particular,

| Signs of the two roots | Agreement product | Exact size restrictions |
| --- | --- | --- |
| `epsilon=eta` | `A_ij` | `M/s_ij <= A_ij <= d_ij` |
| `epsilon=-eta` | `D_ij=M/A_ij` | `M/d_ij <= D_ij <= s_ij` |

These inequalities follow directly from the exact gcd identities because
both relevant integers are nonzero. Each agreement product is also a unitary
divisor of `M`: it consists of full blocks and is coprime to its complement.
If integer endpoints are wanted, intersect the displayed intervals with the
unitary divisors of `M`.

Equivalently, for arbitrary signs and distinct indices,

$$
\boxed{
A(x_{i,\varepsilon},x_{j,\eta})
\le\frac{|\varepsilon m_i-\eta m_j|}{2}},
$$

$$
\boxed{
\frac{M}{A(x_{i,\varepsilon},x_{j,\eta})}
\le\frac{|\varepsilon m_i+\eta m_j|}{2}}.
$$

This is the principal pairwise arithmetic restriction. Its two denominators
are nonzero exactly because the indices are distinct.

### Exact cofactor restriction

The size bounds come with an integer factorization. Put

$$
P_i=i!/N!,\qquad P_j=j!/N!,\qquad\Delta_{ij}=P_j-P_i>0.
$$

There exist positive integers

$$
r_{ij}=d_{ij}/A_{ij},\qquad t_{ij}=s_{ij}/D_{ij}
$$

such that

$$
\boxed{r_{ij}t_{ij}=\Delta_{ij}},\qquad
\gcd(r_{ij},D_{ij})=\gcd(t_{ij},A_{ij})=1.
$$

Indeed,

$$
d_{ij}s_{ij}=\frac{j!-i!}{4}=M\Delta_{ij},
$$

and `A_ij D_ij=M`. The coprimality claims follow from the exact gcd formulas.
Thus `A_ij` is not just a unitary divisor in the displayed real interval: its
residual quotient `d_ij/A_ij` must be an integer divisor of `Delta_ij`.

An equivalent exact logarithmic restriction is

$$
2\log A_{ij}-W
=\log(d_{ij}/s_{ij})+\log(t_{ij}/r_{ij}),
\qquad r_{ij}t_{ij}=\Delta_{ij}.
$$

No assertion of optimality beyond these exact identities is intended.

## 4. Uniform window restriction

Assume `H>=1`. Define the explicit bounds

$$
B_{N,H}
=\frac{\sqrt{K!+1}+\sqrt{(K-1)!+1}}{2},
$$

$$
L_{N,H}
=\frac{\sqrt{K!+1}-\sqrt{N!+1}}{2}.
$$

The letters refer only to real numerical bounds; the endpoint indices need
not themselves be Brown indices. Monotonicity of factorial gives

$$
s_{ij}\le B_{N,H},\qquad d_{ij}\le L_{N,H}<B_{N,H}.
$$

The first bound uses `i<=j-1`, so it is sharper than replacing the sum by
`sqrt(K!+1)`.

It follows that every pair of distinct indices, for arbitrary signs, obeys

$$
\boxed{M/B_{N,H}\le A(x,y)\le B_{N,H}}.
$$

The orientation-sensitive uniform bounds are stronger:

$$
\begin{array}{ll}
\varepsilon=\eta:
&M/B_{N,H}\le A(x,y)\le L_{N,H},\\
\varepsilon=-\eta:
&M/L_{N,H}\le A(x,y)\le B_{N,H}.
\end{array}
$$

For a partial common assignment on `S`, this gives, without any assumption on
the other columns,

$$
\boxed{\sum_{p\in S}\log q_p\le\log B_{N,H}}.
$$

When `B>=M`, the elementary bound `A<=M` is stronger than the displayed upper
bound; the informative range is `B<M`.

### Weighted signed-row formulation

Put

$$
v(x)=\bigl(\sigma_p(x)\sqrt{\log q_p}\bigr) _ {p\le N}.
$$

Then

$$
\Vert v(x)\Vert^2=W,
\qquad
\langle v(x),v(y)\rangle=2\log A(x,y)-W.
$$

Define

$$
\Gamma_{N,H}=2\log B_{N,H}-W.
$$

For distinct indices, all sign choices satisfy

$$
\boxed{|\langle v(x),v(y)\rangle|\le\Gamma_{N,H}}.
$$

For equally signed roots there is the sharper, asymmetric interval

$$
W-2\log s_{ij}
\le\langle v(x_{i,+}),v(x_{j,+})\rangle
\le2\log d_{ij}-W.
$$

The two endpoints have width `2 log Delta_ij`. Reversing either sign negates
the inner product.

The constant is fully explicit. With `P=K!/N!`,

$$
\Gamma_{N,H}
=\log P+\log(1+1/K!)
 +2\log\left(1+\sqrt{\frac{(K-1)!+1}{K!+1}}\right).
$$

Since `(K-1)!>=N!`, it follows that

$$
\boxed{
\Gamma_{N,H}
\le H\log K+\frac1{K!}
 +2\sqrt{\frac{1+1/N!}{K}}}.
$$

For completeness, the elementary integral bound

$$
W\ge N\log N-N+1-\log4
$$

gives an entirely explicit upper bound on the normalized correlation
`Gamma/W`. In particular, when `H>=1` and `H=o(N)`, the normalized error is
`(1+o(1)) H/N`. This conclusion uses no prime-distribution theorem.

For **all distinct signed rows**, including the antipodal pair from one
index, the one-sided inequality

$$
\langle v(x),v(y)\rangle\le\Gamma_{N,H}
$$

remains valid. The absolute-value inequality does not extend to antipodal
rows from the same index.

## 5. The power of two

Since `N>=4`, the dyadic block `q_2=2^{v_2(N!)-2}` is nontrivial. It belongs
entirely to exactly one of `x` and `x+1`, and the proof in Section 2 applies
without modification.

In the original square-root variable, the two assignments correspond to

$$
m_i\equiv+1\text{ or }-1\pmod{2q_2}
=\pmod{2^{v_2(N!)-1}}.
$$

Using `+1/-1` modulo `2^{v_2(N!)}` instead would lose the two additional
dyadic square roots of unity. The `x=(m-1)/2` formulation avoids this error.
Equivalently, for signed square roots,

$$
\gcd\left(N!/2,\varepsilon m_i-\eta m_j\right)=2A(x,y),
$$

$$
\gcd\left(N!/2,\varepsilon m_i+\eta m_j\right)=2D(x,y).
$$

The factor 2 in both formulas is essential.

There is also an exact valuation statement. For `i<j`, set `T=j!/i!` and
`e_i=v_2(i!)-2`. The integers `d_ij,s_ij` have opposite parity, and their even
member has valuation

$$
\boxed{e_i+v_2(T-1)}.
$$

If `(i,j]` contains an even integer, then `T` is even and this valuation is
exactly `e_i`. In particular that is always the case when `j-i>=2`. For the
remaining case `j=i+1` with `j` odd, it equals `e_i+v_2(j-1)`.

Finally, choosing from each antipodal pair the root divisible by `q_2` gives
a canonical orientation in which every row has the same dyadic assignment.
This is valid because precisely one of `a_i` and `-a_i-1` is divisible by
`q_2`. One must not infer that the other prime columns can also be oriented
independently: the available operation reverses all columns at once.

## 6. Further exact restrictions on the cofactors

For `i<j`,

$$
\gcd(d_{ij},s_{ij})=\gcd(m_i,m_j).
$$

To see this, their sum and difference are the odd numbers `m_j,m_i`, and
`d_ij,s_ij` have opposite parity; the usual factor-of-two ambiguity in the gcd
therefore disappears. Every prime factor of this gcd is greater than `j`,
because a prime at most `j` cannot divide `m_j` when `m_j^2=j!+1`.

The cross-coprimality in Section 3 then gives

$$
\gcd(r_{ij},t_{ij})=\gcd(d_{ij},s_{ij}),
$$

so this common cofactor has no prime factor at most `j`. If the common gcd is
`g`, then also

$$
g^2\mid T-1,\qquad T=j!/i!.
$$

Indeed `g^2` divides `d_ij s_ij=(i!/4)(T-1)`, and `g` is coprime to `i!/4`.
For `j-i<=2`, `T-1<j^2`, whereas a nontrivial `g` would exceed `j`; hence
`g=1` in this case.

For any odd prime `p<=i`, exactly one of `d_ij,s_ij` carries the whole
valuation

$$
v_p(i!)+v_p(T-1).
$$

For a prime `i<p<=j`, neither `d_ij` nor `s_ij` is divisible by `p`, since
`p|T` and `p` does not divide `i!`. These refinements are unconditional but do
not by themselves improve the general uniform size bound in Section 4.

## 7. Distinctness and boundary cases

1. **Identical signed row.** If `(i,epsilon)=(j,eta)`, then `x=y`,
   `A=M`, and `D=1`. The inequality `A<=|x-y|` is false and must not be used.

2. **Same index, opposite signs.** Here `y=-x-1`, hence
   `A=1`, `D=M`, and `x+y+1=0`. The rows are antipodal and distinct, since
   `M>1`. Their inner product is `-W`. The lower bound `A>=M/B` and the
   absolute correlation bound generally fail for this pair.

3. **Distinct indices.** Both `x-y` and `x+y+1` are nonzero, so all bounds in
   Sections 3 and 4 apply. The integer roots themselves are distinct.
   Coincidence of the binary assignment rows is a separate issue.

4. **Injective encoding in a sufficiently short window.** If `B_{N,H}<M`,
   every pair of distinct indices has `1<A<M`; hence its rows can be neither
   equal nor antipodal. Together with item 2, all `2k` signed rows from `k`
   Brown indices are distinct. The same condition is `Gamma<W`. It holds
   eventually in any regime `H=o(N)`.

5. **Injectivity is not automatic.** At `N=5`, `M=30`, the two known Brown
   indices 5 and 7 have `a_5=5` and `a_7=35`. Their difference is `30`, so
   `A=30=M`: they have exactly the same assignments at `2,3,5`. Their negative
   roots also have the same assignments. The exact bounds remain valid:
   `d=30`, `s=41`, and `M/s<=A<=d`. Thus an unconditional assertion that
   distinct Brown indices always yield distinct rows is false.

6. **Zero-length window.** If `H=0`, there is at most one index and thus no
   distinct-index pair to bound. Its possible two rows are precisely the
   antipodal pair in item 2.

7. **Small factorial indices.** `N>=4` guarantees that `M` is integral and
   its dyadic block is nontrivial. The values `n=0,1,2,3` are not Brown
   indices, as direct substitution shows. They need not be incorporated
   into the factorial-split encoding.

## 8. Finite exact replay

The companion script `arithmetic-replay.py` uses only Python integer
arithmetic and the standard library. Its run checked:

- all roots of `x(x+1)=0 (mod M)` for every `1<=M<=256`, and all 5,545 ordered
  pairs of those roots, including zero differences and zero complementary
  sums;
- all factorials through `1000!` by exact integer square roots, obtaining the
  Brown indices `4,5,7` in that finite range;
- every pair of both signed roots of those Brown indices, at anchors
  `N=4,5,6,7`, checking the exact gcd identities, the nonzero size inequalities,
  and the integer cofactor factorization;
- the same-index antipodal exception and the assignment collisions at
  anchors 4 and 5.

Representative positive-root pairs are:

| Anchor `N` | Indices `i,j` | `M` | `d` | `s` | Agreement `A` | Disagreement `D` | `r,t` | `Delta` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 4,5 | 6 | 3 | 8 | 3 | 2 | 1,4 | 4 |
| 4 | 4,7 | 6 | 33 | 38 | 3 | 2 | 11,19 | 209 |
| 4 | 5,7 | 6 | 30 | 41 | 6 | 1 | 5,41 | 205 |
| 5 | 5,7 | 30 | 30 | 41 | 30 | 1 | 1,41 | 41 |

The search limit is a replay parameter, not a claim about the absence of
larger Brown indices. The general results are proved above independently of
these checks.

## Conclusion for the isolated question

The exact restriction is the complementary gcd factorization in Section 2,
together with the pair-specific integer factorization in Section 3. In a
window `[N,N+H]`, the product of any two distinct signed rows' common
prime-power blocks is at most `B_{N,H}`. For different indices its
complementary product is bounded by the same number, yielding weighted
correlations of magnitude at most `H log(N+H)+O(N^{-1/2})` before normalizing
by `log(N!/4)`.

All signs and the entire dyadic block are included. The necessary exceptions
are identical rows, same-index antipodes, and potential cross-index
assignment collisions when the window bound does not ensure injectivity.
The explicit `N=5`, `i=5`, `j=7` collision rules out discarding the last
qualification.
