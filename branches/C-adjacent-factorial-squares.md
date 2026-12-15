# An effective upper bound for consecutive Brown indices

### C5.9 Consecutive factorials above the cutoff

**Plain statement:** For every integer $n\ge10^{18}$, at least one of $n!+1$ and $(n+1)!+1$ is nonsquare. This is unconditional. The known consecutive pair starts at 4. C5.10 below lowers the cutoff to $10^{15}$. P2.1 records the published verification through $10^9$.

**Proof idea:** Two square roots force an algebraic number in $\mathbb Q(\sqrt{n+1})$ to be extremely close to one at a prime above 2. Multiplication by powers of a fundamental unit changes its real size without changing its finite denominators. Two short independent lattice vectors produce two bases for a logarithm estimate whose *product* of heights is small even when the regulator is large. The resulting upper bound contradicts the factorial valuation.

**The dyadic approximation.** Suppose $x^2=n!+1$, $y^2=(n+1)!+1$, with both roots positive. Set $R=n+1$. If $R=k^2$, then $y^2=(kx)^2-(k^2-1)$ lies strictly between $(kx-1)^2$ and $(kx)^2$ since $2kx>k^2$. Hence assume $R$ nonsquare, put $K=\mathbb Q(\sqrt R)$ and normalize $v$ at any prime above 2 by $v(2)=1$. Write $m=v_2(n!)$. By C5.7 take $a,b\in\lbrace-1,1\rbrace$ with $y\equiv a$ and $x\equiv b\bmod 2^{m-1}$. The algebraic integers $\alpha=y+x\sqrt R$ and $u=a+b\sqrt R$ both have norm $-n$. Thus $\gamma=\alpha/u$ has norm one, and $v(u)\le\log_2 n$ since its conjugate is integral. As $m=n-s_2(n)$, with $s_2$ the binary digit sum,

$$
v(\gamma-1)\ge m-1-\log_2 n \ge n-2-2\log_2 n>0.99n .
$$

In particular $\gamma$ is a dyadic unit. Write $L=\log n$, $t=\log|\gamma|$. We have $0<t<nL$: $\alpha>1+\sqrt R$, $|u|\ge\sqrt R-1>1$, and $\alpha\le 2\sqrt{2R\thinspace n!}<n^n$ on this range.

**Size of a unit.** Let $\epsilon>1$ generate the units positive in the chosen real embedding and let $H=\log\epsilon$. The other embedding has absolute value $\epsilon^{-1}$, including when the norm is $-1$. Its integral trace gives $H\ge\log((1+\sqrt5)/2)>0.48$. If $\Delta$ is the field discriminant, the ordinary real quadratic class number formula gives $2h_KH=\sqrt\Delta L(1,\chi_\Delta)$. The character has sum zero over a period. Summing the first $\Delta$ terms and bounding the tail by partial summation gives $L(1,\chi_\Delta)\le\log\Delta+2$. Since $\Delta\le4(n+1)$ and $L\ge18\log10$, this yields

$$
H\le\sqrt{n+1}\thinspace[\log(4(n+1))+2]\le1.09\sqrt n\thinspace L.
$$

