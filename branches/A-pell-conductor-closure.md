# Complete conductor profile and rank-saturation closeout

Continuation of A6.64–74. The deductions A6.75–78 below are unconditional written arguments, pending independent hostile review; A6.79 is finite evidence. No abc, GRH, announced theorem, or unproved asymptotic distribution of ranks is used. A6.72's separate prime-window bound remains conditional on Dirichlet GRH.

## Notation

For n>=4, write F=n!=Ds² with D>1 squarefree, and let epsilon=x+y√D generate the positive norm-one units of Z[√D]. Put h=t_s (least positive exponent with s|y_h). Then beta=epsilon^h=A+B√F, A,B>0, is fundamental in Z[√F]. For f>=1 let H(f)=h⁺(4Df²), the narrow class number; the conductor f is measured relative to Z[√D], not necessarily the maximal order. Let J(d)=H(sd)/H(s). For every positive integer d, the relative positive-unit index is

    rho(d) = min {a>=1 : d|B_a},  beta^a=A_a+B_a√F.

It exists by finiteness of the unit image modulo d. The set of scalar exponents is the subgroup rho(d)Z of Z. In particular t_(sd)=h*rho(d). By the narrow order class formula already normalized in A6.39/A6.67, J(d)=C_D(sd)/(C_D(s)*rho(d)), where C_D(f)=f product_{p|f}(1-chi_(4D)(p)/p). This uses the positive norm-one generator, not the least ordinary unit if that has norm -1. No regulator is computed from an alleged solution.

## A6.75 Exact external conductor towers

Fix an odd prime q>n, set chi=(D/q), and define

    r = rho(q),   b = v_q(B_r) >= 1.

Then for every a>=1,

    v_q(B_a) = 0                       if r does not divide a;
             = b + v_q(a/r)            if r divides a.

For every j>=1,

$$
\rho(q^j)=r q^{\max(j-b,0)},\qquad
\boxed{J(q^j)=\frac{q-\chi}{r}\thinspace q^{\min(j-1,b-1)}.}
$$

This also holds for any squarefree D>1, any initial integer order Z[f√D], its own positive norm-one generator, and odd q not dividing 2Df (substitute f for s). In particular the first *positive-level* plateau J(q^j)=J(q^(j+1)) is exactly j=b. It measures the coefficient of beta^r, not generally that of beta. Here v_q(B)=b when r=1, and is zero otherwise. The first-level ratio equals q-chi iff r=1. When r=1, J(q^j)=(q-chi)q^(min(j,b)-1).

**Proof.** The subgroup of scalar powers modulo q gives the first dichotomy. In the nonzero case put gamma=beta^r=P+Q√F, where q|Q and q does not divide P by the norm-one equation. The coefficient of gamma^u divided by Q is the integral sum

$$
\sum_{i=0}^{\lfloor(u-1)/2\rfloor}\binom u{2i+1}P^{u-2i-1}(FQ^2)^i.
$$

For q not dividing u this is nonzero modulo q, since it is uP^(u-1) there. For u=q, its first summand has q-valuation exactly one. Every intermediate summand is divisible by q³ (the binomial factor has valuation one and Q² contributes at least two), and the last summand is divisible by q^(q-1), at least q² even for q=3. Thus raising a scalar-return unit to the q-th power increments the valuation exactly one, and raising to an exponent coprime to q leaves it unchanged. Factoring u=q^v*w proves the formula. The least index satisfying depth j is therefore r q^max(j-b,0). The Euler factor ratio at this previously absent unramified prime is (q-chi)q^(j-1), giving the class-number ratio.

**Boundary example (already a Brown solution):** n=4, D=6, s=2, beta=5+√24, B=1. At q=7, direct computation gives r=4 and b=2: B_4=980=20*49. The independently enumerated narrow class numbers of the orders at f=2,14,98,686 are 4,8,56,56. Thus J(7)=2, J(49)=J(343)=14, while v_7(B)=0. Growth beyond the first external level is not an overshoot certificate unless r=1. This contrasts with the internal-conductor criterion A6.67.

## A6.76 Complete mixed conductor formula and exact coefficient recovery

For a prime power p^j||d, put rho_p(j)=rho(p^j). For every n>=4 and d>=1,

