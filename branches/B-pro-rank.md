# What the quadratic rank test sees

**Precise link.** Use [PRO-01](../docs/research/2026-12-12-pro-01-quadratic-rank.md) §§2–5 and 13.
Write $F=n!=Ds^2$, $D$ squarefree. The ramified products $d$ use
the primes of $D$ and also 2 for $D\equiv3\bmod4$, multiplied modulo
squares. $W_1$ is the kernel of the odd ramified rows in (2.1).
An odd prime $p\nmid D$ is eligible when $8\mid p-\chi_p(D)$, with
$\chi_p$ the Legendre symbol. It rejects $d$ when $\chi_p(d)=-1$.
B5.16–17 explain why the test with $p\le n$ matters. B5.50–51 concern
the different question of using primes of arbitrary size.

For $D=35$ the class 14 at 7 uses the extra column. The counterexample
in §8 to an imaginary description with too small a conductor does
not extend to [B5.14–15](B-order-ranks.md). The correct conductor
in B5.14 here is 8. For the finite checks below see the
[commands and output record](../docs/research/2026-12-12-pro-sources.md).

### B5.50 Exact span without a prime cutoff

**Plain statement:** For each fixed $D>1$ the eligible rows with no upper bound on the prime are equidistributed on the functionals on $W_1$ killing $W_1\cap\lbrace1,2\rbrace$. Every $d\in W_1$ other than 1 and 2 has a rejecting eligible prime below $C(8D)^5$ for an effective absolute $C$.

