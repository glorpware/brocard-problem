# T4 follow-up: summed local heights, unrestricted allocations and rank three

Date: 2026-12-10. Base: 09f2f13d0ddf569ecd132cbcaa7c23378fcca085.
**Review state:** new deductions are unregistered drafts (no fresh independent hostile referee available). No conjectural input is used. Section 6 depends on Yu's estimate as quoted in Bugeaud's notes, not an inspection of the original 2007 proof. The new finite sweeps and rational checks were run locally and the source files are preserved byte for byte. Historical T1/T4 certificates are inherited at their recorded evidence level, not rerun here. Neither the workspace-wide checks nor Lean were available in this session. The standalone Lean file is an unbuilt draft. Do not assign new formalized or derived claim statuses until the required review/build steps have occurred. No assertion about a further solution of Brocard's equation follows just from bounding small supports.

## 1. Sum the local estimates before imposing a depth

Write \(a,b=a+1\) for positive n-smooth neighbours, \(n\ge4\), and set
\(A_n=v_2(n!)-2,\ B_n=v_3(n!)\). We prescribe \(2^{A_n}3^{B_n}\mid ab\) except where explicitly using a single depth. Write \(\omega\) for the distinct prime count. All logs are natural.

Suppose one member \(Y=u^r v^s\), with distinct primes \(u,v\le n\) and positive integral exponents. Put \(X=Y\pm1>0\), \(h=\log Y\), \(L=\log n\). Do **not** bound \(\omega(X)\).

