# PRO-07 — Factorial digits, forbidden prefixes, and false zero runs

> **Imported AI manuscript.** [Sources and replay checks](2026-12-12-pro-sources.md)
> distinguish the supplied version and its hashes from this edited copy.
> Historical status labels belong to the author. Use the [claim index](../../INDEX.md) for project status.
> Sections 4, 6 and 10 clarify the step at four, complete prime powers and the lifts needed for a minimum.

**Date:** 12 December 2026.

**Status:** Unconditional elementary deductions with complete written proofs; one additional unconditional deduction from Yu's effective p-adic theorem; and finite exact computations checked by independent methods. All AI deductions are candidates pending independent mathematical review. No unconditional finiteness theorem or classification of Brown indices is obtained. No priority claim is made.

## 1. Strongest conclusion and its consequence for Brocard

The strongest new result is a restriction on how late a factorial root can retain one global sign across all its prime-power factors.

**Principal statement, PRO-07-L9.** For every integer \(t\ge1\), every integer \(k\ge16t!\), and \(j=k+t+1\), there is no integer \(r\) satisfying

\[
1<r<(j-1)!,\qquad r\equiv\pm1\pmod{k!},\qquad j!\mid r^2-1.
\]

Here either one of the two global residues \(+1,-1\) is permitted; mixed prime-power signs are outside this statement. Section 9 gives a complete elementary proof, including the factorial valuation estimate, Wilson congruences, an exact CRT expression, and the denominator obstruction at two and three. The explicit constant \(16t!\) is sufficient, not claimed sharp.

For a Brown solution, put \(H_n=\lfloor\sqrt{n!+1}\rfloor\), let \(h=h(n)\) be the first index with \(h!>H_n\), and let

\[
\kappa(m)=\max\{k\ge2:m\equiv1\text{ or }-1\pmod{k!}\}.
\]

For every hypothetical solution beyond the known three, \(t=h-\kappa(m)\) is positive and satisfies

\[
\kappa(m)<16t!,\qquad h<t+16t!.
\]

Thus every subclass with bounded \(h-\kappa(m)\) is effectively finite. Along any hypothetical sequence with \(h\to\infty\),

\[
h-\kappa(m)\ge(1-o(1))\frac{\log h}{\log\log h}.
\]

Combining the parameterized theorem with the exact finite checks below gives the complete classification of the subclass \(\kappa(m)\ge h(n)-3\): its solutions are precisely \((4,5),(5,11),(7,71)\). An unknown Brown root must therefore have left the global-sign prefixes at least four factorial levels before its terminal zero run. This does **not** classify arbitrary Brown roots, whose signs may have split much earlier.

The continuation also establishes the following narrower results:

| Result | Scope and status |
|---|---|
| Sharp one-level prefix exclusion | For \(1<r<h!\), \(r\equiv\pm1\bmod(h-1)!\), and \((h+1)!\mid r^2-1\), the complete list is \((h,r)=(3,5),(4,11),(4,19),(5,71)\). Elementary proof, PRO-07-L10. |
| Dyadic-neighbor class | The only Brown solution with \(m=2^a\pm1\), \(a\ge1\), is \((4,5)\). Elementary proof plus two-method small-case enumeration, PRO-07-L11. |
| Proper-divisor screen | The complete short-root set for \(\operatorname{lcm}(h(n)!,2^{v_2(n!)})\) is empty for every \(39\le n\le316\). Thirty exact interval certificates, each checked by two algorithms. |
| Long false factorial runs | The maximum over targets \(4\le n\le250\) is five zero digits, first attained at \(n=213\). Its final carry is even and its two next digits are nonzero. Two exact least-root methods and a stopping certificate establish the finite maximum. |
| Small odd parts | Yu's unconditional effective theorem implies that both odd parts of \(r-1,r+1\) eventually exceed every fixed power of \(h\) for any \(1<r<h!\) with \(h!\mid r^2-1\). This excludes specified families; no polynomial upper bound for Brown roots is assumed. |

The supplied height and lift facts are derived in Section 2 before they enter the proofs. These results do not prove unconditional finiteness of all Brown indices, do not produce a counterexample to the three-solution conjecture, and do not infer a numerical threshold from an ineffective theorem.

### A separate structural obstruction: infinite continuation

The initial investigation found that pruning to factorial roots that can continue indefinitely discards every Brown endpoint. That result remains essential to all subsequent experiments.

### PRO-07-L1 — Infinite continuation is exactly even carry

For every integer \(k\ge4\), let

\[
F_k=k!,\qquad
\mathcal R_k=\{r\in\mathbb Z:0\le r<F_k,\ r^2\equiv1\pmod{F_k}\},
\qquad c_k(r)=\frac{r^2-1}{F_k}.
\]

A state \(r\in\mathcal R_k\) is **infinitely extendible** if there are roots \(r_j\in\mathcal R_j\) for every \(j\ge k\), with \(r_k=r\) and \(r_{j+1}\equiv r_j\pmod{j!}\). The sequence need not be the residue sequence of one fixed ordinary integer.

Then:

1. The state is infinitely extendible **if and only if** \(c_k(r)\) is even.
2. If its carry is odd, it has no compatible root extension to the next even factorial index: to \(k+1\) if \(k\) is odd, and to \(k+2\) if \(k\) is even. This excludes every choice of intervening digits, not merely zero digits.
3. If \(r>1\) is infinitely extendible, then
   \[
   r\ge\left\lceil\sqrt{2k!+1}\right\rceil.
   \]
   The bound is attained at \(k=4,r=7\).
4. If \(n\ge4\) and \(n!+1=m^2\), the terminal state \(r_n=m\) has carry \(1\), is not infinitely extendible, and belongs to one of the two exceptional roots modulo \(2^{v_2(n!)}\):
   \[
   m\equiv 1+2^{v_2(n!)-1}
   \quad\text{or}\quad
   -1+2^{v_2(n!)-1}\pmod{2^{v_2(n!)}}.
   \]

The proof is given in Section 4 after the residue and carry rules have been derived. It uses no abc hypothesis, generalized Riemann hypothesis, announced theorem, asymptotic prime estimate, or unproved input.

This result changes how the proposed search must be implemented. A finite root can be valid through the desired Brown index although it cannot be continued to the next even index. Keeping only the ordinary roots \(+1,-1\) at the terminal power of two deletes all three known solutions. Infinite continuation is a stronger condition than the problem permits.

There are two further precise conclusions:

- **Exact zero-run characterization.** For a reachable positive-carry state at level \(h\), a zero run through level \(j\) exists exactly when \(j!/h!\) divides its carry. This gives effective valuation bounds and a lossless gcd compression for a fixed horizon, but the complete horizon condition remains equivalent to the original least-root problem.
- **A proved limitation of arguments for arbitrary nested moduli.** Section 7 constructs arbitrarily long false zero runs below the target square-root height for an explicit chain of nested moduli. It does not construct such an infinite family for successive factorials.

The initial experiments reconstruct all known solutions, compare complete root sets through \(59!\), and exhaust all bounded starting states for target indices \(4\le n\le100\). Their three-digit maximum is extended to a five-digit maximum through target 250 in Section 10. Section 11 develops the separate screen through 316. These ranges validate the deductions and implementation; they do not improve the established computational frontier for Brown indices.

## 2. Definitions and derivation of the supplied setup

A **Brown index** is a positive integer \(n\) for which \(n!+1=m^2\) for a positive integer \(m\). The values \(n=1,2,3\) give \(2,3,7\), respectively, and are not squares. Hence all subsequent Brown statements concern \(n\ge4\).

For a fixed target \(n\ge4\), define

\[
F=n!,\qquad H_n=\lfloor\sqrt{F+1}\rfloor,\qquad
h=h(n)=\min\{k\ge2:k!>H_n\}.
\]

Every height decision in the experiments uses the integer square root.

### PRO-07-L2 — Residues, digits, carry, and the height equivalence

For any positive integer \(m\), let \(r_k\) be its unique residue in \([0,k!)\). Since reduction from \((k+1)!\) to \(k!\) is compatible, there is a unique integer digit

\[
0\le d_k\le k,\qquad r_{k+1}=r_k+d_k k!.
\]

If \(r_k^2\equiv1\pmod{k!}\), expansion of the square gives

\[
\begin{aligned}
r_{k+1}^2-1
&=r_k^2-1+2d_k r_k k!+d_k^2(k!)^2\\
&=k!\bigl(c_k+2d_k r_k+d_k^2 k!\bigr).
\end{aligned}
\]

Consequently the child is a root modulo \((k+1)!\) precisely when

\[
k+1\mid c_k+2d_k r_k+d_k^2k!,
\]

and its carry then equals

\[
c_{k+1}=\frac{c_k+2d_k r_k+d_k^2k!}{k+1}.
\tag{2.1}
\]

Conversely every root modulo \((k+1)!\) reduces to a root modulo \(k!\) and has a unique such digit. Therefore literal digit lifting starting with the sole root \(r_2=1\) enumerates all roots at every later level. “Reachable” adds no hidden condition beyond membership in \(\mathcal R_k\).

Now \(H_n<n!\) for \(n\ge4\). If \(n\) is Brown, then \(H_n=m\). For every \(k\ge h\), one has \(k!>H_n=m\), so \(r_k=m\). Thus

\[
d_h=d_{h+1}=\cdots=d_{n-1}=0,\qquad
r_h=m,\qquad c_n=1.
\tag{2.2}
\]

Conversely, if

\[
1<r\le H_n,\qquad r^2\equiv1\pmod{n!},
\]

then

\[
0<r^2-1\le H_n^2-1\le n!.
\]

The only positive multiple of \(n!\) in that interval is \(n!\) itself. Hence \(r^2-1=n!\), and \(r=H_n=m\). This proves the claimed equivalence, including its endpoint.

The root \(r=1\) must be excluded: its carry is zero and it survives every height test that only asks for divisibility.

### The size of the high-digit region

For \(n\ge4\), \((n-1)!^2>n!+1\), since \((n-1)!\ge6>n\) at \(n=4\) and the difference only grows thereafter. More explicitly, \((n-1)!\ge n+2\) follows by induction from \(n=4\), and then
\((n-1)!((n-1)!-n)>1\). Hence \(h\le n-1\).

Also \((\lfloor n/2\rfloor!)^2<n!\), so \(\lfloor n/2\rfloor!\le H_n\) and

\[
\frac n2<h\le n-1.
\tag{2.3}
\]

The elementary lower bound shows that every prime introduced after level \(h\) occurs only to exponent one in \(n!\).

For scale, Stirling's formula gives

\[
h=\frac n2+\frac{n\log2}{2\log n}
  +O\!\left(\frac{n}{(\log n)^2}\right),
\qquad n\longrightarrow\infty.
\tag{2.4}
\]

Indeed \((h-1)!\le H_n<h!\) implies
\(\log h!=\tfrac12\log n!+O(\log n)\). Substituting
\(\log x!=x\log x-x+O(\log x)\) first gives \(h/n\to1/2\);
expanding about \(n/2\) then yields (2.4). The cited Stirling expansion is DLMF §5.11(i), equation (5.11.1) [E6]. This asymptotic is explanatory only: it supplies no numerical onset used in a proof. A Brown solution would require approximately \(n/2\) terminal zero digits.

## 3. Complete local classification

### PRO-07-L3 — Roots at prime powers

For an odd prime \(p\) and exponent \(a\ge1\),

\[
x^2\equiv1\pmod{p^a}\quad\Longleftrightarrow\quad
x\equiv1\ \text{or}\ -1\pmod{p^a}.
\]

The proof is that \(p^a\mid(x-1)(x+1)\), while the two factors have gcd dividing \(2\). Thus the entire odd prime power divides one factor.

At the prime two, the complete list is

\[
\begin{array}{c|c}
\text{modulus}&\text{root residues}\\ \hline
2&1\\
4&1,3\\
2^a,\ a\ge3&1,\ -1,\ 1+2^{a-1},\ -1+2^{a-1}.
\end{array}
\tag{3.1}
\]

For odd \(x\), exactly one of \(x-1,x+1\) has 2-adic valuation one. The other must have valuation at least \(a-1\). This gives \(x\equiv\pm1\pmod{2^{a-1}}\), and its two lifts for each sign give (3.1). Each displayed residue squares to one modulo \(2^a\).

Call the first two residues in the last row **ordinary** and the latter two **exceptional**. These adjectives describe finite residues, not their legitimacy: all four are required.

The Chinese remainder theorem now gives

\[
|\mathcal R_2|=1,\quad |\mathcal R_3|=2,\quad
|\mathcal R_k|=2^{\pi(k)+1}\quad(k\ge4).
\tag{3.2}
\]

For example,
\[
\mathcal R_4=\{1,5,7,11,13,17,19,23\}.
\]

### PRO-07-L4 — Every factorial step

Put \(q=k+1\), \(F_k=k!\), \(r=r_k\), and \(c=c_k\).
For \(k\ge2\), every lift is described by the following table. Congruences for digits mean representatives in \(0,\ldots,q-1\).

| Next index \(q\) | Allowed digits | Number of children |
|---|---|---:|
| An odd prime \(p\) | \(d\equiv r-1\) or \(r+1\pmod p\) | 2 |
| \(q=4\) | Every \(d=0,1,2,3\), for each of the two parent roots modulo \(6\) | 4 |
| Odd composite \(q\) | \(d\equiv-c(2r)^{-1}\pmod q\) | 1 |
| Even composite \(q\ge6\), \(c\) odd | None | 0 |
| Even composite \(q\ge6\), \(c\) even | \(d\equiv-(c/2)r^{-1}\pmod{q/2}\) | 2 |

In the last row the two digits differ by \(q/2\).

**Prime step.** Wilson's theorem gives \((p-1)!\equiv-1\pmod p\). It follows immediately by pairing inverse residues in the multiplicative group modulo \(p\), leaving only \(1,-1\). The parent carry relation implies \(c\equiv1-r^2\pmod p\). Therefore the lift numerator is congruent to

\[
1-r^2+2dr-d^2=1-(d-r)^2\pmod p.
\]

Its two zeros are exactly the stated digits. The new residue modulo \(p\) is \(r-d\), so the two choices introduce the two signs at the new prime. This proof includes \(p=3\).

**Composite step.** Every composite \(q\ne4\) divides \((q-1)!\).
If \(q=ab\) with distinct \(a,b\ge2\), those two factors occur in the factorial.
If the needed factorization is \(q=a^2\), with \(a\ge3\), the distinct factors \(a\) and \(2a<q\) have a product divisible by \(q\).
Thus the quadratic term in (2.1) vanishes modulo \(q\), leaving

\[
2rd\equiv-c\pmod q.
\tag{3.3}
\]

All prime divisors of \(q\) already divide \(F_k\), so \(\gcd(r,q)=1\).
The coefficient \(2r\) is invertible when \(q\) is odd and has gcd exactly two with \(q\) when \(q\) is even. This proves all composite rows.

**Exceptional step \(3!\to4!\).** The parents are \(r=1,c=0\) and \(r=5,c=4\).
Modulo four the numerator is

\[
c+2dr+6d^2\equiv c+2d(d+1)\equiv0.
\]

All four digits work for each parent. Applying the linear composite rule at \(q=4\) would be an error.

In particular, at every step, a **zero** digit is allowed exactly when \(q\mid c\). This is true even at the exceptional step and follows directly from (2.1).

### What the digits and carry remember

At an odd prime already present, the sign \(r\equiv\pm1\pmod p\) can never change under a lift. Whenever its exponent increases, the sign at the larger prime power is forced. At a new prime step, the digit selects its sign.

At an even composite step \(q\ge6\), a parent with a child must have even carry. Its two children have opposite carry parities. To see this, write one child residue as \(s\) and the other as \(s+q!/2\), with \(s<q!/2\). Their carries differ by

\[
\frac{(s+q!/2)^2-s^2}{q!}=s+\frac{q!}{4},
\]

which is odd because \(s\) is odd and \(8\mid q!\). Exactly one child is ordinary at the new full power of two.

Thus the state \((k,r,c)\) records the exact CRT residue together with an integer quotient that is determined by \(k,r\). The carry is not an additional independent arithmetic constraint. Its residue modulo the next index is useful because it supplies the next divisibility test without squaring a new large integer.

## 4. Proof and interpretation of infinite continuation

Let \(k\ge4\) and \(e=v_2(k!)\ge3\).
Since \(k!/2^e\) is odd,

\[
c_k(r)\text{ is odd}
\quad\Longleftrightarrow\quad
v_2(r^2-1)=e.
\tag{4.1}
\]

When \(r=1\), the carry is zero; (4.1) is read only on its nonzero side.
For an ordinary residue modulo \(2^e\), one factor \(r\pm1\) is divisible by \(2^e\) and the other by two, so the carry is even.
For an exceptional residue, those valuations are exactly \(e-1\) and one, so the carry is odd. This proves the parity classification.

If \(k\) is odd, the next index \(k+1\) is even composite, and an odd-carry parent has no child by (3.3). If \(k\) is even, the next step has odd index. Any existing child has the same carry parity as its parent, because the numerator in (2.1) has parity \(c\) and division is by an odd number. The following even index then has no child. This proves the finite obstruction in PRO-07-L1.

Conversely, suppose \(c_k(r)\) is even. Its residue at the full power of two is ordinary; choose that fixed sign in every higher power of two. At every odd prime \(p\le k\), choose the sign already prescribed by \(r\). At each prime \(p>k\), choose either sign, for example \(+1\). For every \(j\ge k\), CRT gives a unique root modulo \(j!\) with all these signs. These residues reduce compatibly and reduce to the prescribed \(r\) at level \(k\). Hence the state has an infinite continuation.

If \(r>1\), a positive even carry is at least two, and
\(r^2-1=c_k(r)k!\ge2k!\). This proves the height gap.
For \(k=4,r=7\), \(49-1=2\cdot24\), so the gap is sharp.

At a Brown solution, Section 2 gives the terminal representative \(m\) and carry one. Equation (4.1) then proves its exceptional 2-adic class and lack of infinite continuation. The proof of PRO-07-L1 is complete.

### Exactly where a Brown path becomes exceptional

It would be wrong to say that every state in a Brown terminal zero run is exceptional. For every \(4\le k\le n\), write \(m=r_k+u k!\). Then

\[
\frac{n!}{k!}-c_k
=\frac{m^2-r_k^2}{k!}
=2ur_k+u^2k!
\]

is even. Hence, at a Brown solution,

\[
c_k\equiv \frac{n!}{k!}\pmod2.
\tag{4.2}
\]

Its state is exceptional exactly when \(v_2(k!)=v_2(n!)\): only \(k=n\) if \(n\) is even, and \(k=n-1,n\) if \(n\) is odd, with \(k\ge4\) understood. Earlier states are infinitely extendible, although the particular continuation ending at the Brown solution eventually takes a child that is not.

For \(m=71,n=7\), the carries at levels \(5,6,7\) are \(42,7,1\). Thus the level-five state is infinitely extendible; the level-six and level-seven states are not.

### A compactness argument does not imply finiteness

Any infinite compatible trajectory that is eventually all zero digits has an eventually constant representative \(r\). Every sufficiently large factorial then divides the fixed integer \(r^2-1\), so \(r=1\); compatibility makes this the global \(+1\) trajectory.

This is not a uniform bound on the length of a finite zero run. Nor does PRO-07-L1 prove that there are only finitely many Brown indices. If infinitely many Brown endpoints existed, one could select a diagonal sequence of common finite prefixes, producing an infinite compatible path. At each fixed level the selected prefixes would eventually be ordinary at two; the exceptional choice could occur arbitrarily far along each moving endpoint. Infinite paths and arbitrarily deep terminating branches can coexist.