$$
\boxed{J(d)=
\frac{\prod_{p^j\parallel d} C_p(j)}
{\operatorname{lcm} _ {p^j\parallel d}\rho_p(j)}},\qquad
C_p(j)=\begin{cases}
p^j & p\le n,\\
(p-(D/p))p^{j-1}&p>n.
\end{cases}
$$

Empty products and LCM equal one. Equivalently,

$$
J(d)=\left(\prod_{p^j\parallel d}J(p^j)\right)
\frac{\prod_{p^j\parallel d}\rho_p(j)}
{\operatorname{lcm} _ {p^j\parallel d}\rho_p(j)}.
$$

Thus composite-conductor class numbers need not be multiplicative, but the departure from multiplicativity is an explicit integral common-rank factor. The complete prime-power profile determines every mixed-conductor ratio: mixed-conductor data of this type cannot supply a further independent obstruction once all individual prime-power ranks are certified. They may still be cheaper to compute in a particular case.

For p<=n, n>=5, A6.65 gives rho_p(j)=p^max(j-v_p(B),0) and J(p^j)=p^min(j,v_p(B)). For external q>n the formula is A6.75. Hence, for n>=5 and arbitrary positive integer d, the coefficient's truncated prime factorization is recovered exactly:

$$
\boxed{\gcd(B,d)=
\prod_{\substack{p^j\parallel d\cr p\le n}}J(p^j)
\prod_{\substack{q^j\parallel d\cr q>n,\ J(q)=q-(D/q)}}
\frac{q\thinspace J(q^j)}{q-(D/q)}.}
$$

For n=4 the mixed-conductor formula itself is still valid, but the internal gcd-recovery formula has the A6.67 triadic exception and should not be used without that correction. In this case B=1 directly. The external factor is always valid. The whole (infinite) external profile together with the internal one determines B uniquely by unique prime factorization; this statement does not give a finite uniform search bound.

**Proof.** A positive power beta^a is in the order at conductor sd iff d divides B_a, equivalent to each p^j dividing B_a. Taking the intersection of exponent subgroups gives rho(d)=lcm rho_p(j). The class Euler factor for p<=n is p^j because p|s or p|D; for p>n it is as above. Multiplication of these factors gives both expressions. For the gcd formula, at an internal p use the exact n>=5 law; at an external q the maximal initial ratio is precisely r=1. If maximal, the displayed normalized ratio is q^min(j,b), otherwise q contributes one to gcd(B,d). These arguments do not assume compatibility.

For n=4 and d=35, rho(5)=2 and rho(7)=4; J(5)=2, J(7)=2, while J(35)=8, not 4. The reduced-form control counts H(70)=32 and H(2)=4 independently. The correction factor is 2*4/lcm(2,4)=2.

## A6.77 Rank saturation without evaluating external scalar ranks

At q>n let

    M_q = (q-(D/q))/2,
    C_1 = sf(2(x+1)),

where sf means positive squarefree part. Suppose L is any certified positive divisor of h. Define

    M*_q = M_q/2    if M_q is even and (C_1/q)=+1;
           M_q      otherwise.

Then

$$
\boxed{M_q\mid L\ \Longrightarrow\ q\mid B},\qquad
\boxed{M^\ast_q\mid L\ \Longrightarrow\ q\mid B}.
$$

The first test requires only D and L; the second also uses C_1. It is not necessary to compute any q-adic Pell rank or H(q) to apply the first test. If M_q is even and (C_1/q)=-1, then

$$
v_2(h)<v_2(M_q)\ \Longrightarrow\ q\nmid B.
$$

More generally the base-unit scalar rank r_q divides M*_q and, when r_q|h, lifting at q gives v_q(B)=v_q(y_(r_q))+v_q(h), since q does not divide s or r_q. In the factorial case q>n implies q does not divide h (A6.66), so this is just the base return depth. For every finite set of tested external primes Q, put

    P_Q = product_{q in Q : M_q|L} q,
    P*_Q = product_{q in Q : M*_q|L} q.