**Proof idea:** Eligibility is exactly $\chi_p(2)=\chi_p(-D)=1$. Add the characters of a basis modulo the possible class 2. A product representing a relation cannot contain $-D$ by positivity, and removing 2 leaves independent classes. Thus the sign patterns are equally frequent in the reduced classes modulo $8D$. Apply Bennett et al. (2018), Theorem 1.3, at this fixed modulus. A single reduced class giving rejection suffices for [Xylouris (2018), Theorem 1, p. 81](https://doi.org/10.22405/2226-8383-2018-19-3-80-94). The guarantee grows exponentially in $n$ on factorial cores.

### B5.51 The only factorial indices with a permanently invisible word

**Plain statement:** For $D=\operatorname{sf}(n!)$ with $n\ge1$, the common kernel of all eligible rows on $W_1$ is trivial except at 2 and 10, where it is $\lbrace1,2\rbrace$.

**Proof idea:** Use the trivial group at $D=1$. At an odd prime dividing $D$, the word 2 requires that prime to be 1 or 7 modulo 8. For $11\le n<1024$ the chain $11,19,37,67,131,251,499,997$ gives a prime in $(n/2,n]$ violating this. Above that range Ramaré and Rumely (1996), Theorems 1–2, give positive log mass in 3 modulo 8. Up to $10^{10}$ the lower bound is $n/8-2.072(\sqrt n+\sqrt{n/2})$, and from there it is $n/8-0.004560n/2$. Such primes occur to exponent one. Inspecting the initial ten cores concludes the proof by B5.50. At $4,5,7$ the actual words $3,6,14$ first fail at $7,17,17$, so primes above $n$ cannot be used to exclude the solution.

### B5.52 A single extra row at two

**Plain statement:** Let $F=Ds^2$, $e=v_2(F)\ge7$. If $m+s\sqrt D=(u+v\sqrt D)^r$ with $r=1,2$ and both positive norm-one units in $\mathbb Z[\sqrt D]$, the dyadic class of $d=\operatorname{sf}(2(u+1))$ lies in $H_D=\langle -D\rangle$ for $D\not\equiv7\bmod8$ and in $H_D=\langle2\rangle$ otherwise. On $W_1$ membership needs at most one extra binary row.

**Proof idea:** An odd $u$ has $v_2(u^2-1)\ge e-2\ge5$, so $u$ is 1 or $-1$ modulo 16. The class follows from $(u+1)/2$ or $(u-1)/2$ and the norm. For even $u$ only $r=2$ works, forcing $e=2+2v_2(u)$, $8\mid u$ and $D\equiv7\bmod8$. For a word $2^a w$ with $w$ odd use the bits $a,(w-1)/2,(w^2-1)/8$ modulo 2. The norm condition at 2 by reciprocity and the available columns already put them on a plane containing the required line, as in table (13.2). The bound 7 matters, since squaring $9+4\sqrt5$ has $e=6$ and gives class 5.

### B5.53 No smaller dyadic class set from the isolated equation

**Plain statement:** With $F,D,s$ fixed as in B5.52 over $\mathbb Z_2$, allow either root $m$ and either $r$. Exactly the two classes in $H_D$ occur, even at full precision.

**Proof idea:** Take the root $\xi$ of $1+F$ near 1 with $v_2(\xi-1)=e-1$. The two choices of sign with $r=1$ give 1 and $-D$. They coincide just when $D\equiv7\bmod8$. Then $z=(1-\xi)/2$ has class $-D$ and valuation $e-2$. Choose $u^2=z$ and $v=s/(2u)$, a dyadic unit. The identity $z(z-1)=F/4$ gives norm one and the square has scalar $-\xi$ and coefficient $s$. Here $8\mid u$, giving class 2.

### B5.54 Higher odd precision leaves every binary power quotient unchanged

**Plain statement:** For odd $p\nmid D$ let $T_k$ be the norm-one group in $(\mathbb Z/p^k)[\sqrt D]$. Reduction induces $T_k/T_k^{2^j}\simeq T_1/T_1^{2^j}$ for all $j,k\ge1$.

**Proof idea:** The norm equation has nonzero gradient modulo $p$ at each norm-one pair. Thus each one-step lift has $p$ choices and the kernel of reduction has odd order $p^{k-1}$. On it raising to any power of two is bijective. Lift a proposed root and correct the error in the kernel. This preserves the power test even when the algebra is split.

### B5.55 A lower bound for the fourth-power parameter using the full dyadic residue

**Plain statement:** For $n\ge8$ let $W'$ be the product of the odd blocks of B5.20 and $e=v_2(F)$. Set $B=2^{e-4}W'$ unless $D\equiv7\bmod8$ and $e$ is even, when we take the smaller of this and $W'r$, with $r$ the least positive solution of $W'r\equiv2^{e-4}-1\bmod 2^{e-1}$. A fourth power requires $F\ge f(B)$ for $f(X)=16X(X+1)(2X+1)^2$.

**Proof idea:** For the positive fourth root $a+b\sqrt D$ in the integer order put $A=Db^2=a^2-1$. Then $F=f(A)$ and $W'\mid A$ by B5.19. Indeed at any additional odd block the root reduces to a sign since its eighth power is 1 and the torus order has 2-part two. Thus $p\mid b$ and all the valuation is in $A$. If $A$ is even, $v_2(A)=e-4$. Otherwise $e-4=2v_2(a)$, so $4\mid a$, forcing $D\equiv7\bmod8$. The odd part of $a^2$ is 1 modulo 8, giving the stated congruence. Now $A\ge B$ and $f$ is increasing. The same proof works with only the ramified odd blocks $W$.

### B5.56 Test distances through 32768

**Plain statement:** On $737\le n\le32768$ every nonidentity $W_1$ word fails at least one ninth of the eligible tests through $n$, with equality precisely at $876,926,1543$. The minimum over $16385$ through $32768$ is $25/71$, first at $17887$.

**Computation:** The two eliminations agree on 65,163 words from 1 through 32,768 and on both prime lists for each word. Equality at 876 and 926 uses one rejection at 337 out of nine. At 1543 the two rejections are 367 and 383 out of eighteen. This extends B5.47 and B5.49 without extrapolating either minimum.

### B5.57 Effect of the dyadic row on the odd-prime survivors

**Plain statement:** Among 157 indices in $1\le n\le8192$ with at least one nonidentity word passing the odd tests, 92 still have one after imposing B5.52 from 8 on. The last is 727.

**Computation:** One calculation reduces the actual products modulo 8 after removing powers of two. The other computes the linear form directly on the selected columns. Both counts include 2 and 3. At 736 the core is 1 modulo 8 and the odd-test survivor is 3 modulo 8, outside the two allowed classes 1 and 7.

### B5.58 Finite fourth-power certificate with no small exceptions from eight

**Plain statement:** Using only $W$ in B5.55 gives a successful fourth-power exclusion at every $n$ from 8 through 32768.

**Computation:** Up to 1024 both evaluations of $F<f(B)$ agree, repairing the eight failures of $F<f(W)$ at $10,48,49,50,54,78,112,370$. From 371 onward in the stated range even $W^4>F$ works and $W\le B$. The asymptotic A7.9 is separate.

### B5.59 Independent short Pell searches at the two last survivors

**Plain statement:** At 727 and 736 there is no integral norm-one unit $a+b\sqrt D$ with $1<a\le\lfloor\sqrt F\rfloor+1$ and $b>0$.

**Computation:** Such a pair would be coprime and $a/b$ would approximate $\sqrt D$ to better than $1/(2b^2)$, hence would be a convergent by Legendre's criterion (PRO-01, §13.3). The two algorithms agree term by term through the first numerator over the bound. There are 1512 within the bound at each index, with neither norm sign. The controls include both positive returns at 7 and a negative return at 2. This tests short units without finding a regulator.
