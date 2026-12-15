# Independent arithmetic review: Brown rows and common prime powers

## Scope and evidence

This note derives the arithmetic independently of a proposed counting bound. Its
authoritative repository input is
`glorpware/brocard-problem` at
`1b9187c444631a7887f18b80a284ffe490832830`. The contextual files read were
`AGENTS.md`, `README.md`, and `ai/DIGEST.md`. No proposed Brown-count manuscript or
intended exponent was supplied or consulted. The upstream workspace rules were
unavailable in this reconstruction, as identified in the assignment.

Every deduction below is unconditional. In particular, neither ordinary abc nor
an announcement hypothesis is used. The evidence consists of the self-contained
written proofs and the exact finite replay described in Section 8; there is no
Lean verification and no assertion that the replay proves an infinite statement.

**Main finding.** For two normalized roots, the product of their common
prime-power assignments is exactly a gcd with their difference. At every prime
in the baseline, its valuation in the appropriate difference or sum is also
known exactly. This gives the uniform correlation bound in Section 5. A genuine
boundary obstruction is that distinct Brown indices need not have distinct
assignment vectors; the known indices 5 and 7 provide an example. A stated height
inequality is sufficient to recover injectivity.

## 1. Precise inputs and both orientations

Let `N >= 4` and `H >= 0` be integers, and put

$$
M=N+H,\qquad Q=\frac{N!}{4},\qquad
e_p=v_p(Q),\qquad q_p=p^{e_p}.
$$

Every prime `p <= N` occurs in `Q`. In particular
`e_2=v_2(N!)-2 >= 1`. A Brown index here means an integer
`i in [N,M]` for which

$$
i!+1=m_i^2,\qquad m_i>0.
$$

The square root `m_i` is odd. Set

$$
a_i=\frac{m_i-1}{2},\qquad b_i=\frac{m_i+1}{2}.
$$

Then `b_i=a_i+1`, `gcd(a_i,b_i)=1`, and
`a_i b_i=i!/4`. The two integer roots of `x(x+1)=i!/4` are

$$
r_{i,\varepsilon}=\frac{\varepsilon m_i-1}{2}
\quad(\varepsilon\in\lbrace+1,-1\rbrace),
\qquad r_{i,+}=a_i,\quad r_{i,-}=-b_i.
\tag{1}
$$

These are the two orientations of the consecutive coprime split. A general
coprime factorization without the consecutive condition does not supply such
integer roots.

Since `N!` divides `i!`, each row `r=r_{i,epsilon}` satisfies

$$
Q\mid r(r+1),\qquad
r\equiv0\text{ or }-1\pmod{q_p}
\quad\text{for every }p\le N.
\tag{2}
$$

Define its sign coordinate by

$$
\sigma_r(p)=
\begin{cases}
+1,&q_p\mid r,\\
-1,&q_p\mid r+1.
\end{cases}
\tag{3}
$$

Exactly one case holds, including at `p=2`. The transformation
`r -> -r-1` reverses every coordinate. Thus each Brown index contributes an
antipodal pair of assignment vectors.

Consequently one may choose exactly one row per Brown index by requiring
`sigma_r(2)=+1`. Its dyadic coordinate is then fixed, with weight
`(v_2(N!)-2) log 2`. The pairwise bounds proved below remain valid for this
selection; no assumption about the original positive root's parity is
needed.

## 2. The exact common-assignment identity

Let `r` and `s` be any integers satisfying (2), and define

$$
D=D(r,s)=\prod_{\sigma_r(p)=\sigma_s(p)}q_p,
\qquad
E=E(r,s)=\prod_{\sigma_r(p)\ne\sigma_s(p)}q_p.
\tag{4}
$$

Empty products equal 1. Then

$$
\boxed{
D=\gcd(Q,r-s),\qquad
E=\gcd(Q,r+s+1),\qquad DE=Q,\qquad\gcd(D,E)=1.
}
\tag{5}
$$

Gcds use absolute values, with `gcd(Q,0)=Q`.

**Proof.** Fix `q_p`. If both roots have residue 0, their difference is 0
and their sum plus 1 is 1 modulo `q_p`. If both have residue -1, their
difference is 0 and their sum plus 1 is -1. If their residues differ, their
difference is 1 or -1 and their sum plus 1 is 0. Consequently precisely the
full baseline blocks in (4) occur in the respective gcds. This argument uses
only the two consecutive residues and applies unchanged to every prime,
including 2. Multiplication proves the remaining assertions. ∎

