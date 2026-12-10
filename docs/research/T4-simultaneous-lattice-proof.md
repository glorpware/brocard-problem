# Simultaneous binary and ternary depth on a two-prime neighbour

Research date: 2026-12-10. This note supplies a local equivalence, an exact
rank-two lattice, and an unconditional exponent ceiling for a finite prime range.
These are written arguments; the finite prime-pair sweep and its outcome are
recorded separately. No assertion here uses abc or the December 2026 announcement.
The accompanying standalone Lean source checks the auxiliary determinant
implication, not the full statements of these results.

## Scope and relation to existing work

The remaining five-prime, same-side configuration in T1.21 is

\[
 X=2^i3^j t^k,\qquad Y=p^r q^s,\qquad |X-Y|=1,
\]

where the five primes are distinct, all are at most the index \(n\), and

\[
 i\ge A_n=v_2(n!)-2,\qquad j\ge B_n=v_3(n!).
\]

A proof may forget \(t,k\) and ask only whether \(Y\equiv\pm1\pmod{2^{A_n}3^{B_n}}\)
is possible. Unlike a single-prime depth test, this keeps both depth conditions on
the same exponent pair \((r,s)\). It is a necessary condition for the configuration;
it is not sufficient to make \(Y\mp1\) have only three prime factors.

The companion arrangement \(X=2^i3^j\), with three primes on the other side,
is already excluded through \(10^8\) by T1.21. The split allocation and supports of
size at most four already have separate complete classifications in T1.15/T1.20.
Consequently extending the displayed configuration through a finite index range
would extend the full five-prime classification over that range, using those
existing dependencies. It would not settle the case of arbitrarily many primes.

## 1. An exact local equivalence

Fix integers \(A\ge3\) and \(B\ge1\), and put

\[
 Q=2^A3^B,\quad m_2=2^{A-2},\quad m_3=3^{B-1},\quad M=m_2m_3=Q/12.
\]

For every positive integer \(z\) coprime to 6, define the unique residues

\[
 \begin{aligned}
 25^{\lambda_2(z)}&\equiv z^2\pmod{2^{A+1}},
 &\lambda_2(z)&\in\mathbb Z/m_2\mathbb Z,\\
 4^{\lambda_3(z)}&\equiv z^2\pmod{3^B},
 &\lambda_3(z)&\in\mathbb Z/m_3\mathbb Z.
 \end{aligned}
\]

When \(B=1\), the second residue is the unique residue modulo one.
Let \(\lambda(z)\pmod M\) combine these residues by the Chinese remainder theorem.
Finally put

\[
 c(z)=\begin{cases}
 0,&z\equiv1,11\pmod{12},\\
 1,&z\equiv5,7\pmod{12}.
 \end{cases}
\]

**Theorem 1.** For integers \(p,q>1\) coprime to 6 and nonnegative integers \(r,s\),

\[
 Q\mid p^r q^s-1\quad\hbox{or}\quad Q\mid p^r q^s+1
\]

holds if and only if

\[
 r\lambda(p)+s\lambda(q)\equiv0\pmod M,
 \qquad r c(p)+s c(q)\equiv0\pmod2.                 \tag{1}
\]

Primality of \(p,q\) is unnecessary for this equivalence.

**Proof.** The order of 25 modulo \(2^{A+1}\) is \(2^{A-2}\): for \(e\ge0\),
\(v_2(25^{2^e}-1)=e+3\), by repeated factorization and
\(25^{2^e}+1\equiv2\pmod8\). Its powers therefore generate all residues equal to
one modulo 8. Every odd square belongs to this group. Likewise
\(v_3(4^{3^e}-1)=e+1\), and 4 generates the residues equal to one modulo 3
in \((\mathbb Z/3^B\mathbb Z)^\times\). This proves existence and uniqueness of
the two logarithms. Multiplication adds the logarithms, and multiplication adds
\(c\) modulo 2, as direct multiplication of the four unit classes modulo 12 shows.

