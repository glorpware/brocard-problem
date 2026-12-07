# L133 Habsieger 2019 — Explicit bounds for A!B! = C!

Source: arXiv:1903.08370v1 (= Fibonacci Quart. 57 (2019)); numbering as in the arXiv version.
Used by: R1.12.
Digest: claude-opus-5-5, 2026-12-07, from data/papers/L133-habsieger-2019.md (b29dbe40b9c2).

$$A!B!=C! \tag{2}$$

Nontrivial solution: positive integers with $A\le B\le C-2$. Conjecture (Surányi): only $(6,7,10)$.
Known before: checked to $C=10^6$ (Caldwell [2]); $C-B\le 5\log\log C$ (Erdős [5]);
$C-B\le(1/\log2+o(1))\log\log C$ (Bhat–Ramachandra [1]); for solutions $\ne(6,7,10)$:
$C<5(B-A)$ and $B-A\ge10^6$ (Hajdu–Papp–Szakács [7]).

## Results

For a nontrivial solution $(A,B,C)\ne(6,7,10)$:

**Theorem 1**. For any real $t>-1-\frac{1+2\log\log2}{\log2}=-1.3851\dots$,
$A\le \frac{\log(B+1)}{\log2}+\frac{2\log\log(B+1)}{\log2}+t$ when $B$ is sufficiently large.
Moreover $A\le \frac{\log(B+1)}{\log2}+\frac{2\log\log(B+1)}{\log2}+2.1221$.

**Theorem 2**. For any real $u>-\frac{1+\log\log2}{\log2}=-0.9139\dots$,
$C-B\le\frac{\log\log(B+1)}{\log2}+u$ when $B$ is sufficiently large.
Moreover $C-B\le\frac{\log\log(B+1)}{\log2}+1.819$.

**Theorem 3**. For any real $v<1+\frac{2+3\log\log2}{\log2}=2.299\dots$,
$B-A>C-\frac{\log(C+1)}{\log2}-\frac{3\log\log(C+1)}{\log2}+v$ when $B$ is sufficiently large.
Moreover $B-A>C-\frac{\log(C+1)}{\log2}-\frac{3\log\log(C+1)}{\log2}-3.9411$.

**Theorem 4**. $B\ge10^{3000}$ and

$$\begin{aligned} A&\le \frac{\log(B+1)}{\log2}+\frac{2\log\log(B+1)}{\log2}-1.3479\,,\\ C-B&\le\frac{\log\log(B+1)}{\log2}-0.8803\,,\\ B-A&>C-\frac{\log(C+1)}{\log2}-\frac{3\log\log(C+1)}{\log2}+2.2282\,.\end{aligned}$$

**Remark 5**. So Surányi's conjecture holds for $C<10^{3000}$ (was $10^6$).

The "moreover" parts of Theorems 1–3 use $B\ge10^6$, from [7].

## Notation

$s_a(n)$: digit sum of $n$ in base $a$. $\Psi=\Gamma'/\Gamma$. $\gamma$: Euler's constant.
$A_t=\frac{\log(B+1)}{\log2}+\frac{2\log\log(B+1)}{\log2}+t$.
$R(A,B)=\log\Gamma\!\left(A+B+2-\frac{\log(A+1)}{\log2}-\frac{\log(B+1)}{\log2}\right)-\log\Gamma(A+1)-\log\Gamma(B+1)$.

## Proofs

**Inequality (3).** Legendre: $v_p(n!)=\frac{n-s_p(n)}{p-1}$. Apply to (2) with $p=2$:
$s_2(A)+s_2(B)=A+B-C+s_2(C)$, $s_2(C)\ge1$, and Lemma 1 ⇒

$$C\ge A+B+1-\frac{\log(A+1)}{\log2}-\frac{\log(B+1)}{\log2}\,. \tag{3}$$

[note: the source writes $v_p(A)$ etc. in this step where $s_p$ is meant; the inequality used
is $s_p(n)\le\frac{(p-1)\log(n+1)}{\log p}$ from Lemma 1.]

**Lemma 1**. For integers $a\ge2$, $n\ge0$: $s_a(n)\le \frac{(a-1)\log(n+1)}{\log a}$.
- Write $s_a(n)=(a-1)b+r$, $0\le r\le a-2$ ⇒ $n\ge\sum_{i<b}(a-1)a^i+ra^b=(r+1)a^b-1$.
- $x\mapsto x-(a-1)\frac{\log(x+1)}{\log a}$ is convex, $=0$ at $x=0,a-1$ ⇒ $\le0$ on $[0,a-1]$ ⇒
  $r\le(a-1)\frac{\log(r+1)}{\log a}$ ⇒ $s_a(n)\le(a-1)\frac{\log((r+1)a^b)}{\log a}\le\frac{(a-1)\log(n+1)}{\log a}$. ∎