## 5. Zero runs: exact bounds, useful compression, and its limit

### PRO-07-L5 — Exact zero-run criterion

Fix \(h\ge2\) and a reachable state \(1<r<h!\). Put

\[
C=\frac{r^2-1}{h!}>0.
\]

For every \(j\ge h\), the following are equivalent:

1. The state has a compatible zero-digit run from level \(h\) through level \(j\).
2. \(j!\mid r^2-1\).
3. \(j!/h!\mid C\).

During such a run its representative remains \(r\) and

\[
c_j=\frac{C}{j!/h!}.
\tag{5.1}
\]

**Proof.** With digit zero, (2.1) divides the carry by the next index. Successive integral divisions are equivalent to divisibility by their product. Conversely, if the whole product divides \(C\), every prefix product divides it, so every intermediate division is integral. This also proves (5.1).

Define the finite last zero index

\[
J_h(C)=\max\{j\ge h:j!/h!\mid C\}.
\tag{5.2}
\]

It is finite because \(C>0\). Its exact value can be computed without enumerating new digits.

### Deterministic valuation bounds

For every prime \(p\), a run of length \(\ell=j-h\) satisfies

\[
v_p(j!)-v_p(h!)\le v_p(C).
\tag{5.3}
\]

Counting just the multiples of \(p\) among \(h+1,\ldots,h+\ell\), and writing \(a=h\bmod p\), gives

\[
\left\lfloor\frac{a+\ell}{p}\right\rfloor\le v_p(C),
\qquad
\ell\le p\bigl(v_p(C)+1\bigr)-a-1.
\tag{5.4}
\]

The exact factorial valuations give a stronger effective bound whenever higher powers occur. Legendre's formula
\[
v_p(j!)=\sum_{b\ge1}\left\lfloor j/p^b\right\rfloor
\]
follows by counting the multiples of each \(p^b\), so it needs no unproved input.

For two, writing \(b=v_2(C)\),

\[
\ell\le
\begin{cases}
2b+1,&h\text{ even},\\
2b,&h\text{ odd}.
\end{cases}
\tag{5.5}
\]

An odd carry thus permits at most one further zero digit, and none when the next index is even.
These are deterministic upper bounds for each supplied state. They are not uniform bounds on Brown candidates: at a Brown state \(C=n!/h!\), the necessary valuations are present by definition.

The size bound is similarly exact but insufficient:

\[
j!\le r^2-1<(h!)^2.
\tag{5.6}
\]

It does not contradict the Brown scale, since \(h!>H_n\) was chosen to make precisely this scale possible.

### A lossless gcd state for a fixed target

Fix \(n\ge h\), put \(T_h=n!/h!\), and retain

\[
Z_h=\gcd(C,T_h).
\tag{5.7}
\]

For every \(h\le j\le n\), because \(j!/h!\mid T_h\),

\[
j!/h!\mid C\quad\Longleftrightarrow\quad j!/h!\mid Z_h.
\]

After an allowed zero step \(q=k+1\), both \(C_k\) and \(T_k\) are divisible by \(q\), so

\[
Z_{k+1}=\gcd(C_k/q,T_k/q)=Z_k/q.
\tag{5.8}
\]

This compression discards all factors of the carry that cannot affect a zero run before \(n\). It is exact for zero digits; no claim is made that it suffices to update arbitrary nonzero digits without additional information.

At the Brown height, \(1<r\le H_n\) gives \(1\le C\le T_h\). Consequently

\[
Z_h=T_h
\quad\Longleftrightarrow\quad C=T_h
\quad\Longleftrightarrow\quad r^2-1=n!.
\tag{5.9}
\]

Thus lossless compression does not by itself prove exclusion. The case \(r=1\) is a particularly important control: \(\gcd(0,T_h)=T_h\), but its terminal carry remains zero. This is why the positive-carry condition must be retained.

### An explicit failure of a fixed residue summary

For the same target \(n=8\),
\[
H_8=200,\qquad h(8)=6.
\]
The two states
\[
(r,c)=(71,7),\qquad (199,55)
\]
are both reachable and lie below the height:
\[
71^2-1=7\cdot720,\qquad199^2-1=55\cdot720.
\]
Both have
\[
(r\bmod8,c\bmod8)=(7,7).
\]
Yet the zero digit to \(7!\) works for \(71\) and fails for \(199\), since \(7\mid7\) and \(7\nmid55\).

This is a counterexample to the specific proposed state \((k,n,r\bmod8,c\bmod8)\) as a complete zero-transition summary, even with the actual Brown-height restriction. It is not a theorem that every possible bounded summary fails.

### The upper boundary root must be treated separately

For \(r_k=k!-1\), direct calculation gives
\[
c_k=k!-2.
\]
The compatible global negative trajectory uses \(d_k=k\), since
\[
(k!-1)+k\,k!=(k+1)!-1.
\]

A zero digit would require \(k+1\mid k!-2\). For \(k\ge4\) this never happens. At a prime next index \(p\ge5\), Wilson gives the remainder \(-3\), which is nonzero modulo \(p\). At a composite next index \(q\ge6\), \(q\mid k!\), leaving remainder \(-2\), also nonzero.

The exception \(k=3\) is real: \(r_3=5\), \(c_3=4\), and the zero lift gives the Brown solution at \(n=4\). This root is not the constant \(+1\) trajectory.

## 6. Exact comparison with CRT, and a different carry truncation

### PRO-07-L6 — The full recurrence is a change of coordinates

For every \(n\ge2\), the following sets are in bijection:

- compatible digit trajectories from the root modulo \(2!\) through \(n!\);
- roots \(r_n\in\mathcal R_n\);
- choices of one local root at each full prime-power block \(p^{v_p(n!)}\), using all roots in (3.1).

The first bijection follows from unique reduction and the unique factorial digit. The second is CRT.
For a fixed target \(n\ge4\) and its height \(H_n\), the same bijections restricted to \(1<r_n\le H_n\) describe precisely the Brown solutions by PRO-07-L2.

There is therefore no independent exclusion hidden in the recurrence. To obtain one, a new bound must restrict the least representative for every surviving sign assignment, or a provably sufficient truncated collection of assignments. Counting typical digit strings does not handle a single exceptional representative.

### Translating the repository's pronic convention

The closest R3 work uses
\[
N_s=s!/4,\qquad a=(m-1)/2,\qquad
A_n=\left\lfloor\frac{\sqrt{n!+1}-1}{2}\right\rfloor
=\left\lfloor\frac{H_n-1}{2}\right\rfloor.
\]
For \(s\ge4\), all square roots are odd and
\[
s!\mid m^2-1\quad\Longleftrightarrow\quad N_s\mid a(a+1).
\]
But square-root residues \(m\bmod s!\) correspond to \(a\bmod2N_s\), whereas pronic residues are ordinarily recorded modulo \(N_s\). There are two representatives in the former description for each in the latter. Omitting that second representative can omit exceptional 2-adic roots.

Also, \(h!>H_n\) does not imply \(N_h>A_n\). The latter is roughly the stronger inequality \(h!>2H_n\).
R3's prime cutoff varies the set of complete prime-power blocks of a fixed factorial; PRO-07 varies the factorial index. The two cutoff parameters must not be identified.

### PRO-07-L7 — A bounded carry near the target

For any \(j\) with \(h(n)\le j\le n\), let
\[
T_j=n!/j!.
\]
Then all nontrivial bounded roots at level \(j\) are exactly
\[
\left\{r\in\mathbb Z:r>1,\ r^2=1+cj!\text{ for some integer }1\le c\le T_j\right\}.
\tag{6.1}
\]
The height and representative bounds are automatic: \(r^2\le n!+1\) gives \(r\le H_n<j!\).
Conversely every bounded root defines such a carry.

In particular, at \(j=n-1\), only \(1\le c\le n\) need be checked. The final zero digit works exactly when \(n\mid c\), and hence exactly when \(c=n\). This gives a finite exact screen with \(n\) integer square tests instead of a complete CRT enumeration at \((n-1)!\).

This is computationally useful but provides no uniform exclusion theorem. At \(j=n\), it reduces to the single test \(1+n!\) for being a square. Reversing the recurrence from \(c_n=1\) forces
\[
c_j=n!/j!\qquad(h\le j\le n),
\]
and recovering \(r\) then asks whether \(1+n!\) is a square. The missing argument has not disappeared.

## 7. A rigorous negative result for arbitrary nested moduli

### PRO-07-L8 — Arbitrarily long false zero runs at the target height

For every integer \(t\ge3\), put
\[
A=2^{t-1}-1,\qquad r=2^t-1=2A+1,\qquad
M_i=2^i A\quad(0\le i\le t+2).
\]
Use the target modulus \(M_{t+2}\) and its square-root height
\[
H=\left\lfloor\sqrt{M_{t+2}+1}\right\rfloor.
\]
Then:

1. The first \(M_i\) exceeding \(H\) is \(M_2\), and \(1<r\le H<M_2\).
2. The root \(r\) remains fixed from level \(2\) through level \(t+1\), giving exactly \(t-1\) successive zero digits in this radix-two chain.
3. At the final step to \(M_{t+2}\), this root has no lift for either digit \(0\) or \(1\).

**Proof.** The factorization
\[
r^2-1=(2^t-2)2^t=2^{t+1}A=M_{t+1}
\tag{7.1}
\]
shows divisibility at every earlier modulus. At levels zero and one the representative is \(1\); at level two it becomes \(r=1+M_1\), so the state is reachable.

The target modulus is \(M_{t+2}=2(r^2-1)\), and therefore \(H=\lfloor\sqrt{2r^2-1}\rfloor\ge r\). Moreover \(M_1=r-1\), \(M_2=2r-2\), and
\[
(2r-2)^2-(2r^2-1)=2r^2-8r+5>0\qquad(r\ge7).
\]
Thus \(M_1\le H<M_2\).

At every level \(2\le i\le t+1\), the fixed representative is \(r\) and the carry is \(2^{t+1-i}\). Division by two preserves integrality through level \(t+1\), where the carry is one. At the last step the lift numerator
\[
1+2dr+d^2M_{t+1}
\]
is odd for both allowed digits. It cannot be divided by two. This proves all assertions.

The chosen \(r\) is a false candidate for the target because \(r^2-1=M_{t+2}/2\), not \(M_{t+2}\). The theorem does not assert that \(M_{t+2}+1\) has no other square root.

This family proves that nested divisibility, reachability, and the target square-root height alone cannot imply a uniform constant bound on false zero runs. It is not a counterexample to a factorial-specific bound: its successive ratios are always two, and it introduces none of the required odd prime powers at the intervening factorial indices. The fact that every one of these moduli divides some factorial does not embed the chain into successive factorials.

## 8. Initial exact experiments and what they establish

All computations use integer arithmetic under Python 3.12.16 and the standard library. The complete program and its exact output are in Appendix A. No probabilistic primality test, floating-point square decision, external package, or software installation is used.

### Independent methods and input ranges

**Method A:** Start at \(r_2=1,c_2=0\), try every digit at every reachable state, and use the exact carry numerator. This enumerates complete root sets for every \(2\le k\le59\).

**Method B:** Independently obtain the prime-power exponents of \(k!\) from Legendre's formula, enumerate the local roots in (3.1), and combine them with modular inverses by CRT. The complete root sets agree with Method A at every \(2\le k\le59\), not only in their counts.

For every target \(4\le n\le100\), \(h(n)\le59\). Filter the independently agreed complete root set at \(h(n)\) by \(1<r\le H_n\). Every candidate's last zero index is checked both by carry division and by independent membership in all relevant prime-power root sets.

A third check tests \(n!+1\) directly with integer square root. Independently enumerating the carries \(1,\ldots,n\) at the penultimate stage agrees with the full bounded-trajectory lists.

Selected complete counts are:

| Factorial index | Number of roots |
|---:|---:|
| 2 | 1 |
| 3 | 2 |
| 4 | 8 |
| 5 | 16 |
| 7 | 32 |
| 10 | 32 |
| 20 | 512 |
| 30 | 2,048 |
| 40 | 8,192 |
| 50 | 65,536 |
| 59 | 262,144 |

The only Brown survivors in the tested target range are \((4,5),(5,11),(7,71)\). This is a finite cross-check, not an unconditional classification.

### All known solutions, reconstructed in digits

Each row gives \((k,r_k,c_k,d_k)\); the final digit is not defined within the displayed trajectory.

| Solution | \(h\) | Complete trajectory from \(2!\) |
|---|---:|---|
| \((n,m)=(4,5)\) | 3 | \((2,1,0,2),(3,5,4,0),(4,5,1,-)\) |
| \((5,11)\) | 4 | \((2,1,0,2),(3,5,4,1),(4,11,5,0),(5,11,1,-)\) |
| \((7,71)\) | 5 | \((2,1,0,2),(3,5,4,3),(4,23,22,2),(5,71,42,0),(6,71,7,0),(7,71,1,-)\) |

Their terminal 2-adic residues are \(5\bmod8\), \(3\bmod8\), and \(7\bmod16\), respectively. All are exceptional.

### The longest false run in this tested range

Over **all targets \(4\le n\le100\)** and **all** their bounded nontrivial starting roots, the maximum false zero-run length is three. The first target attaining it is

\[
n=25,\quad h=16,\quad H_{25}=3\,938\,427\,356\,614,\quad
r=1\,182\,699\,520\,001.
\]

Here
\[
c_{16}=66\,854\,284\,830,\qquad
c_{19}=11\,498\,845.
\]
The digits \(d_{16},d_{17},d_{18}\) are zero. The next zero digit fails because
\[
c_{19}\equiv5\pmod{20}.
\]
In fact no digit can lift this particular state to \(20!\), since its carry is odd. Its initial 2-adic carry valuation is one, so the three-digit run attains the elementary upper bound (5.5) for even \(h\).

At this target the numbers of bounded candidates surviving through successive horizons are

\[
\begin{array}{c|rrrrrrrrrr}
j&16&17&18&19&20&21&22&23&24&25\\ \hline
\text{survivors}&25&3&1&1&0&0&0&0&0&0.
\end{array}
\]

This example refutes a universal false-run bound of two under the actual Brown-height convention. No assertion of a universal three-digit bound is made.

### False roots one step before the target

The complete list of false penultimate triples \((n,r,c)\), with \(1\le c<n\), for \(4\le n\le100\) is

\[
(5,5,1),(5,7,2),(6,11,1),(6,19,3),(8,71,1),(9,449,5).
\]

For example,
\[
449^2-1=5\cdot8!,
\]
but \(9\nmid5\), so this candidate fails its last zero digit for target \(n=9\).
The absence of false penultimate roots for \(10\le n\le100\) was checked by both bounded trajectories and direct enumeration of \(c=1,\ldots,n\).

### Initial screen using only the power of two

The set \(\mathcal S_2(n)\) defined in (15.1) was checked for every target \(4\le n\le100\) in two ways: by the required 2-adic carry valuation and by the full local root residues at \(2^{v_2(n!)}\). These tests agreed on every bounded starting state. Its complete list of nonempty targets is:

| Target \(n\) | Number of survivors | Least survivor |
|---:|---:|---:|
| 4 | 1 | 5 |
| 5 | 3 | 5 |
| 7 | 4 | 31 |
| 9 | 1 | 449 |
| 11 | 1 | 4,481 |
| 12 | 1 | 8,191 |
| 15 | 1 | 1,024,001 |
| 26 | 1 | 5,818,703,413,249 |
| 27 | 1 | 79,881,043,967,999 |
| 31 | 1 | 46,723,842,286,026,751 |
| 38 | 1 | 9,793,074,879,308,759,040,001 |

Thus this specified screen excludes every target \(39\le n\le100\), but this is only a finite interval result. The later survivors at 26, 27, 31, and 38 show why earlier empty intervals cannot justify an eventual onset. Surviving this screen does not imply surviving the intervening odd factorial conditions.

The generic nested-modulus construction was also checked for \(3\le t\le20\). The complete assertion code and its exact output are included below. The proof in Section 7, rather than that finite check, establishes the unbounded family.

### Negative controls

The program verifies the \(+1\) trajectory, the separate \(k!-1\) trajectory, and all roots modulo \(2^e\) by direct enumeration for \(1\le e\le10\).
It also verifies the odd-carry/exceptional-root equivalence for every root at levels \(4\) through \(59\), the absence of children for every odd-carry parent at each odd level \(5\le k\le57\), and the modulo-eight compression collision in Section 5. The rejection message in the recorded output refers to those parent levels actually visited by the loop; the transition \(59!\to60!\) was not enumerated.
Appendix A records any additional targeted truncation diagnostics explicitly; their range is finite.

## 9. Global-sign prefixes and dyadic neighbors

### PRO-07-L9 — Exclusion at every fixed lag

**Statement.** For every integer \(t\ge1\), every integer \(k\ge16t!\), and \(j=k+t+1\), there is no integer \(r\) satisfying all three conditions

\[
1<r<(j-1)!,\qquad r\equiv\pm1\pmod{k!},\qquad j!\mid r^2-1.
\]

The conclusion excludes the two global-sign residue classes in the stated range. It does not exclude roots that have already split their prime-power signs below \(k!\).

#### Old prime powers are absorbed by the earlier factorial

**Auxiliary lemma.** If \(k\ge4\), \(k\le j\le4k/3\), and \(p\le k\) is prime, then

\[
v_p(j!)\le2v_p(k!).
\]

**Proof.** For every real \(x\ge1\),

\[
\lfloor4x/3\rfloor\le2\lfloor x\rfloor.
\]

If \(x\ge2\), the upper bound improves to \(2\lfloor x\rfloor-1\). To see this, put \(m=\lfloor x\rfloor\), use \(x<m+1\), and note that \(4(m+1)/3\le2m\) for \(m\ge2\).

There is at most one power of \(p\) in \((k,j]\), because \(j/k\le4/3<p\). If there is none, apply the first inequality term by term in Legendre's sum. If \(p^a\in(k,j]\), this new power contributes one extra unit. When \(p\ge3\), the previous power has

\[
k/p^{a-1}\ge3p/4\ge9/4,
\]

so the improved inequality at that power saves at least one unit. When \(p=2\), necessarily \(a\ge3\), because \(k\ge4\); at the power \(2^{a-2}\) we have \(k/2^{a-2}\ge3\), again saving one unit. This pays for the only new power. Summing proves the claim. \(\square\)

#### Proof of PRO-07-L9

Set

\[
s=t+1,\quad D=t!,\quad A=k!,\quad
P=\frac{j!}{k!}=\prod_{a=1}^{s}(k+a).
\]

The assumption \(k\ge16t!\) implies \(k\ge3(t+1)\), hence \(j\le4k/3<2k\). Separate the prime factors of \(P\) as \(P=OQ\): \(O\) contains precisely the prime powers with primes at most \(k\); \(Q\) contains the primes greater than \(k\). The auxiliary lemma gives \(O\mid A\). Because \(j<2k\), \(Q\) is a squarefree product of odd primes, and \(\gcd(O,Q)=1\).

Suppose a forbidden \(r\) exists. Write

\[
r=uA+\varepsilon,\qquad\varepsilon\in\{-1,1\}.
\]

The inequalities on \(r\) imply \(0<u\le P/j\). The congruence on \(r^2\) says

\[
P\mid u(Au+2\varepsilon).
\]

In particular, \(O\mid2u\). Consider a prime \(p=k+a\) dividing \(Q\), where \(1\le a\le s\). Wilson's theorem gives

