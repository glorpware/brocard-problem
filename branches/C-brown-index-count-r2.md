# C8 — Counting Brown indices by prime-power assignments

All logarithms in this note are natural. A **Brown index** is a positive
integer `n` such that `n! + 1` is an integer square. Write

$$
B(X)=\operatorname{card}\lbrace1\le n\le X:n!+1\text{ is a square}\rbrace.
$$

This investigation starts at the GitHub-verified default-branch commit
`1b9187c444631a7887f18b80a284ffe490832830`. The supplied research brief is
the source of the candidate argument, not a published theorem. The specified
checkpoint and its two draft notes were unavailable at this base. See the
[provenance and verification record](../docs/research/C8-brown-packing-handoff.md).

**Main conclusion (independently AI-reviewed written proof).** Unconditionally,

$$
\boxed{B(X)\ll (1+\log X)^3\qquad(X\ge1).}
$$

The proof below is self-contained apart from elementary properties of primes,
factorials, and real logarithms. It uses no version of abc, GRH, or an announced
unproved theorem. The claim register and links below identify the Lean proofs
of C8.1–C8.3. Independent review
and actual execution results are recorded in the handoff, separately from this
mathematical argument.

## 1. Arithmetic before packing

### C8.1 Prime-power assignments and signed-root intersections

Plain statement: Let `N>=4` and let distinct Brown indices `i,j` satisfy
`N<=i<j`. Put `T=N!/4`. Every signed root `u` of `u(u+1)=i!/4` assigns each
complete prime power `q_p=p^{v_p(T)}`, for `p|T`, to exactly one of `u,u+1`. For signed
roots `u,v` belonging to the two indices, the product of the prime powers
assigned to the same side divides the nonzero integer `u-v`. In fact it equals
`gcd(T,|u-v|)`. The product assigned to opposite sides equals
`gcd(T,|u+v+1|)`. Also, for `R=j!/i!`,
`gcd(|u|,|v|)^2` divides the nonzero integer `Ru-v`.

Proof idea: Consecutive integers are coprime, so a complete prime power cannot
split between them. Equal assignments force a difference divisible by the
whole power, and opposite assignments force a difference congruent to `1` or
`-1`. The square-gcd identity follows by subtracting the two quadratic equations.

**Both representatives and their size.** Take the nonnegative square root
`m_i=sqrt(i!+1)`. For `i>=4`, `m_i` is odd, and

$$
a_i=(m_i-1)/2\ge1,\qquad a_i(a_i+1)=i!/4=:T_i.
$$

The two integer roots of `x(x+1)=T_i` are `a_i` and `-a_i-1`.
For either root,

$$
|x|\le a_i+1<\sqrt{T_i}+1\le2\sqrt{T_i}.
\tag{1}
$$

The last bound is valid for the negative representative as well as the positive
one. Distinct indices at least four give different factorials, so their signed
representatives cannot coincide. They also cannot satisfy `u+v+1=0`, since that
would again make `u(u+1)=v(v+1)`.

**Exact intersection identities.** Since `T|T_i` and `gcd(u,u+1)=1`, each
`q_p` divides exactly one of `u,u+1`. If the assignments for `u,v` agree,
then `q_p|u-v`; if they disagree, then `u-v` is congruent to `1` or `-1`
modulo `q_p`, so even `p` does not divide it. Therefore

$$
A(u,v):=\prod_{p:\text{same side}}q_p=\gcd(T,|u-v|).
\tag{2}
$$

The same argument applied to `u+v+1` gives

$$
C(u,v):=\prod_{p:\text{opposite sides}}q_p
=\gcd(T,|u+v+1|),\qquad A(u,v)C(u,v)=T.
\tag{3}
$$

There is no exception at two. At `N=4`, the dyadic power in `T` is already
nontrivial. These identities also explain why the two roots of the **same**
factorial must not be treated as two solution indices: they give complementary
rows. We use one representative per index.

**Independent square-gcd derivation.** From
`v(v+1)=R u(u+1)` one gets

$$
Ru-v=v^2-Ru^2.
\tag{4}
$$

