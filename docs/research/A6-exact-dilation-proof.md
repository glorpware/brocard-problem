# Exact internal-prime spectra of factorial Pell dilations

Written proof supporting A6.64–A6.68. Independent AI hostile review and the
verification scope are recorded in `A6-exact-dilation-referee.md` and
`A6-exact-dilation-verification.md`. No Lean build is claimed. All deductions
below are unconditional; no abc or announced conjectural hypothesis is used.

## 1. Definitions and the exact target

Fix an integer `n >= 4`, and write

$$
F=n!,\qquad N=F/4,\qquad F=Ds^2,
$$

where `D > 1` is squarefree and `s > 0`. A prime in `(n/2,n]` occurs once
in `F`, so `D > 1`. Also `8 | F`, and `2 | s`.

Let

$$
\varepsilon=x+y\sqrt D>1
$$

be the generator of the positive norm-one units of the **integer order**
`Z[sqrt(D)]`; this is not necessarily the maximal quadratic order. Write
`epsilon^k = x_k + y_k sqrt(D)`, and let `h=t_s` be the least positive `k`
with `s | y_k`. The scalar-order argument of A6.37 gives

$$
s\mid y_k\quad\Longleftrightarrow\quad h\mid k.
$$

Consequently

$$
\beta=\varepsilon^h=A+B\sqrt F,
\qquad A=x_h,\quad B=y_h/s,
$$

generates the positive norm-one units of `Z[sqrt(F)]`. Both `A,B` are
positive integers, `A^2-FB^2=1`, and `A` is odd. For `a >= 1` write

$$
\beta^a=A_a+B_a\sqrt F,
\qquad r_a=(A_a-1)/2.
$$

Every positive integer solution of

$$
r(r+1)=Nt^2
$$

arises uniquely as `(r,t)=(r_a,B_a)`: one direction follows by taking
`2r+1+t sqrt(F)`, and the other from the norm equation. In particular a
coprime square dilation means precisely `gcd(B_a,F)=1`.

This is an exact classification of the dilation equation, not a claim that
an admissible multiplier is one. Brocard's equation is the further condition
`B_a=1`.

## 2. The complete capped gcd spectrum

The following elementary statement applies to **any** positive integral
norm-one unit `A+B sqrt(F)` with positive nonsquare `F`, whether or not the
unit is fundamental. Only the application to the generator exhausts all
dilations.

**Theorem 1.** For every integer `a >= 1`,

$$
\boxed{B_a\equiv aA^{a-1}B\pmod F,\qquad
\gcd(B_a,F)=\gcd(aB,F).}
\tag{1}
$$

If `g=gcd(B,F)` and `F'=F/g`, this gives

