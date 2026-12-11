# Independent arithmetic report: signed Brown rows and common blocks

Baseline: `1b9187c444631a7887f18b80a284ffe490832830` of
`glorpware/brocard-problem`.

This is a written, independently derived arithmetic proof. It does not assert a
global counting theorem or a Lean verification. The derivation preceded reading
`branches/C-analytic.md`; no Brown counting manuscript or previous review was
read. The named `branches/C-adjacent-factorial-squares.md` is absent at the
baseline. The workspace rules referenced by the project AGENTS file were not
available, as reported by the coordinating agent.

## 1. Encoding and scope

Let `4 <= N <= B` be integers and put

\[
M=N!/4,\qquad F_i=i!/4,\qquad P_i=i!/N!,\qquad P=B!/N!.
\]

For each Brown index `i` in `[N,B]`, choose the positive odd root
\(m_i^2=i!+1\), and write

\[
a_i=(m_i-1)/2,\quad b_i=(m_i+1)/2=a_i+1,
\quad a_i b_i=F_i.
\]

Both signed integer roots of `u(u+1)=F_i` are

\[
u_i^+=a_i,\qquad u_i^-=-b_i.
\]

For every prime `p <= N`, let

\[
e_p=v_p(M)=v_p(N!)-2\,[p=2],\qquad q_p=p^{e_p}.
\]

Each `e_p` is positive, including `e_2 >= 1`. Since `gcd(u,u+1)=1`,
exactly one of `q_p | u` and `q_p | u+1` holds. Define the binary row

\[
z_p(u)=1\quad\Longleftrightarrow\quad q_p\mid u.
\]

The two rows belonging to one index are coordinatewise complements, because
`u_i^-=-u_i^+-1`. Define their selected base-block product by

\[
S(u)=\prod_{z_p(u)=1}q_p=\gcd(|u|,M).
\]

Thus `S(u)` is a unitary divisor of `M` and
`S(-u-1)=M/S(u)`.

This encoding applies to the actual consecutive coprime split at a Brown index.
An arbitrary unitary split of `F_i` determines CRT residue classes, but those
classes need not have an integer representative satisfying `u(u+1)=F_i`.
The height and square-divisibility statements below require that equation.
For example, the split `6=1*6` has CRT representative `u=5`, but `5*6 != 6`.

For an interval symmetric about a central parameter, use its left integer
endpoint as `N`; a base `N!/4` cannot be imposed on indices below `N` without
changing the exponents.

## 2. Square divisibility: the main restriction

**Lemma.** Suppose `F>0`, `R>1`, and nonzero integers `u,v` satisfy

\[
u(u+1)=F,\qquad v(v+1)=RF.
\]

Then

\[
\boxed{\gcd(u,v)^2\mid Ru-v,\qquad Ru-v\ne0.}
\]

**Proof.** Subtract the two equations to obtain

\[
Ru-v=v^2-Ru^2.
\]

Both terms on the right are divisible by `gcd(u,v)^2`. If `v=Ru`, the original
equations give `R(R-1)u^2=0`, contrary to the assumptions. This proves both
claims, for all four possible choices of the signs of `u,v`.

For Brown indices `i<j`, put `R=j!/i!`. The lemma applies to any of the signed
roots at those two indices. Consequently the common selected base-block product

\[
A(u,v)=\prod_{z_p(u)=z_p(v)=1}q_p
      =\gcd(S(u),S(v))
\]

satisfies

\[
\boxed{A(u,v)^2\mid Ru-v,\qquad A(u,v)^2\le |Ru-v|.}
\]

The nonvanishing argument uses distinct indices and the quadratic equations. It
does **not** assume that the binary rows are distinct.

## 3. All four intersections and their exact bounds

For `i<j`, abbreviate `a=a_i`, `b=a+1`, `c=a_j`, `d=c+1`, and `R=j!/i!`.
The four full-factor intersections obey

| Intersection | Positive integer divisible by its square |
|---|---|
| `g00 = gcd(a,c)` | `Ra-c` |
| `g01 = gcd(a,d)` | `Ra+d` |
| `g10 = gcd(b,c)` | `Rb+c` |
| `g11 = gcd(b,d)` | `Rb-d` |

All four integers in the right column are positive. The cross terms are
immediate. For the first one, `Ra>c` follows by comparing
`Ra(Ra+1)` with `c(c+1)=Ra(a+1)`; their difference is
`R(R-1)a^2>0`. Similarly `Rb>d` follows by comparing
`Rb(Rb-1)` with `d(d-1)=Rb(b-1)`.