Thus `g=gcd(|u|,|v|)` satisfies `g^2|Ru-v`. If `Ru=v`, equation (4)
gives `R(R-1)u^2=0`, impossible since `R>1` and `u!=0`.
Let `a,b` be the positive representatives at `i,j`. Replacing either root
by its other representative gives four nonzero absolute values:

$$
Ra-b,\quad Ra+b+1,\quad R(a+1)+b,\quad R(a+1)-(b+1).
$$

Here `b<Ra`, since `t(t+1)` increases for positive `t` and
`Ra(Ra+1)>R a(a+1)=b(b+1)`. Consequently every one of the four
prime-power assignment cells has product at most

$$
\sqrt{R(a+1)+b}.
\tag{5}
$$

This independently restricts all signs and all four intersections. Multiplying
two such cell bounds gives a weaker estimate for their union than (2); the
main proof uses (2), not an unjustified strengthening of (5).

**Lean:** [`Brocard.Analytic.block_intersections`](../lean/Brocard/Analytic/BlockIntersections.lean) also proves coprimality of the complementary gcds.

## 2. A fixed short window

Let `N>=64` and let `H` be an integer with

$$
0\le H\le\frac{N}{10\log(2N)}.
\tag{6}
$$

Fix the following quantities for the **entire closed interval** `[N,N+H]`:

$$
T=N!/4,\quad M=\log T,\quad D=H\log(2N),\quad
q_p=p^{v_p(T)},\quad w_p=\log q_p.
\tag{7}
$$

Because `H<=N` and every added factorial factor is at most `2N`,

$$
T\le T_i=i!/4\le T\exp D
\qquad(N\le i\le N+H).
\tag{8}
$$

For each Brown index in the window choose `x_i` from `a_i,-a_i-1`
so that `q_2|x_i`. This is possible and unique because exactly one of
`a_i,a_i+1` contains the complete dyadic power. Define

$$
s_i(p)=\begin{cases}+1,&q_p\mid x_i,\cr-1,&q_p\mid x_i+1.\end{cases}
$$

In particular `s_i(2)=+1` for all rows. The assignment bound is now proved
for these actual signed representatives; we do not change signs after assuming
a pairwise upper bound.

By (1), (2), (7), and (8), distinct indices satisfy

$$
0<|x_i-x_j|\le4\sqrt{T}\thinspace\exp(D/2),
$$

and hence

$$
\begin{aligned}
\sum_{p\mid T}w_p s_i(p)s_j(p)
 &=2\log A(x_i,x_j)-M\\
 &\le2\log|x_i-x_j|-M\\
 &\le D+4\log2=:E.
\end{aligned}
\tag{9}
$$

This proves the error term in the brief, including the negative root. A smaller
absolute constant is possible by using the exact square roots, but is unnecessary.

### C8.2 Weighted sign packing, with its exact hypothesis

Plain statement: Suppose `K` vectors have coordinates `sqrt(w_p)s_i(p)`,
nonnegative weights totaling `M`, a common sign in one coordinate of weight
`w`, and distinct-pair inner products at most `E<w`. If `K>0`, then
`K(w-E)<=M-E`. The empty family is allowed and treated separately.

Proof idea: The aligned coordinate contributes `K^2 w` to the squared norm of
the sum; the diagonal and off-diagonal terms contribute at most
`K M+K(K-1)E`.

More explicitly,

$$
K^2w\le\left\Vert\sum_i v_i\right\Vert^2
\le KM+K(K-1)E.
\tag{10}
$$

For `K>0`, division by `K` and rearrangement yield

$$
\boxed{K\le\frac{M-E}{w-E}.}
\tag{11}
$$

The sign structure supplies a parity refinement: if `K>=3` is odd, every
other coordinate sum has absolute sign sum at least one. Thus the left side
of (10) can be increased by `M-w`, giving
`(K+1)(w-E)<=M-E`. With no restrictions on the individual remaining
weights, these inequalities are sharp: an equal-weight family of all balanced sign columns
attain the even bound. No attainability for factorial weights is asserted.