If `r != s`, (5) immediately gives

$$
D\le |r-s|.
\tag{6}
$$

If also `r+s+1 != 0`, it gives

$$
E\le |r+s+1|.
\tag{7}
$$

The second nonvanishing hypothesis cannot be dropped. The two rows of one
Brown index satisfy `s=-r-1`, hence `D=1`, `E=Q`, and `r+s+1=0`.

## 3. Exact additional valuations for two different indices

Suppose now `N <= i < j <= M`, with arbitrary signs in (1). Write

$$
B_i=\frac{i!}{N!},\qquad B_j=\frac{j!}{N!},\qquad
\Delta=B_j-B_i>0.
$$

The elementary factorization

$$
(r-s)(r+s+1)=r(r+1)-s(s+1)=Q(B_i-B_j)
\tag{8}
$$

has two nonzero factors. For any prime `p <= N`, precisely one factor is
divisible by `p`, by the proof of (5). Therefore

$$
\begin{array}{c|cc}
&v_p(r-s)&v_p(r+s+1)\cr \hline
\sigma_r(p)=\sigma_s(p)&e_p+v_p(\Delta)&0\\
\sigma_r(p)\ne\sigma_s(p)&0&e_p+v_p(\Delta)
\end{array}
\tag{9}
$$

This is an equality of valuations, not merely a divisibility statement.
It captures both the extra factorial powers between `N` and `i` and any
additional valuation of `j!/i!-1`.

For an equivalent integer formulation, define

$$
T=\prod_{p\le N}p^{v_p(\Delta)},\qquad R=\frac{\Delta}{T},
$$

and the strengthened assignment blocks

$$
D^\ast=\prod_{\sigma_r(p)=\sigma_s(p)}p^{e_p+v_p(\Delta)},
\qquad
E^\ast=\prod_{\sigma_r(p)\ne\sigma_s(p)}p^{e_p+v_p(\Delta)}.
\tag{10}
$$

Then

$$
|r-s|=D^\ast u,\qquad |r+s+1|=E^\ast v,
\qquad uv=R,\qquad\gcd(uv,Q)=1.
\tag{11}
$$

Here `u,v` are positive integers, and every prime divisor of either exceeds
`N`. The integer `R` has no prime divisor at most `N`; it need not be
squarefree. The strengthened products satisfy `D* E*=QT`.

Using only the original blocks gives the still exact statement

$$
|r-s|=Da,\qquad |r+s+1|=Eb,\qquad
ab=\Delta,\qquad
\gcd(a,E)=\gcd(b,D)=1.
\tag{12}
$$

Thus `a` is a divisor of `Delta`, and the allocation of every prime of
`Delta` at most `N` is forced by the row assignments. If `Delta` is
`N`-smooth, (11) reduces to `|r-s|=D*` and `|r+s+1|=E*`.
For example, if `i=N` and `j=N+1`, then `Delta=N`, so this exact reduction
always applies.

Equations (9)–(12) are the strongest arithmetic restriction established in
this note. The height bound below deliberately discards their divisorial
information to obtain one threshold valid across an entire interval.

## 4. Signs, pair-specific bounds, and an exact logarithmic interval

For `i<j`, put

$$
X=\frac{m_j-m_i}{2}>0,\qquad
Y=\frac{m_j+m_i}{2}>X.
\tag{13}
$$

Both are integers, and

$$
XY=\frac{j!-i!}{4}=Q\Delta.
\tag{14}
$$

All four sign combinations follow from

$$
r-s=\frac{\varepsilon m_i-\eta m_j}{2},\qquad
r+s+1=\frac{\varepsilon m_i+\eta m_j}{2}.
$$

| Signs of the two roots | `|r-s|` | `|r+s+1|` | Consequent upper bounds |
| --- | ---: | ---: | --- |
| Equal signs, `(+,+)` or `(-,-)` | `X` | `Y` | `D <= X`, `E <= Y` |
| Opposite signs, `(+,-)` or `(-,+)` | `Y` | `X` | `D <= Y`, `E <= X` |

Let

$$
w_p=e_p\log p,\qquad W=\sum_{p\le N}w_p=\log Q,
$$

and define the weighted correlation

$$
C(r,s)=\sum_{p\le N}w_p\sigma_r(p)\sigma_s(p)
=\log D-\log E=2\log D-W.
\tag{15}
$$