Use Bugeaud–Laurent (1996), Corollary 1 to Theorem 3, in degree one, with rational bases \(u,v^{-1}\), exponents \(2r,2s\). The bases are multiplicatively independent and p-units at each prime dividing X; the difference is nonzero and differs from \(Y^2-1\) by a p-unit. With \(a_i=\log A_i\ge\max(\log p,\log u_i)\), the specialization gives
\[
 v_p(X)\le v_p(Y^2-1)\le C_p a_1 a_2
 \max\{\log(2r/a_2+2s/a_1)+\log\log p+0.4,\ 10\log p,\ 10\}^2,
 \quad C_p=\frac{24p}{(\log p)^4}.
\]
See the [original PDF, Corollary 1](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4), [DOI](https://doi.org/10.1006/jnth.1996.0152), and Bugeaud's [Theorem H, p.6](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6). This is a published two-logarithm bound, not an assumption of abc. The rational specialization has residue and field degrees one. We take \(a_1=a_2=L\). Since \(r+s\le h/\log2\), the maximum is at most \(B=\max(\log h+1.5,10L)\) for \(n\ge4\). Using \(X>Y/e\), sum over **all** the primes on X:
\[
 h-1<\log X\le24L^2B^2\sum_{p\le n}\frac{p}{(\log p)^3}. \tag{1}
\]
In particular no height estimate involving the number of primes of X is needed.

For \(n\ge10000\) the function \(t/(\log t)^3\) on [2,n] is bounded by \(n/L^3\): the derivative changes from negative to positive at \(e^3\), and the endpoint n dominates 2 already at 10000 and thereafter. Hence the sum is at most \(n^2/L^3\), and (1) gives
\[
 h-1<24 n^2 B^2/L.
\]
At \(h_0=2500n^2L\), the maximum B is \(10L\): \(\log2500+1.5+\log L<8L\) at \(L\ge\log10000\) and the difference increases. At this height the right-hand side is \(2400n^2L<h_0-1\). Above \(h_0\) the function \((h-1)/B^2\) is increasing, on both pieces of the maximum (for the log piece differentiate; its derivative has the sign of \(B-2+2/h>0\)). Therefore
\[
 \boxed{\log Y<2500 n^2\log n\quad(n\ge10000).} \tag{2}
\]
For smaller n the same inequality at any larger ceiling \(N\ge10000\) holds by N-smoothness. It is an effective but not optimized upper bound. It applies even when X uses every prime through n.

A sharper small-ceiling bound for \(n\le230\) is \(h<10^9\): use \(L=\log230<5.5\), the 50 primes at that ceiling, \(p/(\log p)^3<7\) throughout [2,230], and the same maximum B. At \(10^9\), \(B<55\), and \(24(5.5)^2\cdot350\cdot55^2<10^9-1\). Monotonicity then gives the strict height bound. Every exponent in Y is less than \(2^{31}\).

## 2. A two-prime member opposite just one factorial depth

For \(p\in\{2,3,5\}\) fixed, suppose \(v_p(X)\ge v_p(n!/4)\) (here n!/4 is an integer). No bound on \(\omega(X)\) is imposed. At \(n\ge10000\), use (2), \(a_1=a_2=L\), and
\[
 \log(2(r+s)/L)+\log\log p+0.4
 < 2L+\log(5000/\log2)+\log\log5+0.4 <2L+10.
\]
The remaining terms of the maximum are also smaller than \(2L+10\).
Legendre's digit bound gives
\[
 v_p(n!/4)\ge n/(p-1)-L/\log p-1-2{\bf1}_{p=2}>
 0.99 n/(p-1).
\]
The error divided by n decreases for \(n\ge10000\), and the endpoint is checked rationally. The constants satisfy \(C_2<209,\ C_3<50,\ C_5<18\). Thus
\[
 n<212L^2(2L+10)^2.
\]
At \(2\cdot10^8\) the right-hand side is strictly less than n. Its ratio to n decreases beyond that point: the logarithmic derivative with respect to L is \(2/L+4/(2L+10)-1<0\). Therefore
\[
 \boxed{n<2\cdot10^8.} \tag{3}
\]
This holds with only a single depth at 2, 3 or 5 and arbitrary opposite support. It is independent of the announced conjecture-based height bounds.

## 3. Both depths: unrestricted-support two-prime exclusions

### 3.1 Same-side allocation: the member opposite both depths

Suppose \(2^{A_n}3^{B_n}\mid X\), \(Y=u^r v^s\). Then \(u,v\ge5\).
By (3), \(n<2\cdot10^8\). For the analytic reduction assume \(n\ge10^6\). Put \(d=\gcd(r,s)\), \(r=da,\ s=db\), \(W=u^av^b\). Since \(W^2\equiv1\bmod24\), LTE at 2 and 3 gives
\[
 v_\ell(W^2-1)=v_\ell(Y^2-1)-v_\ell(d)\quad(\ell=2,3).
\]
Equation (2) and the ceiling (3) give \(\log d\le\log h<71\log2,45\log3\). Thus the depth losses are less than 71 and 45 respectively.

Use Bugeaud, [Linear forms in two m-adic logarithms and applications to Diophantine problems (2002), Theorem 2](https://doi.org/10.1023/A:1015825809661), with the same basis normalization as T4.5 in [the previous logarithm proof](T4-logarithm-bounds.md). The hypotheses can be enforced without assumptions on the parity of d:

* If \(\gcd(b,6)=1\), use \(u^2,v^{-2}\) with exponents a,b.
* Otherwise, if \(\gcd(a,6)=1\), interchange a,b and u,v.
* Otherwise \(a+b\) is coprime to 6 (coprimality of a,b implies opposite divisibilities by 2 and 3); use \((u/v)^2,u^2\) with exponents \(b,a+b\).

All rational bases are 1 modulo 24, p-units at 2 and 3, multiplicatively independent, and of logarithmic height at most \(2L\). The difference in each case equals \(W^2-1\) times a local unit up to sign. Use \(m=24,g=1,\mu=15,c_2=18,\log A_1=\log A_2=2L\). The parameter \(b'\) is at most \(h/(L\log5)\), since the total transformed exponent is at most \(2(a+b)\). The logarithmic maximum in that theorem is bounded by 48:
\[
 \max(\log b'+\log\log24+0.64,\ 15\log24)<48
\]
using (2), \(n<2\cdot10^8\), and the exact scalar check. The resulting estimate is
\[
 v_{24}(W^2-1)<\frac{72\cdot48^2}{(\log24)^4} L^2<1630 L^2.
\]
Here \(v_{24}(z)=\min(\lfloor v_2(z)/3\rfloor,v_3(z))\) for the integer z. Legendre's lower bounds, the lifting losses, and the rounding of \(v_2/3\) give the weaker sufficient lower bound \(n/3-L/\log2-80\). Consequently
\[
 n<4890 L^2+3L/\log2+240 .
\]
At \(10^6\) the RHS is less than n, and its ratio to n decreases thereafter. Hence \(n<10^6\).

Now inherit the previous two-dimensional certificates with **the new exponent bounds**, not the earlier five/six-support real logarithm bounds. At \(100\le n\le10^5\), using (2) at ceiling \(10^5\) yields all Y exponents less than \(2^{67}\); \(A_n\ge95,\ B_n\ge48\), so T4.3 excludes the two-prime Y. For \(10^5<n<10^6\) use the ceiling \(10^6\), yielding exponents less than \(2^{56}\), well inside the \(2^{78}\) box of T4.7. The binary depth exceeds 296 there. The complete historical 100-smooth catalogue T1.2 excludes \(9\le n\le100\).

**Draft conclusion A:** for every \(n\ge9\), if both depths lie on X, the opposite member Y cannot have exactly two prime factors, even with no bound on the support of X. By T1.6 it cannot be a prime power either. This strengthens the finite-support T4.8 and T4.12 conclusions.

### 3.2 Split depths: a two-prime member containing 2 or 3

Suppose the depths are on opposite members and one of them is \(Y=f^r q^s\), \(f\in\{2,3\},q\ge5\) prime; p denotes the other one of 2,3. Use Bugeaud–Laurent as in Section 1 with \(a_1=\log3,a_2=L\). Then \(b'\le2h/(\log2\log3)\). For \(n\ge10000\) the maximum is less than
\[
 D(L)=2L+\log L+9.3 .
\]
The constant check is \(\log2500+\log(2/(\log2\log3))+\log\log3+0.4<9.3\); the fixed floors are smaller too. Hence
\[
 0.99n/(p-1)<C_p(\log3)L D(L)^2.
\]
At \(n=8\cdot10^6\) for p=2 and \(4\cdot10^6\) for p=3, the inequality fails, and the RHS divided by n decreases beyond the respective endpoint (differentiate \(L D(L)^2 e^{-L}\)). So the existing T1.20 ceilings of \(13\cdot10^6\) and \(6\cdot10^6\) suffice. Using (2) at \(13\cdot10^6\) also gives the exponent box \(r,s<10^{22}\). For \(n\ge231\) the historical T1.20 lattice minima at moduli \(2^{190},3^{112}\) therefore give the required exclusion without a support restriction on X.

Do not reuse the historical low-index sparse-kernel enumeration, since that had a bound on total support. For \(101\le n\le230\) use the new height bound \(h<10^9\) (Section 1), hence exponents less than \(E=2^{31}\). Use fixed depths \(A_{101}=95,B_{101}=48\) and enumerate the 48 moving primes \(q=5,\ldots,229\). At p=2 a sign congruence implies a squared congruence modulo \(2^{96}\), with log order \(M=2^{93}\) generated by 9. At p=3 use modulo \(3^{48}\), order \(M=3^{47}\) generated by 4. In either case the necessary equation is \(r+ts\equiv0\bmod M\). This allows signed exponents, so excludes the positive box as well.

New verifier [check_split.py](../../scripts/arithmetic/t4_summed/check_split.py) uses two acceptance criteria. The first finds the log digit-by-digit, checks its power identity, and verifies a Gauss-reduced kernel basis, determinant M, with least squared norm greater than \(2E^2\). The second independently constructs the first-order additive local map from a high power of the squared unit, normalizes by the unit coefficient of the fixed base, and uses Euclidean reduction to get two independent row vectors in the dual modular lattice with \(E\|w\|_1<M\). Any vector in the candidate box has dot products divisible by M and of absolute value less than M, hence both zero, which forces the candidate to vanish. The row vectors originate in the dual basis \((0,M),(1,t)\); every operation is integral and unimodular.

Both orientations passed. Exact least squared norms:
* p=2: 9243303866485018445259961 at q=191.
* p=3: 1233388459122740579353 at q=19.

The largest dual row one-norms across q are 4607774830494634968 and 12221794423883 respectively; multiplying by E remains strictly below each M. The raw output is committed in the data directory. Below 101 use T1.2; prime-power members use T1.6.

**Draft conclusion B:** in every two-depth n-smooth pair for \(n\ge9\) with split depths, each member must have at least three distinct prime factors. There is no total-support restriction.

## 4. Pure member \(2^i3^j\): exclude four opposite primes

Suppose \(X=2^i3^j\), with \(i\ge A_n,j\ge B_n\) and \(Y=X\pm1\), \(Y\) n-smooth. For \(n\ge10^8\), T4.11 gives \(\omega(Y)>\log n/4>4\), since the prescribed depths imply \(\log X\ge1.24n\) on that range.

For \(n\le10^8\), apply (2) to X at ceiling \(10^8\). This gives \(i,j<10^{22}\), even without a bound on \(\omega(Y)\). Reuse the two historical reverse-prime sweeps of T1.21: for these exponents, each prime \(5\le p\le10^8\) has
\[
 p^{v_p(2^i3^j\pm1)}<2^{184}p
\]
for the nonzero neighbour. Thus if \(\omega(Y)\le4\), then \(Y<2^{736}n^4\).
The two exact integer comparisons at n=440,441 show
\[
 2^{A_n}3^{B_n}>2^{736}n^4+1 .
\]
Every increment by two increases the forced product by at least 2, whereas \(((n+2)/n)^4<2\) for \(n\ge440\); each parity propagates. Thus \(n\le439\). Now \(\log X<4(184\log2+\log439)+1<536\), so \(i<800,j<500\). For \(n\ge101\) the lower exponent bounds are \(i\ge95,j\ge48\).

Two exact tests of this complete rectangular box and both signs were run using [pure_six.py](../../scripts/arithmetic/t4_summed/pure_six.py). Each covers 637,320 sign cases; neither found even a 439-smooth neighbour with at most four supporting primes, let alone one satisfying both depths. One enumerates primes with a sieve and removes each full prime power by division. The other enumerates primes by trial division, reverses loop order, computes the gcd G of Y with the primorial through 439 excluding 2,3, counts its distinct prime divisors, and checks whether \(G^{\operatorname{bitlength}(Y)}\equiv0\bmod Y\). This last condition is equivalent to all prime divisors of Y belonging to G. Positive control Y=35 and unsmooth control Y=443 passed both methods. No historical 100-million-prime sweep was rerun here; T1.21 is explicitly inherited.

**Draft conclusion C:** for every \(n\ge9\), a pure deep member \(X=2^i3^j\) requires at least five distinct prime factors on its opposite member. Its union therefore contains at least seven primes. Combining A, B and C, the only possible six-prime allocation for \(n\ge9\) is three versus three. A and B have independent scope beyond six supporting primes.

## 5. Rank-three binary short-relation certificates

For the balanced case and \(304\le n\le1000\), use the rational real-logarithm estimate in [Bugeaud, Mignotte, Siksek, Theorem 9.4](https://annals.math.princeton.edu/2006/163-3/p05) as in T1.13. Let \(H=\log\max(X,Y)\), at most six distinct prime bases with both 2 and 3 included. The ratio of the two consecutive integers differs from 1 by the inverse of the larger one. Taking \(D=1\), exponent bound \(H/\log2\), logarithmic heights \(\log2,\log3\) and four copies of L (or fewer if appropriate) yields
\[
 H<1.4\cdot30^9\cdot6^{9/2}(\log2)(\log3)L^4(1+\log(H/\log2)).
\]
At \(n=1000\), substitution of \(H_0=2^{74}\log2\) contradicts this inequality (checked rationally); \(H/(1+\log(H/\log2))\) increases for \(H>\log2\). Thus each exponent is less than \(2^{74}\). The odd member has three distinct odd prime bases (3 may occur) and is congruent to either sign modulo \(2^{296}\) because \(A_n\ge A_{304}\ge296\).

The exact new C++ program [triple_binary.cpp](../../scripts/arithmetic/t4_summed/triple_binary.cpp) verifies the stronger statement:
\[
 3\le p<q<r\le1000\text{ primes},\quad
 \max(|x|,|y|,|z|)\le2^{74},\quad
 p^xq^yr^z\equiv\pm1\bmod2^{296}
 \ \Longrightarrow\ (x,y,z)=(0,0,0).
\]
Negative exponents mean inverse units. Here are the details of the two acceptance routes, both using exact integers:

1. Put \(A=296,t=A-2,M_0=2^t\). Squaring a sign relation implies a congruence modulo \(2^{A+1}\) (one more binary level). The order of 9 modulo that power is \(M_0\) by LTE; the squares of all odd units belong to its cyclic subgroup of units congruent to 1 mod 8. Digit lifting provides the log of each squared prime relative to 9, with direct modular power verification.
2. Alternatively, take \(u^{2^{t+1}}\bmod 2^{2t+3}\), subtract 1, divide by \(2^{t+3}\), and reduce modulo \(M_0\). LTE proves divisibility by the divisor, and the cross term in the product vanishes at the required precision. This is additive in the multiplicative input u. The squared sign relation lifted by \(2^t\) forces the resulting linear form to vanish modulo \(M_0\).
3. In either case normalize the coefficients by their common power of two including the modulus, pivot on an odd coefficient, and divide by it, obtaining \(x+ay+bz\equiv0\bmod M\). If the modulus becomes 1 the verifier rejects. The primal kernel has index M since the first coefficient is a unit. Construct a basis \((M,0,0),(-a,1,0),(-b,0,1)\). A reducer proposes a different basis; checking membership and absolute determinant M establishes equality of the lattices. If \(D_1=\|v_1\|^2,\ D_2=D_1\|v_2\|^2-(v_1\cdot v_2)^2\), the squared Gram–Schmidt lengths are \(D_1,D_2/D_1,M^2/D_2\). A nonzero integer combination has projection along the last occupied Gram–Schmidt direction at least its length. Checking each squared length \(>3E^2\), where \(E=2^{74}\), excludes every nonzero vector in the closed box. The reduction algorithm itself is not a trusted acceptance criterion.
4. The dual route constructs rows in the lattice \((1,a,b),(0,M,0),(0,0,M)\). It checks \(w_2-aw_1=w_3-bw_1=0\bmod M\), \(E\|w\|_1<M\) for each row w, and that the three rows are independent (nonzero determinant). Each dot product with a candidate vector is divisible by M, but its absolute value is less than M. Therefore all three dot products are zero and the vector is zero. The same reducer is used only to propose the rows, not to justify acceptance.

The primary digit-log/Gram–Schmidt route uses a sieve; the principal-unit/dual route uses trial division. Both enumerated 167 primes, \(\binom{167}{3}=762355\) triples, including 13695 triples containing 3. Both returned zero failures. A negative-control run at ceiling 11, depth 8, exponent bits 4 returned four uncertified triples out of four on each route, as intended. No failure is treated as an existence proof. The two routes share one executable and a reducer and are not independent referee runs. Their acceptance conditions are distinct. Full results are in the data directory.

**Draft conclusion D:** there are no two-depth n-smooth pairs with at most six distinct supporting primes for \(304\le n\le1000\), using A–C, the previous five-prime classification T4.10, and the new rank-three sweep. Below 101 the historical complete catalogue applies. The remaining six-prime balanced windows are 101–303 and above 1000. No result for the full three-versus-three tail is claimed by this calculation.

## 6. Arbitrary rank opposite a prescribed depth: polynomial height and support growth

This section uses the explicit multivariate p-adic bound of Yu (2007), as quoted in [Yann Bugeaud, Estimates for linear forms in logarithms, Theorem G, p.6](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6). The displayed statement and its parameter definitions in the notes were inspected. The original paper (Forum Math. 19, 187–280, bound on p.190) was not available for direct inspection. The application is a draft based on that quoted published bound; no new conjectural hypothesis is being introduced.

Let \(Y=\prod_{j=1}^k u_j^{r_j}\), distinct primes \(u_j\le n\), all exponents positive, \(k\ge2\), \(X=Y\pm1>0\) n-smooth, \(h=\log Y,L=\log n\). Set
\[
 C_k=(16e)^{2(k+1)}k^{5/2}(\log(2k))^2.
\]
For each prime p of X all bases are p-units, take degree one, \(\log A_j=L\), integer exponents \(2r_j\), \(B=3h\) when \(h\ge2\). The logarithmic form \(Y^2-1\) is nonzero, and \(2r_j\le2h/\log2<3h\). The quoted inequality specializes to
\[
 v_p(X)\le v_p(Y^2-1)<C_k\frac p{(\log p)^2} L^k\log(3h).
\]
Sum over the opposite member exactly as before. Using \(\sum_{p\le n}p/\log p\le2n^2\),
\[
 h-1<2C_k n^2L^k\log(3h).
\]
For \(h\ge2\) let \(U=4C_k n^2L^k\), so \(h<U\log(3h)\). The function \(h/\log(3h)\) increases there. At \(h_*=2U\log(3U)\) we have \(\log(3h_*)<2\log(3U)\), from \(2\log(3U)<3U\) (here \(U>1\)). Thus
\[
 \boxed{h<2U\log(3U),\quad U=4 C_k n^2L^k.} \tag{4}
\]
For \(h<2\) the height bound is immediate. For every fixed k this gives a polynomial-logarithmic height bound without an opposite support restriction. It is not as sharp for k=2 as the specialized bound (2).

Now fix a prime p and prescribe \(v_p(X)\ge v_p(n!/4)\) in the factorial setting. For large n the latter is at least \(n/(2(p-1))\), and \(h\ge2\) follows. Insert \(\log(3h)<2\log(3U)\) into the local bound:
\[
 n<4 C_k\frac{p(p-1)}{(\log p)^2} L^k\log(3U). \tag{5}
\]
For an unbounded sequence of indices, if \(k>L/\log L\) the desired conclusion already holds; otherwise \(\log C_k=O(k+\log k)\) and \(\log(3U)=O(L)\). Taking logs in (5) gives \(L\le k\log L+O(k+\log L)\). Consequently
\[
 \boxed{k\ge(1-o(1))\frac{\log n}{\log\log n}.} \tag{6}
\]
The \(o(1)\) statement is uniform for a fixed p and the indicated range of k. This eliminates the earlier need in T1.23 for subpolynomial total support or ordinary abc. In the two-depth model, k=1 is already excluded by T1.6 from n=9. Thus when the prescribed 2- and 3-depths split, (6) applies separately on each side, implying
\[
 \omega(XY)\ge (2-o(1))\,\log n/\log\log n.
\]
No bound on total support occurs in the derivation. This is asymptotic, not a practical threshold for large k.

For k=3 and p=2,3,5 we can also use an explicit, deliberately loose number: \(C_3<10^{15}\), \(4p(p-1)/(\log p)^2<32\); the first follows from \(16e<44,\ 3^{5/2}<16,\ (\log6)^2<4\). Legendre's weaker half-depth bound holds for all \(n\ge10000\) by the earlier scalar checks. Equation (5) gives
\[
 n<32\cdot10^{15} L^3(\log(12\cdot10^{15})+2L+3\log L).
\]
The RHS is less than \(10^{24}\) at \(n=10^{24}\), checked by exact rational arithmetic; the ratio of RHS to n decreases thereafter (differentiate with respect to L, using \(L\ge\log10^{24}\)). Therefore a three-prime member opposite a single prescribed depth at 2,3 or 5 requires \(n<10^{24}\), independently of the size of the opposite support. In particular the remaining balanced six-prime tail is bounded in this draft deduction by \(n<10^{24}\); this is not a practicable exhaustive upper limit. More effective three-logarithm estimates and rank-three simultaneous-depth arguments remain important.

## 7. Evidence, exact commands, next targets

Run the following at the repository root (Python 3 without -O; GMP and OpenMP for the C++ program). The rational script bounds all logarithms by interval arithmetic: range reduction to [1,2], rounding outward to 56-bit dyadics, the 64-term series for \(2\operatorname{atanh}((x-1)/(x+1))\), and a geometric tail bound. It performs 38 endpoint/count checks, not a formal proof of monotonicity or the cited estimates.

    python3 scripts/arithmetic/t4_summed/summed_height_bounds.py
    python3 scripts/arithmetic/t4_summed/check_split.py
    python3 scripts/arithmetic/t4_summed/pure_six.py
    python3 scripts/arithmetic/t4_summed/pure_six.py --audit
    g++ -O3 -std=c++17 -fopenmp -Wall -Wextra -Werror scripts/arithmetic/t4_summed/triple_binary.cpp -lgmpxx -lgmp -o /tmp/triple_binary
    OMP_NUM_THREADS=4 /tmp/triple_binary 1000 296 74
    OMP_NUM_THREADS=4 /tmp/triple_binary 1000 296 74 dual
    # expected nonzero status, 4 uncertified triples:
    /tmp/triple_binary 11 8 4
    /tmp/triple_binary 11 8 4 dual

Both full triple runs and both pure-member runs returned status 0. The expected negative-control runs returned status 1. The split check and scalar checks also returned status 0. Results and source hashes are in [data](../data/t4_summed/). Exact tested source blobs are retained. The mathematical implications depend on the displayed arguments and inherited T1.2, T1.6, T1.20, T1.21, T4.3, T4.7, T4.10 and T4.11; these older results were not independently rerun. No claim has been added to the generated database/index pending review. [Lean draft](../../lean/DepthTransferRankThree.lean) isolates the elementary independent-row implication; no compilation or axiom audit was performed.

Priorities: (i) independent hostile review of (1)–(6), including the exact primary Yu specialization; (ii) complete the 101–303 balanced interval with combined local constraints or a complete smooth-neighbour search; (iii) make rank-three exclusion scalable by a certified filter using progressively increasing depth, rather than a cubic all-prime sweep to an astronomically large ceiling; (iv) reduce the three-prime analytic cutoff by applying sharper three-logarithm estimates or deriving a simultaneous local interpolation determinant. The present results do not improve the direct computational search range for \(n!+1=m^2\), since a genuine factorial pair uses the entire prime support through n.

## 8. Finalization replay (2026-12-10)

All six recorded outputs were reproduced byte for byte, including both
complete pure-member scans and both complete rank-three scans. All ten
original checksums matched. See the [final handoff](T4-final-handoff.md)
for the source self-check, tested replay wrapper, evidence inventory, and
remaining verification obligations. No draft claim has been promoted.