\[
A\equiv\frac{(-1)^a}{(a-1)!}\pmod p.
\]

Consequently either \(u\equiv0\pmod p\), or

\[
u\equiv2\varepsilon(-1)^{a-1}(a-1)!\pmod p.
\]

Let \(S\) be the set of indices \(a\) at which the latter, nonzero residue occurs. It is nonzero because \(a-1<p\). Put \(W_a=P/(k+a)\). Modulo \(p=k+a\),

\[
W_a\equiv(-1)^{a-1}(a-1)!(s-a)!.
\]

Define the integer

\[
U=2\varepsilon\sum_{a\in S}\frac{D}{(s-a)!}W_a.
\]

Each displayed factorial denominator divides \(D\), and each \(W_a\) is a multiple of \(O\), so \(O\mid U\). At every prime dividing \(Q\), the construction gives \(U\equiv Du\). Thus

\[
P\mid2(Du-U).
\]

On the other hand, using \(u\le P/j\) and \(\sum_{b=0}^{t}1/b!<3\),

\[
\left|\frac{2(Du-U)}P\right|
\le\frac{2D}{j}+4D\sum_{a\in S}\frac1{(s-a)!(k+a)}
<\frac{14D}{k+1}<1.
\]

An integer of absolute value less than one vanishes. Therefore

\[
u=2\varepsilon P\sum_{a\in S}\frac1{(s-a)!(k+a)}.
\tag{9.1}
\]

The set \(S\) is nonempty because \(u>0\), and positivity in (9.1) forces \(\varepsilon=1\). For each selected prime \(p=k+a\), put \(b=j-p=s-a\). The bound on \(u\) gives

\[
2\sum_{p\text{ selected}}\frac1{b!p}\le\frac1j.
\tag{9.2}
\]

If any \(b\) equals 0, 1, or 2, its term alone exceeds \(1/j\): the respective terms are \(2/j\), \(2/(j-1)\), and \(1/(j-2)\). Hence all selected \(b\) satisfy \(b\ge3\).

Divide (9.1) by \(O\), and write \(V=u/O\). Then

\[
V=2\sum_{p\text{ selected}}\frac{Q/p}{b!},\qquad 2V\in\mathbb Z.
\tag{9.3}
\]

Every \(Q/p\) is odd. All selected primes are odd, so all \(b=j-p\) have the same parity. Let \(b_*\) be the largest selected gap and put \(B=b_*!\). Then

\[
V=\frac{2N}{B},\qquad
N=\sum_{p\text{ selected}}\frac Qp\frac{B}{b!}\in\mathbb Z.
\]

The summand for \(b_*\) is odd. Every other selected gap is at most \(b_*-2\), so its factorial quotient \(B/b!\) includes two consecutive integers and is even. Hence \(N\) is odd. Because \(2V=4N/B\) is integral, \(v_2(B)\le2\). Since \(b_*\ge3\) and \(v_2(4!)=3\), necessarily \(b_*=3\). There is then exactly one selected prime, \(p=j-3\), and (9.3) reduces to

\[
V=\frac{Q/p}{3}.
\]

All prime factors of \(Q/p\) exceed \(k\ge16\), so \(3\nmid Q/p\). This contradicts \(2V\in\mathbb Z\). \(\square\)

#### Brown-index consequence and a family of excluded intervals

Let \(H_n=\lfloor\sqrt{n!+1}\rfloor\), and let \(h=h(n)\) be the first index with \(h!>H_n\). For \(n\ge4\), one has \(h\le n-1\): \(((n-1)!)^2>n!+1\). A Brown root \(m\) has \(1<m<h!\), and \((h+1)!\mid m^2-1\).

For every integer \(t\ge1\) such that \(k=h-t\ge16t!\), the theorem with \(j=h+1\) therefore gives

\[
m\not\equiv\pm1\pmod{(h-t)!}.
\tag{9.4}
\]

Let \(\kappa\) be the largest index for which \(m\equiv\pm1\pmod{\kappa!}\). For a hypothetical new Brown solution, \(\kappa<h\); equality would force \(m=h!-1\), which fails the next factorial divisibility. Put \(t=h-\kappa\). Then

\[
\kappa<16t!,\qquad h<t+16t!.
\tag{9.5}
\]

For a fixed \(t\), this bounds \(h\) explicitly. Along any hypothetical sequence with \(h\to\infty\), the distance \(t\) from the last global-sign prefix to the first high zero digit must tend to infinity. More precisely, (9.5) implies \(h<17t!\), hence \(\log h<\log17+t\log t\). If \(t\le\log h\), then \(t>(\log h-\log17)/\log\log h\); if \(t>\log h\), the following bound is automatic. Thus

\[
t\ge(1-o(1))\frac{\log h}{\log\log h}.
\]

This is a restriction on the location of sign splitting, not a bound on the number of Brown indices.

**Effective finiteness and a classified subclass.** For each fixed integer \(T\ge1\), every hypothetical new Brown solution with \(h-\kappa\le T\) satisfies

\[
n<2h<2(T+16T!).
\]

This follows from \(n/2<h\), already proved in Section 2, and (9.5). In particular \(T=3\) gives \(n<198\). Appendix A excludes every unknown Brown index through 100 by two independent complete-root methods; the two-method screen certificates in Section 11 exclude every index from 39 through 316. Therefore there is no unknown Brown solution with \(h-\kappa\le3\). For the known roots, \((h,\kappa)=(3,3),(4,3),(5,4)\), respectively. This proves that the entire subclass \(\kappa\ge h-3\) consists exactly of the three known solutions. The proof of positivity of \(h-\kappa\) for an unknown solution uses the sharp boundary exclusion just below; it does not apply the \(t\ge1\) theorem to the known \(t=0\) case.

**Why the size condition cannot simply be dropped.** The lag-one conclusion cannot simply be asserted at arbitrary lags. At \(k=10,t=3,h=13\), the integer

\[
r=1524096001=420\cdot10!+1
\]

lies below the Brown height \(H_{20}=1559776268\), for which \(h(20)=13\), and satisfies \(14!\mid r^2-1\). Its carries are \(c_{13}=373030490\) and \(c_{14}=26645035\). Since \(c_{14}\equiv10\pmod{15}\), the next zero digit fails; the unique lift digit is \(d_{14}=10\). Both restricted CRT and literal digit enumeration produce this sole prefix survivor for \((k,t)=(10,3)\). In the proof's notation, \(D=6\), \(P=24024\), \(u=420\), and the selected primes are 11 and 13, giving \(U=26544\) and \(2(Du-U)/P=-2\). The integer forced to vanish by the theorem's size condition is nonzero here. This supplies a concrete control for that condition, not a counterexample to the stated theorem.

There is also a geometric formulation for arbitrary roots in the stated height range. Let \(t\ge1\), \(k\ge16t!\), and \(j=k+t+1\). For any integer \(r\) satisfying only \(1<r<(j-1)!\) and \(j!\mid r^2-1\), put \(F=k!\), and let \(\delta\) be its distance to the nearest multiple of \(F\). The excluded prefix congruence is not assumed here. The cases \(\delta=0\) and \(1\) are impossible. Write \(r=aF\pm\delta\). Since \(F\) is even,

\[
2F\mid r^2-\delta^2.
\]

Since \(j!\) is a multiple of \(2F\), one gets \(2F\mid\delta^2-1\), and \(\delta>1\) gives

\[
\delta\ge\left\lceil\sqrt{2F+1}\right\rceil.
\tag{9.6}
\]

Thus open intervals of that radius around all multiples of \(k!\) contain no permitted nontrivial root. The trivial root \(r=1\) is expressly excluded.

### PRO-07-L10 — The sharp result at lag one

**Statement.** The complete set of pairs \((h,r)\), with \(h\ge2\), satisfying

\[
1<r<h!,\qquad r\equiv\pm1\pmod{(h-1)!},\qquad (h+1)!\mid r^2-1
\]

is

\[
(3,5),\quad(4,11),\quad(4,19),\quad(5,71).
\]

In particular no such pair exists for \(h\ge6\).

**Elementary factorial fact.** Every composite \(q\ge6\) divides \((q-2)!\). If \(q=ab\) with \(2\le a<b\), both distinct factors appear in that factorial. If \(q=a^2\), then \(a\ge3\), and both \(a\) and \(2a\) appear, whose product is a multiple of \(q\).

**Proof for \(h\ge6\).** Put \(A=(h-1)!\), and write \(r=uA+\varepsilon\), \(\varepsilon=\pm1\). For \(\varepsilon=1\), the range is \(0\le u\le h-1\); for \(\varepsilon=-1\), it is \(1\le u\le h\). The first lift requires

\[
h\mid u(Au+2\varepsilon).
\]

The root \(r=1\) is excluded. Treat \(r=h!-1\) separately: its next carry is \(h!-2\), so it would require \(h+1\mid h!-2\). If \(h+1\) is composite, this requires \(h+1\mid2\); if it is prime, Wilson's theorem requires \(h+1\mid3\). Neither occurs here.

If \(h\) is odd composite, \(h\mid A\) and \(h\) is odd, so the first lift has only those two global roots. There are no candidates left.

If \(h\) is even composite, \(h\mid A\), and the other roots are

\[
r=h!/2\pm1,
\]

with carries \(h!/4\pm1\). Put \(q=h+1\), which is odd. If \(q\) is composite, \(q\mid h!\), so neither carry is divisible by \(q\). If \(q\) is prime, Wilson gives \(h!\equiv-1\pmod q\). Multiplying the carry by four shows that divisibility requires \(q\mid3\) or \(q\mid5\). This is impossible for \(q\ge7\).

If \(h\ge7\) is prime, Wilson gives \(A\equiv-1\pmod h\). Apart from the global roots, the two children are

\[
r=2A+1,\qquad r=(h-2)A-1.
\]

The integer \(q=h+1\) is composite and at least eight, so the factorial fact gives \(q\mid A\). Divisibility through \((h+1)!\) then forces \(q\mid2u\). For \(u=2\), this requires \(q\mid4\); for \(u=h-2=q-3\), it requires \(q\mid6\). Both are impossible.

For the small cases: \(h=2\) has no permitted representative; \(h=3\) gives only \(r=5\); at \(h=4\), the representatives congruent to \(\pm1\pmod6\) are \(1,5,7,11,13,17,19,23\), and divisibility by \(120\) retains \(1,11,19\); at \(h=5\), the four first-lift candidates are \(1,49,71,119\), and divisibility by \(720\) retains \(1,71\). Remove the control \(1\) throughout. \(\square\)

**Sharp distance consequence.** For every \(h\ge6\) and every \(1<r<h!\) with \((h+1)!\mid r^2-1\),

\[
\operatorname{dist}(r,(h-1)!\mathbb Z)
\ge\left\lceil\sqrt{2(h-1)!+1}\right\rceil.
\]

This follows from the same elementary distance argument in (9.6), using the sharp lag-one exclusion instead of the bound \(k\ge16\).

The known Brown roots \(5,11,71\) all occur among the exceptional pairs. The fourth pair \((4,19)\) is a useful negative control: it is excluded by the Brown-height condition, since for \(n=5\), \(H_5=11\), and already for \(n\ge6\) the first height index is at least five.

### PRO-07-L11 — Complete dyadic-neighbor obstruction

**Statement.** For every \(h\ge9\), no integer \(r\) of the form \(2^a\pm1\), \(a\ge1\), satisfies

\[
1<r<h!,\qquad h!\mid r^2-1.
\]

For all \(h\ge2\), the complete list is

\[
(h,r)=(3,5),(4,5),(4,7),(4,17),(5,31),(8,8191).
\]

**Proof of the infinite exclusion.** Put \(E=v_3(h!)\). A candidate at \(h\ge9\) must have \(a\ge2\), and

\[
r^2-1=2^{a+1}(2^{a-1}\pm1).
\]

When this expression is divisible by three,

\[
v_3(r^2-1)=1+v_3(a-1).
\tag{9.7}
\]

For completeness, \(v_3(4^u-1)=1+v_3(u)\): when \(3\nmid u\), factor the geometric sum modulo three; replacing \(u\) by \(3u\) increases the valuation by one because for \(Y=1+3b\), \(Y^2+Y+1=3(1+3b+3b^2)\). For the minus sign in (9.7), \(a-1\) is even and reduce to \(4^{(a-1)/2}-1\). For the plus sign, \(a-1\) is odd and factor \(4^{a-1}-1\); its other factor \(2^{a-1}-1\) is a three-adic unit.

Thus \(3^{E-1}\mid a-1\), implying \(a-1\ge3^{E-1}\). We claim

\[
2^{3^{v_3(h!)-1}}>h!\qquad(h\ge9).
\tag{9.8}
\]

For \(h=9,10,11\), the exponent is \(27\), and \(11!<2^{27}\). Passing from \(h\) to \(h+3\) increases \(v_3(h!)\) by at least one. Also \((h+3)!<(h!)^3\), because

\[
(h+1)(h+2)(h+3)<(h!)^2\qquad(h\ge4).
\]

The latter inequality holds at \(h=4\); its left side grows by \((h+4)/(h+1)\), while its right side grows by \((h+1)^2\). Therefore (9.8) follows by induction separately in the three residue classes modulo three.

But \(r<h!\) implies \(2^{a-1}<h!\), contradicting

\[
2^{a-1}\ge2^{3^{E-1}}>h!.
\]

This proves the infinite exclusion. The six small cases are obtained by the complete finite enumeration in Appendix D, independently cross-checked against all prime-power roots. \(\square\)

**Consequence for the dyadic screen.** Let

\[
S_2(n)=\{1<r\le H_n:h(n)!\mid r^2-1,\;
2^{v_2(n!)}\mid r^2-1\}.
\]

Since \(h(n)\ge9\) for \(n\ge13\), the complete list of dyadic-neighbor representatives in \(S_2(n)\), for \(n\ge4\), is

\[
(n,r)=(4,5),(5,5),(5,7),(7,31),(12,8191).
\]

Among these, only \((4,5)\) is Brown. This rules out the natural family \(m=2^a\pm1\); it does not assert that the full set \(S_2(n)\) is eventually empty.

**Odd-part consequence.** For \(h\ge9\) and any nontrivial root \(1<r<h!\) modulo \(h!\), each odd part of \(r-1\) and \(r+1\) exceeds \(h/2\). If such an odd part is at most \(h\), it must be a prime in \((h/2,h]\).

Indeed, an odd part equal to one is excluded by the theorem. If an odd part \(u\le h\) is composite, choose a prime \(p\mid u\) with \(p<u\). Both distinct integers \(p,u\) occur in \(h!\), so \(v_p(h!)>v_p(u)=v_p(r^2-1)\), a contradiction. If \(u=p\le h/2\) is prime, use the two distinct factors \(p,2p\) instead.

### Exact checks of the prefix statements

Appendix D contains the complete standard-library program and exact stdout. Literal factorial-digit lifting and an independently restricted prime-power CRT enumeration agree for all one-level cases \(3\le h\le200\), and for \(t=1,2,3,4\) with \(16t!\le k\le16t!+16\). The program also checks the below-threshold control, every relevant distance-gap root at \(6\le h\le12\), the small dyadic-neighbor cases, and all 2-adic roots for exponents 1 through 12 against brute force. These checks test the proofs; the infinite statements rest on the arguments above.

## 10. Exact least roots and longer false runs

### PRO-07-L12 — Least roots organize every bounded horizon

For \(j\ge3\), define
\[
\rho(j)=\min\{r\in\mathbb Z:1<r<j!,\ j!\mid r^2-1\}.
\]
The set is nonempty because \(j!-1\) belongs to it. The constant root \(1\) is excluded.

**Monotonicity.** The function \(\rho(j)\) is nondecreasing.

**Proof.** If \(\rho(j+1)<\rho(j)\), then \(\rho(j+1)<j!\), since \(\rho(j)<j!\). Reduction of its congruence modulo \((j+1)!\) to \(j!\) makes it an admissible smaller member of the defining set for \(\rho(j)\), a contradiction. \(\square\)

For a target \(n\ge4\), retain the manuscript's height \(H_n=\lfloor\sqrt{n!+1}\rfloor\) and \(h(n)=\min\{k:k!>H_n\}\).

**Bounded-horizon equivalence.** For every \(h(n)\le j\le n\), some bounded nontrivial starting root has a zero run reaching \(j\) if and only if \(\rho(j)\le H_n\).

**Proof.** A run reaching \(j\) has a fixed representative \(r\) with \(1<r\le H_n<j!\) and \(j!\mid r^2-1\), so \(\rho(j)\le r\le H_n\). Conversely, if \(\rho(j)\le H_n\), that same representative is a root at all factorial levels from \(h(n)\) to \(j\), with zero digits throughout. \(\square\)

For a nonsolution target, every bounded candidate is false, and its maximum horizon is therefore exactly
\[
q(n)=\max\{j:h(n)\le j<n,\ \rho(j)\le H_n\},
\]
when that set is nonempty. The maximum false-run length is \(q(n)-h(n)\), witnessed by \(\rho(q(n))\). This witness cannot also be a root at \(q(n)+1\), since that would imply \(\rho(q(n)+1)\le H_n\), contradicting maximality when \(q(n)+1<n\), or the nonsolution assumption when \(q(n)+1=n\), by the height equivalence of PRO-07-L2. At Brown targets the actual Brown root must be removed separately; the finite program does this explicitly for 4, 5, and 7 after independently testing every target square.

**Finite stopping certificate.** If \(\rho(J)>H_N\), then by monotonicity no target \(n\le N\) has a bounded nontrivial root at any horizon \(j\ge J\). Thus an exact table through \(J\), rather than all roots through \(N!\), suffices to determine every maximal horizon below \(N\).

These statements reorganize exact least-root data; they do not supply a new analytic lower bound for \(\rho(j)\).

### PRO-07-L13 — A fixed root has one exact interval of false targets

Let \(r>1\) be an integer with factorial order
\[
J(r)=\max\{j:j!\mid r^2-1\}\ge3.
\]
Write \(K=r^2-1>0\), and define
\[
\nu(r)=\min\{n\ge4:n!>K\},
\qquad
B(J)=\max\{n\ge4:n!\le(J!)^2-2\}.
\]

**Statement.** The targets \(n\ge4\) for which \(r\) is a false candidate below \(H_n\) and its high-digit start satisfies \(h(n)\le J(r)\) are exactly
\[
[\nu(r),B(J(r))]\cap\mathbb Z.
\]
This interval may be empty. On it, the terminal zero-run length is
\[
J(r)-h(n),
\]
which is nonincreasing with \(n\), and hence is longest at the first target \(\nu(r)\).

**Proof.** The inequality \(r\le H_n\) is equivalent to \(K\le n!\). Equality is precisely a Brown solution with this root; a false candidate therefore requires \(K<n!\), equivalent to \(n\ge\nu(r)\). Since \(J! \mid K\), these targets automatically satisfy \(n>J\).

The condition \(h(n)\le J\) is equivalent to \(H_n<J!\). Because \(J!\) is an integer, this is equivalent to
\[
n!+1<(J!)^2,
\]
or \(n!\le(J!)^2-2\), which is precisely \(n\le B(J)\). The root is fixed from \(h(n)\) through \(J\) and cannot zero-lift through \(J+1\) by definition of factorial order. Finally \(h(n)\) is nondecreasing. \(\square\)

The strict inequalities matter. If \(r^2-1=n!\), that target is excluded from the false interval, but \(n+1\) may belong to it. The familiar root 71 is false for targets 8 through 10, for example.

### Two exact meet-in-the-middle algorithms