For equal signs, the pair-specific restriction is

$$
W-2\log Y\ \le C(r,s)\ \le 2\log X-W.
\tag{16}
$$

Using (14), this is equivalently

$$
\boxed{
\left|C(r,s)-\log\frac{X}{Y}\right|\le\log\Delta
\quad\text{for equal signs.}
}
\tag{17}
$$

In fact (12) gives the discrete possibilities

$$
C(r,s)=\log\frac{X}{Y}+\log\Delta-2\log a,
\qquad a\mid\Delta,
\tag{18}
$$

with the additional coprimality restrictions in (12). Opposite signs negate
the correlation and therefore negate the interval (16). Independently of
the signs, two different indices satisfy

$$
|C(r,s)|\le 2\log Y-W.
\tag{19}
$$

For the two opposite roots of the **same** index one instead has
`C(r,-r-1)=-W`. The absolute bound (19), and any later absolute bound
deduced from it, is a statement about different indices.

## 5. A uniform interval threshold

Assume `H >= 1` and define

$$
U=\frac{\sqrt{M!+1}+\sqrt{(M-1)!+1}}2,
\qquad B=2\log U-W.
\tag{20}
$$

For distinct indices in `[N,M]`, the largest possible value of `(m_i+m_j)/2`
under the interval endpoints is at most `U`. For two rows of one index,
their agreement product is 1. Since `U>1`, every pair of distinct signed
rows consequently satisfies

$$
\boxed{D(r,s)\le U,\qquad C(r,s)\le B.}
\tag{21}
$$

For rows from **different** indices,

$$
\boxed{|C(r,s)|\le B.}
\tag{22}
$$

The use of `(M-1)!` in (20) exploits distinct indices. A simpler valid
bound is `U <= sqrt(M!+1)`, but it loses a constant in its logarithm.

An explicit elementary estimate with no asymptotic convention is

$$
\boxed{
B\le H\log M+2\log(1+M^{-1/2})+\frac1{(M-1)!}.
}
\tag{23}
$$

**Proof of (23).** Factoring `M!` out of (20) gives

$$
B=\log\frac{M!}{N!}
+2\log\left(
\sqrt{1+\frac1{M!}}
+\frac1{\sqrt M}\sqrt{1+\frac1{(M-1)!}}
\right).
$$

Now `M!/N! <= M^H`. The inequality `sqrt(1+t) <= exp(t/2)` for `t>=0`
bounds the parenthesized expression by

$$
(1+M^{-1/2})\exp\negthinspace\left(\frac1{2(M-1)!}\right).
$$

Taking logarithms proves the claim. ∎

In particular, when `H=o(N)` one has the safe scale estimate
`B <= H log(N+H) + O(N^(-1/2))`, with the exact error already specified
by (23). No estimate for the distribution of primes is used.

### Optional constant assignment vectors

The integers 0 and -1 also satisfy `Q | r(r+1)` and give the two constant
vectors `(+1,...,+1)` and `(-1,...,-1)`. They are antipodal. Against any
Brown row, their relevant difference has magnitude at most
`(sqrt(M!+1)+1)/2 <= U`. Thus (21) remains valid if these two anchor rows
are adjoined, and (22) holds between an anchor row and any Brown row.
This is an arithmetic observation, not an additional Brown index.

## 6. Distinctness and boundary cases

1. **Distinct integer rows.** For `i>=4`, the numbers `i!+1` strictly
   increase. Hence different indices have different positive `m_i`.
   Positive normalized roots are positive, and negative normalized roots
   are negative. Therefore all pairs `(i,epsilon)` give distinct integers.
   This justifies the nonzero difference used in (6).

2. **Distinct assignment vectors require a further argument.** Equality
   of the vectors is equivalent to `D=Q`, or to `r congruent s mod Q`.
   It does not follow merely from the distinctness of the integers.
   The explicit sufficient condition

   $$U<Q\qquad\text{equivalently}\qquad B<W \tag{24}$$

   makes all signed row vectors distinct by (21). It is sufficient, not
   necessary. The same condition also handles the optional anchors.

3. **Actual collision.** At baseline `N=5`, `Q=30`, the Brown indices 5
   and 7 have positive normalized roots 5 and 35. Both assign the 5-block
   to the root, and the 2- and 3-blocks to its successor. Their assignment
   vectors coincide, with `D=30`. Their negative roots -6 and -36 likewise
   coincide as vectors. The same collisions occur at baseline `N=4`.
   Thus blanket injectivity without a size condition is false.