The maximum among these four positive integers is

\[
\boxed{Rb+c=\frac{Rm_i+m_j+R-1}{2}.}
\]

Indeed `Rb+c` exceeds `Ra+d` by `R-1`, and exceeds both same-side
expressions. Therefore every one of the four base-block intersections satisfies

\[
A^2\le Rb_i+a_j.
\]

The indices `i=4,j=5` give an exact equality in the individual bound:
`a=2,b=3,c=5,d=6,R=5` and
`g11^2=3^2=Rb-d=9`. Thus strict inequality cannot replace every individual
square-divisibility bound.

### A useful refinement by the growth allocated to the later factor

The four `g`'s are pairwise coprime and their product is `F_i`. This follows
prime by prime: every full prime power of `F_i` lies on exactly one side of
each split, so it belongs to exactly one `g`.

There are coprime positive integers `r,s`, with `rs=R`, such that

\[
a=g_{00}g_{01},\quad b=g_{10}g_{11},\quad
c=r g_{00}g_{10},\quad d=s g_{01}g_{11}.
\]

Here `r` and `s` record the additional factorial valuations allocated to the
later factors `c` and `d`. One has the stronger divisibilities

\[
\begin{aligned}
g_{00}^2r&\mid Ra-c,&g_{01}^2s&\mid Ra+d,\\
g_{10}^2r&\mid Rb+c,&g_{11}^2s&\mid Rb-d.
\end{aligned}
\]

For completeness, let `g=gcd(u,v)` and let `r_v` be the additional valuation
part of `|v|`, so `r_v=|v|/gcd(|v|,F_i)` and `r_v | R`. If `p | g`, write
`e=v_p(F_i)` and `h=v_p(R)`. Then `v_p(u)=e` and `v_p(v)=e+h`.
The identity `Ru-v=v^2-Ru^2` gives valuation at least `2e+h`, exactly
`2e+h` if `h>0`. At every other prime of `r_v`, both `Ru` and `v`
are divisible by the corresponding prime power of `r_v`. Hence
`g^2 r_v | Ru-v`, proving all four assertions, including the prime `2`.

In particular,

\[
\begin{aligned}
g_{00}^2&\le (Ra-c)/r=s a-c/r<s a,\\
g_{11}^2&\le (Rb-d)/s=r b-d/s<r b,\\
g_{01}^2&\le (Ra+d)/s=r a+d/s,\\
g_{10}^2&\le (Rb+c)/r=s b+c/r.
\end{aligned}
\]

For the actual pair `i=5,j=7`, one has
`(a,b,c,d)=(5,6,35,36)`, `R=42`, `r=7`, `s=6`,
`g00=5`, `g11=6`, and the first two refined upper bounds are exact:
`(Ra-c)/r=25`, `(Rb-d)/s=36`.

## 4. A uniform bound across the entire interval

For any real factorial height define

\[
\alpha_k=\frac{\sqrt{k!+1}-1}{2},\qquad
\beta_k=\frac{\sqrt{k!+1}+1}{2}.
\]

They equal `a_k,b_k` at Brown indices. For `N <= i < j <= B`,

\[
Rb_i=\frac{F_j}{a_i}\le\frac{F_B}{\alpha_N}
     =P\beta_N,
\qquad a_j\le\alpha_B.
\]

Therefore every intersection between any chosen signed rows at distinct indices
satisfies the completely explicit uniform bound

\[
\boxed{A^2\le P\beta_N+\alpha_B,
\qquad A\le\left\lfloor\sqrt{P\beta_N+\alpha_B}\right\rfloor.}
\]

The square-root floor is legitimate even when the endpoints are not Brown
indices: it is simply the integer floor of the displayed real upper bound.
At the same index, the two different signed rows have `A=1` exactly.

Since `beta_N < sqrt(M)+1` and `alpha_B < sqrt(MP)`, this implies

\[
A<M^{1/4}P^{1/2}
\sqrt{1+P^{-1/2}+M^{-1/2}},
\]

and hence

\[
\boxed{\log A\le\frac14\log M+\frac12\log P+O(1).}
\]

The absolute `O(1)` can be replaced by
`(1/2)log(1+P^(-1/2)+M^(-1/2))`. If `B=N+H`, then
`log P <= H log(N+H)`. In particular, for `H=o(N)`,

\[
\log A\le(1/4+o(1))\log M
\]