**Gamma facts** ([3] pp. 15, 22).

$$\Psi(z)=-\gamma+\sum_{k\ge0}\left(\frac{1}{k+1}-\frac{1}{z+k}\right),\qquad \Psi'(z)=\sum_{k\ge0}\frac{1}{(z+k)^2} \tag{4}$$

$$\log\Gamma(x)=\left(x-\tfrac12\right)\log x-x+\tfrac{\log(2\pi)}{2}+2\int_0^{\infty}\frac{\arctan(t/x)}{e^{2\pi t}-1}\,dt \tag{5}$$

$0\le\arctan(t/x)\le t/x$ ⇒

$$0\le \log\Gamma(x)-x(\log x-1)-\frac{\log(2\pi/x)}{2}\le \frac{1}{12x} \tag{6}$$

Differentiate (5), $0\le 1/(t^2+x^2)\le1/x^2$ ⇒

$$-\frac{1}{12x^2}\le \Psi(x)-\log x+\frac{1}{2x}\le0 \tag{7}$$

**Lemma 2**. For real $t>-1-\frac{1+2\log\log2}{\log2}=-1.3851\dots$ there is $C(t,B+1)$ with
$R(A_t,B)\ge C(t,B+1)\log(B+1)$ and $\lim_{B\to\infty}C(t,B+1)=t+1+\frac{1+2\log\log2}{\log2}>0$.
Moreover $C(2.1221,B+1)>0$ for $B\ge10^6$.
- $B\ge2$: $\log(A_t+1)\le\log\log(B+1)-\log\log2+\frac{2\log\log(B+1)+(t+1)\log2}{\log(B+1)}$.
- ⇒ the argument of the first $\log\Gamma$ in $R(A_t,B)$ exceeds $B+1$ for $B\ge35$.
- Mean value with $\Psi$ increasing (4), then (7), $B\ge35$:
  $\log\Gamma(\text{that argument})-\log\Gamma(B+1)\ge\left(\frac{\log\log(B+1)}{\log2}+t+1+\frac{\log\log2}{\log2}+\varphi_1(t,B+1)\right)\log(B+1)$, where
  $\varphi_1(t,x)=-\frac{2\log\log x+(t+1)\log2}{\log2\log x}-\frac{1}{\log x}\left(\frac{1}{2x}+\frac{1}{12x^2}\right)\left(\frac{\log\log x}{\log2}+t+1+\frac{\log\log2}{\log2}-\frac{2\log\log x+(t+1)\log2}{\log2\log x}\right)$.
- (6) ⇒ $\log\Gamma(x)\le x(\log x-1)$ for $x\ge6.448$; $A_t\ge6.448$ for $B\ge23$ (all allowed $t$) ⇒
  $\log\Gamma(A_t+1)\le\left(\frac{\log\log(B+1)}{\log2}-\frac{1+\log\log2}{\log2}+\varphi_2(t,B+1)\right)\log(B+1)$, where
  $\varphi_2(t,x)=\frac{2\log\log x+(t+1)\log2}{\log2\log x}\left(\log\log x-\log\log2+\frac{2\log\log x+(t+1)\log2}{\log x}\right)$.
- Subtract, $B\ge35$: $C(t,B+1)=t+1+\frac{1+2\log\log2}{\log2}+\varphi_1(t,B+1)-\varphi_2(t,B+1)$;
  $\varphi_1,\varphi_2\to0$ ⇒ the limit.