Write \(Y=p^r q^s\). If \(Y=1\), both sides of the equivalence hold directly;
assume \(Y>1\) for the valuation argument. The logarithmic congruence in (1) says exactly that

\[
 Y^2\equiv1\pmod{2^{A+1}},\qquad Y^2\equiv1\pmod{3^B}.
\]

Because \(Y\) is odd, precisely one of \(Y-1,Y+1\) has 2-adic valuation one.
The first square congruence thus forces the other factor to be divisible by
\(2^A\), so \(Y\equiv\sigma_2\pmod{2^A}\) for a sign \(\sigma_2\in\{1,-1\}\).
Because 3 cannot divide both \(Y-1\) and \(Y+1\), the second forces
\(Y\equiv\sigma_3\pmod{3^B}\). The two signs agree exactly when the reductions
modulo 4 and 3 have the same sign, namely when \(Y\equiv1\) or \(11\pmod{12}\).
That is precisely the parity congruence in (1). The Chinese remainder theorem
then gives \(Y\equiv\pm1\pmod Q\). Every step reverses. \(\square\)

**Why the extra binary level and the parity bit matter.** Testing squares only
modulo \(2^A\) permits unwanted residues \(\pm1+2^{A-1}\). Testing both squares
without the parity bit permits opposite signs at 2 and 3. Neither weakened test
is equivalent to divisibility of one of the two adjacent integers by \(Q\).
Dropping the parity condition still gives a valid *necessary* test and can be
useful for a simpler exclusion certificate; it loses information but cannot
falsely exclude a genuine solution.

For a concrete sign mismatch, take `A=5`, `B=4` and `Y=7*23=161`.
Then `Y^2-1=25920` is divisible by both `2^6` and `3^4`, but `Y-1=160`
and `Y+1=162` are each missing one of `2^5,3^4`. The parity bit rejects
this example: `c(7)+c(23)=1`. It is an adversarial control for a claim of
equivalence based only on squaring, not a factorial-depth solution.

The map \(Y\mapsto(\lambda(Y),c(Y))\) identifies the unit group modulo \(Q\),
quotiented by the common sign \(\{1,-1\}\), with
\(\mathbb Z/M\mathbb Z\times\mathbb Z/2\mathbb Z\). In particular the target has
size \(2M=Q/6\); it need not be cyclic, because \(M\) is even.

## 2. The exact kernel and its index

Write

\[
 a=\lambda(p),\quad b=\lambda(q),\quad c=c(p),\quad d=c(q),
\]

using any integer representatives for the first two residues, and define

\[
 L=\{(x,y)\in\mathbb Z^2:
       ax+by\equiv0\pmod M,\ cx+dy\equiv0\pmod2\}.
\]

**Theorem 2.** This full-rank lattice has index

\[
 [\mathbb Z^2:L]
 =\frac{2M}{\gcd(ad-bc,\,2a,\,2b,\,Mc,\,Md,\,2M)}.       \tag{2}
\]

The gcd is positive, irrespective of signs of its other arguments.

**Proof.** Let \(K\) be the lattice in \(\mathbb Z^2\) generated by
\((a,c),(b,d),(M,0),(0,2)\). The image of the homomorphism defining \(L\) is
\(K/\langle(M,0),(0,2)\rangle\), so its cardinality is \(2M/[\mathbb Z^2:K]\).
For a full-rank integer matrix with two rows, the index of its column lattice is
the gcd of its two-by-two minors. This follows directly by the integer Euclidean
row and column operations that reduce the matrix to Smith form: these operations
preserve the column-lattice index and the gcd of the minors, and the equality is
immediate in diagonal form. The six minors here are
\(ad-bc,Mc,Md,2a,2b,2M\), up to sign. The first isomorphism theorem proves (2).
\(\square\)

Here is a constructive basis independent of Smith form. Let