Then P_Q divides P*_Q and P*_Q divides B; hence B>=P*_Q, and the target regulator satisfies log(beta)>=arsinh(P*_Q√F). Any forced q rules out B=1, without compatibility. Candidate q for the basic test have the form 2d+1 (split) or 2d-1 (inert) with d|L, q>n prime and the indicated character; the refinement may also use 4d±1. This is an exact finite enumeration rule, not a prime-existence theorem.

**Proof.** The norm-one group G in F_q[T]/(T²-D) is cyclic of order 2M_q, in both split and inert cases. Its scalar subgroup is {±1}. The order of the class of epsilon in the quotient of size M_q is r_q. A6.71's trace square criterion gives the square status in G, including the scalar cases, as follows: for alpha not equal to -1, a norm-one square root exists iff 2(x+1) is a nonzero square mod q, via (alpha+1)/t. At alpha=-1 the complementary trace 2(x-1)=-4 gives (C_1/q)=(D/q)(-1/q), precisely +1 iff M_q is even, which is exactly when -1 is square in G. Thus the symbol equals the group square status even in the scalar boundary case. If M_q is even, the quotient square subgroup has order M_q/2; a nonsquare has order with exact 2-part 2^v2(M_q). If M_q is odd, both square statuses can project onto every quotient element. This proves the rank divisibilities and the 2-adic exclusion. By A6.70, q|B iff r_q|h, and by the lifting proof A6.75 the stated valuation follows. Distinct prime divisors multiply, and beta=A+B√F has log(beta)=arsinh(B√F).

Examples from the audited data:
- n=10, D=7, L=h=6, q=11 inert gives M_q=6; 11|B. The refinement also forces q=23; the actual B=4301 has an additional prime 17 not forced by saturation.
- n=14, h=12; basic saturation at q=23 excludes, whereas the first actual external divisor is 19.
- n=52, basic saturation forces 74 distinct primes q<=1000, whose product has 183 decimal digits. The claim is a lower bound for B, not an expansion of B.
- n=9, incompatible already; basic saturation finds no q in the window, while the refinement forces 47. At n=16, the refinement lowers the first forced q from 31 to 17.

## A6.78 Optimality of the local rank-only model, and residual h=1

The exact possible projective orders of arbitrary elements of the cyclic group G of order 2M, conditional on square status, are:

| Condition | Possible orders in G/{±1} |
|---|---|
| M odd, either square status | all divisors of M |
| M even, square | all divisors of M/2 |
| M even, nonsquare | all r|M with v2(r)=v2(M) |

Proof: fix a generator g of G; squares have exponent even. Projective orders are M/gcd(M,k) for elements g^k. If M odd, replacing k by k+M changes parity without changing the order; if M even it does not, and the stated sets follow. Every order in the listed sets is attained, for example by a suitable exponent M/r (or by a parity-adjusted one when M odd).

Consequently M* in A6.77 is the maximal possible projective order and itself is attained; forcing scalar return at exponent h for *every* element of the specified square status is equivalent to M*|h. The 2-adic negative test is similarly exact for impossibility of a scalar return in this relaxed model. For squares there is always a scalar element; for odd M either status has a scalar representative; for even M nonsquares the minimum rank is 2^v2(M).

For n>=5 and q>n, M>=3, and when M is even M/2>=2. Thus h=1 cannot force a scalar return at any external prime using only the torus order and square status, regardless of the squareclass recovered by A6.71–72. This limitation also holds simultaneously at any finite set of external primes in the relaxed local model: choose a nonscalar element at each prime of the specified square status; each lifts to a norm-one element modulo arbitrary powers by lifting one coordinate (one of 2x,-2Dy is nonzero modulo q), and CRT combines the congruences. This does **not** construct a single global fundamental unit realizing those choices. It identifies exactly the missing global arithmetic.

For a fixed n and its actual beta, q|B occurs at only finitely many q, a set of prime density zero. Positive-density splitting conditions used for squareclass separation in A6.72 are therefore not a positive-density source of divisors of B. In the compatible case, the assertion "some external q has r_q|h" is equivalent to B>1. Proving it uniformly for every sufficiently large compatible n would be an eventual exclusion theorem, not an automatic consequence of Chebotarev or the finite group calculation.