**Lean:** [`Brocard.Analytic.scaled_sign_packing`](../lean/Brocard/Analytic/ScaledSignRows.lean) uses rows scaled by the square roots of their weights.

### C8.3 Unconditional local and global Brown counts

Plain statement: For the integers `N,H` in (6), the number of Brown indices
in `[N,N+H]` is at most `4 log N`. Consequently `B(X)=O((1+log X)^3)`
for every real `X>=1`, with an absolute implied constant.

Proof idea: Apply C8.2 to the signed rows in (9). The dyadic weight is linear
in `N`, while the total weight is at most `N log N`. Use disjoint integer
blocks of length about `N/log N` in each dyadic range, including the last
partial block, and sum the resulting quadratic logarithmic count over scales.

**Numerical margins.** Legendre's formula gives

$$
w_2=(N-s_2(N)-2)\log2.
\tag{12}
$$

If `2^k<=N<2^{k+1}` with `k>=6`, then `s_2(N)<=k+1` and
`k+3<=2^{k-2}<=N/4`. The first of these last inequalities holds at `k=6`
and is preserved when `k` increases. Since `log2>2/3`, this proves

$$
w_2\ge(3N/4)\log2\ge N/2.
\tag{13}
$$

Also `log2<1`, so for `N>=64`,

$$
0\le E\le N/10+4\log2\le N/4,
\qquad M\le N\log N.
\tag{14}
$$

For a nonempty window, (11) now gives

$$
K\le\frac{M-E}{w_2-E}\le4\log N.
\tag{15}
$$

For an empty window this is immediate. No division by zero or unproved
assumption that the window contains a solution is used.

**Actual integer blocks.** Let `X>=64`, `J=floor(log X/log2)`. For
each `j=6,...,J`, set

$$
A_j=2^j,\quad h_j=\left\lfloor\frac{A_j}{10\log(2A_j)}\right\rfloor,
\quad L_j=h_j+1,\quad U_j=\min(2A_j-1,\lfloor X\rfloor).
$$

Put `B_j=ceil((U_j-A_j+1)/L_j)`. For `b=0,...,B_j-1` use the
closed integer block with

$$
N_{j,b}=A_j+bL_j,\qquad
H_{j,b}=\min(h_j,U_j-N_{j,b}).
\tag{16}
$$

The blocks are disjoint and cover every integer in `[A_j,U_j]`. The last
block may have `H=0`. The function `x/log(2x)` is increasing for `x>=64`,
so each block satisfies (6) with its own starting point `N_{j,b}`.
Moreover,

$$
B_j\le\lceil A_j/L_j\rceil<10\log(2A_j)+1.
$$

Thus the count in the entire dyadic range is at most
`40(log(2A_j))^2+4log(2A_j)`. There are at most 63 indices below 64.
With `a=log2`, we have the explicit, unoptimized bound

$$
\boxed{\begin{aligned}
B(X)\le63
&+40a^2\left(\frac{(J+1)(J+2)(2J+3)}6-91\right)\\
&+4a\left(\frac{(J+1)(J+2)}2-21\right),\qquad X\ge64.
\end{aligned}}
\tag{17}
$$

In particular the leading asymptotic bound supplied by this cover is
`(40/(3 log2))(log X)^3+O((log X)^2)`. For `1<=X<64`, the trivial
bound suffices. This proves C8.3 without a finite Brown search.

**Lean:** [`Brocard.Analytic.brown_dyadic_polynomial`](../lean/Brocard/Analytic/DyadicPolynomial.lean) evaluates both finite sums in (17). Subtracting the first six terms gives exactly 91 and 21.

## 3. What the estimate does not imply

### C8.4 The scalar window count permits cubic logarithmic growth

Plain statement: There is an infinite set of positive integers with counting
function asymptotic to `(log X)^3` that satisfies the numerical local bound
`#(S intersect [N,N+H])<=4 log N` for every window in (6). Therefore this
local numerical bound alone neither proves finiteness nor improves the global
logarithmic exponent below three.

