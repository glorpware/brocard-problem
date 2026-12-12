# PRO-07 — Factorial digits, terminal roots, and the zero-run obstruction

**Date:** 12 December 2026.  
**Status:** Unconditional elementary deductions with complete written proofs, and finite exact computations checked by independent methods. All AI deductions are candidates pending independent mathematical review. No unconditional finiteness theorem or classification of Brown indices is obtained. No priority claim is made.

## 1. Strongest conclusion and its consequence for Brocard

The main obstruction found here is to a particular proposed pruning rule: keeping only factorial roots that can continue indefinitely. That rule discards every Brown solution.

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

The finite experiments reconstruct all known solutions, compare complete root sets through \(59!\), and exhaust all bounded starting states for target indices \(4\le n\le100\). The longest false zero run in that target range has three digits. These modest ranges validate the deductions and implementation; they do not improve the established computational frontier.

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

At an even composite step a parent must have even carry. Its two children have opposite carry parities. To see this, write one child residue as \(s\) and the other as \(s+q!/2\), with \(s<q!/2\). Their carries differ by

\[
\frac{(s+q!/2)^2-s^2}{q!}=s+\frac{q!}{4},
\]

which is odd because \(s\) is odd and \(8\mid q!\). Exactly one child is ordinary at the new full power of two.

Thus the state \((k,r,c)\) records the exact CRT residue together with an integer quotient that is determined by \(k,r\). The carry is not an additional independent arithmetic constraint. Its residue modulo the next index is useful because it supplies the next divisibility test without squaring a new large integer.

## 4. Proof and interpretation of the main result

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
- choices of one local root at each prime power dividing \(n!\), using all roots in (3.1).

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

## 8. Exact experiments and what they establish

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

### A future screen using only the power of two

The set \(\mathcal S_2(n)\) defined in (11.1) was checked for every target \(4\le n\le100\) in two ways: by the required 2-adic carry valuation and by the full local root residues at \(2^{v_2(n!)}\). These tests agreed on every bounded starting state. Its complete list of nonempty targets is:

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

## 9. Comparison with the closest existing work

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

The external literature establishes the background rather than any new theorem claimed here. Berndt–Galway's publisher abstract reports calculations through \(10^9\) [E1]; its complete article was not accessible in this session. Kihel–Luca, p.353, explicitly distinguish the factorial-square problem from conditional finiteness under weak Szpiro/abc [E2]. Overholt's original proof was located bibliographically but not inspected [E3].

The prime-mass asymptotics used in R3 have a primary source in Axler [E5], equations (8), (18), and (19). None is needed for PRO-07-L1–L8. Ordinary abc, stronger refinements, GRH, and the December 2026 announced results remain separate inputs; no result proved in this manuscript depends on any of them, and no numerical threshold has been inferred from an ineffective theorem.

## 10. Failed routes and precise remaining gaps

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

The maximum three-digit false run and the absence of penultimate false roots after target nine hold only in the tested range. No extrapolation to all \(n\) is justified.
The existing R3 interval certificates are substantial finite evidence, but they supply no automatic bound for discovery at every later interval.

## 11. Hostile review and next mathematical target

Two separate AI subtasks reviewed the local lifting and zero-run arguments; another subtask designed the independent arithmetic computations. This is an AI review record, not human verification and not a Lean proof.

The hostile checks identified or emphasized the following points, all reflected in the statements above:

- “Exceptional at the terminal level” must not be changed into “exceptional throughout the terminal zero run.” Equation (4.2) locates the exceptional suffix exactly; \(m=71\) supplies a counterexample to the broader wording.
- Infinite Brown endpoints, if they existed, could still have a diagonal infinite path of stable finite prefixes. The main theorem does not disprove such compactness arguments in general.
- The modulo-eight collision can be placed at the same actual target \(n=8,h=6,H=200\), so it is a relevant failure of that particular compression.
- The arbitrary-modulus theorem concerns the selected false root; it does not prove that the target modulus plus one is nonsquare.
- The pronic-to-square-root dictionary has two representatives and a factor-of-two height distinction.
- The transition \(3!\to4!\) is exceptional; applying the generic composite linearization there loses roots.
- The zero carry must be excluded before using positivity, valuations, minima, or the gcd endpoint criterion.

**Strongest objection left.** No argument here proves that every bounded nontrivial factorial root has a valuation deficit before the desired endpoint. The exact carry and CRT reformulations preserve that question. Therefore there is no proof of finiteness and no proof that the three known pairs are the complete list.