The complete implementation and exact stdout are in Appendix B as `least_roots.py`. It contains two different constructions and two different ordered-pair searches.

#### Method A: square-root CRT halves and cyclic successor searches

Partition the full prime-power factors of \(M=j!\) into coprime products \(A,B\), balancing the products of their local root counts. Enumerate all roots modulo each half independently:
\[
\mathcal R(A),\qquad\mathcal R(B).
\]
At the power of two, enumerate all four roots when its exponent is at least three. Every full root is uniquely
\[
r=(x(u)+y(v))\bmod M,
\]
where
\[
x(u)=B(uB^{-1}\bmod A),\qquad
y(v)=A(vA^{-1}\bmod B).
\]
Both contributions lie in \([0,M)\). Sort all \(y(v)\). For each \(x(u)\), the least possible nontrivial residual is found by taking the successor of each of the two thresholds
\[
2-x(u),\qquad M+2-x(u).
\]
These correspond to sums before and after the single possible wrap modulo \(M\), respectively. The threshold 2 excludes the trivial root 1. Reject a first-branch candidate of value at least \(M\). Minimizing over all \(u\) gives the exact \(\rho(j)\).

For \(j\ge4\), there are \(2^{\pi(j)+1}\) full roots. Balanced halves have at most \(2^{\lceil(\pi(j)+1)/2\rceil}\) entries each. The method uses a number of integer comparisons and arithmetic operations of order the half-list size times its logarithm, rather than enumerating every full root. Integer bit costs depend on \(\log(j!)\).

#### Method B: pronic idempotents and a predecessor scan

For \(j\ge4\), put \(N=M/4\). Factor this actual integer by repeated division, independently of Method A's Legendre exponents. For each prime-power factor \(q_i\) of \(N\), form the CRT idempotent
\[
E_i=(N/q_i)\big((N/q_i)^{-1}\bmod q_i\big)\in[0,N).
\]

Every idempotent modulo \(N\) is a subset sum of the \(E_i\). Its complement \(a=-e\bmod N\) satisfies \(N\mid a(a+1)\). Hence the least positive pronic root is \(N-e_{\max}\), where \(e_{\max}\) is the largest representative of a nonzero idempotent in \([0,N)\).

Divide the idempotent weights into two halves and enumerate their subset sums modulo \(N\), sorting both resulting lists. Their sums lie in \([0,2N)\). The largest residue before wrapping is the largest pair sum strictly below \(N\), found by a two-pointer predecessor scan. After wrapping, it is the largest pair sum minus \(N\), if that largest sum is at least \(N\). The maximum of these two answers is \(e_{\max}\).

Return
\[
\rho(j)=2(N-e_{\max})+1.
\]
This retains the correct least square-root representative despite using pronic residues. Each pronic root also has a second square-root representative larger by \(M/2\), but a positive pronic root \(a=N-1\) always supplies \(M/2-1\); therefore no second representative, all at least \(M/2+1\), can be the least nontrivial square root. The omitted representative of \(a=0\) is \(M/2+1\), also too large. Thus this algorithm does not accidentally discard exceptional 2-adic roots from the minimum.

### Actual finite results

Command run from this directory:

```bash
python3 least_roots.py --max-target 250 > least_roots_250.out
```

The two least-root methods agree for every factorial index \(4\le j\le148\). Both agree with complete literal digit lifting for \(4\le j\le40\). The stopping root satisfies \(\rho(148)>H_{250}\), so PRO-07-L12 covers every target \(4\le n\le250\).

The exact maximum false-run length over these targets is **five**, with new records:

| First target | High-digit start | Last root horizon | Zero digits |
|---:|---:|---:|---:|
| 5 | 4 | 4 | 0 |
| 8 | 6 | 7 | 1 |
| 9 | 6 | 8 | 2 |
| 25 | 16 | 19 | 3 |
| 138 | 80 | 84 | 4 |
| 213 | 122 | 127 | 5 |

Every witness is the exact least root at its displayed last horizon. The full integer witnesses are in the recorded output, making the result independently reproducible without a database or repository script.

The first five-digit witness is

```text
29979915927103357132191962878296480085294970730476142059259857596195965447482597906272360582272202984383719298433179580912548153750930330690949410428050689399033332128027751786760045215487480163574218751
```

It satisfies \(1<r\le H_{213}<122!\), is a root through \(127!\), and has
\[
c_{127}\equiv34\pmod{128}.
\]
Thus the zero digit fails at \(127!\to128!\). In contrast with the earlier three-digit witness, this carry is **even**. Its state is infinitely extendible, and its exact allowed next digits are **17 and 81**. Both nonzero children exceed \(H_{213}\), since \(127!>H_{213}\). This is a concrete distinction between unconstrained continuation and continuation within the Brown height.

For this fixed root, PRO-07-L13 gives the exact false-target interval **213 through 222**. The first target gives its longest high-digit zero run.

The four-digit witness ends at \(84!\), where its carry is odd. The next index is the odd composite 85; its unique allowed digit is 17. Thus its zero step fails even though one nonzero child still exists at the next level. That child cannot continue past the following even index.

No universal five-digit bound is claimed. The new witnesses refute universal bounds of three or four under the actual Brown-height convention, but they remain very far from the roughly \(n/2\) zero digits needed for an unknown Brown solution.

### Checks and limitations

- Both methods retain all possibilities needed for the minimum, including the exceptional classes at two. In Method B the discarded second lifts exceed \(M/2\), while \(M/2-1\) is available for \(M=j!\), \(j\ge4\).
- The constant root 1 is excluded by the successor threshold and by the positive pronic minimum.
- The separate negative root \(j!-1\) establishes existence of the minimum. For \(j\ge4\), the explicit root \(j!/2-1\) shows that the least nontrivial root is strictly smaller than \(j!-1\).
- Exact integer square roots classify the finite targets; only 4, 5, and 7 are Brown in this experiment. This is not a new computational frontier for the Brown problem.
- Existing Brown targets are handled separately when taking a maximum over **false** trajectories.
- Complete enumeration is used only through \(40!\). The large-index conclusion uses exact least-root computation and the proved monotonicity/stopping criterion.

## 11. Exact interval certificates for the two-adic screen

For \(n\ge4\), let
\[
H_n=\operatorname{isqrt}(n!+1),\quad h(n)=\min\{h:h!>H_n\},\quad
M_n=\operatorname{lcm}\bigl(h(n)!,2^{v_2(n!)}\bigr).
\]
Then \(\mathcal S_2(n)=\{r\in\mathbb Z:1<r\le H_n,\ M_n\mid r^2-1\}\).

**Finite result:** \(\mathcal S_2(n)\) is empty for every \(39\le n\le316\).
Thirty common-modulus interval certificates establish this. Each uses an exact least-root computation for \(M_a\), with \(a\) the interval's first target. The two independent algorithms agree on every exact least root.

This rejects all short roots for a specified proper divisor modulus shared across a whole interval; it is stronger than merely checking \(n!+1\) at each index. It does not improve the existing Brocard computational frontier and does not establish an eventual threshold.

### PRO-07-L14 — A common-modulus interval certificate

Write \(R(M)=\min\{r\in\mathbb Z:1<r<M,\ r^2\equiv1\pmod M\}\). Our moduli have \(M-1>1\), so the minimum exists.

If \(a\le b\) and \(R(M_a)>H_b\), then \(\mathcal S_2(n)=\varnothing\) for every \(a\le n\le b\).

**Proof.** Both \(h(n)\) and \(v_2(n!)\) are nondecreasing. Hence \(M_a\mid M_n\) for \(n\ge a\). A member \(r\) of \(\mathcal S_2(n)\) would satisfy \(M_a\mid r^2-1\) and \(1<r\le H_n\le H_b<R(M_a)<M_a\), a contradiction.

The largest endpoint for a fixed \(M_a\) satisfies the exact integer inequalities
\[
b!<R(M_a)^2-1\le(b+1)!.
\]
The strict first inequality is equivalent to \(H_b<R(M_a)\). The second says \(H_{b+1}\ge R(M_a)\), so the explicit root \(R(M_a)\) breaks this same modulus's height certificate at the next target. It need not survive the larger screen modulus \(M_{b+1}\).

### Method A: CRT idempotents and subset sums

Factor \(M=2^e\prod_{i=1}^{s}q_i\), with odd prime powers \(q_i\), \(e\ge3\), and pairwise coprime blocks. Let \(E_2,E_i\) be the CRT idempotents. For each of the four roots \(\rho\) modulo \(2^e\), all corresponding roots modulo \(M\) have the unique form
\[
r\equiv\beta_\rho+\sum_{i=1}^{s}b_iw_i\pmod M,\quad
\beta_\rho=1+(\rho-1)E_2,\quad w_i=-2E_i,\quad b_i\in\{0,1\}.
\]
Split the odd weights into two halves, enumerate their subset sums modulo \(M\), and sort the second list \(B\).

For a fixed \(\rho\) and left sum \(a\), put \(t=(2-\beta_\rho-a)\bmod M\). The first entry of \(B\) encountered cyclically from \(t\) minimizes \(\delta=(b-t)\bmod M\). Its root is \(r=(2+\delta)\bmod M\). For \(\delta\le M-3\) this is exactly the least available root greater than one. If the smallest \(\delta\ge M-2\), no entry gives a root greater than one. Thus one cyclic-successor query per pair \((\rho,a)\), discarding outputs at most one, gives the exact \(R(M)\).

The lists have sizes \(2^{\lfloor s/2\rfloor}\) and \(2^{\lceil s/2\rceil}\). This replaces enumeration of all \(4\cdot2^s\) roots by roughly their square root in storage/query count, up to logarithmic factors and exact-integer arithmetic costs. The trivial root is excluded and all four 2-adic classes are retained.

### Method B: independent quotient minimization

Partition complete prime-power blocks into coprime \(M=UV\) with \(1<U,V\). Independently enumerate \(\mathcal R(U)\) and \(\mathcal R(V)\) by incremental CRT. For \(u\in\mathcal R(U)\), every completion has the form
\[
r=u+Uk,\quad0\le k<V,\qquad
k\equiv U^{-1}(v-u)\pmod V,\quad v\in\mathcal R(V).
\]
Sort \(T=\{U^{-1}v\bmod V:v\in\mathcal R(V)\}\). Set \(k_{\min}=0\) for \(u>1\), and \(k_{\min}=1\) for \(u=1\) to exclude the trivial root. The cyclic successor from \(U^{-1}u+k_{\min}\) gives the smallest admissible quotient, unless it wraps to excluded quotient zero. Minimize \(u+Uk\) over all \(u\).

This implementation constructs local half-modulus roots and minimizes the quotient directly; it does not use Method A's global idempotents, four-offset representation, or sign subset sums.

### Actual checks

Command run from this directory:

    python3 pro07_screen_mitm.py --last 300 > pro07_screen_mitm.out

Standard library only; no installation, floating point, or probabilistic decisions.

1. Both methods agree with complete CRT enumeration for every target \(4\le n\le100\).
2. Direct integer enumeration independently checks the least roots for every target \(4\le n\le9\).
3. Methods A and B give identical exact least roots at every interval anchor.
4. Every printed root is checked modulo its modulus.
5. Both endpoints are checked by factorial inequalities and integer square-root comparisons.
6. Every interval starts one beyond the preceding endpoint; the cover is contiguous.
7. Four 2-adic roots are retained and \(1\) is excluded.

The command asks to cover target 300. The final natural endpoint is 316, so the certificate also covers 301 through 316. It does not enumerate every complete root modulo the largest modulus.

The thirty intervals, with columns \((a,b,h(a),v_2(a!))\), are:

    (39,40,24,35), (41,42,25,38), (43,45,26,39),
    (46,49,28,42), (50,52,30,47), (53,56,32,49),
    (57,58,34,53), (59,61,36,54), (62,65,37,57),
    (66,71,40,64), (72,77,43,70), (78,82,46,74),
    (83,88,49,79), (89,96,53,85), (97,104,57,94),
    (105,112,62,101), (113,121,66,109), (122,130,71,117),
    (131,140,76,128), (141,150,82,137), (151,162,88,146),
    (163,175,94,159), (176,190,102,173), (191,204,110,184),
    (205,220,118,200), (221,236,127,215), (237,254,136,231),
    (255,273,146,247), (274,294,156,271), (295,316,168,290).

Appendix C includes the entire code and stdout, including every exact least root and half-list size. For anchor \(a=295\), the modulus has \(2^{40}=1\,099\,511\,627\,776\) roots. Method A's lists each have \(524\,288\) entries; Method B's lists each have \(1\,048\,576\). Their exact least roots agree.

### Comparison and remaining gap

The common-modulus implication is the elementary principle already present in repository R3.19/R3.23. This continuation applies it to the specified two-adic screen with two exact algorithms and a concrete interval cover. No novelty or priority claim is made for meet-in-the-middle search.

There is no proof that these intervals continue indefinitely. Their finite observed lengths do not establish an eventual recurrence or a uniform bound for \(R(M_a)\). The previous survivor at \(n=38\) remains a control against claiming an earlier onset.

## 12. An effective restriction on both odd parts

### PRO-07-L15 — Statement and verified external input

All logarithms in this section are natural. This is an unconditional deduction from a published theorem, not an elementary proof of that theorem. The primary-source scope is stated explicitly.

#### Primary source and checked hypotheses

