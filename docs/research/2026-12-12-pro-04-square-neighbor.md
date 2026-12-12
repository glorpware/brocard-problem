# PRO-04 — The square upper neighbor: support exclusions and an omitted-factor obstruction

**Date:** 12 December 2026. **Model exposed by this session:** ChatGPT, GPT-6 Astra Pro. The owner explicitly supplied `gpt-6-astra-pro` for commit attribution in the continuation request. This identifier is owner-supplied; the exposed model name remains as stated.

**Status of this manuscript:** unconditional candidate deductions, including a computer-assisted classification of explicitly bounded-support families. All new deductions are AI-generated candidates pending independent mathematical review. Separate AI agents reviewed the main arguments and implemented independent checks. This is not human review or formal verification. No Lean theorem, unrestricted finiteness theorem, or solution of the Brocard–Ramanujan conjecture is claimed.

## 1. Strongest results and their scope

Write \(\omega(u)\) for the number of distinct prime divisors of a positive integer \(u\). Consider

\[
 n!=4t^2(t-1)(t+1),\qquad n\ge4,\quad t\ge2. \tag{1}
\]

This is exactly the square-upper-neighbor case of \(n!+1=m^2\), with
\(m=2t^2-1\) and \((m+1)/2=t^2\).

### PRO-04-L1 — Effective classification with bounded central support

Every solution of (1) other than \((n,t)=(7,6)\) satisfies

\[
 n\ge10001,\qquad
 \begin{cases}
 \omega(t)\ge25,&2\mid t,\\
 \omega(t)\ge44,&2\nmid t,\\
 \omega(t)\ge69,&\gcd(t,6)=1.
 \end{cases} \tag{2}
\]

The third line strengthens the second under its additional hypothesis. Equivalently, (1) is completely classified in each of the infinite families
\(\omega(t)\le24\), odd \(t\) with \(\omega(t)\le43\), and \(\gcd(t,6)=1\) with \(\omega(t)\le68\): the only solution belonging to their union is \((7,6)\).

**Evidence and proof status.** Section 7 proves the infinite-tail exclusion by elementary valuation and size inequalities. Appendices A and B independently certify the finite interval \(4\le n\le10000\). Appendix C gives two exact certificates for the numerical constants. The result uses no abc, GRH, announced theorem, asymptotic onset, or inherited finite search.

### PRO-04-L2 — An explicit infinite family of excluded indices

For every prime \(p\ge7\), a solution of (1) with \(n=p-3\) requires

\[
 p\equiv1\text{ or }15\pmod{16}. \tag{3}
\]

In fact, the necessary quartic congruence at \(p\) is soluble **if and only if** (3) holds. Thus every index \(p-3\) with prime \(p\not\equiv\pm1\pmod{16}\) is excluded. Infinitely many such primes exist by the elementary CRT argument in Section 6; no density theorem is needed. The underlying Brown congruence only requires \(p\equiv\pm1\pmod8\), so the square upper neighbor additionally excludes the classes \(7,9\pmod{16}\).

For the other Wilson offset, \(n=p-1\), a solution additionally requires
\(p\equiv\pm1\pmod8\) and \(p^2\mid(p-1)!+1\). These conditions are necessary, not sufficient.

### The individual-index obstruction

Sections 3–5 give an exact, computable restriction on a single hypothetical solution. First bound the central factor by a product \(C\) of all locally eligible factorial half-blocks. The omitted factor \(d=C/t\) must be small, must omit whole blocks, and must satisfy a deep congruence. In the even case the strongest displayed condition is

\[
 d^2\equiv -V^2(U-2^{2h})^{-1}\pmod{2^{2h+4}},
 \qquad C=2^hV,\quad n!=2^{2+2h}U. \tag{4}
\]

The least positive root of (4) already exceeds the permissible size of \(d\) for all eleven nonsolutions left by the capacity test through 10000. The odd case has a separate signed condition retaining which outer neighbor receives the large power of two.

**What remains unresolved.** There is no proof here that these tests reject every \(n>10000\), or even all sufficiently large \(n\). They do not establish finiteness of the square-upper-neighbor solutions. The assertion that \(n=7\) is the only index in this case, and the full Brocard classification, remain open in this investigation. The finite interval was already covered in the pinned base; the present checks give another certificate, not an enlarged search range. No priority claim is made.

## 2. Exact allocation and the three labelled factors

Put

\[
 F=n!,\quad f(T)=4T^2(T^2-1),\quad
 e_p=v_p(F),\quad U_p=F/p^{e_p},\quad E=e_2.
\]

The symbol \((a/p)\) denotes the Legendre symbol for an odd prime \(p\). A *whole block* is the complete power \(p^{e_p}\) in \(F\); a central *half-block* is \(p^{e_p/2}\), when \(e_p\) is even. A divisor \(d\mid V\) is *unitary* when \(\gcd(d,V/d)=1\), so it selects complete prime-power factors of \(V\).

### PRO-04-L3 — Complete labelled allocation

At a solution of (1), every odd prime dividing \(F\) has exactly one of three labels:

| Label | Exact allocation |
|---|---|
| \(-\) | \(p^{e_p}\parallel t-1\) |
| \(0\) | \(e_p\) is even and \(p^{e_p/2}\parallel t\) |
| \(+\) | \(p^{e_p}\parallel t+1\) |

Here \(a\parallel b\) means that the indicated prime power is exact. This follows from

\[
 \gcd(t,t-1)=\gcd(t,t+1)=1,\qquad \gcd(t-1,t+1)\mid2.
\]

The powers of two have precisely these possibilities:

* If \(t\) is even, \(E=2+2h\) for \(h=v_2(t)\ge1\); both outer factors are odd.
* If \(t\) is odd, \(E\ge5\), and the ordered pair
  \((v_2(t-1),v_2(t+1))\) is either \((1,E-3)\) or \((E-3,1)\).

The ordered outer pair matters. Multiplying \(t-1\) and \(t+1\) too early forgets the gap two and the sign of the heavily divisible neighbor.

Conversely, an allocation with these powers of two gives a solution exactly when the three reconstructed positive factors are \(t-1,t,t+1\). This yields an exhaustive algorithm: enumerate the central subsets; the subset and its dyadic mode determine \(t\); each remaining odd block then has at most one possible outer label. Check both outer products separately for exact equality. Appendix A performs this unfiltered enumeration for every \(4\le n\le120\).

The known solutions are recovered without changing normalization:

\[
7!=5040=4\cdot6^2\cdot5\cdot7,
\]

with central odd block \(3\), lower block \(5\), and upper block \(7\). The upper factors \((m+1)/2\) at the other Brown pairs are \(3\) and \(6\), not squares. Statements about \(m+1\) itself being square concern a different question.

## 3. Complete local analysis and what an extra digit can do

The next result applies to any positive integer \(F\), not just a factorial. A \(p\)-adic solution means a compatible solution at every power of the same prime. All uses of lifting below can be proved digit by digit: if a polynomial has a simple root modulo \(p\), replacing an approximate root by \(x+cp^k\) selects a unique next digit because its derivative is a unit.

### PRO-04-L4 — Local roots at primes dividing \(F\)

For an odd prime \(p\mid F\), write \(e=v_p(F)\) and \(U=F/p^e\).

1. There is exactly one \(p\)-adic root of \(f(t)=F\) in each of the classes \(t\equiv1\pmod p\) and \(t\equiv-1\pmod p\). The corresponding outer valuation is exactly \(e\).
2. There is a root with \(p\mid t\) exactly when \(e=2h\) is even and
   \[
   \left(\frac{-U}{p}\right)=1. \tag{5}
   \]
   When this happens there are two central roots, both with \(v_p(t)=h\).