uniformly over the signed rows. No prime number theorem is needed for this
deduction; the elementary growth `log(N!) ~ N log N` suffices.

This is a bound on each of the **four quadrant intersections**, not on the
product of all blocks on which the two binary entries are equal. That latter
product combines two quadrants and has a different, square-root scale.

## 5. Aggregate equal assignments: an independent exact refinement

For signed roots `u,v` at `i<j`, set

\[
D=u-v,\qquad T=u+v+1.
\]

Then

\[
DT=F_i-F_j=-F_i(R-1).
\]

At a prime `p <= N`, exactly one of `D,T` is divisible by `p`. The
divisible factor is `D` precisely when the two binary assignments agree:
if both roots are `0 mod p` or both are `-1 mod p`, the other factor is
`1 mod p` or `-1 mod p`, respectively. If the assignments differ, `D`
is `1 mod p` or `-1 mod p` and `T` is divisible by `p`. This argument
works unchanged at `p=2`.

Consequently the exact valuation of the divisible factor is

\[
v_p(F_i)+v_p(R-1).
\]

Writing `E_i(p)=v_p(i!/4)`, the enhanced products satisfy

\[
\prod_{z_p(u)=z_p(v)}p^{E_i(p)+v_p(R-1)}\mid |D|,
\qquad
\prod_{z_p(u)\ne z_p(v)}p^{E_i(p)+v_p(R-1)}\mid |T|.
\]

The ordinary equal-assignment product
`Q=product_{z_p(u)=z_p(v)} q_p` therefore satisfies `Q | |D|`.
With equal root orientations, `|D|=(m_j-m_i)/2`; with opposite
orientations, `|D|=(m_j+m_i)/2`.

## 6. Distinctness, the power of two, and boundary cases

1. **Integer representatives are distinct.** Different factorial indices at
   least `4` give different positive `m_i`, hence different positive roots and
   different negative roots. Opposite signs cannot coincide. The two roots at
   one index differ by `m_i>0`. Thus all signed integer representatives are
   distinct. The square-divisibility nonvanishing proof is stronger than merely
   using this fact: it specifically rules out `v=Ru`.

2. **Binary rows need not be distinct.** With base `N=5`, `M=30`, the positive
   representatives at indices `5` and `7` are `5` and `35`. Both have
   `S=5`; their negative representatives `-6` and `-36` both have `S=6`.
   Thus the two indices have identical base rows. In this example the
   equal-assignment product is `Q=M=30=35-5`. Any argument assuming
   unconditional injectivity of the row encoding is false.

3. **A sufficient height condition for distinct rows.** If `B>N` and

   \[
   M>\frac{\sqrt{B!+1}+\sqrt{(B-1)!+1}}2,
   \]

   then all signed base rows are distinct. Equal rows would imply
   `M | u-v`. For different indices the right side bounds `|u-v|` from
   above, making this impossible because `u-v != 0`. The two roots at one
   index already have complementary, distinct rows because `M>1`.
   The simpler sufficient condition `M>sqrt(B!+1)` also works.
   No such height condition is needed for the square-divisibility lemma or
   the common-intersection bound themselves.

4. **The dyadic block is exactly `2^(v_2(N!)-2)`.** Work with
   `u=(signed m-1)/2`, as above. Treating `m` directly as only `+1` or
   `-1` modulo `2^(v_2(N!))` is invalid: that modulus can have four square
   roots of unity. Already `m_4=5` is neither `+1` nor `-1` modulo `8`.
   The consecutive-root encoding retains the correct full block of `M`.

5. **Empty products and singleton intervals.** An empty common support has
   product `1`, never `0`. If the interval has no Brown index, there are no
   rows. If it has one Brown index, its two rows are complements and their
   selected intersection is `1`. For `[N,N+H)` replace `B` above by
   `N+H-1` when `H>=1`; `H=0` is empty. The model assumes `N>=4`, so
   `M` is an integer and has a nonempty prime support.

## 7. Baseline comparison and evidence status

The authoritative baseline `claims.sql` records C5.1 as `published`,
C5.4 and C5.6 as `derived`, and C5.5, C5.7, C5.8 as `formalized`.
Those are the existing published/global count, short-interval count,
even-offset packing, fixed-gap classification, dyadic sign, and numerical
margin claims in `branches/C-analytic.md`.

The arithmetic argument above does not use any of them, does not depend on
ordinary or effective abc, and makes no global counting conclusion. No claim
status has been changed. In particular, a new counting bound would still need
its own complete combinatorial argument and independent review.