A useful next investigation is to fix a genuinely smaller local screen and measure exactly what it loses. One natural screen keeps the complete root condition at \(h(n)!\) but raises only its 2-adic modulus to \(2^{v_2(n!)}\):

\[
\mathcal S_2(n)=
\left\{\,r\in\mathbb Z:1<r\le H_n,\ 
h(n)!\mid r^2-1,\quad 2^{v_2(n!)}\mid r^2-1\,\right\}.
\tag{11.1}
\]

It is exactly the short-root set for
\[
\operatorname{lcm}\bigl(h(n)!,\,2^{v_2(n!)}\bigr).
\]
Every Brown candidate belongs to it, but it does not impose the missing odd-prime powers or new odd-prime signs. For example \(449\in\mathcal S_2(9)\), although it fails the ninth factorial step. This makes the loss explicit instead of assuming independence.

The next lemma to test is an effective uniform lower bound for the least nontrivial representative of this specified modulus, or a precisely stated augmentation by a small number of odd prime powers. A theorem asserting \(\mathcal S_2(n)=\varnothing\) beyond a specified onset would be stronger than the Brown exclusion there and requires proof; this manuscript makes no such assertion. The finite diagnostic in Appendix A is only a test of this proposed truncation.

An alternative next target is a deterministic bound for the maximum zero run among the exact sign assignments that survive such a truncated screen. It must retain the exceptional endpoint branches. Any proposed bound should first be tested against \(m=71\), the \(n=25\) false run, and the generic-chain family of Section 7.

## 12. Access, authorship, and delivery audit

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
| Remote branch / report commit | This revision is the initial checkpoint prepared for the authorized new branch. Exact read-back commit identifiers will be recorded in the continuation and pull request. |
| Project metadata | No official claim IDs, database writes, digest changes, index changes, or Lean registration |
| Local arithmetic | All assertions in Appendix A passed; exact ranges and methods are stated there |
| Repository checker | `python3 -I scripts/check.py` not run: no complete authorized checkout and its dependencies were available |
| Owner workspace checker | `python3 tools/check.py` not run: the owner workspace was unavailable |
| Lean | No Lean source is supplied or claimed; no pinned build or axiom audit was performed |
| Delivery | Initial standalone manuscript, followed by authorized branch delivery and continued research. Only this report is in scope. |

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

Only the manuscript is proposed for integration. The report's temporary labels PRO-07-L1–L8 do not register project claims.

## 13. References and source-inspection status

### Primary external references