\[
 g=\gcd(a,M),\quad h=\gcd(a,b,M),\quad
 u=M/g,\quad v=g/h.
\]

Choose \(w\pmod u\) solving

\[
 (a/g)w\equiv-b/h\pmod u;
\]

when \(u=1\), take \(w=0\). Since \(\gcd(a/g,u)=1\), this is well defined.
Then

\[
 e_1=(u,0),\qquad e_2=(w,v)
\]

is a basis of the kernel of the first congruence. To see it, that congruence
forces \(g\mid by\), equivalently \(v\mid y\). Write \(y=vk\); the remaining
congruence gives \(x\equiv wk\pmod u\). Thus every kernel point has a unique
integer expression in \(e_1,e_2\). Its determinant is \(M/h\).

Let \(\epsilon_j=c(e_j)_1+d(e_j)_2\pmod2\).

- If both \(\epsilon_j=0\), retain \(e_1,e_2\).
- If \(\epsilon_1=1\), use \(2e_1,e_2-\epsilon_2e_1\).
- If \(\epsilon_1=0,\epsilon_2=1\), use \(e_1,2e_2\).

These are bases of \(L\), because they impose exactly the remaining parity
condition on the unique coordinates in the previous basis. Hence the index is
\(M/h\) or \(2M/h\), and the construction gives a second way to evaluate (2).
All statements allow \(a=0\), \(b=0\), and \(M/h=1\).

## 3. A certificate excluding an entire exponent box

Let \(u=(u_1,u_2),v=(v_1,v_2)\) be a basis of \(L\), oriented so that
\(\Delta=\det(u,v)>0\). Let \(R,S\ge0\).
If

\[
 R|u_2|+S|u_1|<\Delta,\qquad
 R|v_2|+S|v_1|<\Delta,                              \tag{3}
\]

then \(L\cap([-R,R]\times[-S,S])=\{(0,0)\}\).
Indeed, for a point \(z\) in the intersection, the two determinants
\(\det(z,u)\) and \(\det(z,v)\) are multiples of \(\Delta\), since \(u,v\)
span the full lattice. The bounds (3) make both determinants smaller than
\(\Delta\) in absolute value, so both vanish. Independence of \(u,v\) forces
\(z=0\).

A verifier can check row membership and \(|\det(u,v)|=[\mathbb Z^2:L]\) from (2)
to establish that the supplied rows span the *entire* kernel. Verifying only row
membership is insufficient: a proper sublattice could omit a genuine exponent
pair. Integer unimodular row operations preserve a known full basis.

A separate certificate uses Gauss reduction. If
\(\|u\|^2\le\|v\|^2\) and \(2|u\cdot v|\le\|u\|^2\), then every nonzero
integer combination has squared norm at least \(\|u\|^2\). For coefficients
\(j,k\), the norm is bounded below by
\((j^2+k^2-|jk|)\|u\|^2\), and the integer factor is at least one except at
\((j,k)=(0,0)\). Thus \(\|u\|^2>R^2+S^2\) excludes the same box.
These are exact arithmetic criteria; floating-point reduction is unnecessary.

## 4. Unconditional exponent ceiling for primes at most 100000

**Theorem 3.** Let \(x,y\) be consecutive positive integers whose union of prime
supports consists of five distinct primes, includes 2 and 3, and has no prime
above 100000. Then every prime exponent in \(xy\) is smaller than \(2^{67}\).
No factorial condition and no allocation condition is needed for this theorem.