[Dirichlet class number formula, Bernardini, Eq. (1)](https://doi.org/10.1007/s00605-026-02202-5)

**Two short vectors.** The lattice of $(lt-jH,lL)$, $l,j\in\mathbb Z$, has determinant $HL$. Take independent vectors attaining the successive minima $s_1,s_2$ in the sum norm. Its unit diamond has area two, so $s_1s_2\le2HL$ by Minkowski's second theorem. Both minima are at least $\min(H,L)$. For the corresponding $\zeta_i=\gamma^{l_i}\epsilon^{-j_i}$, the sum of the two archimedean positive logarithms is $|l_it-j_iH|$. At finite places the denominator ideal divides $(u)^{l_i}$ if $l_i\ge0$, and $(\alpha)^{-l_i}$ otherwise. The absolute logarithmic height therefore satisfies $2h(\zeta_i)\le s_i$. Also $|j_i|/s_i\le(1+t/L)/H$. The determinant $d=l_1j_2-l_2j_1$ is nonzero, so $\zeta_1^{j_2}/\zeta_2^{j_1}=\gamma^d$. For any nonzero signed $d$, $v(\gamma^d-1)\ge v(\gamma-1)$ by the geometric sum and inversion. [Minkowski's second theorem, Theorem 7.9.4](https://live.ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec22-25.pdf#page=21)

**The logarithm estimate.** First suppose $\gamma,\epsilon$ are multiplicatively independent and both $j_i$ are nonzero. The determinant makes $\zeta_1,\zeta_2$ independent. Apply Bugeaud–Laurent to the difference of powers of these two local units, inverting bases as needed for positive exponents $|j_2|,|j_1|$. Multiplying by a dyadic unit preserves its valuation. For $D=[\mathbb Q(\zeta_1,\zeta_2):\mathbb Q]/f$, where $f$ is the residue degree, and local residue subgroup order $g$, one has $gD^4\le16$: if $f=1$ then $g=1$, otherwise $f=2$, $D=1$ and $g\le3$. With parameters $(15,10)$ their Théorème 4 gives

$$
v(\gamma-1)\le 2500 A_1 A_2
 \max\lbrace\log b'+0.04,15\log(2)/D,10\rbrace^2,\quad
 b'=\frac{|j_2|}{DA_2}+\frac{|j_1|}{DA_1}.
$$

Here $A_i$ denote logarithmic height bounds, at least $\max(h(\zeta_i),\log(2)/D)$. The constant follows from $36\cdot16/(\log2)^4<2500$. [Bugeaud and Laurent (1996), §2, Théorème 4 and its table](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=5)

If $H\ge2\log2$, take $A_i=s_i/2$. Then $b'\le4(n+1)/H$ and $A_1A_2\le HL/2$. The maximum is at most $\log(4.3n/H)$, which exceeds $15\log2$ throughout the stated range. The function $H\log^2(4.3n/H)$ increases here. Substituting the regulator bound gives

$$
\frac{v(\gamma-1)}n \le 1363 e^{-L/2}L^2 (L/2-\log L+\log4)^2 <0.81 .
$$

For $L\ge18\log10$ the parenthesis is at least $L/3$, so the logarithmic derivative is at most $-1/2+5/L<0$. At the lower endpoint $L<41.45$ and $\log L>3.7$, giving a ratio below 0.80. If $H<2\log2$, take $A_i=2s_i$. Now $b'\le(n+1)/H<3n$, $A_1A_2\le8HL$ and the maximum is at most $1.04L$. The resulting $31000L^3$ is below $0.9n$ at $10^{18}$ and its ratio to $n$ decreases.

**Exceptional cases.** If $j_i=0$, then $l_i\ne0$ and $\zeta_i=\gamma^{l_i}$. The height inequality for a nonzero difference at a single normalized place gives

$$
v(\gamma-1)\le v(\zeta_i-1)\le 2(h(\zeta_i)+\log2)/\log2.
$$

Here $s_i\le2HL/0.48$, making the right side less than $0.9n$ throughout the range. If $\gamma,\epsilon$ are dependent, a nonzero power of $\gamma$ is a global unit, so $\gamma=\pm\epsilon^J$, $1\le J=t/H<n^2$. The residue field at 2 has at most four elements, hence $v(\epsilon^3-1)\ge1/2$. Two squarings give $v(\epsilon^{12}-1)>1$. For $v(z-1)>1$, binomial expansion yields $v(z^J-1)=v(z-1)+v_2(J)$. As $|N(\epsilon^{12}-1)|<\epsilon^{12}$, it follows that

$$
v(\gamma-1)\le v(\epsilon^{12J}-1)\le(12H+2L)/\log2<0.9n .
$$

The bounds in both exceptional cases follow already at the lower endpoint and improve since $L^2/\sqrt n$ decreases. All cases contradict the dyadic lower bound. An independent AI referee checked this written proof. C5.7 formalizes the sign congruences used at its start.

### C5.10 A cutoff at the boundary of the reported search

**Plain statement:** For every integer $n\ge10^{15}$, at least one of $n!+1$ and $(n+1)!+1$ is nonsquare, unconditionally. Consequently, if the Epstein–Glickman report for $n<10^{15}$ is correct, the only consecutive Brown indices are $4,5$. The large-index theorem is independent of that computation. P2.2 documents a failed first-prime test in an archived search revision. [Finite search evidence](P-problem.md#p2-reported-computations) · [Epstein and Glickman, findings](https://github.com/jhg023/brocard#findings)

**Proof idea:** Apply the lattice argument of C5.9 at 7. The factor of 6 lost in the factorial valuation is offset by a smaller logarithm constant. At a place with residue field $\mathbb F_7$, the sign of a fundamental unit may be chosen so that its residue is a square. An explicit upper bound for the regulator, using the parity of the field discriminant, gives the required margin.

Use the real quadratic field, $R=n+1$, $L=\log n$ and $\alpha=y+x\sqrt R$ of C5.9. Its square $R$ argument works on this range as well. Fix a place above 7 with $v(7)=1$. Write $m=v_7(n!)$. Each of $x,y$ is congruent to a sign modulo $7^m$, since 7 cannot divide both neighbors of a square root of one. Choose $a,b=\pm1$ with $y\equiv a$, $x\equiv b$, and use $u=a+b\sqrt R$, $\gamma=\alpha/u$. Since $N(u)=-n$,

$$
6v(\gamma-1)\ge 6m-6\log_7 n
 \ge n-6-12\log_7 n>0.99n .
$$

The second inequality uses $6m=n-s_7(n)$ and the base-seven digit sum. As in C5.9, $t=\log|\gamma|>0$. Since $|\alpha|\le2\sqrt{2R\thinspace n!}$ and $|u|\ge\sqrt R-1$, we have $t\le\log(3\sqrt{2n!})<0.501nL$.

Let $H$ be the logarithm of the absolute value of a fundamental unit $\epsilon$ chosen with $|\epsilon|>1$ at the specified real embedding. The real quadratic class number formula gives $H\le\sqrt\Delta L(1,\chi_\Delta)/2$. For this even primitive character, Ramaré gives $L(1,\chi_\Delta)\le\frac12\log\Delta$, and for even conductor gives the stronger $\frac14\log\Delta+\frac12\log 2$. An odd field discriminant is at most $n+1$, and an even one is at most $4(n+1)$. In either case

$$
0.48<H\le\sqrt{n+1}\big[\tfrac14\log(n+1)+\log2\big]
 \le 0.272\sqrt n\thinspace L .
$$

The last ratio decreases on this range and satisfies the bound already at $10^{15}$. [O. Ramaré, *Approximate formulae for L(1,χ)*, Acta Arith. 100 (2001), Corollaries 1 and 3](https://www.impan.pl/shop/publication/transaction/download/product/83550#page=4)

Take the two independent lattice vectors and elements $\zeta_i=\gamma^{l_i}\epsilon^{-j_i}$ of C5.9. All the height, determinant and exponent bounds there use only $|\epsilon|$ and hold with either sign. If the residue field of the chosen place is $\mathbb F_7$, choose the sign of $\epsilon$ to make its residue a square; $-1$ is a nonsquare there. Since $\gamma\equiv1$, both bases then reduce into the group of order three. In this case $gD^4\le3\cdot 2^4=48$ in the notation of C5.9. At residue degree two, in the independent case the two bases generate the quadratic field: a rational element of norm $\pm1$ in it must be $\pm1$. Therefore $D=1$ there, and $g\le7^2-1=48$.

For independent bases with $j_1j_2\ne0$, let $A_i\ge\max(h(\zeta_i),\log(7)/D)$ be logarithmic height bounds. Use Théorème 4 with $(\mu,\nu)=(8,10)$ and $c=27.3$. With $b'$ as in C5.9 and the same treatment of signed exponents,

$$
6v(\gamma-1)\le640 A_1 A_2
 \max\lbrace\log b'+\log\log7+0.4,\mkern5mu8\log(7)/D,\mkern5mu10\rbrace^2,
$$

since $27.3\cdot7\cdot48/(\log7)^4<640$. [Bugeaud and Laurent, Théorème 4 and table](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=5)

If $H\ge2\log7$, set $A_i=s_i/2$. Then $A_1A_2\le HL/2$ and $b'\le4(1+t/L)/(DH)<2.005n/H$. All three terms in the maximum are at most $\log(6n/H)$: for the last two use $H\le0.272\sqrt nL$ and $L\ge15\log10$. The function $H\log^2(6n/H)$ increases over this range. Hence

$$
6v(\gamma-1)/n
 \le 87.04 L^2 e^{-L/2}
       (L/2-\log L+\log(6/0.272))^2 < 0.94 .
$$

At $L=15\log10$ the right-hand expression is less than $0.93$ (use $34.538<L<34.539$, $\log L>3.542$, $\log(6/0.272)<3.094$). The parenthesis is at least $L/3$ and the logarithmic derivative is at most $-1/2+5/L<0$. C5.11 gives an independent Lean proof of the stronger $0.93$ margin on the whole half-line. If $H<2\log7$, set $A_i=5s_i$. Since $s_i\ge\min(H,L)>0.48$, these meet the height floor. Then $A_1A_2\le50HL$ and $b'<n$. The bound for $6v(\gamma-1)$ is less than $10^6L^3<0.99n$, since $L^3e^{-L}$ decreases.

If $j_i=0$, the argument for a single power in C5.9 gives $6v(\gamma-1)\le6(s_i+2\log2)/\log7$, with $s_i\le2HL/0.48$. This is below $0.99n$ by the same regulator bound and the decrease of $L^2/\sqrt n$. If $\gamma$ and $\epsilon$ are dependent, write $\gamma=\pm\epsilon^J$ with $1\le J=t/H<n^2$. The residue group order divides 48 and $v(\epsilon^{48}-1)\ge1/2>1/6$. The binomial valuation formula at 7 therefore gives

$$
6v(\gamma-1)\le 6v(\epsilon^{48J}-1)
 \le 6(48H+2L)/\log7<0.99n .
$$

Here $|N(\epsilon^{48}-1)|<\exp(48H)$, and taking a 48th power also removes the sign of $\gamma$. Every case contradicts the lower bound.

### C5.11 A real inequality for the seven-adic estimate

**Plain statement:** For every real $n\ge10^{15}$, let $L=\log n$. Then

$$
87.04L^2(L/2-\log L+\log(6/0.272))^2<0.93\sqrt n.
$$

This verifies the main numerical comparison in C5.10 over its entire range.

**Proof idea:** Put $t=\log(n/10^{15})$ and $z=1+t/8$. Bounds from the exponential series give $L\le34.539z$ and $0\le L/2-\log L+\log(6/0.272)\le16.8295z$. Since $1+t/8\le\exp(t/8)$, one has $z^8\le n/10^{15}$. After factoring out $z^4$, the remaining inequality is rational arithmetic.

**Lean:** [Brocard.Analytic.adjacent_seven_log_margin](../lean/Brocard/Analytic/AdjacentSevenMargin.lean).