**[E1]** Bruce C. Berndt and William F. Galway (2000), “On the Brocard–Ramanujan Diophantine Equation \(n!+1=m^2\),” *The Ramanujan Journal* **4**, 41–42. DOI: [10.1023/A:1009873805276](https://doi.org/10.1023/A:1009873805276). The [publisher abstract](https://link.springer.com/article/10.1023/A:1009873805276) was inspected and reports computation through \(10^9\). The complete article PDF was inaccessible; detailed methodology was not independently verified here.

**[E2]** Omar Kihel and Florian Luca (2008), “Variants of the Brocard–Ramanujan equation,” *Journal de théorie des nombres de Bordeaux* **20**(2), 353–363. DOI: [10.5802/jtnb.631](https://doi.org/10.5802/jtnb.631). [Full primary text](https://www.numdam.org/item/JTNB_2008__20_2_353_0.pdf), especially p.353, inspected. Used only for the distinction between the open problem and conditional finiteness, not as a proof of PRO-07.

**[E3]** Marius Overholt (1993), “The Diophantine Equation \(n!+1=m^2\),” *Bulletin of the London Mathematical Society* **25**(2), 104. DOI: [10.1112/blms/25.2.104](https://doi.org/10.1112/blms/25.2.104). Bibliographic record located; original proof inaccessible and unverified in this session. Its conditional scope is described by [E2], p.353.

**[E4]** Olivier Robert, Cameron L. Stewart, and Gérald Tenenbaum (2014), “A refinement of the abc conjecture,” *Bulletin of the London Mathematical Society* **46**, 1156–1166. DOI: [10.1112/blms/bdu069](https://doi.org/10.1112/blms/bdu069). [Author's full text](https://tenenb.perso.math.cnrs.fr/PPP/abc.pdf), Conjecture A, author-PDF p.2 / journal p.1157, inspected. The statement is a conjectural refinement, not ordinary abc or an unconditional theorem.

**[E5]** Christian Axler (2024), “Effective estimates for some functions defined over primes,” *Integers* **24**, A34, 34 pp. DOI: [10.5281/zenodo.10943995](https://doi.org/10.5281/zenodo.10943995). [Journal PDF](https://math.colgate.edu/~integers/y34/y34.pdf), equations (8), (18), and (19), pp.3 and 5, inspected for the R3 comparison. Not an input to the elementary main results.

**[E6]** NIST Digital Library of Mathematical Functions, Chapter 5, “Gamma Function,” §5.11(i), [equation (5.11.1)](https://dlmf.nist.gov/5.11.E1), inspected 12 December 2026. The logarithmic Stirling expansion is used solely for the explanatory asymptotic (2.4).

### Pinned project sources

All project sources below refer to the commit `d3214ab3cca2a42008a472f947825ba8df06fa7b`. They are AI research records whose stated verification statuses must be read with their scope; they are not publications or human referee reports.

**[R1]** Project R3, [“How many factorial primes are needed to exclude a square?”](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-prime-prefix-roots.md), claims R3.19–R3.24. Full text inspected.

**[R2]** Project R3, [binary interval certificates](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-binary-interval-certificates.md), claims R3.40–R3.43. Full text inspected.

**[R3]** Project R3, [binary contraction](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/branches/R-binary-contraction.md), including R3.60–R3.66. Written proofs and corresponding SQL statuses inspected.

**[R4]** Project [R3.23 digest](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/R3.23.md), inspected; its finite certificate and archived execution record were not rerun.

**[R5]** Project [claims.sql](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/claims.sql), [README](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/README.md), [INDEX](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/INDEX.md), [DIGEST](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/DIGEST.md), [problem digest](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/ai/P.md), and [AGENTS](https://github.com/glorpware/brocard-problem/blob/d3214ab3cca2a42008a472f947825ba8df06fa7b/AGENTS.md), consulted as described in Section 12.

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
    q = p ** exponent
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
        powers.append((p, exponent, p ** exponent))
    return powers


def crt_roots(n):
    """Independent method B: Legendre valuations + prime-power roots + CRT."""
    roots, modulus = [0], 1
    for p, exponent, q in factorial_prime_powers(n):
        inv = pow(modulus, -1, q)
        roots = [r + modulus * (((a - r) * inv) % q)
                 for r in roots for a in local_roots(p, exponent)]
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
        q = 2 ** e
        brute = [a for a in range(q) if (a * a - 1) % q == 0]
        assert brute == local_roots(2, e)
    print('2-adic local roots: formulas agree with direct enumeration for e=1..10')

    max_lift = max(50, height(MAX_TARGET)[0])
    needed = {height(n)[0] for n in range(4, MAX_TARGET + 1)}
    local_data = {n: [(q, set(local_roots(p,e))) for p,e,q in factorial_prime_powers(n)]
                  for n in range(2, MAX_TARGET + 1)}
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
            assert all((c % 2 == 1) == (r % (2 ** e) in exceptional)
                       for r, c in states.items())
        if compression_counterexample is None and 4 <= n <= 20:
            compressed = {}
            for r in sorted(states):
                if r in [1, f - 1]:
                    continue
                c = states[r]
                key = (r % 8, c % 8)
                accepts_zero = c % (n + 1) == 0
                if key in compressed and compressed[key][2] != accepts_zero:
                    compression_counterexample = (n, key, compressed[key],
                                                  (r, c, accepts_zero))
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
    print('Complete root sets: literal lifting = independent CRT for n=2..' + str(max_lift))
    print('Selected root counts:', [(n, counts[n]) for n in [2,3,4,5,7,10,20,30,40,50,59] if n in counts])
    print('Roots modulo 4!:', roots_at_four)
    print('Trivial controls: r=1, c=0 and r=n!-1, c=n!-2 pass at every n=2..' + str(max_lift))
    print('Parity control: odd carry iff exceptional 2-adic root for n=4..' + str(max_lift))
    print('Even-index rejection: every odd-carry parent at an odd k>=5 has zero lifts')
    print('Brown solutions from complete root sets for n=2..' + str(max_lift) + ':', brown_full)
    assert compression_counterexample is not None
    print('Compression collision (k, (r mod8,c mod8), (r,c,zero works), (r,c,zero works)):',
          compression_counterexample)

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
                penultimate_from_runs.append((n,r,(r*r-1)//factorial(n-1)))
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
    print('Brown solutions from bounded starts for n=4..' + str(MAX_TARGET) + ':', brown)
    penultimate_from_carries = []
    for n in range(4, MAX_TARGET + 1):
        f = factorial(n - 1)
        for c in range(1, n + 1):
            r = isqrt(1 + c * f)
            if r * r == 1 + c * f:
                penultimate_from_carries.append((n,r,c))
    assert penultimate_from_runs == penultimate_from_carries
    print('Penultimate carry c=1..n agrees with bounded trajectories for n=4..' + str(MAX_TARGET))
    print('All false penultimate triples (n,r,c):',
          [(n,r,c) for n,r,c in penultimate_from_carries if c < n])
    print('Known-solution trajectories; rows are (k, r_k, c_k, d_k), last d=None:')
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
        assert m % (2 ** e) in [1 + 2 ** (e - 1), 2 ** (e - 1) - 1]
        print((n, m), 'h=', h, 'trajectory=', trajectory, 'terminal 2-adic residue=', m % (2 ** e), 'mod', 2 ** e)

    print('False-run summary: n,h,H,number of starts,maximum zero digits,least witness,ending j')
    for row in rows:
        n = row[0]
        if n <= 20 or n % 5 == 0:
            print(row)
    print('First occurrence of the longest false run in this range:', best[1])
    n, h, bound, count, length, r, j = best[1]
    print('Longest false witness detailed:', {'n':n,'h':h,'r':r,'j':j,
        'c_h':(r*r-1)//factorial(h),'c_j':(r*r-1)//factorial(j),
        'next_divisor':j+1,'next_remainder':((r*r-1)//factorial(j))%(j+1)})
    # Exact survival counts by horizon for the displayed worst case.
    starts = starts_by_target[n]
    print('Survivors at each index for that n:', [(k, sum(last_zero_index(s,h,n)>=k for s in starts))
                                                for k in range(h,n+1)])
    two_adic_survivors = []
    for n in range(4, MAX_TARGET + 1):
        h, bound = height(n)
        e_final = valuation(factorial(n), 2)
        e_start = valuation(factorial(h), 2)
        f_start = factorial(h)
        from_carry = [r for r in starts_by_target[n]
                      if valuation((r*r-1)//f_start,2) >= e_final-e_start]
        q = 2 ** e_final
        allowed = set(local_roots(2,e_final))
        from_local_root = [r for r in starts_by_target[n] if r % q in allowed]
        assert from_carry == from_local_root
        if from_carry:
            two_adic_survivors.append((n,len(from_carry),min(from_carry)))
    print('2-adic future screen, all nonempty targets (n,count,least r) in n=4..' + str(MAX_TARGET) + ':',
          two_adic_survivors)

    chain_example = None
    for t in range(3,21):
        a = 2 ** (t-1) - 1
        r = 2 ** t - 1
        target = 2 ** (t+2) * a
        bound = isqrt(target+1)
        assert 2*a <= bound < 4*a and 1 < r <= bound
        assert r*r-1 == 2 ** (t+1) * a
        # The prefix begins with r_1=1 and d_1=1, then d_2=...=d_t=0.
        residue, carry = 1, 0
        zero_digits = 0
        for i in range(1,t+1):
            modulus = 2 ** i * a
            digit = 1 if i == 1 else 0
            numerator = carry + 2*digit*residue + digit*digit*modulus
            assert numerator % 2 == 0
            residue += digit*modulus
            carry = numerator//2
            assert residue == r % (2*modulus)
            assert residue*residue-1 == carry*(2*modulus)
            zero_digits += (digit == 0)
        assert residue == r and carry == 1 and zero_digits == t-1
        final_modulus = 2 ** (t+1) * a
        assert all((carry + 2*d*r + d*d*final_modulus) % 2 != 0 for d in [0,1])
        if t == 10:
            chain_example = {'t':t,'A':a,'r':r,'target_modulus':target,
                             'H':bound,'h':2,'zero_digits':zero_digits,
                             'last_index':t+1,'terminal_carry':carry}
    print('Arbitrary-chain family verified for t=3..20; zero length=t-1; final step has no lift')
    print('Arbitrary-chain example:', chain_example)
    print('All assertions passed.')


if __name__ == '__main__':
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