Kunrui Yu (1999) [E7], “p-adic logarithmic forms and group varieties II,” *Acta Arithmetica* **89**(4), 337–378, DOI [10.4064/aa-89-4-337-378](https://doi.org/10.4064/aa-89-4-337-378). Primary PDF: <https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf>. We use the displayed consequence of Theorem 1 on p.337, with definitions (1.1), (1.5), (1.8), and the hypotheses of Theorem 1 on pp.338–339. In the rational 3-adic case with two factors it gives

\[
 v_3(\alpha_1^{b_1}\alpha_2^{b_2}-1)
 < C_Y\max(h_0(\alpha_1),\log3)
         \max(h_0(\alpha_2),\log3)\log B,
\]

where

\[
 C_Y=19(20\sqrt3)^6\frac{3}{(\log3)^2}\log(2e^5),
 \qquad B\ge\max(|b_1|,|b_2|,3).
\]

Here the nonzero rational factors are 3-adic units, the exponents are arbitrary integers, and the product minus one must be nonzero. Rational logarithmic height is \(h_0(x/y)=\log\max(|x|,|y|)\) in lowest terms. Multiplicative independence is **not** required: the paper's extra Kummer-degree condition (1.11) only improves the constant. Its field condition (1.2) holds for \(K=\mathbb Q,p=3\), since \(3\equiv3\pmod4\). Ramification index, residue degree and field degree are all one. In particular signs, a factor equal to \(\pm1\), and a zero exponent are allowed.

For concise notation set

\[
 C_0=C_Y\log3
 =\frac{57(20\sqrt3)^6\log(2e^5)}{\log3}.
\]

#### Exact finite-height inequality

Let \(h\ge3\), \(1<r<h!\), and \(r^2\equiv1\pmod{h!}\). For either \(\varepsilon\in\{-1,1\}\), write

\[
 r-\varepsilon=2^a u,\qquad u\ge1\text{ odd}.
\]

Define

\[
 E_h=v_3(h!),\qquad
 B_h=\max\{3,\log(h!)/\log2\}.
\]

Then exactly one of the following necessary bounds applies:

\[
 \begin{array}{ll}
 3\mid u:&\log u\ge E_h\log3,\\
 3\nmid u:&E_h<C_0\max(\log u,\log3)\log B_h.
 \end{array}
\]

**Proof.** The root is odd, so \(a\ge1\). Since \(r\le h!-1\), \(2^a\le r-\varepsilon\le h!\), and hence \(a-1\le\log(h!)/\log2\). The neighbors have gcd two. If \(3\mid u\), the entire power \(3^{E_h}\) dividing their product lies in \(r-\varepsilon\); therefore \(3^{E_h}\mid u\).

Otherwise the entire power lies in

\[
 r+\varepsilon=2(2^{a-1}u+\varepsilon).
\]

Apply Yu with

\[
 \alpha_1=2,\quad\alpha_2=-\varepsilon u,
 \quad b_1=a-1,\quad b_2=1,\quad B=B_h.
\]

Both factors are rational 3-adic units. The form is

\[
 \Xi=-\varepsilon 2^{a-1}u-1
     =-\varepsilon(r+\varepsilon)/2\ne0,
\]

because \(r>1\). Thus \(E_h\le v_3(\Xi)\). Its heights are \(h_0(2)=\log2\) and \(h_0(-\varepsilon u)=\log u\), giving the asserted inequality. This checks the cases \(u=1\) and \(a=1\) without any separate multiplicative-independence assumption. ∎

#### Effective exponential lower bound and polynomial exclusion

For \(h\ge12\), \(E_h\ge\lfloor h/3\rfloor\ge h/4\) and \(B_h\le h^2\). Therefore, provided

\[
 \frac{h}{8C_0\log h}>\log3,
\]

both odd parts satisfy

\[
 \operatorname{odd}(r-1),\operatorname{odd}(r+1)
 >\exp\!\left(\frac{h}{8C_0\log h}\right).
\]

For \(3\nmid u\), substitute these bounds into Yu's inequality. Its right side forces \(\max(\log u,\log3)>h/(8C_0\log h)\), so the displayed hypothesis eliminates the second entry of the maximum. For \(3\mid u\), the stronger bound \(\log u\ge E_h\log3\) implies the same conclusion (the explicit constant satisfies \(2C_0(\log h)(\log3)>1\)).

Consequently, for every fixed real \(A>0\), there is an effectively computable \(N(A)\) such that for every integer \(h\ge N(A)\) and every nontrivial root \(1<r<h!\),

\[
 \min\{\operatorname{odd}(r-1),\operatorname{odd}(r+1)\}>h^A.
\]

Indeed it is enough that \(h\ge12\), \(h>8C_0(\log3)\log h\), and \(h>8C_0A(\log h)^2\). The two ratios \(h/\log h\) and \(h/(\log h)^2\) eventually increase without bound, so an effective search with certified logarithm bounds can choose a tail threshold. No numerical threshold is asserted here. If an explicit symbolic sufficient choice is preferred, one can take any integer strictly larger than

\[
 \max\{e^{16},(8C_0\log3)^2,(8C_0A)^2\};
\]

for \(h\ge e^{16}\), \((\log h)^2\le\sqrt h\), which proves the two needed inequalities directly.

#### Implication and limitations

At a Brown solution, \(r=m\) and \(h!>m\) for the first factorial exceeding the Brown height; this lemma applies. It excludes any infinite family of such trajectories whose chosen neighbor has odd part bounded by one fixed power of the starting index. It does not show that Brown solutions must have a polynomially bounded odd part. Both odd parts may be exponentially large. Therefore this does not establish finiteness of Brown indices, an onset of the two-adic screen, or the desired three-solution classification.

The same proof uses only \(3^{v_3(h!)}\mid r^2-1\), oddness and \(r<h!\). It is not a new structural theorem specific to the factorial lift, and no priority claim should be made. The estimate could be useful for pruning a rigorously defined small-odd-part family, but its explicit constant is large and no practical finite frontier is claimed.

The primary PDF was inspected directly, including its first-page image to verify the constant, and pp.338–339 for the hypotheses. A separate AI reviewer checked the specialization and the elementary consequences. The assertion remains a candidate pending independent mathematical review; no numerical onset was computed.

## 13. Comparison with the closest existing work

The repository was read at the requested commit, not assumed current from earlier conversations. The full SQL dump was queried in an in-memory database to check claim statuses; the written proofs in the supplied R3 manuscripts were compared with those records.
The table below reports the repository's statuses, not new certification by PRO-07.

| Existing result | Recorded status | Scope and relation to this manuscript |
|---|---|---|
| R3.19, in [R1] | derived | The full pronic modulus together with the height is already equivalent to a Brown solution. PRO-07-L6 derives the factorial-digit version and makes no stronger conclusion from the equivalence. |
| R3.20, in [R1] | derived; mixed hypotheses | Its lower prime-cutoff obstruction is unconditional; its upper exclusion scale uses ordinary abc. Neither supplies an unconditional terminal zero-run bound. |
| R3.21, in [R1] | heuristic | Its sharper threshold uses a stronger abc error assertion, related to Robert–Stewart–Tenenbaum Conjecture A [E4]. It is not an unconditional theorem. |
| R3.23, in [R1] and [R4] | computed | A specified exact lattice certificate excludes every short pronic root for one common modulus over \(100001\le n\le110000\). It is stronger than counting typical assignments, but no uniform discovery theorem follows. Its archived verifiers were not rerun here. |
| R3.24, in [R1] | derived; mixed hypotheses | It separates unconditional common-modulus size ceilings from abc-dependent eventual interval exclusion. A common-modulus interval ceiling is not a bound for all successive factorial digit runs. |
| R3.40–R3.41, in [R2] | derived / computed | Binary sign constraints and signed rounding can provide stronger exact interval certificates. Their finite successes retain information a scalar carry size would discard. |
| R3.42–R3.43, in [R2] | heuristic / formalized | The proposed recurring interval family lacks a uniform support bound. The formalized claim is a scalar support-divisibility lemma, not certification of the entire method. |
| R3.61, in [R3] | derived | If the assigned CRT block product already exceeds the height, a partial assignment has at most one possible completion. This is a predecessor for unique-representative truncations; uniqueness alone does not exclude that completion. |
| R3.64, in [R3] | derived | An infinite family of arbitrary grouped coprime moduli defeats a specified support contraction while exact height rejects its survivors. Like PRO-07-L8, it must not be transferred to factorials without a new argument. The two counterexample families concern different procedures. |
| R3.65–R3.66, in [R3] | derived | Unconditional support and rank bounds still leave growing free coordinates. Rank growth does not eliminate the one possible exceptional root. |

The SQL records also distinguish the heuristic contraction statements R3.51/.52/.54/.56/.57, the finite computations R3.53/.55/.59, and the formalized scalar inequality R3.58. A prose heading calling an old proof provisional does not override the later SQL verification record; conversely a nearby formalized scalar fact does not formally verify an entire manuscript.

The following external literature supplies background. The separate theorem of Yu [E7] is the explicitly identified unconditional input to PRO-07-L15. Berndt–Galway's publisher abstract reports calculations through \(10^9\) [E1]; its complete article was not accessible in this session. Kihel–Luca, p.353, explicitly distinguish the factorial-square problem from conditional finiteness under weak Szpiro/abc [E2]. Overholt's original proof was located bibliographically but not inspected [E3].

The prime-mass asymptotics used in R3 have a primary source in Axler [E5], equations (8), (18), and (19). None is needed for the elementary PRO-07-L1–L14 results. Ordinary abc, stronger refinements, GRH, and the December 2026 announced results remain separate inputs; no result proved in this manuscript depends on any of them, and no numerical threshold has been inferred from an ineffective theorem.

The new comparison points are specific. PRO-07-L9 excludes the two global-sign residue classes in a short factorial window; it does not supply R3's missing uniform support bound for arbitrary binary assignments. Its factorial absorption and Wilson identities use the actual consecutive factors and are unavailable for arbitrary nested moduli. PRO-07-L10 gives explicit empty intervals around multiples of \((h-1)!\), a family of prohibited locations stronger than a typical-string count. PRO-07-L12 reorganizes the exact least-root problem without claiming an analytic lower bound.

The screen certificates of PRO-07-L14 use the common-modulus implication already present in R3.19/R3.23, specialized to \(\operatorname{lcm}(h!,2^{v_2(n!)})\). The two meet-in-the-middle implementations are exact search algorithms, not claims of a new general search principle. Their range is much smaller than the earlier R3 certificate or the published Brown search range; their purpose is to test this precise truncation and its endpoint behavior.

Yu's p-adic logarithmic-form bound [E7], p.337 with hypotheses on pp.338–339, supplies effective finiteness of the small-odd-part subclasses in Section 12. No multiplicative-independence condition is imported. This mechanism is different from assuming ordinary abc, a stronger abc refinement, GRH, or a December 2026 announcement. There is no claim of novelty or priority for any of the deductions or algorithms here.

## 14. Failed routes and precise remaining gaps

### Keeping only roots that survive forever

This fails as a necessary condition for a Brown endpoint. PRO-07-L1 proves that every Brown terminal root is removed. The valid weaker observation that an eventually constant infinite trajectory is trivial does not bound finite zero runs.

### Dropping the exceptional 2-adic roots

This changes the finite root problem. It misses \(5\bmod8\), \(11\bmod8\), and \(71\bmod16\), hence every known solution. At an even step, the child that dies at a later even step may be exactly the small child of interest.

### Using carry size or a few carry residues

The bounds (5.3)–(5.6) are valid for individual states. Their missing ingredient is a uniform deficit in the valuations of every small nontrivial root. Brown candidates would have precisely the required valuations.
The explicit modulo-eight collision shows that one natural finite summary is insufficient. It does not rule out more informative summaries.

### Reversing from carry one

The reverse zero descent specifies \(c_j=n!/j!\). Substitution into \(r^2=1+j!c_j\) returns \(r^2=n!+1\). Without an independently proved restriction on the reachable prefix or its least representative, this is circular as an exclusion argument.

### Counting typical strings

All zero digits impose many divisibilities, and the numerical survivor counts collapse quickly. But there is no proved independence law for these digits or CRT representatives. Even an exponentially small heuristic expectation does not exclude a single actual trajectory.

### Replacing factorials by arbitrary nested moduli

PRO-07-L8 provides an infinite counterexample family to a constant run bound based only on the generic chain properties. A factorial-specific argument must use the intervening odd factors, their changing powers, or an exact least-representative property.

### Treating finite evidence as a threshold theorem

The original maximum of three false zero digits through target 100 is not a universal bound: the new runs at targets 138 and 213 have four and five digits. The maximum of five through 250, the initial penultimate-root diagnostic through 100, and screen emptiness on 39 through 316 all retain their stated finite ranges. No extrapolation to all \(n\) is justified.
The existing R3 interval certificates are substantial finite evidence, but they supply no automatic bound for discovery at every later interval.

### Assuming every maximal false run ends in a state without children

The five-digit witness at target 213 ends at level 127 with even carry and permitted next digits 17 and 81. It fails the zero requirement while remaining infinitely extendible. The four-digit witness ends with odd carry but still has one child at the next odd index. Carry parity and zero extension answer different questions.

### Extending a prefix theorem without its size condition

The exact control \(k=10,t=3,r=1524096001\le H_{20}\) defeats such an extension. In the proof of PRO-07-L9, the relevant CRT multiple is \(-2\), rather than zero. The height bound and \(k\ge16t!\) are what rule out this displacement in the theorem.

### Inferring Brown finiteness from bounded-structure families

Every fixed-lag subclass is effectively finite, but its lag bound varies with the subclass. Likewise each fixed polynomial bound on an odd part yields an effective finite subclass, but there is no established common polynomial bound on Brown roots. A union over unbounded lag or polynomial degree need not be finite.

## 15. Hostile review and next mathematical target

Separate AI subtasks reviewed the local lifting and zero-run arguments and designed the independent arithmetic computations. In the continuation, the parameterized prefix proof was independently audited for old-prime absorption, Wilson signs, CRT factors, the size estimate, and the final denominator contradiction. Yu's theorem and every hypothesis of its specialization were checked against the primary pages by the authoring agent and a separate reviewer. This is an AI review record, not human verification and not a Lean proof.

The hostile checks identified or emphasized the following points, all reflected in the statements above:

- “Exceptional at the terminal level” must not be changed into “exceptional throughout the terminal zero run.” Equation (4.2) locates the exceptional suffix exactly; \(m=71\) supplies a counterexample to the broader wording.
- Infinite Brown endpoints, if they existed, could still have a diagonal infinite path of stable finite prefixes. The continuation theorem PRO-07-L1 does not disprove such compactness arguments in general.
- The modulo-eight collision can be placed at the same actual target \(n=8,h=6,H=200\), so it is a relevant failure of that particular compression.
- The arbitrary-modulus theorem concerns the selected false root; it does not prove that the target modulus plus one is nonsquare.
- The pronic-to-square-root dictionary has two representatives and a factor-of-two height distinction.
- The transition \(3!\to4!\) is exceptional; applying the generic composite linearization there loses roots.
- The zero carry must be excluded before using positivity, valuations, minima, or the gcd endpoint criterion.

- The geometric corollary assumes the root and height conditions, but does not assume the prefix congruence that PRO-07-L9 excludes. Otherwise it would be vacuous.
- The general-prefix denominator argument requires only \(2u/O\in\mathbb Z\); replacing this with \(u/O\in\mathbb Z\) would be unjustified.
- The \(t=0\) known solution is not passed to the \(t\ge1\) theorem. The classified \(t\le3\) subclass uses the sharp boundary result and explicit finite coverage.
- Each screen certificate uses a fixed modulus. Its maximal endpoint is exact for that modulus; the next target may still be excluded by its own larger modulus.
- The coverage program asserts contiguity and completion. A discovered survivor or a resource stop cannot silently support the reported interval cover.
- Yu's result is effective and permits signed or dependent factors, a factor equal to one, and zero exponents. The paper's optional improvement hypothesis is not a condition of the bound used here.

**Strongest objection left.** No argument here proves that every bounded nontrivial factorial root has a valuation deficit before the desired endpoint. The exact carry and CRT reformulations preserve that question. Therefore there is no proof of finiteness and no proof that the three known pairs are the complete list.

The continuation tested a smaller local screen and measured exactly what it loses. It keeps the complete root condition at \(h(n)!\) but raises only its 2-adic modulus to \(2^{v_2(n!)}\):

\[
\mathcal S_2(n)=
\left\{\,r\in\mathbb Z:1<r\le H_n,\quad
h(n)!\mid r^2-1,\quad 2^{v_2(n!)}\mid r^2-1\,\right\}.
\tag{15.1}
\]

It is exactly the short-root set for
\[
\operatorname{lcm}\bigl(h(n)!,\,2^{v_2(n!)}\bigr).
\]
Every Brown candidate belongs to it, but it does not impose the missing odd-prime powers or new odd-prime signs. For example \(449\in\mathcal S_2(9)\), although it fails the ninth factorial step. This makes the loss explicit instead of assuming independence.

The next lemma to test is an effective uniform lower bound for the least nontrivial representative of this specified modulus, or a precisely stated augmentation by a small number of odd prime powers. A theorem asserting \(\mathcal S_2(n)=\varnothing\) beyond a specified onset would be stronger than the Brown exclusion there and requires proof; this manuscript makes no such assertion. Appendix A gives the initial diagnostic; Appendix C extends it to a two-method certificate on 39 through 316. Neither proves eventual emptiness.

An alternative next target is a deterministic bound for the maximum zero run among the exact sign assignments that survive such a truncated screen. It must retain the exceptional endpoint branches. Any proposed bound should first be tested against \(m=71\), the false runs at targets 25, 138, and 213, and the generic-chain family of Section 7.

**Most concrete next structural lemma.** Fix a mixed residue \(a\in\mathcal R_k\), rather than \(a=\pm1\), and seek a family of intervals around \(a+k!\mathbb Z\) that no root through \((k+t+1)!\) can enter below \((k+t)!\). PRO-07-L9 suggests an exact strategy: separate old and new prime powers, write the forced CRT displacement, and prove that its contributions cannot cancel within the permitted height. For mixed signs the baseline residue is large and correlated with the new-prime terms; the small Wilson expression used here no longer controls that cancellation. This is the first missing lemma, not an independence assumption that can be supplied by a count of typical signs.

## 16. Access, authorship, and delivery audit

| Item | Actual observation or action |
|---|---|
| Assignment | PRO-07 |
| Model as exposed in this session | ChatGPT, GPT-6 Astra Pro |
| Machine-readable model ID | Not separately exposed. The owner explicitly approved using "GPT-6 Astra Pro" with the runtime ID marked unavailable in commit attribution. |
| Intended repository | `glorpware/brocard-problem` |
| Requested base | `d3214ab3cca2a42008a472f947825ba8df06fa7b` |
| Observed live main | `d3214ab3cca2a42008a472f947825ba8df06fa7b`, read through the GitHub connector on 12 December 2026 |
| Ancestry check | Equality of the observed live main and the requested base establishes ancestry at that read |
| Repository access | GitHub connector read/write access is available. The earlier shell `git ls-remote` failed because credentials were unavailable; the configured shell identity does not match the pinned author, so delivery uses the connector without changing Git identity settings. |
| Remote-write authorization | In the continuation, the owner explicitly authorized an initial commit and push, further research, a final commit and push, and a pull request. The earlier standalone delivery made no remote write. |
| Intended branch | `research/pro-07-factoradic` |
| Intended sole tracked path | `docs/research/2026-12-12-pro-07-factoradic.md` |
| Verified initial checkpoint | `846dce9d8edce32d402c341f532dee280da4f4c3`. Read back from `refs/heads/research/pro-07-factoradic`; its sole parent is the pinned base, its only changed path is this report, and the retrieved file matched the staged text. |
| Project metadata | No official claim IDs, database writes, digest changes, index changes, or Lean registration |
| Local arithmetic | All assertions in Appendices A–D passed under Python 3.12.16; exact ranges, independent methods, full code, stdout, and hashes are included. The final embedded programs were extracted and rerun with byte-identical stdout. |
| Repository checker | `python3 -I scripts/check.py` not run: no complete authorized checkout and its dependencies were available |
| Owner workspace checker | `python3 tools/check.py` not run: the owner workspace was unavailable |
| Lean | No Lean source is supplied or claimed; no pinned build or axiom audit was performed |
| Delivery | Initial standalone manuscript, then the verified checkpoint above, then this expanded continuation for a second commit and pull request. The final commit cannot include its own hash; final immutable identifiers and read-back checks are recorded in the pull request and session handoff. Only this report is in scope. |

The connector authored the checkpoint under the authenticated owner account, `glorpware <glorpware@proton.me>`. The pinned base's author display name is `glorpy` with the same email. The connector normalizes the display name to the account login; exact display-name equality to the base is therefore not claimed. The shell's unrelated identity was neither used nor changed. The owner explicitly approved the exposed model name and the unavailable-runtime-ID annotation.

The following requested files were read at the pinned base: `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/P.md`, `INDEX.md`, `claims.sql`, the three supplied R3 branch manuscripts, and `ai/R3.23.md`.
The referenced owner files `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent at the checked owner-workspace locations; this limitation is recorded rather than replaced with invented instructions.

The pinned repository's AGENTS file treats ordinary abc and the December 2026 announcement as standing hypotheses. The present assignment requires unconditional main results and explicit hypothesis separation. No such standing hypothesis is used in the proofs here.

For reproducible source identification, returned Git blob SHAs included:

| Source | Returned Git blob SHA |
|---|---|
| `claims.sql` | `db4d5a95bac955e77d1da941160eccd55ad90904` |
| `branches/R-prime-prefix-roots.md` | `836d18142dd6fbefcdc647c05ce6fcf12472ab20` |
| `branches/R-binary-interval-certificates.md` | `44a445eb4d12a681d9d5f1067ca6438571567035` |
| `branches/R-binary-contraction.md` | `2a7dfe731b8fc83dc1d4e23eb2ef08affb42a1e0` |
| `ai/R3.23.md` | `45a078ee4520065f637de333d8757bfb6f9e5fbc` |

Only the manuscript is proposed for integration. The report's temporary labels PRO-07-L1–L15 do not register project claims.

## 17. References and source-inspection status

### Primary external references

**[E1]** Bruce C. Berndt and William F. Galway (2000), “On the Brocard–Ramanujan Diophantine Equation \(n!+1=m^2\),” *The Ramanujan Journal* **4**, 41–42. DOI: [10.1023/A:1009873805276](https://doi.org/10.1023/A:1009873805276). The [publisher abstract](https://link.springer.com/article/10.1023/A:1009873805276) was inspected and reports computation through \(10^9\). The complete article PDF was inaccessible; detailed methodology was not independently verified here.

**[E2]** Omar Kihel and Florian Luca (2008), “Variants of the Brocard–Ramanujan equation,” *Journal de théorie des nombres de Bordeaux* **20**(2), 353–363. DOI: [10.5802/jtnb.631](https://doi.org/10.5802/jtnb.631). [Full primary text](https://www.numdam.org/item/JTNB_2008__20_2_353_0.pdf), especially p.353, inspected. Used only for the distinction between the open problem and conditional finiteness, not as a proof of PRO-07.

**[E3]** Marius Overholt (1993), “The Diophantine Equation \(n!+1=m^2\),” *Bulletin of the London Mathematical Society* **25**(2), 104. DOI: [10.1112/blms/25.2.104](https://doi.org/10.1112/blms/25.2.104). Bibliographic record located; original proof inaccessible and unverified in this session. Its conditional scope is described by [E2], p.353.

**[E4]** Olivier Robert, Cameron L. Stewart, and Gérald Tenenbaum (2014), “A refinement of the abc conjecture,” *Bulletin of the London Mathematical Society* **46**, 1156–1166. DOI: [10.1112/blms/bdu069](https://doi.org/10.1112/blms/bdu069). [Author's full text](https://tenenb.perso.math.cnrs.fr/PPP/abc.pdf), Conjecture A, author-PDF p.2 / journal p.1157, inspected. The statement is a conjectural refinement, not ordinary abc or an unconditional theorem.

**[E5]** Christian Axler (2024), “Effective estimates for some functions defined over primes,” *Integers* **24**, A34, 34 pp. DOI: [10.5281/zenodo.10943995](https://doi.org/10.5281/zenodo.10943995). [Journal PDF](https://math.colgate.edu/~integers/y34/y34.pdf), equations (8), (18), and (19), pp.3 and 5, inspected for the R3 comparison. Not an input to the elementary main results.

**[E6]** NIST Digital Library of Mathematical Functions, Chapter 5, “Gamma Function,” §5.11(i), [equation (5.11.1)](https://dlmf.nist.gov/5.11.E1), inspected 12 December 2026. The logarithmic Stirling expansion is used solely for the explanatory asymptotic (2.4).

**[E7]** Kunrui Yu (1999), “p-adic logarithmic forms and group varieties II,” *Acta Arithmetica* **89**(4), 337–378. DOI: [10.4064/aa-89-4-337-378](https://doi.org/10.4064/aa-89-4-337-378). [Primary PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf), displayed consequence of Theorem 1 on p.337 and definitions/hypotheses on pp.338–339, directly inspected. The web fetch endpoint failed, but direct standard-library download succeeded; the PDF had 400952 bytes and SHA-256 `5caa9d90742661045332e15ac4b38f03eeff82c41b341f6b01ea5f90648c068d`. The first-page image was also inspected to verify the constant. This is the sole published deep-theorem input to PRO-07-L15; the optional Kummer-degree improvement in (1.11) is not invoked.

### Pinned project sources

All project sources below refer to the commit `d3214ab3cca2a42008a472f947825ba8df06fa7b`. They are AI research records whose stated verification statuses must be read with their scope; they are not publications or human referee reports.

**[R1]** Project R3, [“How many factorial primes are needed to exclude a square?”](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-prime-prefix-roots.md), claims R3.19–R3.24. Full text inspected.

**[R2]** Project R3, [binary interval certificates](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-binary-interval-certificates.md), claims R3.40–R3.43. Full text inspected.

**[R3]** Project R3, [binary contraction](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-binary-contraction.md), including R3.60–R3.66. Written proofs and corresponding SQL statuses inspected.

**[R4]** Project [R3.23 digest](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/R3.23.md), inspected; its finite certificate and archived execution record were not rerun.

**[R5]** Project [claims.sql](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/claims.sql), [README](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/README.md), [INDEX](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/INDEX.md), [DIGEST](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/DIGEST.md), [problem digest](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/P.md), and [AGENTS](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/AGENTS.md), consulted as described in Section 16.

## Appendix A. Complete reproducible experiment

The code and exact recorded output below form part of this manuscript. Save the Python block as `pro07_experiments.py` and run the command shown. The local execution used the same file under `pro07_work/`.

Command (from the directory containing the extracted file):

```bash
python3 pro07_experiments.py > pro07_experiments.out
```

Actual command used in this session:

```bash
python3 pro07_work/pro07_experiments.py > pro07_work/pro07_experiments.out
```

Input bounds are fixed in the program: target indices 4 through 100, complete factorial root sets 2 through 59, direct 2-adic enumeration for exponents 1 through 10, and the arbitrary-chain check for parameters 3 through 20. The script also checks the small nonsolutions at indices 2 and 3.

### Program

```python
#!/usr/bin/env python3
"""Exact PRO-07 checks. Python >= 3.8, standard library only.

Run: python3 pro07_experiments.py
No probabilistic decisions and no floating point arithmetic are used.
"""

from math import factorial, isqrt

MAX_TARGET = 100


def primes_up_to(n):
    marks = [True] * (n + 1)
    if n >= 0:
        marks[0] = False
    if n >= 1:
        marks[1] = False
    for p in range(2, isqrt(n) + 1):
        if marks[p]:
            for multiple in range(p * p, n + 1, p):
                marks[multiple] = False
    return [p for p in range(2, n + 1) if marks[p]]


def local_roots(p, exponent):
    q = p**exponent
    if p != 2:
        return [1, q - 1]
    if exponent == 1:
        return [1]
    if exponent == 2:
        return [1, 3]
    return sorted([1, q - 1, 1 + q // 2, q // 2 - 1])


def factorial_prime_powers(n):
    powers = []
    for p in primes_up_to(n):
        quotient, exponent = n, 0
        while quotient:
            quotient //= p
            exponent += quotient
        powers.append((p, exponent, p**exponent))
    return powers


def crt_roots(n):
    """Independent method B: Legendre valuations + prime-power roots + CRT."""
    roots, modulus = [0], 1
    for p, exponent, q in factorial_prime_powers(n):
        inv = pow(modulus, -1, q)
        roots = [
            r + modulus * (((a - r) * inv) % q)
            for r in roots
            for a in local_roots(p, exponent)
        ]
        modulus *= q
    assert modulus == factorial(n)
    assert len(roots) == len(set(roots))
    return set(roots)


def literal_lift(states, k, f):
    """Independent method A: every digit at every currently reachable state."""
    lifted = {}
    for r, c in states.items():
        assert r * r - 1 == c * f and 0 <= r < f
        count = 0
        for digit in range(k + 1):
            numerator = c + 2 * digit * r + digit * digit * f
            if numerator % (k + 1) == 0:
                s = r + digit * f
                assert s not in lifted
                lifted[s] = numerator // (k + 1)
                count += 1
        if k >= 4 and k % 2 == 1 and c % 2 == 1:
            assert count == 0  # Odd carry cannot lift at an even next index.
    return lifted


def height(n):
    h, f = 1, 1
    bound = isqrt(factorial(n) + 1)
    while f <= bound:
        h += 1
        f *= h
    return h, bound


def valuation(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def last_zero_index(r, h, stop):
    """Method A for a zero run: repeatedly divide the exact carry."""
    c = (r * r - 1) // factorial(h)
    assert r * r - 1 == c * factorial(h)
    j = h
    while j < stop and c % (j + 1) == 0:
        c //= j + 1
        j += 1
    return j


def last_zero_index_local(r, h, stop, local_data):
    """Method B: check membership separately at all prime-power moduli."""
    j = h
    for k in range(h + 1, stop + 1):
        if not all(r % q in roots for q, roots in local_data[k]):
            break
        j = k
    return j


def main():
    # Negative controls for omission of either exceptional 2-adic branch.
    for e in range(1, 11):
        q = 2**e
        brute = [a for a in range(q) if (a * a - 1) % q == 0]
        assert brute == local_roots(2, e)
    print("2-adic local roots: formulas agree with direct enumeration for e=1..10")

    max_lift = max(50, height(MAX_TARGET)[0])
    needed = {height(n)[0] for n in range(4, MAX_TARGET + 1)}
    local_data = {
        n: [(q, set(local_roots(p, e))) for p, e, q in factorial_prime_powers(n)]
        for n in range(2, MAX_TARGET + 1)
    }
    starts_by_target = {}
    counts = {}
    brown_full = []
    compression_counterexample = None
    states, f = {1: 0}, 2
    for n in range(2, max_lift + 1):
        if n > 2:
            states = literal_lift(states, n - 1, f)
            f *= n
        independent = crt_roots(n)
        assert set(states) == independent
        counts[n] = len(states)
        assert all(r * r - 1 == c * f for r, c in states.items())
        assert states[1] == 0
        assert states[f - 1] == f - 2
        # Both trivial paths are reachable; their digits are respectively 0 and k.
        if n < max_lift:
            assert (0 + 2 * 0 * 1 + 0 * 0 * f) % (n + 1) == 0
            assert ((f - 2) + 2 * n * (f - 1) + n * n * f) % (n + 1) == 0
            assert (f - 1) + n * f == (n + 1) * f - 1
        if n >= 4:
            e = valuation(f, 2)
            exceptional = {1 + 2 ** (e - 1), 2 ** (e - 1) - 1}
            assert all(
                (c % 2 == 1) == (r % (2**e) in exceptional) for r, c in states.items()
            )
        if compression_counterexample is None and 4 <= n <= 20:
            compressed = {}
            for r in sorted(states):
                if r in [1, f - 1]:
                    continue
                c = states[r]
                key = (r % 8, c % 8)
                accepts_zero = c % (n + 1) == 0
                if key in compressed and compressed[key][2] != accepts_zero:
                    compression_counterexample = (
                        n,
                        key,
                        compressed[key],
                        (r, c, accepts_zero),
                    )
                    break
                compressed[key] = (r, c, accepts_zero)
        bound = isqrt(f + 1)
        found = sorted(r for r in states if 1 < r <= bound)
        expected = [bound] if bound * bound == f + 1 else []
        assert found == expected
        brown_full.extend((n, r) for r in found)
        if n == 4:
            roots_at_four = sorted(states)
        if n in needed:
            for target in range(4, MAX_TARGET + 1):
                h, bound = height(target)
                if h == n:
                    bounded = sorted(r for r in states if 1 < r <= bound)
                    assert bounded == sorted(r for r in independent if 1 < r <= bound)
                    starts_by_target[target] = bounded
    print(
        "Complete root sets: literal lifting = independent CRT for n=2.."
        + str(max_lift)
    )
    print(
        "Selected root counts:",
        [
            (n, counts[n])
            for n in [2, 3, 4, 5, 7, 10, 20, 30, 40, 50, 59]
            if n in counts
        ],
    )
    print("Roots modulo 4!:", roots_at_four)
    print(
        "Trivial controls: r=1, c=0 and r=n!-1, c=n!-2 pass at every n=2.."
        + str(max_lift)
    )
    print(
        "Parity control: odd carry iff exceptional 2-adic root for n=4.."
        + str(max_lift)
    )
    print("Even-index rejection: every odd-carry parent at an odd k>=5 has zero lifts")
    print(
        "Brown solutions from complete root sets for n=2.." + str(max_lift) + ":",
        brown_full,
    )
    assert compression_counterexample is not None
    print(
        "Compression collision (k, (r mod8,c mod8), (r,c,zero works), (r,c,zero works)):",
        compression_counterexample,
    )

    brown = []
    rows = []
    best = (-1, None)
    penultimate_from_runs = []
    for n in range(4, MAX_TARGET + 1):
        h, bound = height(n)
        starts = starts_by_target[n]
        candidates, survivors = [], []
        for r in starts:
            j = last_zero_index(r, h, n)
            assert j == last_zero_index_local(r, h, n, local_data)
            if j >= n - 1:
                penultimate_from_runs.append((n, r, (r * r - 1) // factorial(n - 1)))
            if j == n:
                survivors.append(r)
            else:
                # Final zero fails exactly because the next carry is nonintegral.
                c = (r * r - 1) // factorial(j)
                assert c % (j + 1) != 0
                candidates.append((j - h, r, j))
        # Third independent decision: integer square root of n!+1.
        expected = [bound] if bound * bound == factorial(n) + 1 else []
        assert survivors == expected
        brown.extend((n, r) for r in survivors)
        if candidates:
            longest = max(a for a, r, j in candidates)
            r, j = min((r, j) for a, r, j in candidates if a == longest)
            row = (n, h, bound, len(starts), longest, r, j)
            if longest > best[0]:
                best = (longest, row)
        else:
            row = (n, h, bound, len(starts), None, None, None)
        rows.append(row)
    print(
        "Brown solutions from bounded starts for n=4.." + str(MAX_TARGET) + ":", brown
    )
    penultimate_from_carries = []
    for n in range(4, MAX_TARGET + 1):
        f = factorial(n - 1)
        for c in range(1, n + 1):
            r = isqrt(1 + c * f)
            if r * r == 1 + c * f:
                penultimate_from_carries.append((n, r, c))
    assert penultimate_from_runs == penultimate_from_carries
    print(
        "Penultimate carry c=1..n agrees with bounded trajectories for n=4.."
        + str(MAX_TARGET)
    )
    print(
        "All false penultimate triples (n,r,c):",
        [(n, r, c) for n, r, c in penultimate_from_carries if c < n],
    )
    print("Known-solution trajectories; rows are (k, r_k, c_k, d_k), last d=None:")
    for n, m in brown:
        h, bound = height(n)
        trajectory = []
        for k in range(2, n + 1):
            fk = factorial(k)
            r = m % fk
            c = (r * r - 1) // fk
            assert (r * r - 1) % fk == 0
            digit = None if k == n else (m % factorial(k + 1) - r) // fk
            trajectory.append((k, r, c, digit))
        e = valuation(factorial(n), 2)
        assert m % (2**e) in [1 + 2 ** (e - 1), 2 ** (e - 1) - 1]
        print(
            (n, m),
            "h=",
            h,
            "trajectory=",
            trajectory,
            "terminal 2-adic residue=",
            m % (2**e),
            "mod",
            2**e,
        )

    print(
        "False-run summary: n,h,H,number of starts,maximum zero digits,least witness,ending j"
    )
    for row in rows:
        n = row[0]
        if n <= 20 or n % 5 == 0:
            print(row)
    print("First occurrence of the longest false run in this range:", best[1])
    n, h, bound, count, length, r, j = best[1]
    print(
        "Longest false witness detailed:",
        {
            "n": n,
            "h": h,
            "r": r,
            "j": j,
            "c_h": (r * r - 1) // factorial(h),
            "c_j": (r * r - 1) // factorial(j),
            "next_divisor": j + 1,
            "next_remainder": ((r * r - 1) // factorial(j)) % (j + 1),
        },
    )
    # Exact survival counts by horizon for the displayed worst case.
    starts = starts_by_target[n]
    print(
        "Survivors at each index for that n:",
        [
            (k, sum(last_zero_index(s, h, n) >= k for s in starts))
            for k in range(h, n + 1)
        ],
    )
    two_adic_survivors = []
    for n in range(4, MAX_TARGET + 1):
        h, bound = height(n)
        e_final = valuation(factorial(n), 2)
        e_start = valuation(factorial(h), 2)
        f_start = factorial(h)
        from_carry = [
            r
            for r in starts_by_target[n]
            if valuation((r * r - 1) // f_start, 2) >= e_final - e_start
        ]
        q = 2**e_final
        allowed = set(local_roots(2, e_final))
        from_local_root = [r for r in starts_by_target[n] if r % q in allowed]
        assert from_carry == from_local_root
        if from_carry:
            two_adic_survivors.append((n, len(from_carry), min(from_carry)))
    print(
        "2-adic future screen, all nonempty targets (n,count,least r) in n=4.."
        + str(MAX_TARGET)
        + ":",
        two_adic_survivors,
    )

    chain_example = None
    for t in range(3, 21):
        a = 2 ** (t - 1) - 1
        r = 2**t - 1
        target = 2 ** (t + 2) * a
        bound = isqrt(target + 1)
        assert 2 * a <= bound < 4 * a and 1 < r <= bound
        assert r * r - 1 == 2 ** (t + 1) * a
        # The prefix begins with r_1=1 and d_1=1, then d_2=...=d_t=0.
        residue, carry = 1, 0
        zero_digits = 0
        for i in range(1, t + 1):
            modulus = 2**i * a
            digit = 1 if i == 1 else 0
            numerator = carry + 2 * digit * residue + digit * digit * modulus
            assert numerator % 2 == 0
            residue += digit * modulus
            carry = numerator // 2
            assert residue == r % (2 * modulus)
            assert residue * residue - 1 == carry * (2 * modulus)
            zero_digits += digit == 0
        assert residue == r and carry == 1 and zero_digits == t - 1
        final_modulus = 2 ** (t + 1) * a
        assert all((carry + 2 * d * r + d * d * final_modulus) % 2 != 0 for d in [0, 1])
        if t == 10:
            chain_example = {
                "t": t,
                "A": a,
                "r": r,
                "target_modulus": target,
                "H": bound,
                "h": 2,
                "zero_digits": zero_digits,
                "last_index": t + 1,
                "terminal_carry": carry,
            }
    print(
        "Arbitrary-chain family verified for t=3..20; zero length=t-1; final step has no lift"
    )
    print("Arbitrary-chain example:", chain_example)
    print("All assertions passed.")


if __name__ == "__main__":
    main()
```

### Exact recorded output

```text
2-adic local roots: formulas agree with direct enumeration for e=1..10
Complete root sets: literal lifting = independent CRT for n=2..59
Selected root counts: [(2, 1), (3, 2), (4, 8), (5, 16), (7, 32), (10, 32), (20, 512), (30, 2048), (40, 8192), (50, 65536), (59, 262144)]
Roots modulo 4!: [1, 5, 7, 11, 13, 17, 19, 23]
Trivial controls: r=1, c=0 and r=n!-1, c=n!-2 pass at every n=2..59
Parity control: odd carry iff exceptional 2-adic root for n=4..59
Even-index rejection: every odd-carry parent at an odd k>=5 has zero lifts
Brown solutions from complete root sets for n=2..59: [(4, 5), (5, 11), (7, 71)]
Compression collision (k, (r mod8,c mod8), (r,c,zero works), (r,c,zero works)): (6, (7, 7), (71, 7, True), (199, 55, False))
Brown solutions from bounded starts for n=4..100: [(4, 5), (5, 11), (7, 71)]
Penultimate carry c=1..n agrees with bounded trajectories for n=4..100
All false penultimate triples (n,r,c): [(5, 5, 1), (5, 7, 2), (6, 11, 1), (6, 19, 3), (8, 71, 1), (9, 449, 5)]
Known-solution trajectories; rows are (k, r_k, c_k, d_k), last d=None:
(4, 5) h= 3 trajectory= [(2, 1, 0, 2), (3, 5, 4, 0), (4, 5, 1, None)] terminal 2-adic residue= 5 mod 8
(5, 11) h= 4 trajectory= [(2, 1, 0, 2), (3, 5, 4, 1), (4, 11, 5, 0), (5, 11, 1, None)] terminal 2-adic residue= 3 mod 8
(7, 71) h= 5 trajectory= [(2, 1, 0, 2), (3, 5, 4, 3), (4, 23, 22, 2), (5, 71, 42, 0), (6, 71, 7, 0), (7, 71, 1, None)] terminal 2-adic residue= 7 mod 16
False-run summary: n,h,H,number of starts,maximum zero digits,least witness,ending j
(4, 3, 5, 1, None, None, None)
(5, 4, 11, 3, 0, 5, 4)
(6, 5, 26, 2, 0, 11, 5)
(7, 5, 71, 9, 0, 11, 5)
(8, 6, 200, 4, 1, 71, 7)
(9, 6, 602, 12, 2, 449, 8)
(10, 7, 1904, 11, 1, 449, 8)
(11, 8, 6317, 4, 0, 449, 8)
(12, 8, 21886, 17, 0, 449, 8)
(13, 9, 78911, 5, 0, 28351, 9)
(14, 9, 295259, 25, 2, 246401, 11)
(15, 10, 1143535, 10, 1, 246401, 11)
(16, 11, 4574143, 8, 0, 246401, 11)
(17, 11, 18859677, 28, 1, 15551999, 12)
(18, 12, 80014834, 9, 1, 60810751, 13)
(19, 12, 348776576, 46, 2, 179379199, 14)
(20, 13, 1559776268, 31, 1, 179379199, 14)
(25, 16, 3938427356614, 25, 3, 1182699520001, 19)
(30, 19, 16286585271694955, 70, 1, 5170556518399999, 20)
(35, 22, 101652092779175702171, 46, 1, 6600265256632319999, 23)
(40, 25, 903280290523322408635610, 55, 0, 3302541185094409781249, 25)
(45, 28, 10937194378152021970306618007, 25, 1, 865688794292138152713781249, 29)
(50, 30, 174396368086360611696209329639024, 1331, 1, 3748802539530398147678985781249, 31)
(55, 33, 3563201278858419461033351267854721464, 1707, 2, 153495647598745969035589577974218751, 35)
(60, 36, 91219444817107882594696857529818207676198, 1005, 2, 38073256174817789877438661420646399999999, 38)
(65, 39, 2871872314724746021942727901945240734448707786, 1142, 2, 1376739260765000870261703849958965247999999999, 41)
(70, 42, 109446661301155695857080695109221322834464193656741, 1280, 2, 47125849530927629708589171651880147079523574218751, 44)
(75, 45, 4980877514193196669713282991946078429827937232372941867, 1384, 2, 898539820667274420440681748233692591885242723574218751, 47)
(80, 48, 267524684928818862621490012042605003730753817304274266583374, 1381, 2, 105298890218447039319276816991420156142469900807836425781249, 50)
(85, 50, 16784231035053557904028966906346483792025484094796637394973403970, 36164, 2, 512304028914165102789258515043198778250205157392383999999999999, 52)
(90, 53, 1218899489080933816973227253068021382231629321448981884930371490328689, 37380, 2, 135174940575948239731428439324102311003402861885783665159836425781249, 55)
(95, 56, 101636501751285493870798488028947073709983082260934656117721845292980988580, 18720, 2, 4125342191250984718744826912095031021548337971407803540695559836425781249, 58)
(100, 59, 9660549437994929731330008703623090686749740703966627762447361940629179634967623, 18261, 2, 683714883986149290616724269289526405463253462188724450921493299200000000000001, 61)
First occurrence of the longest false run in this range: (25, 16, 3938427356614, 25, 3, 1182699520001, 19)
Longest false witness detailed: {'n': 25, 'h': 16, 'r': 1182699520001, 'j': 19, 'c_h': 66854284830, 'c_j': 11498845, 'next_divisor': 20, 'next_remainder': 5}
Survivors at each index for that n: [(16, 25), (17, 3), (18, 1), (19, 1), (20, 0), (21, 0), (22, 0), (23, 0), (24, 0), (25, 0)]
2-adic future screen, all nonempty targets (n,count,least r) in n=4..100: [(4, 1, 5), (5, 3, 5), (7, 4, 31), (9, 1, 449), (11, 1, 4481), (12, 1, 8191), (15, 1, 1024001), (26, 1, 5818703413249), (27, 1, 79881043967999), (31, 1, 46723842286026751), (38, 1, 9793074879308759040001)]
Arbitrary-chain family verified for t=3..20; zero length=t-1; final step has no lift
Arbitrary-chain example: {'t': 10, 'A': 511, 'r': 1023, 'target_modulus': 2093056, 'H': 1446, 'h': 2, 'zero_digits': 9, 'last_index': 11, 'terminal_carry': 1}
All assertions passed.
```

### Integrity and execution status

The embedded program and output have the following SHA-256 values (UTF-8, Unix newlines):

```text
02eb11ab28062b35e44490a6b27f67d2790378c1855aaf43fbf3651c99cfa658  pro07_experiments.py
62990539849a7b9412bd312d61837457f997dc86e32aff685872eccb78f59f7b  pro07_experiments.out
```

All displayed experiments were run; all assertions passed. The Python block was also extracted from this manuscript and executed again: it matched the original program byte for byte, and its stdout matched the recorded output byte for byte, with empty stderr. The complete root-set comparison stops at 59, while the bounded-start, zero-run, penultimate-carry, and final-square comparisons stop at target 100. No claim is made to have enumerated the complete root set modulo 100!. No larger computational range is reported or implied.

## Appendix B. Exact least roots and false runs through target 250

Two independently structured least-root algorithms agree at every factorial index 4 through 148; complete literal digit lifting supplies a third comparison through 40. The exact inequality rho(148)>H_250 closes the target range. The constant root is excluded, all four 2-adic classes are retained, and genuine Brown trajectories are removed when measuring false runs.

Save the following program as `least_roots.py` in a fresh directory. It requires Python 3.8 or later and only the standard library. The actual runs used Python 3.12.16. Run exactly:

```bash
python3 least_roots.py --max-target 250 > least_roots_250.out
cat least_roots_250.out
```

### Program

```python
#!/usr/bin/env python3
"""Exact least factorial roots and longest false runs; Python 3.8+ stdlib."""

from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from hashlib import sha256
from math import factorial, isqrt, prod


def primes(n):
    a = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        a[0] = 0
    if n >= 1:
        a[1] = 0
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p * p : n + 1 : p] = b"\x00" * (((n - p * p) // p) + 1)
    return [p for p in range(2, n + 1) if a[p]]


def local_roots(p, e):
    q = p**e
    if p != 2:
        return [1, q - 1]
    if e == 1:
        return [1]
    if e == 2:
        return [1, 3]
    return [1, q - 1, 1 + q // 2, q // 2 - 1]


def half_roots(blocks):
    roots, modulus = [0], 1
    for p, e, q in blocks:
        inv = pow(modulus, -1, q)
        roots = [
            r + modulus * (((a - r) * inv) % q)
            for r in roots
            for a in local_roots(p, e)
        ]
        modulus *= q
    return modulus, roots


def least_root_crt(n):
    """Method A: square-root CRT halves and cyclic successor searches."""
    blocks = []
    for p in primes(n):
        q, e = n, 0
        while q:
            q //= p
            e += q
        blocks.append((p, e, p**e))
    groups, counts = [[], []], [1, 1]
    for b in blocks:
        side = 0 if counts[0] <= counts[1] else 1
        groups[side].append(b)
        counts[side] *= len(local_roots(b[0], b[1]))
    A, left = half_roots(groups[0])
    B, right = half_roots(groups[1])
    M = A * B
    assert M == factorial(n)
    ib, ia = pow(B, -1, A), pow(A, -1, B)
    ys = sorted(A * ((v * ia) % B) for v in right)
    best = M
    for u in left:
        x = B * ((u * ib) % A)
        for wrap in (0, 1):
            pos = bisect_left(ys, wrap * M + 2 - x)
            if pos < len(ys):
                r = x + ys[pos] - wrap * M
                if 1 < r < best:
                    best = r
    assert 1 < best < M and (best * best - 1) % M == 0
    return best


def subset_sums(weights, modulus):
    values = [0]
    for w in weights:
        values += [(s + w) % modulus for s in values]
    return sorted(values)


def least_root_pronic(n):
    """Method B: pronic idempotents and a two-pointer predecessor scan."""
    M = factorial(n)
    N = M // 4
    # Independent factor exponents: divide the actual integer N.
    remaining, powers = N, []
    for p in primes(n):
        q = 1
        while remaining % p == 0:
            remaining //= p
            q *= p
        if q > 1:
            powers.append(q)
    assert remaining == 1 and prod(powers) == N
    weights = [(N // q) * pow(N // q, -1, q) for q in powers]
    cut = len(weights) // 2
    left = subset_sums(weights[:cut], N)
    right = subset_sums(weights[cut:], N)
    # Largest x+y strictly below N; its complement gives a positive pronic root.
    largest, j = 0, len(right) - 1
    for x in left:
        while j >= 0 and x + right[j] >= N:
            j -= 1
        if j >= 0:
            largest = max(largest, x + right[j])
    # For x+y>=N the largest residue is achieved by the largest sum.
    total = left[-1] + right[-1]
    if total >= N:
        largest = max(largest, total - N)
    assert 0 < largest < N
    a = N - largest
    r = 2 * a + 1
    assert 1 < r < M and (r * r - 1) % M == 0
    return r


def direct_lift(states, k, f):
    out = {}
    for r, c in states.items():
        for d in range(k + 1):
            numerator = c + 2 * d * r + d * d * f
            if numerator % (k + 1) == 0:
                out[r + d * f] = numerator // (k + 1)
    return out


def last_index(r, h, stop):
    c = (r * r - 1) // factorial(h)
    assert c * factorial(h) == r * r - 1
    j = h
    while j < stop and c % (j + 1) == 0:
        c //= j + 1
        j += 1
    return j


def main(limit):
    assert limit >= 100
    facts = [factorial(n) for n in range(2 * limit + 2)]
    heights = [isqrt(f + 1) for f in facts]
    rho = {2: 3, 3: 5}  # At 2!, least positive nontrivial integer root is 3.
    # Explicit finite root enumeration independently validates both MITM methods.
    small, states, f = {2: {1: 0}}, {1: 0}, 2
    for k in range(2, 40):
        states = direct_lift(states, k, f)
        f *= k + 1
        small[k + 1] = states
    n = 4
    while True:
        a = least_root_crt(n)
        b = least_root_pronic(n)
        assert a == b
        assert a >= rho[n - 1]
        if n <= 40:
            assert a == min(r for r in small[n] if r > 1)
        rho[n] = a
        if a > heights[limit]:
            stop = n
            break
        n += 1
    print(
        "Both independent least-root methods agree for factorial indices 4.."
        + str(stop)
    )
    print("Full literal digit lifting agrees with both for indices 4..40")
    print("Largest computed root-set half:", 2 ** ((len(primes(stop)) + 2) // 2))
    print("Stopping index:", stop, "; rho(stop) exceeds H_" + str(limit))
    digest = sha256(
        "".join(f"{j}:{rho[j]}\n" for j in sorted(rho) if j >= 4).encode()
    ).hexdigest()
    print("SHA256 of canonical j:rho(j) lines:", digest)
    brown, records, best, last_record = [], [], -1, None
    rows = []
    for target in range(4, limit + 1):
        H = heights[target]
        h = bisect_right(facts, H)
        if H * H == facts[target] + 1:
            brown.append((target, H))
            assert target in (4, 5, 7)  # A surprise would stop, not be discarded.
            eligible = [r for r in small[h] if 1 < r <= H]
            false = [
                (last_index(r, h, target) - h, r, last_index(r, h, target))
                for r in eligible
                if last_index(r, h, target) < target
            ]
            if not false:
                rows.append((target, h, None, None, None))
                continue
            length = max(t[0] for t in false)
            r, j = min((r, j) for length0, r, j in false if length0 == length)
        else:
            candidates = [j for j in range(h, min(target, stop)) if rho[j] <= H]
            if not candidates:
                rows.append((target, h, None, None, None))
                continue
            j = max(candidates)
            r = rho[j]
            length = j - h
            assert last_index(r, h, target) == j
            assert j < target
        rows.append((target, h, length, r, j))
        if length > best:
            best = length
            last_record = (target, h, length, r, j)
            records.append(last_record)
    print("Brown square checks:", brown)
    print("Record false runs (target,h,length,least witness,ending index):")
    for row in records:
        print(row)
    print(
        "New long-run final digit audits (target,next index,carry parity,allowed digits):"
    )
    for target, h, length, r, j in records:
        if length >= 4:
            c = (r * r - 1) // facts[j]
            digits = [
                d
                for d in range(j + 1)
                if (c + 2 * d * r + d * d * facts[j]) % (j + 1) == 0
            ]
            print((target, j + 1, c % 2, digits))
    print("Maximum false-run length for every target 4.." + str(limit) + ":", best)
    target, h, length, r, j = last_record
    print(
        "Final record carries:", [(k, (r * r - 1) // facts[k]) for k in range(h, j + 1)]
    )
    print(
        "Final record failure:",
        {
            "next_index": j + 1,
            "carry_remainder": ((r * r - 1) // facts[j]) % (j + 1),
            "target_height": heights[target],
        },
    )
    # A nontrivial root is eligible for false targets exactly on one integer interval.
    earliest = bisect_right(facts, r * r - 1)
    latest = bisect_right(facts, facts[j] * facts[j] - 2) - 1
    assert earliest == target
    assert earliest <= latest
    assert all(r <= heights[t] < facts[j] for t in range(earliest, latest + 1))
    assert heights[earliest - 1] < r or facts[earliest - 1] == r * r - 1
    assert heights[latest + 1] >= facts[j]
    print("Final record false-target interval:", (earliest, latest))
    print("All assertions passed.")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--max-target", type=int, default=250)
    args = parser.parse_args()
    main(args.max_target)
```

### Exact recorded output

```text
Both independent least-root methods agree for factorial indices 4..148
Full literal digit lifting agrees with both for indices 4..40
Largest computed root-set half: 262144
Stopping index: 148 ; rho(stop) exceeds H_250
SHA256 of canonical j:rho(j) lines: 9eb04c82deb4f64cee0149ead6aff41438aa499063771a66f3e23b971e4fb7a8
Brown square checks: [(4, 5), (5, 11), (7, 71)]
Record false runs (target,h,length,least witness,ending index):
(5, 4, 0, 5, 4)
(8, 6, 1, 71, 7)
(9, 6, 2, 449, 8)
(25, 16, 3, 1182699520001, 19)
(138, 80, 4, 17648390306169011839639144128682443799487651932212147955025417892419238531505005175676665663229788159999999999999999999, 84)
(213, 122, 5, 29979915927103357132191962878296480085294970730476142059259857596195965447482597906272360582272202984383719298433179580912548153750930330690949410428050689399033332128027751786760045215487480163574218751, 127)
New long-run final digit audits (target,next index,carry parity,allowed digits):
(138, 85, 1, [17])
(213, 128, 0, [17, 81])
Maximum false-run length for every target 4..250: 5
Final record carries: [(122, 9101684414944834174117112884324188870400983563738947494995777103101988833946819808181325634216439967620612761634972352115527289284032374075755683161414805892908340646248962797952152707580086477058026000), (123, 73997434267844180277374901498570641222772224095438597520290870756926738487372518765701834424523902175777339525487580098500221864097824179477688480987112243031775127205276120308554087053496638024862000), (124, 596753502160033711914313721762666461473969549156762883228152183523602729736875151336305116326805662707881770366835323375001789226595356286110390975702518088965928445203839679907694250431424500200500), (125, 4774028017280269695314509774101331691791756393254103065825217468188821837895001210690440930614445301663054162934682587000014313812762850288883127805620144711727427561630717439261554003451396001604), (126, 37889111248256108692972299794455013426918701533762722744644583080863665380119057227701912147733692870341699705830814182539796141371133732451453395282699561204185933028815217771917095265487269854), (127, 298339458647685895220254329090196956117470090817029312949957347093414688032433521477967812186879471420013383510478851831022016861190029389381522797501571348064456165581222187180449569019584802)]
Final record failure: {'next_index': 128, 'carry_remainder': 34, 'target_height': 31753402415494397407081188096904261537430519318070853668604896285244971794863984561126342959940512301217728821666022243620121861201073599724209880860845665448289513448811059074643643949865682637507731125}
Final record false-target interval: (213, 222)
All assertions passed.
```

### Integrity and execution status

| Artifact | SHA-256 |
|---|---|
| `least_roots.py` | `a9e0c2f98d3305a92f7d14ac91f2c8ac6993e24b17c47139b65cf762760498e8` |
| `least_roots_250.out` | `ae39c0525062e359e42b4025e2bbc3e90cb457767523605d4cc41b8ddd79abbd` |

Exit status was zero and every assertion passed. The program and stdout are reproduced in full; no omitted file, package, repository database, or unrun experiment is needed to reproduce this finite result.

## Appendix C. Two-method screen certificates through target 316

The requested endpoint 300 is covered by a final natural interval ending at 316. Methods A and B are compared with complete CRT for every target 4 through 100 and with direct integer enumeration for 4 through 9. Every interval anchor, endpoint, root congruence, and coverage adjacency is asserted. The code includes explicit completion assertions; all decisions use integers.

Save the following program as `pro07_screen_mitm.py` in a fresh directory. It requires Python 3.8 or later and only the standard library. The actual runs used Python 3.12.16. Run exactly:

```bash
python3 pro07_screen_mitm.py --last 300 > pro07_screen_mitm.out
cat pro07_screen_mitm.out
```

### Program

```python
#!/usr/bin/env python3
"""Exact least-root and interval search for the PRO-07 2-adic screen.

Python >= 3.8, standard library only. Run:
  python3 pro07_screen_mitm.py --last 300
"""

import argparse
from bisect import bisect_left
from math import factorial, isqrt
import hashlib
import json


def primes(n):
    a = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        a[0] = 0
    if n >= 1:
        a[1] = 0
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p * p : n + 1 : p] = bytes((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if a[p]]


def fact_v(n, p):
    v = 0
    while n:
        n //= p
        v += n
    return v


def h_index(n):
    H = isqrt(factorial(n) + 1)
    h, f = 1, 1
    while f <= H:
        h += 1
        f *= h
    return h, H


def local_roots(p, e):
    q = p**e
    if p != 2:
        return (1, q - 1)
    if e == 1:
        return (1,)
    if e == 2:
        return (1, 3)
    return (1, q - 1, q // 2 + 1, q // 2 - 1)


def screen_blocks(n):
    h, H = h_index(n)
    blocks = [(2, fact_v(n, 2))]
    blocks += [(p, fact_v(h, p)) for p in primes(h) if p != 2]
    modulus = 1
    for p, e in blocks:
        modulus *= p**e
    assert modulus == factorial(h) * 2 ** (fact_v(n, 2) - fact_v(h, 2))
    return h, H, modulus, blocks


def subset_sums(weights, modulus):
    sums = [0]
    for w in weights:
        sums += [(s + w) % modulus for s in sums]
    return sums


def successor(values, threshold):
    i = bisect_left(values, threshold)
    return values[i] if i < len(values) else values[0]


def min_root_idempotents(blocks):
    """Method A: CRT idempotents, odd-prime sign subset sums, four 2-offsets."""
    modulus = 1
    for p, e in blocks:
        modulus *= p**e
    weights = []
    two = None
    for p, e in blocks:
        q = p**e
        E = (modulus // q) * pow(modulus // q, -1, q)
        if p == 2:
            two = (e, E)
        else:
            weights.append((-2 * E) % modulus)
    cut = len(weights) // 2
    left = subset_sums(weights[:cut], modulus)
    right = sorted(subset_sums(weights[cut:], modulus))
    best = modulus
    for rho in local_roots(2, two[0]):
        beta = (1 + (rho - 1) * two[1]) % modulus
        for a in left:
            threshold = (2 - beta - a) % modulus
            b = successor(right, threshold)
            r = (beta + a + b) % modulus
            if 1 < r < best:
                best = r
    assert 1 < best < modulus and (best * best - 1) % modulus == 0
    return best, (len(left), len(right))


def crt_group(blocks):
    """Local CRT assembly used only by independent Method B / full oracle."""
    roots, modulus = [0], 1
    for p, e in blocks:
        q = p**e
        inverse = pow(modulus, -1, q)
        roots = [
            r + modulus * (((s - r) * inverse) % q)
            for r in roots
            for s in local_roots(p, e)
        ]
        modulus *= q
    return modulus, roots


def min_root_quotient(blocks):
    """Method B: r=u+U*k; minimize quotient k using roots on coprime V."""
    odd = blocks[1:]
    split = max(0, (len(odd) - 2) // 2)
    U, us = crt_group(blocks[:1] + odd[:split])
    V, vs = crt_group(odd[split:])
    assert V > 1
    inverse = pow(U, -1, V)
    transformed = sorted((v * inverse) % V for v in vs)
    best = U * V
    for u in us:
        k_min = 1 if u == 1 else 0
        shift = (u * inverse) % V
        value = successor(transformed, (shift + k_min) % V)
        k = (value - shift) % V
        if k >= k_min:
            r = u + U * k
            if 1 < r < best:
                best = r
    assert 1 < best < U * V and (best * best - 1) % (U * V) == 0
    return best, (len(us), len(vs))


def interval_end(root):
    """Largest b for which H_b < root; strict endpoint is essential."""
    limit = root * root - 1
    b, f = 1, 1
    while f * (b + 1) < limit:
        b += 1
        f *= b
    assert f < limit <= f * (b + 1)
    return b


def certify(first, last, max_half_bits):
    rows = []
    a = first
    while a <= last:
        h, H, modulus, blocks = screen_blocks(a)
        # Method B has odd-prime count + 2 binary bits of root multiplicity.
        bits = len(blocks) + 1
        if (bits + 1) // 2 > max_half_bits:
            print("RESOURCE_STOP", a, h, bits, flush=True)
            break
        r_a, sizes_a = min_root_idempotents(blocks)
        r_b, sizes_b = min_root_quotient(blocks)
        assert r_a == r_b
        assert modulus % factorial(h) == 0
        if r_a <= H:
            print("SURVIVOR", a, h, r_a, flush=True)
            a += 1
            continue
        b = interval_end(r_a)
        assert b >= a
        # Independent endpoint decisions: square comparison versus isqrt.
        assert isqrt(factorial(b) + 1) < r_a
        assert isqrt(factorial(b + 1) + 1) >= r_a
        row = dict(
            first=a,
            last=b,
            h=h,
            e2=fact_v(a, 2),
            prime_blocks=len(blocks),
            full_root_count=2**bits,
            method_a_sizes=sizes_a,
            method_b_sizes=sizes_b,
            least_root=r_a,
        )
        rows.append(row)
        print("INTERVAL", json.dumps(row, separators=(",", ":")), flush=True)
        a = b + 1
    return rows, a


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--last", type=int, default=300)
    parser.add_argument("--max-half-bits", type=int, default=20)
    args = parser.parse_args()
    # Three-method least-root comparison on every screen target through 100.
    for n in range(4, 101):
        h, H, M, blocks = screen_blocks(n)
        a, _ = min_root_idempotents(blocks)
        b, _ = min_root_quotient(blocks)
        _, full = crt_group(blocks)
        expected = min(r for r in full if r > 1)
        assert a == b == expected
        assert (a > H) == (not any(1 < r <= H for r in full))
    print("CROSSCHECK min-root methods A=B=full CRT for targets 4..100", flush=True)
    # Exhaustive integer oracle at the smallest moduli, independent of local formulas.
    for n in range(4, 10):
        _, _, M, blocks = screen_blocks(n)
        brute = next(r for r in range(2, M) if (r * r - 1) % M == 0)
        assert min_root_idempotents(blocks)[0] == brute
    print("CONTROL direct integer enumeration for targets 4..9", flush=True)
    rows, next_a = certify(39, args.last, args.max_half_bits)
    covered = rows[-1]["last"] if rows else 38
    assert rows and rows[0]["first"] == 39
    assert all(
        left["last"] + 1 == right["first"] for left, right in zip(rows, rows[1:])
    )
    assert covered >= args.last
    print(
        "COVERAGE",
        dict(first=39, last=covered, next_anchor=next_a, intervals=len(rows)),
        flush=True,
    )
    digest = hashlib.sha256(
        json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print("ROWS_SHA256", digest, flush=True)
    print("All assertions passed.", flush=True)


if __name__ == "__main__":
    main()
```

### Exact recorded output

```text
CROSSCHECK min-root methods A=B=full CRT for targets 4..100
CONTROL direct integer enumeration for targets 4..9
INTERVAL {"first":39,"last":40,"h":24,"e2":35,"prime_blocks":9,"full_root_count":1024,"method_a_sizes":[16,16],"method_b_sizes":[32,32],"least_root":5205092317913017221120001}
INTERVAL {"first":41,"last":42,"h":25,"e2":38,"prime_blocks":9,"full_root_count":1024,"method_a_sizes":[16,16],"method_b_sizes":[32,32],"least_root":183999053019787947254218751}
INTERVAL {"first":43,"last":45,"h":26,"e2":39,"prime_blocks":9,"full_root_count":1024,"method_a_sizes":[16,16],"method_b_sizes":[32,32],"least_root":52126761934355408355328000001}
INTERVAL {"first":46,"last":49,"h":28,"e2":42,"prime_blocks":9,"full_root_count":1024,"method_a_sizes":[16,16],"method_b_sizes":[32,32],"least_root":64785800031615092325477622218751}
INTERVAL {"first":50,"last":52,"h":30,"e2":47,"prime_blocks":10,"full_root_count":2048,"method_a_sizes":[16,32],"method_b_sizes":[32,64],"least_root":59398621517319361307729072905781249}
INTERVAL {"first":53,"last":56,"h":32,"e2":49,"prime_blocks":11,"full_root_count":4096,"method_a_sizes":[32,32],"method_b_sizes":[64,64],"least_root":49392369715118065018773106715894218751}
INTERVAL {"first":57,"last":58,"h":34,"e2":53,"prime_blocks":11,"full_root_count":4096,"method_a_sizes":[32,32],"method_b_sizes":[64,64],"least_root":4888136610482995903910589486858239999999}
INTERVAL {"first":59,"last":61,"h":36,"e2":54,"prime_blocks":11,"full_root_count":4096,"method_a_sizes":[32,32],"method_b_sizes":[64,64],"least_root":1861857684752514487250276994896227574218751}
INTERVAL {"first":62,"last":65,"h":37,"e2":57,"prime_blocks":12,"full_root_count":8192,"method_a_sizes":[32,64],"method_b_sizes":[64,128],"least_root":9063210470802261341496732875366844470025781249}
INTERVAL {"first":66,"last":71,"h":40,"e2":64,"prime_blocks":12,"full_root_count":8192,"method_a_sizes":[32,64],"method_b_sizes":[64,128],"least_root":1460563203485818555150792883585537176907420425781249}
INTERVAL {"first":72,"last":77,"h":43,"e2":70,"prime_blocks":14,"full_root_count":32768,"method_a_sizes":[64,128],"method_b_sizes":[128,256],"least_root":2091131047802873906520572935866149303070065283427574218751}
INTERVAL {"first":78,"last":82,"h":46,"e2":74,"prime_blocks":14,"full_root_count":32768,"method_a_sizes":[64,128],"method_b_sizes":[128,256],"least_root":106089669366371112521772047728298076142614285888663196425781249}
INTERVAL {"first":83,"last":88,"h":49,"e2":79,"prime_blocks":15,"full_root_count":65536,"method_a_sizes":[128,128],"method_b_sizes":[256,256],"least_root":24802175067253718962080263586037017592804780171814565314560000000001}
INTERVAL {"first":89,"last":96,"h":53,"e2":85,"prime_blocks":16,"full_root_count":131072,"method_a_sizes":[128,256],"method_b_sizes":[256,512],"least_root":4272643093390152378639699842452350725847117891542393678721324536163574218751}
INTERVAL {"first":97,"last":104,"h":57,"e2":94,"prime_blocks":16,"full_root_count":131072,"method_a_sizes":[128,256],"method_b_sizes":[256,512],"least_root":134719477110708819091578739648954618341615185297875363420863263963474439836425781249}
INTERVAL {"first":105,"last":112,"h":62,"e2":101,"prime_blocks":18,"full_root_count":524288,"method_a_sizes":[256,512],"method_b_sizes":[512,1024],"least_root":110282386376152712241651165269290221769914994683203852519386953690117800974489080163574218751}
INTERVAL {"first":113,"last":121,"h":66,"e2":109,"prime_blocks":18,"full_root_count":524288,"method_a_sizes":[256,512],"method_b_sizes":[512,1024],"least_root":39051190423000516420401780769850485417307611530184336411939026988984290159399194706176519836425781249}
INTERVAL {"first":122,"last":130,"h":71,"e2":117,"prime_blocks":20,"full_root_count":2097152,"method_a_sizes":[512,1024],"method_b_sizes":[1024,2048],"least_root":122365117172697903060026259881832022667139993055364234942869303947383373686590386738706144968447480163574218751}
INTERVAL {"first":131,"last":140,"h":76,"e2":128,"prime_blocks":21,"full_root_count":4194304,"method_a_sizes":[1024,1024],"method_b_sizes":[2048,2048],"least_root":13576533087908564947344529134663958406786606895004643105408591796382079803328083718132475764017750016671487480163574218751}
INTERVAL {"first":141,"last":150,"h":82,"e2":137,"prime_blocks":22,"full_root_count":8388608,"method_a_sizes":[1024,2048],"method_b_sizes":[2048,4096],"least_root":2548516403997701458444366935521230159704611146247939528414713001679542122590339720355283926394423947065791466765664512519836425781249}
INTERVAL {"first":151,"last":162,"h":88,"e2":146,"prime_blocks":23,"full_root_count":16777216,"method_a_sizes":[2048,2048],"method_b_sizes":[4096,4096],"least_root":44349955677382682451260332828035753761707459595797224759775798050376804930178673193863195048922827499464176861056822024619885215487480163574218751}
INTERVAL {"first":163,"last":175,"h":94,"e2":159,"prime_blocks":24,"full_root_count":33554432,"method_a_sizes":[2048,4096],"method_b_sizes":[4096,8192],"least_root":1438303012725838805441437375662477881814541146822485867135057091543584379129071350164525067951516822032374912488610287988755129532039841645215487480163574218751}
INTERVAL {"first":176,"last":190,"h":102,"e2":173,"prime_blocks":26,"full_root_count":134217728,"method_a_sizes":[4096,8192],"method_b_sizes":[8192,16384],"least_root":178206254323173807675822398508216246014882761703592345733627508605168305387198213691303873134387612281515114294200483736433252970921094252509081370624000000000000000000000000001}
INTERVAL {"first":191,"last":204,"h":110,"e2":184,"prime_blocks":29,"full_root_count":1073741824,"method_a_sizes":[16384,16384],"method_b_sizes":[32768,32768],"least_root":9235107836808943571028813311071437055310702738010072019312823728019724330128087317485927556306591478338230233126993880267298292897150913929084845784746852660871902003200000000000000000000000001}
INTERVAL {"first":205,"last":220,"h":118,"e2":200,"prime_blocks":30,"full_root_count":2147483648,"method_a_sizes":[16384,32768],"method_b_sizes":[32768,65536],"least_root":10722359890025241866447539107015476881898504204023261235309291053364913767084925582706330348193367366518215383471241113464580075023973501623144022953430306514910646757365562932678642325239954784512519836425781249}
INTERVAL {"first":221,"last":236,"h":127,"e2":215,"prime_blocks":31,"full_root_count":4294967296,"method_a_sizes":[32768,32768],"method_b_sizes":[65536,65536],"least_root":123405670718266794393333623173291344806014892724043885121173787915189423125132231573433334189294801583725177082001726095845167240195579417504107839503549626497047658683913087436154126201665881245488231786760045215487480163574218751}
INTERVAL {"first":237,"last":254,"h":136,"e2":231,"prime_blocks":32,"full_root_count":8589934592,"method_a_sizes":[32768,65536],"method_b_sizes":[65536,131072],"least_root":169533274096215571043907350421621084629904272897539959813774225634170906920574047655710418114608337278942411383225220834030273542260021950881826162015853786145262582749184681533349088956927130286293790390637945180651519999999999999999999999999999999999}
INTERVAL {"first":255,"last":273,"h":146,"e2":247,"prime_blocks":34,"full_root_count":34359738368,"method_a_sizes":[65536,131072],"method_b_sizes":[131072,262144],"least_root":104520004002537002716203751507225309624445309279894195083338030265551587742697191581278692393117465479245790188561061103463745401594200780684973934489033626030215016009037918211737485005538225834065438685207872908269748906560788432363821465599999999999999999999999999999999999}
INTERVAL {"first":274,"last":294,"h":156,"e2":271,"prime_blocks":36,"full_root_count":137438953472,"method_a_sizes":[131072,262144],"method_b_sizes":[262144,524288],"least_root":1451986133424702826884717609367341145460284944810322015806306889483493922357025768427754847583850718592640191690275902391484220381654544197122026050716476129851873919927350056825519960987273710148081205618936129927049930672574150821549555162812030083492635842969599999999999999999999999999999999999999}
INTERVAL {"first":295,"last":316,"h":168,"e2":290,"prime_blocks":39,"full_root_count":1099511627776,"method_a_sizes":[524288,524288],"method_b_sizes":[1048576,1048576],"least_root":15005271458375530039060311482979744838048258605667247397859465235856644338167754868483355463148549146437081245865065707559809432787147418595474110544152654126816439091218490307255604742377850302577528018118304699960988689563050024019411047827062356315029145956361262728731645102867979444738207781991786760045215487480163574218751}
COVERAGE {'first': 39, 'last': 316, 'next_anchor': 317, 'intervals': 30}
ROWS_SHA256 dec440b417d5611e7654687839deb894b74492c720acb566d23f2676f6ff27e2
All assertions passed.
```

### Integrity and execution status

| Artifact | SHA-256 |
|---|---|
| `pro07_screen_mitm.py` | `1afd5b8977a4dccac1f39e378f7f6da8ea2daa2a75f88d9b76054099c060db55` |
| `pro07_screen_mitm.out` | `ba2e73fbdf601e83f7813790f4fc9a15de10ce71c08a387320bb1c4544a12348` |

Exit status was zero and every assertion passed. The program and stdout are reproduced in full; no omitted file, package, repository database, or unrun experiment is needed to reproduce this finite result.

## Appendix D. Exact checks of the prefix and dyadic-neighbor statements

Literal factorial-digit lifting is compared with independently restricted prime-power CRT enumeration. The output states every tested range. The small dyadic families are checked by direct power enumeration and full CRT; the screen family also uses direct representative enumeration. The trivial root and the upper boundary root are explicit controls.

Save the following program as `theory_checks.py` in a fresh directory. It requires Python 3.8 or later and only the standard library. The actual runs used Python 3.12.16. Run exactly:

```bash
python3 theory_checks.py > theory_checks.out
cat theory_checks.out
```

### Program

```python
#!/usr/bin/env python3
"""PRO-07 continuation: exact checks of the prefix and dyadic-neighbor lemmas.

Run: python3 theory_checks.py
Python >= 3.8; standard library only.
"""

from math import factorial, isqrt


def primes(n):
    a = bytearray(b"\x01") * (n + 1)
    a[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if a[p]]


def exponent(n, p):
    e = 0
    while n:
        n //= p
        e += n
    return e


def roots_local(p, e):
    q = p**e
    if p != 2:
        return [1, q - 1]
    if e == 1:
        return [1]
    if e == 2:
        return [1, 3]
    return [1, q - 1, q // 2 - 1, q // 2 + 1]


def roots_crt(n, prefix=None, sign=None):
    """Prime-power method. Optionally require r=sign mod prefix!."""
    roots, modulus = [0], 1
    for p in primes(n):
        e = exponent(n, p)
        q = p**e
        local = roots_local(p, e)
        if prefix is not None and p <= prefix:
            old = p ** exponent(prefix, p)
            local = [r for r in local if (r - sign) % old == 0]
        inv = pow(modulus, -1, q)
        roots = [r + modulus * (((a - r) * inv) % q) for r in roots for a in local]
        modulus *= q
    assert modulus == factorial(n)
    return set(roots)


def lift(states, k, f):
    """Literal digit method; no prime-step formulas used."""
    out = set()
    for r in states:
        c, rem = divmod(r * r - 1, f)
        assert rem == 0
        for d in range(k + 1):
            if (c + 2 * d * r + d * d * f) % (k + 1) == 0:
                out.add(r + d * f)
    return out


def prefix_survivors(k, t):
    h, f = k + t, factorial(k)
    states = {1, f - 1}
    for i in range(k, h):
        states = lift(states, i, f)
        f *= i + 1
    assert 1 in states and f - 1 in states
    literal = {r for r in states if r > 1 and (r * r - 1) % factorial(h + 1) == 0}
    independent = set()
    for sign in (-1, 1):
        congruence_roots = roots_crt(h + 1, k, sign)
        if sign == 1:
            assert 1 in congruence_roots
        independent |= {r for r in congruence_roots if 1 < r < f}
    assert literal == independent
    if h >= 4:
        assert f - 1 not in literal
    return sorted(literal)


def power_of_two(x):
    return x > 0 and x & (x - 1) == 0


def dyadic_roots(h):
    f = factorial(h)
    direct = {
        2**a + sign
        for a in range(1, f.bit_length() + 1)
        for sign in (-1, 1)
        if 1 < 2**a + sign < f and ((2**a + sign) ** 2 - 1) % f == 0
    }
    independent = {
        r
        for r in roots_crt(h)
        if r > 1 and (power_of_two(r - 1) or power_of_two(r + 1))
    }
    assert direct == independent
    return sorted(direct)


def height(n):
    H, h = isqrt(factorial(n) + 1), 2
    while factorial(h) <= H:
        h += 1
    return h, H


def main():
    for e in range(1, 13):
        q = 2**e
        assert set(roots_local(2, e)) == {r for r in range(q) if (r * r - 1) % q == 0}
    print("Power-of-two roots: formulas equal brute force for 1<=e<=12.")
    pairs = [(h, r) for h in range(2, 9) for r in dyadic_roots(h)]
    assert pairs == [(3, 5), (4, 5), (4, 7), (4, 17), (5, 31), (8, 8191)]
    print("Dyadic-neighbor roots, 2<=h<=8:", pairs)
    survivors = []
    for n in range(4, 13):
        h, H = height(n)
        q = 2 ** exponent(n, 2)
        direct = [r for r in dyadic_roots(h) if r <= H and (r * r - 1) % q == 0]
        independent = [
            r
            for r in range(2, H + 1)
            if (power_of_two(r - 1) or power_of_two(r + 1))
            and (r * r - 1) % factorial(h) == 0
            and (r * r - 1) % q == 0
        ]
        assert direct == independent
        survivors += [(n, r) for r in direct]
    print("Dyadic-neighbor S2 survivors, 4<=n<=12:", survivors)
    exceptions = [(h, r) for h in range(3, 201) for r in prefix_survivors(h - 1, 1)]
    assert exceptions == [(3, 5), (4, 11), (4, 19), (5, 71)]
    print("One-level prefix exceptions, 3<=h<=200:", exceptions)
    ranges = []
    for t in range(1, 5):
        start = 16 * factorial(t)
        for k in range(start, start + 17):
            assert prefix_survivors(k, t) == []
        ranges.append((t, start, start + 16))
    print(
        "General prefix theorem: both methods find no survivor on (t,k_first,k_last):",
        ranges,
    )
    below_threshold = prefix_survivors(10, 3)
    assert below_threshold == [1524096001]
    r = below_threshold[0]
    h, H = height(20)
    assert h == 13 and r <= H
    c13 = (r * r - 1) // factorial(13)
    c14 = (r * r - 1) // factorial(14)
    assert (c13, c14, c14 % 15) == (373030490, 26645035, 10)
    print(
        "Below-threshold control (k,t,n,r,H,c13,c14,c14 mod15):",
        (10, 3, 20, r, H, c13, c14, c14 % 15),
    )
    all_roots, modulus = {1}, 2
    for k in range(2, 13):
        all_roots = lift(all_roots, k, modulus)
        modulus *= k + 1
        assert all_roots == roots_crt(k + 1)
        h = k
        if h < 6:
            continue
        f = factorial(h - 1)
        assert 1 in all_roots  # This control must be excluded from the gap.
        for r in all_roots:
            if 1 < r < factorial(h):
                a = r % f
                distance = min(a, f - a)
                assert distance * distance >= 2 * f + 1
    print("Nearest-multiple gap: both root methods checked all 1<r<h! for 6<=h<=12.")
    print("Controls: r=1 retained before exclusion; r=h!-1 tested separately.")
    print("All assertions passed.")


if __name__ == "__main__":
    main()
```

### Exact recorded output

```text
Power-of-two roots: formulas equal brute force for 1<=e<=12.
Dyadic-neighbor roots, 2<=h<=8: [(3, 5), (4, 5), (4, 7), (4, 17), (5, 31), (8, 8191)]
Dyadic-neighbor S2 survivors, 4<=n<=12: [(4, 5), (5, 5), (5, 7), (7, 31), (12, 8191)]
One-level prefix exceptions, 3<=h<=200: [(3, 5), (4, 11), (4, 19), (5, 71)]
General prefix theorem: both methods find no survivor on (t,k_first,k_last): [(1, 16, 32), (2, 32, 48), (3, 96, 112), (4, 384, 400)]
Below-threshold control (k,t,n,r,H,c13,c14,c14 mod15): (10, 3, 20, 1524096001, 1559776268, 373030490, 26645035, 10)
Nearest-multiple gap: both root methods checked all 1<r<h! for 6<=h<=12.
Controls: r=1 retained before exclusion; r=h!-1 tested separately.
All assertions passed.
```

### Integrity and execution status

| Artifact | SHA-256 |
|---|---|
| `theory_checks.py` | `cb478e5cc8c5b5cc1d6c8ad2c8135ee16af771905a083d6933b94605f31f960f` |
| `theory_checks.out` | `75e6bf75fe80a7164ae6e1630b76a7547f76823f8175418e15dce0420e28cab7` |

Exit status was zero and every assertion passed. The program and stdout are reproduced in full; no omitted file, package, repository database, or unrun experiment is needed to reproduce this finite result.