4. **A repeated row is excluded.** If `r=s`, then `D=Q` while `r-s=0`.
   The gcd identity remains true, but the upper bound (6) does not. Matrix
   diagonal entries must be treated separately.

5. **One index and both signs.** If `H=0`, there is at most one Brown
   index in the interval, and its two vectors are antipodal and distinct.
   Here one can use `D=1` directly; (20) is not needed. For any `H`, the
   antipodal pair at one index has zero sum plus 1, so only its one-sided
   correlation estimate belongs in an all-row bound.

6. **The baseline must be a lower index.** If an interval is presented
   as `[X-H,X]`, use a lower baseline at most `X-H`. In general `X!/4`
   does not divide the earlier normalized factorials. For example the
   Brown root 2 at index 4 has `2*3=6`, which is not divisible by
   `5!/4=30`; there is no assignment at the 5-block. The statement with
   `Q=N!/4` requires every index to be at least `N`.

7. **The power of two must be normalized correctly.** Encoding the raw
   square root `m_i` by `+1` or `-1` modulo the full dyadic part of `N!`
   is false. Already `m_4=5` satisfies `m_4^2 congruent 1 mod 8` but is
   neither `+1` nor `-1 mod 8`. The normalized roots (1), with the
   dyadic block `2^(v_2(N!)-2)` of `N!/4`, give exactly the two consecutive
   residues and validate every argument above.

8. **The lower threshold is explicit.** `N>=4` makes `Q` an integer with
   positive dyadic exponent and with every prime at most `N` in its
   support. The indices 0 through 3 do not satisfy `i!+1=m^2`, as a direct
   check gives 2, 2, 3, and 7. No small Brown index is omitted.

## 7. Worked exact pairs

The following table uses the positive roots and hence the equal-sign line
of Section 4. Every entry follows directly from the displayed integers.

| `N` | `(i,j)` | `Q` | `Delta` | `(X,Y)` | `(D,E)` | `(D*,E*)` |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 4 | `(4,5)` | 6 | 4 | `(3,8)` | `(3,2)` | `(3,8)` |
| 4 | `(4,7)` | 6 | 209 | `(33,38)` | `(3,2)` | `(3,2)` |
| 4 | `(5,7)` | 6 | 205 | `(30,41)` | `(6,1)` | `(6,1)` |
| 5 | `(5,7)` | 30 | 41 | `(30,41)` | `(30,1)` | `(30,1)` |

The first row checks the additional 2-adic valuation in (9): the baseline
2-block has exponent 1, but `Delta=4` raises its assigned exponent to 3,
and the corresponding factor is exactly 8. The last row supplies the
injectivity obstruction rather than an arithmetic counterexample.

## 8. Exact finite replay and its limits

The companion script is
`scripts/brown_count_arithmetic_replay.py`. Reproduce the retained run from
the repository root with

```sh
python3 -I scripts/brown_count_arithmetic_replay.py
```

It uses only Python integer arithmetic and the standard library. There
are two distinct finite components:

- For every modulus `Q=2,...,160`, roots modulo `Q` obtained by direct
  testing of `x(x+1)` agree with roots constructed independently from
  all binary block assignments using the CRT formula. There are 620
  residues in total. For roots in `[-160,160]`, all 193,420 distinct pairs
  satisfy (5), (8), (9), (11), and (12), with separate handling of the
  2,310 antipodal pairs. These abstract modular roots are not being
  asserted to be Brown roots.
- An exact `isqrt` scan of `i!+1` for `0<=i<=1000` finds `(4,5)`, `(5,11)`,
  and `(7,71)`. All 23 signed pairs formed across applicable baselines
  `N=4,...,7` satisfy the same identities; 7 pairs are antipodal. Four
  vector collisions are found, exactly the positive and negative
  `(5,7)` pairs at each of the baselines 4 and 5.

The result was `all exact assertions passed`. The SHA-256 digest of the
enumerated arithmetic cases is

```text
bf318c2589f296a4ec0e9c568241acf0f39310092a051c61e8b6e2bfde747af4
```

The finite scan is an arithmetic regression check within an already known
range. It does not extend a Brocard search certificate, prove the global
conjecture, or independently validate a later packing argument. The proofs
in Sections 2–5, rather than the tests, establish the unrestricted
arithmetic statements under their precise hypotheses.