**Proof.** The derivative \(f'(t)=8t(2t^2-1)\) is a unit at \(t=\pm1\) modulo every odd \(p\). Their simple roots lift uniquely. In those branches \(4t^2\) and the other outer factor are units, giving the exact outer valuation. For a central root write \(t=p^hz\), \(p\nmid z\). Valuations force \(e=2h\), and division gives

\[
 4p^{2h}z^4-4z^2-U=0.
\]

Modulo \(p\), this is \(-4z^2=U\); its two nonzero roots exist exactly under (5), and the normalized derivative is \(-8z\bmod p\). Both lift. These branches exhaust the roots because \(f(t)=0\bmod p\) forces \(t=0,1,-1\bmod p\). \(\square\)

At \(2\), put \(E=v_2(F)\) and \(U=F/2^E\), which is odd.

| Parity of \(t\) | Necessary and sufficient condition for a \(2\)-adic root |
|---|---|
| Odd | \(E\ge5\) |
| Even | \(E=2+2h\), \(h\ge1\), and \(U\equiv3\pmod8\) if \(h=1\), or \(U\equiv7\pmod8\) if \(h\ge2\) |

**Proof of the odd row.** Necessity follows from the outer valuations. For sufficiency substitute \(t=1+4u\):

\[
 f(1+4u)=32u(1+2u)(1+4u)^2.
\]

The polynomial on the right after division by 32 reduces to \(u\bmod2\) and has odd derivative. Every target \(F/32\in\mathbf Z_2\) therefore lifts uniquely in this parameterization. Its negative gives the other odd root.

**Proof of the even row.** With \(t=2^hz\), \(z\) odd, the equation is
\(U=2^{2h}z^4-z^2\). Necessity follows from \(z^2\equiv1\pmod8\). For sufficiency first solve
\(2^{2h}w^2-w-U=0\) for \(w\in\mathbf Z_2\). This polynomial has odd derivative and one root modulo 2. The stated unit condition puts its unique lift at \(w\equiv1\pmod8\), as substitution of \(w=1\) shows. An odd \(2\)-adic unit is square exactly when it is 1 modulo 8, hence \(w=z^2\). The square-unit criterion itself follows by starting modulo 8: for \(k\ge3\), replacing an odd root modulo \(2^k\) by \(z+c2^{k-1}\), with \(c\in\{0,1\}\), adjusts the next square digit. The successive choices are compatible modulo \(2^{k-1}\), and hence form a Cauchy sequence with the required square. \(\square\)

At \(n=4,5\), \(E=3\) excludes both parities. At \(n=6\), \(E=4\) and \(U=45\equiv5\pmod8\) exclude the even case as well. At \(n=7\), \(U=315\equiv3\pmod8\), as required by \(t=6\).

### PRO-04-L5 — A precise obstruction to a purely local strategy

For every integer \(n\ge8\) and every positive modulus \(Q\) whose prime divisors are all at most \(n\), there are infinitely many positive odd integers \(x\) such that

\[
 f(x)\equiv n!\pmod Q. \tag{6}
\]

More generally, prescribe any locally admissible central/outer branch at each factorial prime, and any finite precision at each prime. CRT realizes all these prescriptions simultaneously. If precision exceeds the assigned valuations, those valuations are realized exactly.

**Proof.** For \(n\ge8\), \(32\mid n!\), so the odd dyadic branch exists. At every odd prime \(p\le n\), both outer branches exist. Choose their residues to the requested precisions and combine them, together with odd parity, by CRT. Every resulting residue class contains arbitrarily large positive integers. The same argument applies to any other locally admissible pattern. \(\square\)

The quantifiers are important. This does not impose global smoothness of the three factors, their required sizes, or exact equality in (1). For example, choosing every odd prime outer and choosing \(t\) odd is locally admissible; global prime support would then force \(t=1\), which is forbidden. That contradiction uses support, not another independent local congruence. Nor does (6) cover primes greater than \(n\), such as the primes used in Section 6.

Thus (5), already used in B8.32, is the **complete** free central test at one odd prime: another digit alone cannot kill an admissible branch. Additional digits become restrictive when all primes must describe the same bounded product \(t\), or the same omitted factor below.

## 4. A character-filtered capacity for one index

Define the eligible odd-prime set and its product by

\[
 \mathcal A_n=
 \left\{p\le n:\ p\text{ odd},\ e_p\text{ even},\
 \left(\frac{-U_p}{p}\right)=1\right\},
 \qquad
 V_n=\prod_{p\in\mathcal A_n}p^{e_p/2}. \tag{7}
\]

An empty product is 1. This is computed from \(n\) alone, before any exact integer factors are known.

### PRO-04-L6 — Capacity and the omitted-factor budget

For odd \(t\), take \(C=V_n\), and require \(E\ge5\). For even \(t\), require the even row of L4 and take \(C=2^hV_n\), where \(h=(E-2)/2\). In the corresponding parity case, a solution requires

\[
 t\mid C,\quad d=C/t\text{ is an odd unitary divisor of }V_n,
 \quad f(C)\ge F. \tag{8}
\]

It also requires

\[
 1\le d\le D(F,C):=
 \left\lfloor\sqrt[4]{\left\lfloor\frac{4C^4-1}{F}\right\rfloor}\right\rfloor. \tag{9}
\]

**Proof.** L3 and L4 force every odd prime in \(t\) into \(\mathcal A_n\), with its full half-block. The factor 2 is either absent or entirely selected. Hence \(d\) is the product of the omitted odd half-blocks. Since \(f\) increases on integers \(t\ge1\), \(t\le C\) implies the capacity inequality. Finally

\[
 Fd^4=4C^4-4C^2d^2<4C^4.
\]

Both sides are integers, so \(Fd^4\le4C^4-1\), giving (9). In particular \(D=0\) excludes the parity immediately. \(\square\)

This combines two existing ingredients: A6.19 has the unfiltered capacity, and B8.32 has (5). The useful next step is to retain the common omitted integer, not just its maximum size.

## 5. Deep congruences for the same omitted integer

For a residue \(a\bmod M\), define

\[
 \rho_M(a)=\min\{r:1\le r\le M,\ r^2\equiv a\pmod M\},
\]

and put \(\rho_M(a)=+\infty\) if there is no square root. In all applications below \(a\) is a unit, so a square root is never the zero residue.

### PRO-04-L7 — Central dyadic and labelled outer dyadic tests

**Even case.** Suppose \(E=2+2h\), \(h\ge1\), and put

\[
 U=F/2^E,\quad V=V_n,\quad C=2^hV,\quad M=2^{2h}.
\]

Every even solution satisfies

\[
 d^2\equiv -V^2(U-M)^{-1}\pmod{16M},\qquad
 \rho_{16M}\bigl(-V^2(U-M)^{-1}\bigr)\le D(F,C). \tag{10}
\]

The inverse exists because \(U-M\) is odd.

**Proof.** Write \(t=2^hu\), where \(u\) is odd. Then \(V=ud\) and

\[
 U=u^2(Mu^2-1),\qquad U-M=M(u^4-1)-u^2.
\]

Every odd fourth power is 1 modulo 16. Thus
\(U-M\equiv-u^2\pmod{16M}\). Multiplication by \(d^2\) gives
\((U-M)d^2\equiv-V^2\pmod{16M}\), proving the congruence. Its least positive root cannot exceed the actual positive \(d\), and L6 bounds that \(d\). \(\square\)

For comparison, direct reduction of
\(Ud^4=V^2(MV^2-d^2)\) gives only

\[
 d^2\equiv -V^2U^{-1}\pmod M.
\]

Equation (10) retains four additional binary digits. It also reproduces the mod-8 unit conditions in L4, so it remains correct at the smallest case \(h=1\).

**Odd case.** Put \(C=V_n\), \(E\ge5\), and \(H=2^{E-3}\). A solution requires

\[
 d\equiv H+C\quad\text{or}\quad d\equiv H-C\pmod{2H},
 \qquad 1\le d\le D(F,C). \tag{11}
\]

The first class corresponds to \(v_2(t-1)=E-3\); the second to \(v_2(t+1)=E-3\).

**Proof.** Since \(d\) is odd, the exact heavy valuation becomes either
\(v_2(C-d)=E-3\) or \(v_2(C+d)=E-3\). An integer has valuation \(E-3\) exactly when it is \(H\bmod2H\). Solving these two linear congruences gives (11). The other outer valuation is automatically one. \(\square\)

The exact valuation digit is stronger than the folded assertion \(d\equiv\pm C\pmod H\). The two classes in (11) preserve the outer label instead of conflating the gap-two factors.

### PRO-04-L8 — Adding forced odd central blocks

Let \(C\) be the capacity for either parity. For \(p\in\mathcal A_n\), put \(B_p=p^{e_p/2}\). If \(B_p>D(F,C)\), this block cannot be omitted: unitary divisibility and \(d\le D\) imply \(p\nmid d\). With \(W=C/B_p\), every solution then satisfies

\[
 d^2\equiv -4W^2U_p^{-1}\pmod{p^{e_p}}. \tag{12}
\]

**Proof.** Substitute \(C=p^{e_p/2}W\) into the exact identity from L6 and divide by \(p^{e_p}\):

\[
 U_p d^4=4W^2(p^{e_p}W^2-d^2).
\]

Reduce modulo \(p^{e_p}\) and cancel the unit \(d^2\). \(\square\)

The hypotheses include selection of complete half-blocks. For an arbitrary divisor of \(V_n\), the inequality \(B_p>D\) alone would not forbid a smaller partial power of \(p\).

Equations (10) or (11), and all applicable (12), constrain **one integer \(d\)**. CRT followed by the interval \([1,D]\) can therefore exclude a pattern even though every separate local equation has roots. This is a global size restriction on locally prescribed residues. The experiments below need only (10); a multi-prime implementation of (12) was not run and is not included in the reported counts.

### Two small controls showing why the extra information matters

These are deliberately nonfactorial inputs. They test the algebra independently of the factorial hypothesis.

* For \(F=1584=2^4\cdot3^2\cdot11\), the eligible product is \(V=3\), \(C=6\), \(U=99\), \(M=4\), and \(D=1\). The capacity and mod-8 tests pass, and the weaker congruence permits \(d=1\bmod4\). But (10) gives \(d^2\equiv41\pmod{64}\), whose roots are \(13,19,45,51\). All exceed the budget.
* For \(F=50400=2^5\cdot3^2\cdot5^2\cdot7\), the odd capacity is \(C=15\), with \(D=1\). The folded congruence \(d\equiv\pm15\pmod4\) permits 1. The labelled classes (11) are \(3,5\pmod8\), so neither permits it.

Conversely, every genuine control \(F=4t^2(t^2-1)\) for \(2\le t\le100\) passes all implemented applicable tests, including the actual omitted integer. This prevents a false contradiction based only on adjacency and size. Complete checks for these examples are in Appendices A, B and D.

## 6. Prime-offset exclusions: proof of L2

Let \(p=n+3\) be prime and \(n\ge4\), hence \(p\ge7\). Wilson's theorem gives

\[
 -1\equiv(p-1)!=n!(p-2)(p-1)\equiv2n!\pmod p.
\]

Consequently (1) implies \(8t^4-8t^2+1=0\) in \(\mathbf F_p\). Set \(y=2t\). This becomes

\[
 y^4-4y^2+2=0. \tag{13}
\]

Choose a root \(z\) of \(z^2-yz+1\) in \(\mathbf F_{p^2}\). It is nonzero and \(y=z+z^{-1}\). Therefore

\[
 z^4+z^{-4}=y^4-4y^2+2=0,
 \qquad z^8=-1.
\]

As \(p\) is odd, \(z\) has exact order 16. Frobenius fixes the coefficients of its quadratic, so \(z^p\) is either \(z\) or \(z^{-1}\). Its order now forces \(p\equiv\pm1\pmod{16}\).

Conversely, if \(p\equiv1\pmod{16}\), choose an element \(z\) of order 16 in \(\mathbf F_p^\times\). If \(p\equiv-1\pmod{16}\), choose one in \(\mathbf F_{p^2}^\times\); then \(z^p=z^{-1}\). In both cases \(y=z+z^{-1}\) lies in \(\mathbf F_p\) and satisfies (13). This proves the claimed exact local criterion. Finite-field cyclicity is the only field fact beyond the quadratic extension and Frobenius.

There are infinitely many excluded primes even without invoking Dirichlet's theorem. Otherwise let \(Q\) be the product of all odd primes outside the subgroup \(\{1,15\}\) of \((\mathbf Z/16\mathbf Z)^\times\). CRT supplies a positive integer \(N\equiv3\pmod{16}\) and \(N\equiv1\pmod Q\). No prime divisor of \(N\) divides \(Q\); all its prime divisors would therefore lie in that subgroup. Their product must then be \(1\) or \(15\pmod{16}\), a contradiction. Removing the finitely many small primes still leaves infinitely many indices \(p-3\ge4\).

For \(n=p-1\), Wilson gives \(F\equiv-1\pmod p\), whence
\((2t^2-1)^2\equiv0\pmod p\). Thus \(t^2\equiv2^{-1}\pmod p\), so \((2/p)=1\), equivalently \(p\equiv1,7\pmod8\). Also \(p\mid m\), and the exact equation forces \(p^2\mid(p-1)!+1\). The latter is the Wilson-prime condition, not an assertion that \(p\) belongs to a complete known list. \(\square\)

## 7. A uniform support bound with an effective cutoff: proof of L1

For every prime \(p\mid t\), L3 gives

\[
 4v_p(t)\le2v_p(n!)\le\frac{2n}{p-1}.
\]

The inequality is deliberately weaker at 2; it remains valid there. Hence

\[
 t^4\le\left(\prod_{p\mid t}p^{2/(p-1)}\right)^n. \tag{14}
\]

The function \(x\mapsto\log x/(x-1)\) strictly decreases for \(x>1\): its derivative has numerator \(1-1/x-\log x<0\), as follows by integrating \(1/u>1/x\) on \([1,x)\). Therefore the right-hand base in (14), when the support size is bounded, is maximized by the smallest allowable primes.

Let \(C(S)=\prod_{p\in S}p^{2/(p-1)}\). Appendix C proves, with rational arithmetic and two independent methods,

| Allowed support | Maximizing finite set \(S\) | Certified inequality |
|---|---|---|
| At most 24 primes | First 24 primes, ending at 89 | \(C(S)<3678\) |
| At most 43 odd primes | First 43 odd primes, ending at 193 | \(C(S)<3678\) |
| At most 68 primes different from 2 and 3 | First 68 primes at least 5, ending at 349 | \(C(S)<3678\) |

The same program independently computes the integer factorial and its product-tree version and verifies

\[
 \left\lfloor\frac{10000!}{4\cdot3678^{10000}}\right\rfloor=543>1. \tag{15}
\]

Since \(10001>3678\), induction using the factor \((n+1)/3678>1\) proves
\(n!>4\cdot3678^n\) for every \(n\ge10000\). In any of the three support families, however, (1) and (14) imply

\[
 n!=4t^2(t^2-1)<4t^4<4\cdot3678^n,
\]

a contradiction. Appendices A and B classify the remaining finite interval, with only \((7,6)\). This proves L1.

These constants are effective certificates, not values extracted from an ineffective asymptotic. The negative controls in Appendix C show that adding the next smallest prime makes each corresponding product exceed 3678. This only records the limit of this chosen numerical certificate; it does not assert that the support bounds are optimal.

The dependence on the prime set is explicit. For any *fixed* number of central primes, (14) supplies a computable exponential upper bound, which the factorial eventually exceeds. If \(\omega(t)\) grows, the base in (14) grows too. The proof does not give a contradiction for unrestricted support. In particular, if odd \(t\) cannot contain 3 because \(e_3\) is odd or (5) fails at 3, the third line of (2) applies, but this still allows a large central support.

## 8. Exact experiments and their independence

All included programs use the Python standard library and were run with **Python 3.12.16**, without optimization flags that disable assertions. There are no floating-point decisions. Complete code, commands and output follow in the appendices.

### PRO-04-L9 — Finite classification

For every \(4\le n\le10000\), (1) holds exactly at \((n,t)=(7,6)\).

The computations supporting this statement are:

| Method | Exact range | Result and independence |
|---|---|---|
| Direct integer square roots | \(4\le n\le10000\) | Test \(n!+1\), then \((m+1)/2\); only \((7,6)\) |
| Trial-factor accumulation, literal stripped factorials, capacity, external quartic moduli | Same full range | Independently rejects every other index; no integer square-root decision for those rejections |
| Prime sieve, Legendre valuations, base-\(p\) digit units, deep central dyadic roots | Same full range | Same capacity survivors; (10) leaves only 7, without an external prime |
| Raw labelled allocation, no character screen | \(4\le n\le120\) | Exhaustive central subsets and both ordered odd dyadic allocations; only \((7,6)\) |

The first two methods in Appendix A compare their outcomes at **every index**. The third uses different prime, valuation and unit computations in Appendix B. It is not merely another evaluation of \(\sqrt{n!+1}\). The raw allocation check specifically tests preservation of the two outer labels.

The exact capacity survivors, after the sharp dyadic unit condition, are

\[
7,48,49,78,96,192,480,526,1162,1440,1920,2436.
\]

There are no odd-parity capacity survivors in this finite range. In the following table, \(k=E+2\) is the exponent of the strengthened modulus \(2^k=16M\), and \(\ell(x)=x.\mathrm{bit\_length}()\). The computations compare the integers themselves; differing bit lengths are merely compact certificates for the strict inequality.

| \(n\) | \(k\) | \(\ell(D)\) | \(\ell(\rho_{2^k})\) | Survives (10)? |
|---:|---:|---:|---:|---|
| 7 | 6 | 1 | 1 | Yes, \(d=1,t=6\) |
| 48 | 48 | 10 | 45 | No |
| 49 | 48 | 8 | 45 | No |
| 78 | 76 | 34 | 72 | No |
| 96 | 96 | 4 | 94 | No |
| 192 | 192 | 83 | 188 | No |
| 480 | 478 | 140 | 476 | No |
| 526 | 524 | 100 | 522 | No |
| 1162 | 1160 | 162 | 1157 | No |
| 1440 | 1438 | 130 | 1435 | No |
| 1920 | 1918 | 341 | 1915 | No |
| 2436 | 2434 | 124 | 2429 | No |

Appendix A independently rejects the eleven nonsolutions by listing primes \(q>n\) and checking every residue \(x\bmod q\) against \(4x^2(x^2-1)\equiv n!\pmod q\). A modulus need not be prime for such an exclusion, but the code additionally checks primality.

The digit-unit formula used in Appendix B is

\[
 U_p(n)\equiv(-1)^{e_p}\prod_i a_i!\pmod p,
 \qquad n=\sum_i a_ip^i. \tag{16}
\]

To prove it, split \(1,\ldots,n\) into the multiples of \(p\) and the units. Each full unit block contributes \((p-1)!\equiv-1\pmod p\); strip the multiples and repeat at \(\lfloor n/p\rfloor\). The accumulated sign exponent is \(e_p\), and the terminal partial blocks give the digit factorials. Only even \(e_p\) are retained, so the sign in the actual loop is 1. Appendix A instead divides the literal factorial by \(p^{e_p}\), independently checking the resulting capacity lists.

For binary root lifting, every root modulo \(2^j\) has exactly two possible lifts modulo \(2^{j+1}\); testing them both is exhaustive. Appendix B checks this implementation against direct square maps for all 2046 residue/modulus pairs with \(1\le j\le10\). This test includes nonsquare residues and the zero residue, although the mathematical application uses units only.

## 9. Comparison with the pinned base and primary literature

### Repository evidence actually consulted

The read-only GitHub connector retrieved the following at
`d3214ab3cca2a42008a472f947825ba8df06fa7b`: `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/P.md`, `INDEX.md`, `claims.sql`, all four requested starting points, the fuller `branches/A-arithmetic.md` and `branches/B-modular.md`, and the two referenced Pell/quartic Lean source files. The SQL dump was loaded into an in-memory SQLite database and relevant statements, statuses, dependencies and review records were inspected. No official records were modified.

| Closest base material | Recorded status at the pinned base | Relationship to this manuscript |
|---|---|---|
| A6.8–A6.9 | Formalized | Pell doubling and the quartic equivalence; English and source inspected, not rebuilt here |
| A6.19 | Heuristic | Unfiltered capacity already present |
| A6.20 | Heuristic, earlier scripts removed | Earlier finite upper-square scan; its status must not be silently promoted |
| B8.19–B8.22 | Residual CRT heuristic; finite comparison computed; dyadic check heuristic | Signed outer-block reconstruction and the same mod-8 necessary condition |
| B8.23–B8.25 | Derived, with recorded AI reviews | Fixed-band parity mass and eventual support at least \(n^{1-\epsilon}\); no numerical onset supplied |
| B8.28–B8.31 | Reconstruction derived, scalar helper formalized, scan computed, exceptional modulus formalized | Omitted-factor recovery from outer odd-exponent blocks; already implies the same finite classification through 10000 |
| B8.32 | Derived, with recorded AI review | Exactly (5), then a two-prime second moment and \(O_\epsilon(X^{11/12+\epsilon})\) upper-square count |
| T4, `T-simultaneous-smooth-depth.md` | Individual claims have distinct derived/computed/conditional statuses | Simultaneous depths for bounded supporting sets; it explicitly retains the difficulty of growing support |

The distinction in L7 is the character-filtered capacity and the **selected central dyadic block**, with the common omitted integer constrained modulo \(2^{E+2}\). B8.28 instead uses the product of unfiltered even blocks and remainders at outer odd-exponent blocks. Both are instances of combining congruences with a height budget; neither proves eventual nonexistence of the resulting small representative. The finite range and the ingredients of (5), (8) and the mod-8 screen are not presented as new.

The assignment also supplies an independent comparison count
\(O_\epsilon((\log X)^{11/4+\epsilon})\) for solutions with either neighboring factor square. Its proof was not supplied or reconstructed here. It is treated only as the requested comparison target. No main deduction depends on it. L1, L2 and L7 concern individual solutions or explicit families; they are not improvements to that counting exponent. Even a proven polylogarithmic count would permit an infinite sufficiently sparse sequence.

### Published comparisons and applicability limits

**Berend–Harmse [BH06].** Their Theorem 5.2(a), p. 1753, requires a repeated-factor degree share exceeding \(\lambda_2=0.8431\). For \(4X^2(X-1)(X+1)\), the relevant share is \(2/4=1/2\). Their Theorem 5.4(iii), p. 1759, conditional on their exponent-equidistribution Conjecture 5.1, still requires a strict share exceeding \(1/2\). Thus this polynomial lies at the boundary even in that idealized mass comparison. These theorems do not give finiteness here; this is a scope check, not a proof that every analytic refinement fails.

**Makki Naciri [MN25].** Theorem 1(ii), p. 2, proves finiteness when a Brown neighbor \(m-1\) or \(m+1\) has bounded distinct prime support. Since \(m+1=2t^2\), bounded \(\omega(t)\) belongs to that established setting. L1 gives explicit thresholds and an effective classification of the stated support families from elementary inequalities and an included finite certificate. It makes no priority claim about bounded-support finiteness. Naciri's result does not bound the support of every potential \(t\).

**Stewart [Ste24].** Theorem 1 and equation (4), pp. 1–2 of the author manuscript, give diverging smooth-number gaps when the smoothness bound is
\(o(\log_2 x\,\log_3 x/\log_4 x)\), with iterated logarithms. A hypothetical sequence in (1) has \(\log t\sim\tfrac14n\log n\), hence \(n\sim4\log t/\log\log t\). This is far outside that unconditional regime. His stronger \(o(\log x)\) regime, Theorem 2, assumes abc; it would cover the present smoothness scale but cannot supply an unconditional conclusion.

**Najman [Naj11].** Section 2, pp. 2–3 of the author manuscript, describes the Pell/primitive-divisor algorithm for fixed smoothness ceiling. Its finite list of squarefree Pell coefficients and index bound depend on that ceiling. In (1) the ceiling is \(n\), so fixed-support finiteness cannot be used with a uniform constant without proving additional estimates.

**Garaev–Luca–Shparlinski [GLS04].** Section 2, especially the proof of Theorem 1, is the primary character-sum source cited by B8.32. The averaged argument there and the base's adaptation are not used in L1–L9; no average-over-\(n\) statement is converted into an exclusion of a particular exceptional index.

### Primary references

* **[BH06]** Daniel Berend and Jørgen E. Harmse (2006), *On polynomial-factorial Diophantine equations*, Transactions of the American Mathematical Society **358**(4), 1741–1779. DOI: [10.1090/S0002-9947-05-03780-3](https://doi.org/10.1090/S0002-9947-05-03780-3). Theorems 5.2(a), 5.4(iii), pp. 1753, 1759. [Original article PDF in an accessible mirror](https://scispace.com/pdf/on-polynomial-factorial-diophantine-equations-3tdp9mkzz2.pdf). The AMS PDF endpoint did not open in this session; the full article in the mirror did.
* **[MN25]** Abderrahim Makki Naciri (2025), *On the Brocard–Ramanujan equation with 7-free integers and prime powers*, Integers **25**, A71, 8 pp. DOI: [10.5281/zenodo.16881781](https://doi.org/10.5281/zenodo.16881781). Theorem 1, p. 2. [Journal PDF](https://math.colgate.edu/~integers/z71/z71.pdf).
* **[Ste24]** C. L. Stewart (2024), *On sequences of integers with small prime factors*, Acta Arithmetica **214**, 473–480. DOI: [10.4064/aa230804-2-9](https://doi.org/10.4064/aa230804-2-9); [arXiv:2308.02444](https://arxiv.org/abs/2308.02444). Theorems 1–2 and equations (4)–(5). [Author PDF](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/on_sequences-2.pdf).
* **[Naj11]** Filip Najman (2011), *Large strings of consecutive smooth integers*, Archiv der Mathematik **97**, 319–324. DOI: [10.1007/s00013-011-0301-y](https://doi.org/10.1007/s00013-011-0301-y); [arXiv:1108.3710](https://arxiv.org/abs/1108.3710). Section 2. [Author PDF](https://web.math.pmf.unizg.hr/~fnajman/cs.pdf).
* **[GLS04]** Moubariz Z. Garaev, Florian Luca and Igor E. Shparlinski (2004), *Character sums and congruences with n!*, [arXiv:math/0403422](https://arxiv.org/abs/math/0403422). Section 2, proof of Theorem 1, pp. 4–5 of the arXiv version.

These sources were opened. No inaccessible lead is used as a theorem. The source URLs and repository statuses are comparisons, not dependencies of the elementary main proof.

## 10. Failed routes, hostile review, and the remaining lemma

### Routes pursued and their first unresolved step

1. **Independent local roots.** L5 proves that factorial-supported congruences cannot by themselves exclude the odd branch for any \(n\ge8\). A further free prime-adic digit has no contradiction to find. Global support, height, or an external prime is essential.
2. **Pell descent.** Write \(F=Ds^2\) with \(D\) squarefree. From (1), \(t^2-1=Du^2\), \(s=2tu\), and
   \[
   m+s\sqrt D=(t+u\sqrt D)^2.
   \]
   Thus the square upper neighbor is an integral-coordinate Pell square. The smaller unit does not have a factorial coefficient prescribed by a smaller index; \(u=s/(2t)\) is not known to be such a coefficient. There is no descent in Brown indices. No assertion about half-integral maximal-order generators is needed.
3. **Fixed smooth support or fixed curves.** Størmer/Pell and integral-point theorems give finite sets for fixed data. Here the prime set, squarefree coefficients, conductors and heights grow with \(n\). No uniform theorem at the required scale was obtained. Merely saying that every fixed set gives finitely many points is a quantifier error.
4. **First-order valuation mass.** The repeated factor occupies exactly half the polynomial degree. A parity-mass estimate with main term one half can imply near saturation, as in B8.25, but it does not provide a strict capacity deficit at every index. Subleading mass, signs, or exact residues must still be controlled.
5. **Ordinary abc.** For \((t^2-1)+1=t^2\), ordinary abc bounds \(t^2\) by a constant times a fixed power of the radical of \(t(t^2-1)\). This radical is supported on primes at most \(n\), with logarithm \(O(n)\); (1) has \(\log t\sim n\log n/4\). Hence abc implies finiteness, consistently with the base. Its unspecified constant supplies no numerical threshold or classification. This conditional argument is not used in the main results. GRH and the project's announced December 2026 hypotheses are also unused.

### Hostile self-review

| Objection | Resolution or remaining limitation |
|---|---|
| The character condition might already be B8.32. | It is; no improvement is claimed for (5) itself. The additional condition is on the common bounded omitted integer. |
| A Hensel root might be mistaken for an integer solution. | L4–L5 explicitly leave out global support and height; they prove a limitation of that strategy. |
| The two outer factors might have been merged prematurely. | L3 enumerates them separately; (11) retains the heavy side; the raw allocation check independently exercises both odd modes. |
| A partial prime power might be omitted. | Unitary divisibility is proved before using \(B_p>D\) in L8. |
| A binary factor of two might be lost. | The even modulus is \(16\cdot2^{2h}=2^{E+2}\); the odd labelled modulus is \(2^{E-2}\). The \(h=1\) case and both false-candidate examples are checked. |
| The fourth-root bound might use a non-strict inequality. | Formula (9) uses \(4C^4-1\); nested integer square roots give the exact floor fourth root. |
| A finite scan might be counted twice as independent. | The direct square roots, literal prime-block/modulus method, and digit-unit/dyadic method have distinct rejection mechanisms. Only the stated finite ranges are cross-checked. |
| The support classification might extrapolate the finite scan. | Its tail uses (14)–(15) and induction; the scan is used only below the explicit cutoff. |
| A published or formalized base status might be inherited as a fresh build. | No base Lean build or axiom audit was performed here. The labels in Section 9 are recorded metadata only. |
| The arbitrary-\(t\) identity might refute a purported size contradiction. | All genuine controls survive. The support theorem uses factorial valuations and factorial growth, not adjacency alone. |

The strongest unresolved objection is straightforward: **there is no uniform estimate separating the least permissible omitted-factor residue from its budget.** An exceptional index might have both sufficient eligible mass and a small residue satisfying all the displayed conditions. Neither the finite results nor the counting comparison rules this out.

### Next precise target

For each \(n\), form \(V_n\) from (7). For odd parity, apply capacity and (11). For even parity, apply L4, capacity and (10). Add (12) for every forced odd central block, combine all congruences on the same \(d\), and finally require \(d\) to be a unitary divisor of \(V_n\).

The next lemma to test is: **is this necessary-condition set empty for every sufficiently large \(n\)?** A proof with a stated onset would yield an effective tail exclusion; a proof without an onset would give finiteness only. A surviving nonsolution would disprove that proposed sufficient exclusion mechanism and should be retained as a counterexample rather than hidden by testing the original equation. The present work establishes no answer to this lemma. Testing (12) together with the signed odd condition is the next computational step; it was not run here.

## 11. Provenance, repository access, and handoff

| Item | Actual observation |
|---|---|
| Assignment | PRO-04 |
| Requested manuscript path | `docs/research/2026-12-12-pro-04-square-neighbor.md` |
| Authorized branch | `research/pro-04-square-neighbor` |
| Repository | [glorpware/brocard-problem](https://github.com/glorpware/brocard-problem) |
| Pinned base | `d3214ab3cca2a42008a472f947825ba8df06fa7b` |
| Observed live main | `d3214ab3cca2a42008a472f947825ba8df06fa7b`, read again through the GitHub ref endpoint on 12 December 2026 |
| Base relationship | Observed main equals the base, so ancestry is immediate from equality |
| Access | GitHub connector read/write access verified; local standalone manuscript and reproduction programs, without a full checkout |
| Remote write authorization | The owner explicitly requested a checkpoint commit and push, continued research, a second commit and push, and a pull request |
| Initial branch check | Exact ref absent (API 404), with repository and main ref accessible; specified report path absent at the pinned base |
| Delivery sequence | This revision records the existing research checkpoint. Further research and final remote readback will be recorded in the continuation revision and handoff. |
| Commit model ID | `gpt-6-astra-pro`, explicitly supplied by the owner; no inference from prior repository attribution |
| Git identity | Pinned base author and committer: `glorpy <glorpware@proton.me>`. Local Git identity differs and was not changed; connector-created commit metadata must be checked before branch publication. |
| Restored manuscript | Original saved report SHA-256 `5d1d8c4a7ef1f4cc57dafc9d1bac4f1bf1c260e8d0fde2268556ec8a15a374a7`, 61720 bytes; restored bytes checked before this provenance update |
| Workspace rules | Repository `AGENTS.md` read again. Its referenced `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` remain absent. The launching user instructions and subsequent authorization were followed. |
| Project checker | `python3 -I scripts/check.py` unavailable without the full checkout and project package. No consistency pass is claimed. |
| Owner workspace checker | `python3 tools/check.py` unavailable; no owner workspace was present |
| Mathematical computation | Exact Python programs in Appendices A–D completed in the initial research phase; their complete sources and recorded outcomes are preserved below |
| Lean | No new Lean source supplied; no pinned Lean build or axiom audit run; no formal-verification claim |
| Integration scope | Only this report is proposed as a tracked change. No official claim IDs, database, digest, shared index or Lean registration changed; temporary labels remain for the integrator. |

The first delivery was a standalone manuscript without remote authorization. The subsequent owner instruction authorizes the branch and pull request. The initial mathematical results and their recorded experiments are unchanged at this checkpoint.

## 12. Reproduction instructions

Save each complete Python block below under the indicated filename in a new directory and run the exact command printed with it. All data needed by the experiments are embedded. The scripts use assertions, so do not pass `-O` or `-OO`. They need no repository access, network, third-party packages, or software installation.

Appendix A gives the independent full-range classification and labelled allocation check. Appendix B gives the alternative pointwise dyadic certificate. Appendix C supplies both exact support-constant certificates and the explicit factorial cutoff. Appendix D checks the prime-offset congruences and the two false-candidate examples. The displayed outputs are from completed runs, not forecasts.


## Appendix A. Independent finite classification and labelled allocation

Range: every integer 4 through 10000 inclusive for both main methods; raw labelled allocation through 120; genuine nonfactorial controls for every integer t from 2 through 100. The table of external moduli is a supplied certificate, not an unbounded search. Every certificate is verified from its definition.

Save as `pro04_verification.py`. Portable command:

```bash
python3 -I pro04_verification.py
```

Command executed in this session: `python3 -I pro04_work/experiments/pro04_verification.py`. Exit status: **0**. Source SHA-256: `8878c323326bccb5572d6bb2a3ac9989e05aa73633a337c098b2d52b879e8506`.

```python
#!/usr/bin/env python3
"""Exact independent checks for PRO-04; Python standard library only."""
from math import factorial, isqrt
import argparse


def prime_factors(x):
    out = {}
    p = 2
    while p*p <= x:
        while x % p == 0:
            out[p] = out.get(p, 0) + 1
            x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def direct(F):
    m = isqrt(F + 1)
    if m*m != F + 1 or m % 2 == 0:
        return []
    u = (m + 1)//2
    t = isqrt(u)
    return [t] if t >= 2 and t*t == u else []


def allocation(fac, screened=False):
    """Exhaust all central subsets; assign each remaining block to its only
    admissible labelled outer neighbor. No square-root computation is used.
    Return t plus full (prime:label) certificates, with '-' and '+' distinct.
    """
    F = 1
    for p, e in fac.items():
        F *= p**e
    E = fac.get(2, 0)
    odd = [(p, e) for p, e in sorted(fac.items()) if p != 2]
    eligible = [(p, e) for p, e in odd if e % 2 == 0]
    if screened:
        eligible = [(p, e) for p, e in eligible
                    if pow((-F//(p**e)) % p, (p-1)//2, p) == 1]
    modes = []
    if E >= 4 and E % 2 == 0:
        modes.append((2**((E-2)//2), 0, 0))
    if E >= 5:
        modes.extend([(1, 1, E-3), (1, E-3, 1)])
    answers = []
    for t2, a, b in modes:
        # Every eligible central prime is included with its full half-block
        # or excluded; all other odd blocks are forced into an outer factor.
        for mask in range(1 << len(eligible)):
            t = t2
            central = set()
            for i, (p, e) in enumerate(eligible):
                if mask >> i & 1:
                    t *= p**(e//2)
                    central.add(p)
            if t < 2:
                continue
            L, R = 2**a, 2**b
            labels = {}
            for p, e in odd:
                if p in central:
                    labels[p] = '0'
                elif (t-1) % (p**e) == 0:
                    L *= p**e
                    labels[p] = '-'
                elif (t+1) % (p**e) == 0:
                    R *= p**e
                    labels[p] = '+'
                else:
                    break
            else:
                if L == t-1 and R == t+1:
                    answers.append((t, a, b, tuple(sorted(labels.items()))))
    return sorted(answers)


def capacity(fac, screened):
    """The maximum possible central product, separately for both parities.
    Return whether capacity alone leaves each parity unexcluded.
    """
    F = 1
    for p,e in fac.items():
        F *= p**e
    C = 1
    for p,e in fac.items():
        if p == 2 or e % 2:
            continue
        if not screened or pow((-F//(p**e)) % p, (p-1)//2, p) == 1:
            C *= p**(e//2)
    E = fac.get(2, 0)
    odd = E >= 5 and 4*C*C*(C*C-1) >= F
    D = C * 2**((E-2)//2) if E >= 4 and E % 2 == 0 else 0
    even = D >= 2 and 4*D*D*(D*D-1) >= F
    return odd, even



def sharp_capacity(F, fac):
    odd, even = capacity(fac, True)
    E = fac.get(2, 0)
    if even:
        even = (F >> E) % 8 == (3 if E == 4 else 7)
    return odd, even


def main():
    cert = {48:53, 49:59, 78:83, 96:107, 192:223, 480:487,
            526:557, 1162:1163, 1440:1453, 1920:1931, 2436:2437}
    F = 1
    fac = {}
    direct_hits, sieve_hits, allocation_hits = [], [], []
    cap_survivors, odd_survivors, cert_rows = [], [], []
    cert7 = None
    known_upper = []
    for n in range(1, 10001):
        F *= n
        for p,e in prime_factors(n).items():
            fac[p] = fac.get(p, 0) + e
        if n < 4:
            continue
        d = direct(F)
        direct_hits.extend((n,t) for t in d)
        if n in (4,5,7):
            m = isqrt(F+1)
            assert m*m == F+1
            known_upper.append((n,m,(m+1)//2))
        odd,even = sharp_capacity(F,fac)
        b = []
        if odd:
            odd_survivors.append(n)
        if odd or even:
            cap_survivors.append(n)
            if n == 7:
                assert F == 4*6*6*(6*6-1)
                b = [6]
            else:
                assert n in cert, ('missing certificate',n)
                q = cert[n]
                # Any modulus is sufficient, but also check primality.
                assert all(q % k for k in range(2,isqrt(q)+1))
                r = F % q
                assert all(4*x*x*(x*x-1) % q != r for x in range(q))
                cert_rows.append((n,q,r))
        sieve_hits.extend((n,t) for t in b)
        assert b == d, ('independent methods disagree',n,b,d)
        if n <= 120:
            a = allocation(fac)
            aa = [row[0] for row in a]
            assert aa == d, ('allocation disagrees',n,aa,d)
            allocation_hits.extend((n,t) for t in aa)
            if n == 7:
                cert7 = a
    assert set(cert) == {n for n,_,_ in cert_rows}
    for t in range(2,101):
        G = 4*t*t*(t*t-1)
        gf = prime_factors(G)
        assert direct(G) == [t]
        assert [x[0] for x in allocation(gf)] == [t]
        assert [x[0] for x in allocation(gf,True)] == [t]
        odd,even = sharp_capacity(G,gf)
        assert odd if t % 2 else even
    print('direct range: 4..10000; hits:',direct_hits)
    print('capacity+modulus range: 4..10000; hits:',sieve_hits)
    print('capacity survivors:',cap_survivors)
    print('odd-t capacity survivors:',odd_survivors)
    print('modular certificates (n,q,n! mod q):',cert_rows)
    print('raw labelled allocation range: 4..120; hits:',allocation_hits)
    print('n=7 allocation certificate:',cert7)
    print('known Brown upper factors (n,m,(m+1)/2):',known_upper)
    print('arbitrary-F controls: t=2..100: passed')
    print('All checks passed; no assertion concerns n>10000.')

if __name__ == '__main__':
    main()
```

Recorded standard output:

```text
direct range: 4..10000; hits: [(7, 6)]
capacity+modulus range: 4..10000; hits: [(7, 6)]
capacity survivors: [7, 48, 49, 78, 96, 192, 480, 526, 1162, 1440, 1920, 2436]
odd-t capacity survivors: []
modular certificates (n,q,n! mod q): [(48, 53, 11), (49, 59, 2), (78, 83, 38), (96, 107, 53), (192, 223, 207), (480, 487, 232), (526, 557, 109), (1162, 1163, 1162), (1440, 1453, 1173), (1920, 1931, 1186), (2436, 2437, 2436)]
raw labelled allocation range: 4..120; hits: [(7, 6)]
n=7 allocation certificate: [(6, 0, 0, ((3, '0'), (5, '-'), (7, '+')))]
known Brown upper factors (n,m,(m+1)/2): [(4, 5, 3), (5, 11, 6), (7, 71, 36)]
arbitrary-F controls: t=2..100: passed
All checks passed; no assertion concerns n>10000.
```

## Appendix B. Digit units and the central dyadic omitted-factor certificate

Range: every integer 4 through 10000 inclusive. Additional checks exhaust all residues modulo powers of two from 2 through 1024, and genuine nonfactorial controls t=2 through 100. The odd controls also verify the two exact labelled classes. The unrun forced-odd-prime CRT extension in L8 is not part of this program.

Save as `pro04_local_certificate.py`. Portable command:

```bash
python3 -I pro04_local_certificate.py
```

Command executed in this session: `python3 -I pro04_work/local/pro04_local_certificate.py`. Exit status: **0**. Source SHA-256: `1a90ade92435a50d4a33c506eb74834d7b04d68deb11840dcf8bff3e2ef8c64f`.

```python
#!/usr/bin/env python3
"""Exact PRO-04 character capacity and central-dyadic omission certificate."""
from math import isqrt

LIMIT = 10000

def primes_up_to(n):
    mark = bytearray(b'\x01') * (n + 1)
    mark[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if mark[p]:
            mark[p*p:n+1:p] = b'\x00' * ((n-p*p)//p + 1)
    return [p for p in range(2, n+1) if mark[p]]

def roots_mod_2(a, k):
    roots = [r for r in (0, 1) if (r*r-a) % 2 == 0]
    for j in range(1, k):
        mod = 1 << (j+1)
        roots = [r+(b << j) for r in roots for b in (0, 1)
                 if ((r+(b << j))**2-a) % mod == 0]
    return sorted(roots)

def capacity(F, C):
    return 4*C*C*(C*C-1) >= F

def even_allowed(E, U):
    if E < 4 or E % 2:
        return False
    return U % 8 == (3 if E == 4 else 7)

def omission(F, E, V):
    h = (E-2)//2
    C = (1 << h)*V
    D = isqrt(isqrt((4*C**4-1)//F))
    M = 1 << (2*h)
    U = F >> E
    modulus = 16*M
    a = (-V*V*pow(U-M, -1, modulus)) % modulus
    roots = roots_mod_2(a, 2*h+4)
    r = min(roots) if roots else None
    return r is not None and r <= D, D, r, a

primes = primes_up_to(LIMIT)
digit_fact = {}
for p in primes[1:]:
    row = [1]*p
    for a in range(1, p):
        row[a] = row[a-1]*a % p
    digit_fact[p] = row
F = 1
odd_survivors, even_survivors, final_survivors = [], [], []
rows = []
for n in range(1, LIMIT+1):
    F *= n
    if n < 4:
        continue
    E = n-n.bit_count()
    V = 1
    for p in primes[1:]:
        if p > n:
            break
        q, e, unit = n, 0, 1
        while q:
            unit = unit*digit_fact[p][q % p] % p
            q //= p
            e += q
        # General unit formula has (-1)^e; here e must be even.
        if e % 2 == 0 and pow((-unit) % p, (p-1)//2, p) == 1:
            V *= p**(e//2)
    if E >= 5 and capacity(F, V):
        odd_survivors.append(n)
    if even_allowed(E, F >> E) and capacity(F, (1 << ((E-2)//2))*V):
        even_survivors.append(n)
        keep, D, r, _ = omission(F, E, V)
        rows.append((n, E+2, D.bit_length(), r.bit_length(), keep))
        if keep:
            final_survivors.append(n)
print('range:', (4, LIMIT))
print('odd capacity survivors:', odd_survivors)
print('even capacity survivors:', even_survivors)
print('n, modulus exponent, D bits, minimum root bits, passes:')
for row in rows:
    print(row)
print('even omission survivors:', final_survivors)
assert odd_survivors == [] and final_survivors == [7]

# Independent exhaustive square maps validate every residue for k=1..10.
root_checks = 0
for k in range(1, 11):
    M = 1 << k
    brute = [[] for _ in range(M)]
    for x in range(M):
        brute[x*x % M].append(x)
    for a in range(M):
        assert roots_mod_2(a, k) == brute[a]
        root_checks += 1
print('exhaustive root checks, k=1..10:', root_checks)

# Nonfactorial controls; direct trial stripping independently obtains all units.
control_count = even_controls = 0
for t in range(2, 101):
    G = 4*t*t*(t*t-1)
    rest, factors = G, {}
    for p in primes:
        if p*p > rest:
            break
        if rest % p == 0:
            e = 0
            while rest % p == 0:
                rest //= p
                e += 1
            factors[p] = e
    if rest > 1:
        factors[rest] = 1
    E, V = factors[2], 1
    for p, e in factors.items():
        if p != 2 and e % 2 == 0 and pow(-(G//p**e) % p, (p-1)//2, p) == 1:
            V *= p**(e//2)
    if t % 2:
        assert E >= 5 and V % t == 0 and capacity(G, V)
        d = V//t
        M = 1 << (E-2)
        labels = {((1 << (E-3))+V) % M, ((1 << (E-3))-V) % M}
        assert d % M in labels
    else:
        assert even_allowed(E, G >> E)
        C = (1 << ((E-2)//2))*V
        assert C % t == 0 and capacity(G, C)
        keep, D, _, a = omission(G, E, V)
        d = C//t
        assert keep and d <= D and d*d % (1 << (E+2)) == a
        even_controls += 1
    control_count += 1
print('arbitrary-t controls t=2..100:', control_count, 'passed;', even_controls, 'even')
```

Recorded standard output:

```text
range: (4, 10000)
odd capacity survivors: []
even capacity survivors: [7, 48, 49, 78, 96, 192, 480, 526, 1162, 1440, 1920, 2436]
n, modulus exponent, D bits, minimum root bits, passes:
(7, 6, 1, 1, True)
(48, 48, 10, 45, False)
(49, 48, 8, 45, False)
(78, 76, 34, 72, False)
(96, 96, 4, 94, False)
(192, 192, 83, 188, False)
(480, 478, 140, 476, False)
(526, 524, 100, 522, False)
(1162, 1160, 162, 1157, False)
(1440, 1438, 130, 1435, False)
(1920, 1918, 341, 1915, False)
(2436, 2434, 124, 2429, False)
even omission survivors: [7]
exhaustive root checks, k=1..10: 2046
arbitrary-t controls t=2..100: 99 passed; 50 even
```

## Appendix C. Two exact proofs of the support constants and cutoff

The root method bounds each factor by rational endpoints with denominator 1000000. Its integer inequalities certify those endpoints without evaluating an irrational root.

The independent logarithm method uses, for 0 <= z <= 1/3,

\[
 \log\frac{1+z}{1-z}=2\sum_{j=0}^{23}\frac{z^{2j+1}}{2j+1}+R,
 \qquad 0\le R\le\frac{2z^{49}}{49(1-z^2)}.
\]

This follows by integrating the geometric series and bounding the remaining positive terms by a geometric tail. Range reduction writes an integer x as 2^k times a number in [1,2), so this formula also bounds log(x) and log(2). All endpoints are exact fractions. The next support size in each allowed prime set is checked as a negative control. The finite equation classification itself is deliberately not repeated in this program.

Save as `support_certificate.py`. Portable command:

```bash
python3 -I support_certificate.py
```

Command executed in this session: `python3 -I pro04_work/pell/support_certificate.py`. Exit status: **0**. Source SHA-256: `2ac9793e096f624c4936a7d1361332255098cc32afc96c74e5c51267b32f517b`.

```python
#!/usr/bin/env python3
"""Exact certificates for PRO-04 support-family exclusions.

Run: python3 -I support_certificate.py
No third-party packages. All decisions use integers or fractions.
The separate finite classification 4 <= n <= 10000 is NOT done here.
"""

from fractions import Fraction
from math import factorial, isqrt

N = 10000
BOUND = 3678
DEN = 10**6


def primes_trial(limit):
    return [p for p in range(2, limit + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


def primes_sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p:limit+1:p] = b"\x00" * ((limit-p*p)//p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def root_bracket(p):
    """Return consecutive a-1,a bracketing DEN*p^(2/(p-1))."""
    target = p*p*DEN**(p-1)
    lo, hi = DEN, 4*DEN
    while lo < hi:
        middle = (lo + hi) // 2
        if middle**(p-1) >= target:
            hi = middle
        else:
            lo = middle + 1
    assert (lo-1)**(p-1) < target <= lo**(p-1)
    return Fraction(lo-1, DEN), Fraction(lo, DEN)


def root_product_bounds(primes):
    lower = upper = Fraction(1)
    for p in primes:
        a, b = root_bracket(p)
        lower *= a
        upper *= b
    return lower, upper


def unit_log_bounds(z, terms=24):
    """Bounds log((1+z)/(1-z)) by the positive atanh series."""
    assert 0 <= z <= Fraction(1, 3)
    low = Fraction(0)
    power = z
    for j in range(terms):
        low += 2*power/(2*j + 1)
        power *= z*z
    tail = 2*power/((2*terms+1)*(1-z*z))
    return low, low+tail


def log_bounds(integer):
    """Independent rational logarithm brackets by range reduction."""
    assert integer >= 1
    k = integer.bit_length()-1
    power_two = 1 << k
    z = Fraction(integer-power_two, integer+power_two)
    a, b = unit_log_bounds(z)
    a2, b2 = unit_log_bounds(Fraction(1, 3))
    return a+k*a2, b+k*b2


def log_product_bounds(primes):
    lower = upper = Fraction(0)
    for p in primes:
        a, b = log_bounds(p)
        lower += Fraction(2, p-1)*a
        upper += Fraction(2, p-1)*b
    return lower, upper


def product_tree(lo, hi):
    """Independent balanced multiplication for lo <= k <= hi."""
    if lo > hi:
        return 1
    if lo == hi:
        return lo
    middle = (lo+hi)//2
    return product_tree(lo, middle)*product_tree(middle+1, hi)


def main():
    primes_a = primes_trial(353)
    primes_b = primes_sieve(353)
    assert primes_a == primes_b
    cases = [
        ("all primes, 24", primes_a[:24], True),
        ("all primes, 25", primes_a[:25], False),
        ("odd primes, 43", primes_a[1:44], True),
        ("odd primes, 44", primes_a[1:45], False),
        ("primes >= 5, 68", primes_a[2:70], True),
        ("primes >= 5, 69", primes_a[2:71], False),
    ]
    blog_low, blog_high = log_bounds(BOUND)
    for label, ps, should_be_below in cases:
        root_low, root_high = root_product_bounds(ps)
        log_low, log_high = log_product_bounds(ps)
        if should_be_below:
            first = root_high < BOUND
            second = log_high < blog_low
            relation = "<"
        else:
            first = root_low > BOUND
            second = log_low > blog_high
            relation = ">"
        assert first and second
        print(f"C({label}) {relation} {BOUND}: root bounds={first}; log bounds={second}")
    first_factorial = factorial(N)
    second_factorial = product_tree(1, N)
    assert first_factorial == second_factorial
    threshold = 4*BOUND**N
    assert first_factorial > threshold
    print(f"{N}! > 4*{BOUND}^{N}: math.factorial=True; product tree=True")
    print("factorial ratio integer floor:", first_factorial//threshold)
    assert N+1 > BOUND
    print("induction multiplier 10001 > 3678: True")
    print("Requires separate cross-check of square-neighbor equation for 4 <= n <= 10000.")


if __name__ == "__main__":
    main()
```

Recorded standard output:

```text
C(all primes, 24) < 3678: root bounds=True; log bounds=True
C(all primes, 25) > 3678: root bounds=True; log bounds=True
C(odd primes, 43) < 3678: root bounds=True; log bounds=True
C(odd primes, 44) > 3678: root bounds=True; log bounds=True
C(primes >= 5, 68) < 3678: root bounds=True; log bounds=True
C(primes >= 5, 69) > 3678: root bounds=True; log bounds=True
10000! > 4*3678^10000: math.factorial=True; product tree=True
factorial ratio integer floor: 543
induction multiplier 10001 > 3678: True
Requires separate cross-check of square-neighbor equation for 4 <= n <= 10000.
```

## Appendix D. Prime-offset residues and two false-candidate controls

Range: every odd prime p with 3 <= p < 2000, using trial-division primality and exhaustive polynomial residue values. Both allowed and excluded residue classes occur. The polynomial checks include p=3 and p=5 as algebraic controls; the n=p-3 theorem itself is applied only at p>=7. The two fixed nonfactorial examples verify that the strengthened digits reject candidates accepted by the weaker necessary tests.

Save as `pro04_offset_controls.py`. Portable command:

```bash
python3 -I pro04_offset_controls.py
```

Command executed in this session: `python3 -I pro04_work/pro04_offset_controls.py`. Exit status: **0**. Source SHA-256: `c88941d5911eef43c57b1c5cdda59ad7fc94396b5673d3248a1a2115a685a2f8`.

```python
#!/usr/bin/env python3
"""Exact local-offset checks and false-candidate controls; standard library."""
from math import isqrt

count = accepts_one = accepts_three = 0
for p in range(3, 2000, 2):
    if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
        continue
    one = any((4*t*t*(t*t-1)+1) % p == 0 for t in range(p))
    three = any((y**4-4*y*y+2) % p == 0 for y in range(p))
    assert one == (p % 8 in (1, 7))
    assert three == (p % 16 in (1, 15))
    count += 1
    accepts_one += one
    accepts_three += three
print('odd primes 3 <= p < 2000 checked:', count)
print('p-1 local passes:', accepts_one)
print('p-3 local passes:', accepts_three)
print('All local criteria match exhaustive residues.')

# These inputs are not factorials. They test the strengthened information.
F, E, V = 1584, 4, 3
assert F == 2**4 * 3**2 * 11
assert pow(-(F//9) % 3, 1, 3) == 1
U, M, C = F >> E, 4, 6
D = isqrt(isqrt((4*C**4-1)//F))
assert U % 8 == 3 and D == 1
old = -V*V*pow(U, -1, M) % M
new = -V*V*pow(U-M, -1, 16*M) % (16*M)
roots = [r for r in range(16*M) if r*r % (16*M) == new]
assert old == 1 and new == 41 and roots == [13, 19, 45, 51]
assert 1 % M == old and min(roots) > D
print('F=1584: old residue=1 mod4; new residue=41 mod64; roots:', roots)

F, E, C = 50400, 5, 15
assert F == 2**5 * 3**2 * 5**2 * 7
assert pow(-(F//9) % 3, 1, 3) == 1
assert pow(-(F//25) % 5, 2, 5) == 1
D = isqrt(isqrt((4*C**4-1)//F))
H = 1 << (E-3)
old = {(C % H), (-C % H)}
new = {(H+C) % (2*H), (H-C) % (2*H)}
assert D == 1 and 1 in old and new == {3, 5} and 1 not in new
print('F=50400: budget=1; folded classes:', sorted(old),
      'mod4; exact classes:', sorted(new), 'mod8')
print('Both false-candidate controls rejected by the stronger conditions.')
```

Recorded standard output:

```text
odd primes 3 <= p < 2000 checked: 302
p-1 local passes: 146
p-3 local passes: 72
All local criteria match exhaustive residues.
F=1584: old residue=1 mod4; new residue=41 mod64; roots: [13, 19, 45, 51]
F=50400: budget=1; folded classes: [1, 3] mod4; exact classes: [3, 5] mod8
Both false-candidate controls rejected by the stronger conditions.
```

## Final check record

In the initial research phase, all four included programs were executed again after the mathematical review and exited with status 0. Their source blocks are byte-identical to the executed programs, apart from the Markdown fence delimiters. The Markdown contains no external data dependencies for its experiments. The mathematical statements remain candidate deductions pending independent review; code agreement is not a Lean proof. The repository and owner-workspace checkers, pinned Lean build and axiom audit were unavailable and were not claimed.