No unconditional exclusion of the h=1 tail is obtained. Under h=1 and compatibility, y=sB, gcd(B,F)=1, and Brown is exactly y=s. External prime search in that case is just a search for a prime of the fundamental base coefficient outside the factorial support. The local constraints and capacity tests are genuine but do not bound that coefficient or force an outside factor. This is the stopping point for this branch.

## A6.79 Finite replay, sharpness and class controls

The retained scripts under scripts/arithmetic/pell_conductor_closure/ were executed twice on the data transcribed from the predecessor commit's A6.74 JSON (all 52 rows' n,D,h,base_class,compatible,external_witness fields). Python's unbounded integer arithmetic was used. The output was compared with a separately reconstructed JSON from the live predecessor blob, using exact BigInt for h. Both remote source and data Git hashes match the locally tested files.

- 54,645 continued-fraction steps in all; every n=4..55 agrees on h, base squareclass, compatibility, and first actual external divisor with the preceding record. The CF audit uses only modular convergents; exact local scalar orders are stripped from certified multiples and checked for minimality. It calculates the coefficient modulo F and all external test primes after dividing out s; no large target unit is expanded.
- All 8,224 (n,q) profiles n<q<=1000 are checked. Basic saturation forces 1,749 divisibilities, the refined test 1,755, and direct modular coefficient divisibility occurs at 1,926. The latter contains both forced sets. The negative 2-adic test never contradicts direct divisibility. All 31 compatible nonsolutions admit a **basic** saturation witness <=61, so no external rank calculation is needed once their h has been certified. Known solutions 4,5,7 have no forced or actual external divisor in this window. These are counts of (n,q) pairs, not distinct primes globally.
- For each odd prime q<=43 and every nonzero D mod q, exhaustive norm-one element enumeration checks all the order sets conditional on square status; 266 (q,D) groups agree with the exact formula. This is a finite test of the local sharpness claim, not a construction of global units.
- Seven external towers through level three and three mixed-prime extensions give 30 distinct independently enumerated real orders and 8,477 reduced states. The a-first enumeration of primitive reduced forms and proper two-step Gauss cycles uses no Pell unit. Separately computed scalar ranks verify the class-number equations. Two delayed-plateau controls are D=6,f=2,q=7 (r=4,b=2) and D=38,f=1,q=5 (r=3,b=2). The reduced-form method follows the existing repository's tested scheme. This is not a class-number computation for every large factorial order.
- Only n=4,5 have h=1 in this finite range. No extrapolation is justified. No larger Brocard search range is claimed.

Reproduce from repository root (without Python -O, because assertions check the evidence):
```sh
python3 scripts/arithmetic/pell_conductor_closure/audit.py \
  --input docs/data/pell-external-conductors.json --through 55 \
  --output /tmp/pell-closure.json
cmp /tmp/pell-closure.json docs/data/pell-conductor-closure.json
python3 scripts/arithmetic/pell_conductor_closure/towers.py /tmp/pell-towers.json
cmp /tmp/pell-towers.json docs/data/pell-conductor-closure-towers.json
```

Git blob hashes: audit.py 372ba5ba7a06794d05beddd3f864d7b2b75c3bef; towers.py 7447b6608788b5d905c7e48b18fc923a8d247b66; closure JSON 61dd64ce23e610079a76fcac8d75475f80c3adbf; tower JSON 0bd45cdf3361a5592e86f79dc575297785c41f3a.

## Evidence and scope

The standard norm-one unit generation and class-number formula are those used in [A6.37–39](A-pell-order-witnesses.md), [A6.64–69](A-pell-exact-dilation-spectrum.md) and [A6.70–74](A-pell-external-conductors.md). For the wide formula and narrow normalization see Kaneko–Sakata–Takeuchi, *On the parity of calibers of real quadratic orders*, Proposition 2, and the prior A6 proof section 9. The prime-power lifting is proved here, rather than relying on an unreviewed citation. The claims are not asserted to be new to the literature.

A6.75–78 are heuristic (written proofs, no independent hostile referee this session). The auxiliary Lean source is draft; the pinned toolchain and the external workspace rule files were not present in the container. No Lean build or integrated axiom audit is claimed. The exact numerical comparisons are registered as computed. The previous branch's status and evidence remain intact. There is no proof of the Brocard conjecture, improved counting bound, or uniform external-prime bound here.