**Published input.** Apply the real-field specialization of Theorem 9.4 in
Y. Bugeaud, M. Mignotte and S. Siksek, *Classical and modular approaches to
exponential Diophantine equations I. Fibonacci and Lucas perfect powers*,
Annals of Mathematics 163 (2006), 969–1018, printed pp. 988–989:
[article](https://doi.org/10.4007/annals.2006.163.969),
[publisher PDF, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21).
The theorem and preceding parameter definitions were inspected on 2026-12-10.
This is Matveev's estimate in the multiplicative formulation needed here.

**Proof.** Put \(z=\min(x,y)\), \(H=\log(z+1)\), and write
\(z/(z+1)=\prod_{j=1}^5 p_j^{e_j}\). Coprimality makes the \(e_j\) nonzero signed
prime exponents, with \(|e_j|\le H/\log2\). In the cited theorem take the real
field \(\mathbb Q\), degree one, bases \(p_j\), and logarithmic height bounds
\(\log2,\log3,\log100000,\log100000,\log100000\). Each exceeds 0.16 and bounds
both the absolute logarithmic height and the real logarithm of its base.
The nonzero multiplicative form equals \(-1/(z+1)\), so

\[
 H<C\bigl(1+\log(H/\log2)\bigr),\qquad
 C=1.4\,30^8\,5^{9/2}(\log2)(\log3)(\log100000)^3.       \tag{4}
\]

The function \(h/(1+\log(h/\log2))\) increases for \(h>\log2\).
At \(H_0=2^{67}\log2\) its required comparison is

\[
 C(1+67\log2)<2^{67}\log2.                            \tag{5}
\]

This has a large rational margin. The elementary bounds

\[
 0.693<\log2<0.694,\quad \log3<1.099,\quad
 \log100000<11.513,\quad \sqrt5<2.237
\]

give the upper bound

\[
 C<\frac{14}{10}30^8\,625\,\frac{2237}{1000}
       \frac{694}{1000}\frac{1099}{1000}
       \left(\frac{11513}{1000}\right)^3=:C_*.
\]

Exact rational arithmetic gives

\[
 C_*\left(1+67\frac{694}{1000}\right)
 <\frac{695}{1000}\,2^{67}\frac{693}{1000}
 <2^{67}\log2.
\]

Thus (5) holds, (4) implies \(H<H_0\), and all exponents are less than \(2^{67}\).
The logarithm enclosures can be reproduced using
\(\log t=2\sum_{j\ge0}((t-1)/(t+1))^{2j+1}/(2j+1)\): apply it to 2, 3 and
\(5/4\), use \(\log10=3\log2+\log(5/4)\), and bound the geometric remainder.
The square-root bound follows by squaring 2.237. \(\square\)

## 5. What the finite sweep must establish

Choose \(n_0\ge8\), take \(A=A_{n_0}\), \(B=B_{n_0}\), and use the common
box \(|r|,|s|\le2^{67}\). For every distinct prime pair \(5\le p<q\le100000\),
an exact certificate proving no nonzero lattice point in that box excludes
\(Y=p^r q^s\) at every \(n_0\le n\le100000\): factorial valuations are
nondecreasing, and Theorem 3 supplies the exponent ceiling. The unused prime
\(t\) and its exponent need not be enumerated.

At the selected threshold \(n_0=100\), Legendre's formula gives
\(A=95\), \(B=48\), and \(M=2^{93}3^{47}\).

It is enough to exclude the larger square-log kernel obtained by omitting the
parity condition. A failure of that larger-kernel certificate can be retried
with the parity condition or a sharper exponent region. It does not by itself
exhibit a solution of the original five-prime equation.

A complete finite classification additionally needs coverage below \(n_0\) and
of the other support arrangements; its statement must explicitly identify those
dependencies. Beyond the certified prime range, the number of moving prime pairs
still grows quadratically. No uniform estimate for their shortest lattice
vectors is proved here. The method remains a finite certificate framework.

## Auxiliary Lean source and verification boundary

`lean/SimultaneousSmoothDepth.lean` records the determinant-multiple implication
used in Section 3, with explicit arithmetic hypotheses. It contains neither
`sorry` nor a new axiom. It compiled directly with the pinned Lean 4.24.0,
and the four individual axiom queries reported only standard axioms. It is
outside the project imports and project-wide axiom audit. It does not formalize the group-order argument,
the logarithmic estimate, the lattice sweep, or the claimed finite classification.