- For $t\ge-1$, $x\ge10^6$: $-C(t,x)$ is bounded by an explicit function decreasing in $x$
  (with constants $0.2634+0.0672(t+1)$) [omitted: the bound's formula, §3 end] ⇒
  $C(2.1221,10^6)>0.000016$. ∎

**Lemma 3**. If $(A,B,C)$ solves (2) then $R(A,B)\le0$; $R$ is increasing in $A$ for $1\le A\le B$.
- (3) and monotone $\log\Gamma$ ⇒ $R(A,B)\le\log C!-\log A!-\log B!=0$.
- $\frac{\partial^2R}{\partial A\partial B}=\left(1-\frac{1}{(A+1)\log2}\right)\left(1-\frac{1}{(B+1)\log2}\right)\Psi'(\cdot)\ge0$ ⇐ (4).
- ⇒ $\frac{\partial R}{\partial A}(A,B)\ge\frac{\partial R}{\partial A}(A,A)$, which by (4) equals $\frac{\gamma}{(A+1)\log2}$ plus a series of positive terms when $A+1\ge\max\left(2\frac{\log(A+1)}{\log2}-\frac{1}{\log2},\frac{\log(A+1)}{\log2}\right)$, true for $A\ge1$. ∎

**Theorem 1.** Lemma 3 ⇒ $R(\bar A,B)>0$ implies $A<\bar A$. Lemma 2 gives $R(A_t,B)>0$ for large $B$
(first part); $B\ge10^6$ from [7] and $C(2.1221,B+1)>0$ (second part).

**Theorem 2.** $\log A!=\log\frac{C!}{B!}\ge(C-B)\log(B+1)$; for $A\le A_t$ the bound on
$\log\Gamma(A_t+1)$ from Lemma 2's proof ⇒
$C-B\le\frac{\log\log(B+1)}{\log2}-\frac{1+\log\log2}{\log2}+\varphi_2(t,B+1)$; $\varphi_2\to0$ (first part).
Each term of $\varphi_2$ is positive and decreasing for $t\ge-1$, $x\ge10^6$;
$-\frac{1+\log\log2}{\log2}+\varphi_2(2.1221,10^6)<1.819$ (second part).

**Theorem 3.** $B-A=(C-A)-(C-B)$ with Theorems 1 and 2 ⇒
$B-A\ge C-\frac{\log(B+1)}{\log2}-\frac{3\log\log(B+1)}{\log2}-3.9411$ ⇒ second part; first part the same way.
[note: the proof's bound has $\log(B+1)$; the statement has $\log(C+1)$, which is weaker since $C>B$.]

**Lemma 4**. For a nontrivial solution with $k=C-B\in\{2,3,\dots,20\}$:
$B=B_k(A):=\lceil (A!)^{1/k}-(k+1)/2\rceil$.
- $A!=\prod_{i=1}^k(B+i)=\prod_i\sqrt{(B+i)(B+k+1-i)}<\left(B+\frac{k+1}{2}\right)^k$ (AM–GM) ⇒ $B>(A!)^{1/k}-(k+1)/2$.
- MAPLE: $\prod_{i=1}^k(B+i)-(B+(k-1)/2)^k$ is a polynomial in $B-1$ with nonnegative coefficients
  and positive at $B=1$, for $2\le k\le12$ ⇒ $B<(A!)^{1/k}-(k-1)/2$. ∎
[note: the statement says $k\le20$, the proof checks only $k\le12$; only $k\le12$ is used below.]

**Theorem 4.**
- Theorems 2, 3 for $B\le10^{1000}$ ⇒ $A\le3346$, $k\le12$ ⇒ no solution with $10^6\le B\le10^{1000}$ (computation below).
- With $B\ge10^{1000}$: $C(-1.2979,10^{1000})$ and $\varphi_2(1.2979,10^{1000})$ ⇒
  $A\le A_{-1.2979}$ and $C-B\le\frac{\log\log(B+1)}{\log2}-0.8362$.
- For $10^{1000}\le B\le10^{3000}$ ⇒ $A\le9993$, $k\le11$ ⇒ no solution.
- $C(-1.3479,10^{3000})$, $\varphi_2(1.3479,10^{3000})$ ⇒ the inequalities of Theorem 4.

[note: the source writes $\varphi_2(1.2979,\cdot)$ and $\varphi_2(1.3479,\cdot)$ with positive
arguments beside $C(-1.2979,\cdot)$; the signs look inconsistent.]

## Computations

MAPLE, 40000-digit precision (enough for all digits of $A!$): $A!\ne\prod_{i=1}^k(B_k(A)+i)$ for
all $A\le10000$, $2\le k\le12$. About 28 hours. Together with Lemma 4 this covers every candidate
with $A\le10000$, $k\le12$.

## Open / remarks

- The method uses only the 2-adic valuation (via Lemma 1, applied to both $A!$ and $B!$, rarely
  sharp for both) and Stirling. Better orders of magnitude need more arithmetic input, e.g.
  $p$-adic valuations for $p\ge3$.
- A smarter search algorithm than the basic check above would push $10^{3000}$ much further.

## Cites

- [1] Bhat, Ramachandra 2010: $C-B\le(1/\log2+o(1))\log\log C$ (improved by Theorem 2).
- [2] Caldwell 1994: no solution except $(6,7,10)$ for $C\le10^6$.
- [3] Erdélyi et al. 1953, vol. 1, pp. 15, 22: formulas (4), (5).
- [5] Erdős 1993: $C-B\le5\log\log C$.
- [7] Hajdu, Papp, Szakács 2018: solutions $\ne(6,7,10)$ have $B-A\ge10^6$ and $C<5(B-A)$; used for $B\ge10^6$.