$$
\boxed{\gcd(B_a,F)=g\gcd(a,F').}
\tag{2}
$$

Thus the attainable gcds are exactly `g*d`, for all positive divisors `d`
of `F'`. For each such `d`, the natural density of their exponents `a` is

$$
\frac{\varphi(F'/d)}{F'}.
\tag{3}
$$

**Proof.** In the binomial expansion of `(A+B sqrt(F))^a`, every term of
the coefficient of `sqrt(F)` beyond the first contains a factor `F`.
The first term is `a A^(a-1) B`. The norm equation gives
`gcd(A,F)=1`, so multiplication by `A^(a-1)` does not change the gcd
with `F`. This proves (1). Write `B=g b` and `F=g F'`; then
`gcd(b,F')=1`, proving (2). Choosing `a=d` realizes every listed gcd.
Finally the residues modulo `F'` with `gcd(a,F')=d` are exactly the
`phi(F'/d)` multiples `d*c` with `c` invertible modulo `F'/d`. This
proves (3), also when `F'=1` (then `phi(1)=1`).

Equivalently, for each prime `p | F`,

$$
\min(v_p(B_a),v_p(F))
=\min(v_p(a)+v_p(B),v_p(F)).
\tag{4}
$$

The truncation is essential. No statement about valuations beyond
`v_p(F)` is made. At `n=4`, `F=24`, `beta=5+sqrt(24)`, and `a=3`, the
coefficient is `99`: its 3-adic valuation is two, although `v_3(aB)=1`.
The gcd identity remains correct, both gcds being three.

Theorem 1 concerns divisibility by the fixed integer `F`. It does not imply
that `B_a` has no other prime factors, or bound those factors.

### The full valuation law for every n at least five

Factorial divisibility permits a stronger conclusion once the exceptional
smallest index is separated.

**Theorem 1b.** Let `n>=5`, `F=n!`, and let `A+B sqrt(F)` be **any**
integral norm-one unit with `A>0` and `B>0`. Then, for every prime `p<=n` and integer
`a>=1`,

$$
\boxed{v_p(B_a)=v_p(B)+v_p(a).}
\tag{4a}
$$

**Proof.** If `p` does not divide an exponent `m`, the coefficient in
the `m`th power, after division by `B`, is `m A^(m-1) mod p` and is
a unit. It is enough to prove that taking a `p`th power increases the
coefficient valuation by exactly one, uniformly over every intermediate
positive unit in the same order.

At two, `B_2=2AB` and `A` is odd. At an odd `p>=5`, the `p`th
coefficient divided by `B` is

$$
pA^{p-1}+
\sum_{j=1}^{(p-1)/2}
\binom p{2j+1}A^{p-2j-1}F^jB^{2j}.
$$

The first term has valuation one because `p` does not divide `A`.
Every intermediate term has valuation at least two from the factors
`p` and `F`. The last term has valuation at least `(p-1)/2>=2`.
Thus their sum has valuation exactly one.

At three, `B_3/B=3A^2+FB^2`. When `n>=6`, one has `9|F`, so
again the first term has valuation one and the second at least two.
For `n=5`, `F=120` and the norm equation instead gives

$$
\frac{B_3}{3B}=1+160B^2\equiv1+B^2\pmod3,
$$

which is either one or two modulo three. These arguments apply to
every intermediate unit, whose norm and radicand remain the same.
Iteration of the prime step and then the coprime step proves (4a).

Define the `n`-smooth part of a positive integer `z` by
`[z]_n=product(p^v_p(z):p<=n)`. A direct consequence is

$$
\boxed{[B_a] _ n=[B] _ n[a] _ n\qquad(n\ge5).}
\tag{4b}
$$

The attainable internal valuation vectors are exactly
`(v_p(B)+e_p:p<=n)` with arbitrary nonnegative integer `e_p`.
For a prescribed vector, put `d=product(p^e_p:p<=n)`. It is
attained exactly at exponents `a=d c`, `gcd(c,F)=1`. Its density
among target-order exponents is

$$
\frac1d\prod_{p\le n}(1-1/p).
\tag{4c}
$$

This is a full valuation statement, stronger than the capped identity
(4), with the additional hypothesis `n>=5` proved above.

At `n=4`, the generator `beta=5+sqrt(24)` has instead the exact law

$$
v_2(B_a)=v_2(a),\qquad
v_3(B_a)=
\begin{cases}
0,&3\nmid a,\\
v_3(a)+1,&3\mid a.
\end{cases}
\tag{4d}
$$

For the second formula, reduction modulo three excludes divisibility
when `3` does not divide `a`. The cube is `485+99 sqrt(24)`,
whose coefficient has valuation two. Every power of that cube has
coefficient divisible by three; its next cube raises the valuation
by one because `B_3/(3B)=1+32B^2` is one modulo three when `3|B`.
The coprime-exponent step is the same as above. Thus writing `a=3m`
proves `v_3(B_a)=2+v_3(m)`. The dyadic formula follows by doubling
and the odd-exponent step. In particular, multiplier valuation one
at three is impossible in this exceptional case.

## 3. Coprime dilations: empty or one explicit exponent progression

**Theorem 2.** The following conditions are equivalent:

1. A positive dilation with `gcd(t,F)=1` exists.
2. The least positive coefficient `B` in `Z[sqrt(F)]` satisfies
   `gcd(B,F)=1`.
3. Infinitely many positive dilations with `gcd(t,F)=1` exist.

When these conditions hold, all their exponents in the base order are

$$
\boxed{k=ha,\qquad a\ge1,\qquad \gcd(a,F)=1.}
\tag{5}
$$

If `gcd(B,F)>1`, there are none at any height. In that case the original
factorial equation is excluded as well, since it would give `t=1`.

**Proof.** Equation (1) makes `gcd(B_a,F)=1` equivalent to both
`gcd(B,F)=1` and `gcd(a,F)=1`. The exponent `a=1` supplies a seed when
it is compatible. Infinitely many `a=1+jF` are coprime to `F`; the
coordinates grow strictly with `a` because `beta>1`. This proves every
direction and (5).

In the nonempty case, the seed `a=1` has the least multiplier `B`. The
least exponent after it is the first prime `q>n`. Indeed any integer
`1<a<q` has a prime factor at most `n`, whereas `q` is coprime to `F`.
There is therefore no coprime dilation with target-order exponent between
2 and `q-1`. Its next multiplier satisfies the explicit growth bound

$$
\frac{B_q}{B}
=\beta^{q-1}\frac{1-\beta^{-2q}}{1-\beta^{-2}}
\gt\beta^{q-1}>(2A-1)^{q-1}.
\tag{6}
$$

This is a gap between dilations at a fixed factorial index; it is not a
bound on the distance between distinct Brocard indices.

## 4. The missing terminal-prime obstruction

Put `S={p prime: p<=n/2}`, so `p | s` exactly for `p in S`. For these
primes let `w_p=v_p(s)>0`, and use the fundamental base-order scalar
ranks and depths of A6.48:

$$
r_p=\min\lbrace k\ge1:p\mid y_k\rbrace,\qquad
b_p=v_p(y_{r_p}),\qquad
R=\operatorname{lcm} _ {p\in S}r_p,
\qquad e_p=w_p-b_p+v_p(r_p).
$$

By A6.48 the positive target valuations are compatible exactly when

$$
b_p\le w_p,\qquad v_p(R)\le e_p
\quad(p\in S).
\tag{7}
$$

If they are compatible, its `k_min` equals `h=t_s`, and it gives
`k=h a`, `gcd(a,s)=1`. Explicitly,

$$
h=R\prod_{p\in S}p^{e_p-v_p(R)}.
\tag{8}
$$

Without assuming compatibility, the scalar-order formula is still

$$
h=\operatorname{lcm} _ {p\in S}
  \bigl(r_p p^{\max(w_p-b_p,0)}\bigr).
\tag{9}
$$

**Lemma.** Every prime factor of `h` is at most `n/2`.

**Proof.** At two, `y_2=2xy` is even, so `r_2` is one or two. This
also treats the smallest factorial indices `n=4,5`, for which `S={2}`.
For an odd prime `p | D`, reduction of the norm equation gives
`x^2=1 mod p`, and binomial expansion gives
`y_j = j x^(j-1)y mod p`. Thus `r_p` is one or `p`.
For an odd prime `p` not dividing `D`, the norm-one group of the
quadratic algebra over `F_p` has order `p-(D/p)`. Its scalar subgroup
has the two elements `+-1`, so
`r_p | (p-(D/p))/2`. In every case `r_p <= p`. Formula (9) then
uses only prime factors at most the largest prime of `S`.

**Theorem 3.** A coprime square dilation exists if and only if (7) holds
and

$$
\boxed{q\nmid y\quad\hbox{for every prime }n/2<q\le n.}
\tag{10}
$$

**Proof.** The primes in that terminal interval occur exactly once in
`F`, hence divide `D` and do not divide `s`. Their required coefficient
valuation in the base order is zero. As in the lemma,

$$
y_k\equiv kx^{k-1}y\pmod q.
$$

If `q | y`, every coefficient has an unwanted factor `q`. This is a
global obstruction at every height. If `q` does not divide `y`, then
`q | y_k` exactly when `q | k`. The lemma gives `q` coprime to `h`,
so for `k=h a` the missing zero valuation is equivalent to `q` not
dividing `a`. Combining all these conditions with `gcd(a,s)=1`
gives precisely `gcd(a,F)=1`, proving both directions. When (7)
fails the positive target valuations already obstruct every coprime dilation.

No depth-one assertion at the ramified prime three was used. For the
terminal prime `q=3` at `n=4,5`, the modulo-three rank formula suffices;
the possible exceptional valuation of `y_3` is irrelevant.

Examples that distinguish the missing condition from positive-depth
compatibility:

| n | D | Fundamental unit in `Z[sqrt(D)]` | h | Terminal obstruction |
|---:|---:|---|---:|---|
| 8 | 70 | `251+30 sqrt(70)` | 4 | `5 | 30` |
| 9 | 70 | `251+30 sqrt(70)` | 12 | `5 | 30` |
| 19 | 230945 | `166960639+347424 sqrt(230945)` | 1080 | `11 | 347424` |

In each row (7) is compatible, but no exact-internal-valuation square
dilation exists. These indices are already within known finite Brocard
exclusions; the added conclusion rules out their dilations at **all**
heights. At `n=10`, by contrast, the target-order generator is

$$
8193151+4301\sqrt{10!},
$$

and `gcd(4301,10!)=1`. All its admissible powers have exponents
coprime to `10!`; the resulting infinite family does not contain a
Brocard solution because its least multiplier is already `4301>1`.

## 5. Equivalent adjacent class-number tests

Use precisely A6.39/A6.49's narrow normalization

$$
H(f)=h^+(4Df^2),\qquad
C_D(f)=f\prod_{p\mid f}(1-\chi_{4D}(p)/p),
\qquad H(f)/H(1)=C_D(f)/t_f.
$$

The conductor of `Z[f sqrt(D)]` in the maximal order is `f_0 f`,
where `f_0=2` if `D=1 mod 4` and `f_0=1` otherwise. The formula
uses positive-unit indices, so no additional assumption about negative-norm
units is required.

For every prime `p<=n`,

$$
C_D(ps)/C_D(s)=p.
\tag{11}
$$

If `p | s` this follows by raising an already present prime exponent.
If `p` does not divide `s`, its factorial exponent is one, hence
`p | D`; its new Euler factor is therefore one.

The least positive `a` with `p | B_a` is one if `p | B` and is `p`
otherwise, by (1) modulo `p`. It is also the index `t_{ps}/t_s`.
Consequently

$$
\boxed{\frac{H(ps)}{H(s)}=
\begin{cases}
p,&p\mid B,\\
1,&p\nmid B.
\end{cases}}
\tag{12}
$$

**Theorem 4.** A coprime square dilation exists if and only if

$$
\boxed{H(ps)=H(s)\quad\hbox{for every prime }p\le n.}
\tag{13}
$$

A single growth ratio `H(ps)=p H(s)` excludes both all coprime dilations
and the original factorial equation. At primes dividing `s` this recovers
A6.49. At a terminal prime `q`, there is a smaller independent-order test:

$$
\boxed{H(q)=qH(1)\quad\Longrightarrow\quad
\text{no coprime square dilation and no Brocard solution}.}
\tag{14}
$$

Indeed `q | D`, so `H(q)/H(1)=q/r_q`, and the equality in (14) is
equivalent to `r_q=1`, or `q | y`. Conversely the terminal obstruction
(10) occurs exactly when one of these initial ratios is `q`. Thus the
terminal test uses the base and conductor-`q` class numbers, without
computing at the much larger conductor `s`.

Computing these class numbers from the same Pell regulator gives no
independent method of discovery. The equivalences do not provide a
complexity bound or prove that infinitely many factorial indices meet an
obstruction criterion.

### Every further factorial-smooth conductor, not just immediate layers

**Theorem 5.** Suppose `n>=5`. For every positive integer `d` whose
prime factors are at most `n`,

$$
\boxed{t_{sd}=h\thinspace\frac{d}{\gcd(d,B)},\qquad
\frac{H(sd)}{H(s)}=\gcd(d,B).}
\tag{14a}
$$

**Proof.** By (4a), `d|B_a` holds exactly when
`v_p(a)>=max(v_p(d)-v_p(B),0)` for all primes of `d`. Hence it is
equivalent to `d/gcd(d,B)` dividing `a`, proving the first formula.
Also `C_D(sd)/C_D(s)=d`: a newly occurring conductor prime is at
most `n` and does not divide `s`, so it divides `D` and introduces
Euler factor one; all other conductor-prime increases preserve their
existing Euler factor. Applying the narrow order formula proves the
second formula.

Thus, for `n>=5`, the following are equivalent: existence of a coprime
square dilation; all immediate equalities (13); and the entire family
of equalities

$$
\boxed{H(sd)=H(s)\quad
\text{for every positive }n\text{-smooth }d.}
\tag{14b}
$$

More generally the factorial-smooth conductor class numbers have an
explicit independent-prime growth profile determined by the valuations
of the one coefficient `B`, and their largest possible relative value
is `[B]_n`. This maximum is attained whenever `d` contains `[B]_n`
as a divisor; the formula is a statement about all such conductors,
not a claim that the coefficient or class numbers are cheap to compute.

The exclusion of `n=4` is necessary. At that index `s=2`, `h=1`,
and `B=1`, so all immediate ratios are one. Nevertheless

$$
t_{18}=3,\qquad H(18)/H(2)=3,
$$

because `B_3=99` is divisible by nine and `C_D(18)/C_D(2)=9`.
In contrast, `H(6)=H(2)`. Thus immediate flatness does not imply
flatness at every later conductor level for all `n>=4`.

The complete exceptional profile follows from (4d). For
`d=2^u3^v`,

$$
t_{2d}=
\begin{cases}
2^u,&v=0,\\
2^u3^{\max(1,v-1)},&v\ge1,
\end{cases}
\qquad
\frac{H(2d)}{H(2)}=
\begin{cases}
1,&v=0\text{ or }1,\\
3,&v\ge2.
\end{cases}
\tag{14c}
$$

These formulas cover the smallest factorial case without making a
false unqualified conductor-cone inference.

## 6. Unique factorial block assignment and multiplier residues

Assume the compatible case. Every allowed exponent `a` is odd because
`2 | F`. The scalar coefficient in the binomial expansion satisfies

$$
A_a\equiv A^a\pmod F.
$$

Since `A^2=1 mod F`, oddness gives `A_a=A mod F`. Therefore

$$
\boxed{r_a\equiv r_1\pmod{F/2}.}
\tag{15}
$$

In particular all admissible dilations have exactly the same full
factorial-block assignment. To spell this out, `gcd(r_a,r_a+1)=1`,
and `gcd(B_a,F)=1` gives
`v_p(r_a(r_a+1))=v_p(N)` for every prime of `N`. Congruence (15)
therefore puts every entire prime-power block on the same ordered side
as for the seed. This sharpens the existence-of-a-recurrent-family
statement R4.12 to uniqueness of the assignment among **all** admissible
dilations at that factorial index.

Equation (1), again with `a` odd, gives

$$
\boxed{B_a\equiv aB\pmod F.}
\tag{16}
$$

Because `B` is invertible modulo `F`, the multipliers of admissible
dilations attain every invertible residue modulo `F`. More precisely,
given such a residue `c`, take any positive
`a = c B^{-1} mod F`; it is coprime to `F`, and infinitely many such
positive exponents give the desired multiplier residue. This does not
assert arbitrary simultaneous residues for the first coordinates, which
remain constrained by (15).

## 7. Exact exponent and lower-coordinate counts

Let `P=rad(F)=product(p:p<=n)`. In the nonempty case, the number of
admissible base-order exponents `k<=K` is exactly

$$
\boxed{\sum_{d\mid P}\mu(d)
\left\lfloor\frac{K}{h d}\right\rfloor.}
\tag{17}
$$

This is inclusion-exclusion for the exponents (5). Their natural density
among all positive base-order exponents is

$$
\boxed{\frac1h\frac{\varphi(P)}P
=\frac1h\prod_{p\le n}(1-1/p).}
\tag{18}
$$

For the full gcd spectrum (2), the number of target-order exponents
`a<=L` with `gcd(B_a,F)=g d`, where `d|F'`, is

$$
\sum_{e\mid \operatorname{rad}(F'/d)}
\mu(e)\left\lfloor\frac{L}{d e}\right\rfloor.
\tag{19}
$$

Still assuming the compatible case, for a real lower-coordinate bound `R>=0`, define

$$
L_R=\left\lfloor
\frac{\log(2R+1+2\sqrt{R(R+1)})}{\log\beta}
\right\rfloor.
$$

The identity `A_a=(beta^a+beta^(-a))/2` shows that
`r_a<=R` if and only if `a<=L_R`. Thus the exact number of coprime
dilations up to that height is

$$
\boxed{\sum_{d\mid P}\mu(d)\left\lfloor L_R/d\right\rfloor.}
\tag{20}
$$

For a fixed compatible `n` and `R` tending to infinity this is

$$
\frac{\varphi(P)}{P\log\beta}\log R+O_n(1).
\tag{21}
$$

Indeed inclusion-exclusion differs from `(phi(P)/P)L_R` by at most
`2^pi(n)`, and the logarithm defining `L_R` is `log R+log 4+o(1)`.
The implicit constant is allowed to depend on this fixed factorial index.
There is no uniform-in-`n` estimate in (21), and no probability statement
about Brocard indices follows from the exponent density.

## 8. Boundary cases, checks, and remaining gap

At `n=4`, `D=6`, `s=2`, `h=1`, and `beta=5+sqrt(24)`.
At `n=5`, `D=30`, `s=2`, `h=1`, and `beta=11+sqrt(120)`.
At `n=7`, `D=35`, `s=12`, `h=2`, and `beta=71+sqrt(5040)`.
In all three cases `B=1`, so the generator supplies the known solution;
all later admissible exponents give larger coprime multipliers.

The reproducible two-method computation covers every `4<=n<=55`, with
512 prime profiles and 61,440 compared uncapped valuations for `1<=a<=120`.
The full law holds in all 61,200 comparisons with `n>=5`; at `n=4,p=3`
exactly the 40 multiples of three have the predicted exceptional extra
valuation. There are 34 compatible and 18 incompatible indices.
The terminal test adds `8,9,19,44,55` beyond the complete positive-depth
signature. These are finite computational records, distinct from the
all-exponent proofs. No class numbers were independently enumerated.
See `A6-exact-dilation-verification.md` for methods and commands.

The strongest global conclusion is an exact dichotomy at each fixed `n`:
either a forced internal divisor makes every dilation fail the prescribed
valuations, or all the admissible dilations are given by one coprimality
condition on the Pell exponent, with a unique factorial-block assignment.
The compatible case still permits nonsolutions, as `n=10` demonstrates.
The remaining Brocard requirement is the height condition `B=1`, not
merely `gcd(B,F)=1`; none of the density, recurrence, or class-number
equivalences proves that condition or its negation uniformly in `n`.

## Dependencies and review checklist

- Pell generation in the specified integer order, as in Mathlib's
  positive-solution power framework; A6.1 supplies the factorial-to-Pell reduction.
  A6.5 is a finite experiment and is not used as a generation theorem.
- A6.37/A6.39 for scalar orders and the narrow order class-number formula.
- A6.48 only for expressing compatibility by the base-order positive-depth
  ranks and depths; Theorems 1, 2, and 4 have direct proofs once generation
  and the class-number formula are available.
- A6.49 is recovered on the subcase `p | s`.
- R4.12 is strengthened from propagating an existing seed to the complete
  spectrum and the single forced assignment; no novelty claim beyond the
  repository comparison is intended.
- Check especially: zero target valuations; `n=4,5`; oddness of allowed
  exponents; integer-order versus maximal-order normalization; the
  additional `n>=5` hypothesis for the full valuation and conductor
  formulas; the exact triadic exception at four; and that every
  asymptotic count keeps `n` fixed.

## 9. Source normalization and rejected extensions

The primary literature was read, with the statements separated from the
self-contained deductions here. Carlo Sanna, *The p-adic valuation of Lucas
sequences*, Fibonacci Quarterly 54 (2016), 118–124, Theorem 1.5, Corollaries
1.6–1.7, and Lemmas 2.1 and 2.3 give the general Lucas setting. For a Pell
unit `x+y sqrt(D)`, the normalized sequence `y_k/y` has parameters
`a=2x,b=-1` and discriminant `4Dy²`. The small-prime qualifications matter;
the proof above handles them directly.
[Journal PDF](https://www.mathstat.dal.ca/FQ/Papers1/54-2/Sanna02242016.pdf).

Kaneko–Sakata–Takeuchi, *On the parity of calibers of real quadratic orders*,
Proposition 2, PDF page 3, states the **wide** class-number conductor formula.
[Primary PDF](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf).
For clarity, let `e(O)=1` when the ordinary positive generator of an order
has norm one, and `e(O)=2` when it has norm minus one. Then
`h+(O)/h(O)=2/e(O)`. If the ordinary unit index from `O` to `O'` is `mu`,
its totally positive unit index is `mu*e(O')/e(O)`. Multiplying the wide
formula by the narrow/wide factors replaces its denominator by exactly
this positive-unit index. This proves the normalization used above, even
when negative-norm units disappear. When `D=1 mod4`, taking ratios from
the maximal order cancels the existing conductor-two Euler factor; this
explains the character `chi_(4D)` in the integer-order formula.

Three extensions were tested and rejected or narrowed:

1. **Drop `n>=5` from the full valuation and conductor formulas.** False:
   `n=4`, `(5+sqrt(24))³=485+99 sqrt(24)`, and
   `H(18)=3H(2)` despite all immediate factorial-prime equalities.
2. **Use any norm-one witness in the conductor formula.** False. At
   `n=5`, the generator is `11+sqrt(120)`, while its cube is
   `5291+483 sqrt(120)`. Taking this nonfundamental coefficient in
   `H(sd)/H(s)=gcd(d,B)` with `s=2,d=3` would falsely give three:
   the actual ratio is one. The local coefficient law permits any
   positive unit; the conductor and exhaustive-dilation theorems require
   the fundamental positive generator of the target order.
3. **A failed exact signature forbids every dilation.** False if the
   coprimality condition is omitted. At `n=6`,
   `161+6 sqrt(720)` gives `80*81=(720/4)*6²` although the exact
   internal-valuation signature fails. Only coprime-multiplier dilations
   are excluded.

The compatible case also refutes a proposed implication from flatness
throughout the factorial-prime conductor family to Brocard solvability:
`n=10` has this complete flatness but its smallest multiplier is 4301.
The unresolved information is the size and outside-prime part of `B`.