Proof idea: Select an integer whenever the floor of the cube of its logarithm
increases. Its count telescopes, while a derivative bounds its local increments.

For `n>=64`, set

$$
\delta_n=\lfloor(\log(n+1))^3\rfloor-\lfloor(\log n)^3\rfloor,
\qquad S=\lbrace n\ge64:\delta_n=1\rbrace.
$$

For `f(x)=(log x)^3`, the derivative `3(log x)^2/x` is decreasing
and less than one on `[64,infinity)`. Thus every `delta_n` is zero or one,
and the count telescopes to `floor(f(floor X+1))-floor(f(64))`, which is
asymptotic to `(log X)^3`. For an admissible window,

$$
\begin{aligned}
\operatorname{card}(S\cap[N,N+H])
&\le f(N+H+1)-f(N)+1\\
&\le (H+1)\frac{3(\log N)^2}{N}+1\\
&\le0.3\log N+2<4\log N.
\end{aligned}
$$

This is an obstruction to an inference from the **scalar window estimates**.
It does not claim that `S` consists of Brown indices or has the full factorial
sign-vector structure. The stronger arithmetic data may still yield more.

For a single hypothetical large Brown index the pairwise condition is vacuous,
and (10) reduces to `w_2<=M`. A proof of finiteness must add an eventual
single-index obstruction, a uniform bound on the total number of occupied
windows, or another condition that rules out an infinite sparse sequence.
Ordinary integer abc gives a conditional finiteness result in E1.1; it is not
an ingredient of this theorem. The exact list `4,5,7` remains unresolved here.

## 4. Literature and scope

The primary published benchmark C5.1 is Bui, Pratt, and Zaharescu,
*Power savings for counting solutions to polynomial-factorial equations*,
Advances in Mathematics 422 (2023), 109021,
[DOI 10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021).
Theorem 1.1 treats every fixed `P in Z[x]` of degree at least two and every
fixed nonzero integer `s`, and counts indices in `[N,2N)` with
`s n!=P(x)`, `x in Z`, by `C(P,s)N^{33/34}`. Remark 1.4 gives
`12 sqrt(2)-16+epsilon` for sufficiently small fixed positive `epsilon`.
Taking `P=x^2-1,s=1` gives the Brown benchmark. The present note does not
reinterpret that published theorem or claim that its authors asserted this
logarithmic estimate.

The counting mechanism is a weighted larger-sieve/Vandermonde argument.
Gallagher's original *A larger sieve*, Acta Arithmetica 18 (1971), 77–81,
Theorem 1 already permits prime-power moduli with von Mangoldt weights.
[Primary paper](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf).
Our elementary proof writes the quadratic two-root case as a weighted sign
sum, and exploits the freedom to choose the signed representative at two.
No claim of novelty for the general packing principle is made.

The fixed-polynomial extension is a [separate investigation](C-polynomial-factorial-count-r2.md). A statement that
a degree-`d` polynomial has at most `d` roots modulo every prime power is
false for repeated roots and at exceptional primes. Discarding finitely many
primes can lose a quantity linear in `N`, the same scale as the aligned-prime
gain. Those defects must be repaired explicitly before the argument is used
beyond this Brown setting.

## 6. Auxiliary formalization attempt

### C8.5 Square-gcd kernel

Plain statement: For integers `u,v,R,g`, assume `u!=0`, `R>1`,
`v(v+1)=R u(u+1)`, `g|u`, and `g|v`. Then `g^2|(Ru-v)` and
`Ru-v!=0`. This is the integer kernel proved on paper in C8.1.

Proof idea: Subtract the equations to write `Ru-v=v^2-Ru^2`; substitution
of the divisibility witnesses gives the square divisor. Vanishing would force
`R(R-1)u^2=0`, contradicting the hypotheses.

Lean: `Brocard.Analytic.factorial_pair_gcd_square` in
[`FactorialPairGcdR2.lean`](../lean/Brocard/Analytic/FactorialPairGcdR2.lean)
passed the pinned build and axiom audit. This checks the integer kernel.
