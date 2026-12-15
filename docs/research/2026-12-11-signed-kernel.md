# A signed rank kernel for Brown indices

## Result and scope

With c=log 2+(log 3)/2 and ρ=8107/10000, the unrestricted counting function satisfies

$$
B(X)\le \frac{2}{3c^2\rho}(\log X)^3+O((1+\log X)^2).
$$

The coefficient is below 0.532707. Using the full rational certificate below puts it below 0.532706. This is a small strict improvement over the coefficient π²/(12c²)≈0.53279278 in the project’s earlier symmetric cosine manuscript. The exponent stays at three. The idea is to test the Gram matrix against an autocorrelation which can change sign. The index used in the test is the rank of the point in a sorted list. A second positive semidefinite kernel, 1/max(i,j), makes the arithmetic gap bound linear in a telescoping variable without a Taylor approximation.

## Arithmetic and normalization

Use the signed roots x_i, signs s_i(p), T_i=i!/4 and M_i=log T_i of project C5.20. Thus x_i is the even root of x_i(x_i+1)=T_i. Orient the complete 2-part toward x_i. Divide indices i≥4 into two classes by s_i(3). For any finite list of distinct indices in one class, use a real vector z_i with coordinates (p,l), l=1,...,max_j v_p(T_j). The coordinate equals s_i(p)√log p when l≤v_p(T_i), and zero otherwise. For i<j, the agreement and disagreement products in T_i divide the nonzero integers x_i−x_j and x_i+x_j+1 respectively. Both integers have absolute value ≤4√T_j by the signed-root height bound. Taking logarithms gives

$$
\left|\langle z_i,z_j\rangle\right|\le M_j-M_i+4\log 2.
$$

The absolute value is essential.

Multiply every row by the function 1_{[0,1/i]}(t), with the usual integral inner product in t as well as the coordinate sum. Denote the new row by V_i, and its projection onto the coordinates of primes 2 and 3 by P_i. This tensors with a Gram kernel 1/max(i,j). Write y_i=(log i)²/2. Then

$$
\Vert V_i\Vert^2=M_i/i\le\log i,\qquad
 |\langle V_i,V_j\rangle|\le y_j-y_i+4\log 2/j\quad(i<j).
$$

Indeed, ∑_{n=i+1}^j log n/j ≤∑_{n=i+1}^j (log n)/n ≤∫_i^j (log t)/t dt since the integrand decreases for t≥4. Also, for i≤j, the aligned signs at 2 and 3 give

$$
\langle P_i,P_j\rangle=c\thinspace i/j+O(\log i/j)
$$

by Legendre’s digit sum formula. In particular

$$
|\langle P_i,P_j\rangle-c|\le c(\log j-\log i)+O(\log i/j). \tag{1}
$$

Here 1−i/j≤log(j/i).

## Arbitrary signed autocorrelations

Let f be a fixed real compactly supported piecewise linear continuous function, and

$$
B(u)=\int_\mathbb R f(v) f(v+u)\thinspace dv,\quad
 b=B(0),\quad S=\int_\mathbb R B=(\int_\mathbb R f)^2>0,
 \quad J\ge\int_\mathbb R |u|\thinspace|B(u)|\thinspace du.
$$

The kernel B is even, compactly supported and Lipschitz. It is positive semidefinite by translation of f. In this section B denotes the kernel, distinct from the final counting function.

In one class sort the indices in the shell ℓ≤log i<ℓ+1 as i₁<...<i_K, for an integer ℓ≥2. For t≥1 define H_{rs}=B((r−s)/t). Since the matrix of H is positive semidefinite, so is its pairing with the Gram matrix of V_i−P_i in the sense that

$$
\sum_{r,s} H_{rs}\langle P_{i_r},P_{i_s}\rangle
 \le\sum_{r,s} H_{rs}\langle V_{i_r},V_{i_s}\rangle.
$$

This follows directly by integrating the squared norm of ∑_r f(v+r/t)(V_{i_r}−P_{i_r}). No entrywise sign condition on H is required.

For nondecreasing x₁,...,x_K and h>0,

$$
\sum_{r=1}^{K-h}(x_{r+h}-x_r)\le h(x_K-x_1)
$$

by counting the number of times a consecutive gap is crossed. Sums are empty for h≥K. Apply this with x_r=y_{i_r}+c log i_r, whose diameter is at most ℓ+1/2+c. The diagonal norm bound, off-diagonal absolute bound and (1) now give for K>0

$$
c\sum_{r,s}H_{rs}
 \le b(\ell+1)K
 +2(\ell+1/2+c)\sum_{h\ge1}h|B(h/t)|
 +O(K t(\ell+1)e^{-\ell}).
$$

Every row of H has only O(t) nonzero entries. The fixed constants in the error are independent of K.

Riemann sums for the compact Lipschitz functions B(u) and |u B(u)| give

$$
\sum_{r,s}H_{rs}=K t S+O(K+t^2),\qquad
 2\sum_{h\ge1}h|B(h/t)|\le t^2 J+O(t).
$$

For the first identity compare ∑_{h∈ℤ}(K−|h|)_+ B(h/t) with K∑_{h∈ℤ}B(h/t). Their difference in absolute value is at most ∑|h B(h/t)|=O(t²), even if K is smaller than the support in ranks. Thus with t=2bℓ/(cS) the preceding estimates yield

$$
(b\ell-O(1))K\le \frac{4b^2J}{c^2 S^2}\ell^3+O(\ell^2),\qquad
 K\le\frac{\ell^2}{c^2\rho_f}+O(\ell),\quad
 \rho_f=\frac{S^2}{4bJ}.
$$

This holds for all sufficiently large ℓ. For K=0 the conclusion needs no estimate. Summing the two classes over integer ℓ≤log X, allowing the last shell to be incomplete, gives the claimed remainder and coefficient once ρ_f≥ρ is verified.

## Exact kernel certificate

Use the following list of 68 integers in the stated order, from the left endpoint through the center.

```
 8, 0, 8, -3, -2, -7, -4, 0, 0, 0, -14, -11, -19, -23, -3, 2, 8, 14,
 22, 35, 59, 86, 109, 135, 166, 195, 226, 257, 289, 321, 355, 387, 418, 448,
 476, 505, 533, 560, 588, 614, 640, 663, 687, 710, 733, 754, 775, 795,
 815, 833, 851, 867, 883, 898, 912, 924, 937, 947, 957, 966, 974, 981,
 987, 991, 995, 998, 999, 1000
```

Append the reverse excluding the center, obtaining a vector v with positions 0,...,134. Let h(u)=(1−|u|)_+, f(u)=∑_j v_j h(u−j) and A_r=∑_j v_j v_{j+r} with out-of-range values zero. Thus B(u)=∑_r A_r g(u−r) where g=h*h is nonnegative, even, has integral 1 and equals

$$
g(u)=\begin{cases}
 2/3-u^2+|u|^3/2,& |u|\le1,\\
 (2-|u|)^3/6,&1\le|u|\le2,\\
 0,& |u|\ge2.
 \end{cases}
$$

The formula follows by integrating the two triangles on their overlapping linear pieces. Hence S=(∑v_j)² and 3b=2A₀+A₁. The integral of |u| g(u−r) is 7/15 at r=0, 61/60 at r=±1 and |r| at |r|≥2, by the same direct integration. Triangle inequality therefore permits the cap

$$
30J=14A_0+61|A_1|+60\sum_{r\ge2}r|A_r|.
$$

All the needed numerical checks reduce to finite integer sums. They give

$$
S=3772416400,\qquad 3b=144642660,\qquad 30J=2730638790132.
$$

Consequently ρ_f=90·3772416400²/(4·144642660·2730638790132)>0.8107017514>0.8107>8/π². For example π>3.1415 follows from the alternating series for 16 arctan(1/5)−4 arctan(1/239), using four terms of the first series and one of the second. The logarithm lower bounds from 30 terms of 2∑_{j≥0}((a−1)/(a+1))^{2j+1}/(2j+1) at a=2,3 verify the displayed decimal upper bounds for the counting coefficient. The [exact replay](../../scripts/analytic/signed_rank_kernel.py) evaluates the autocorrelations directly and by balanced-base integer multiplication. Replacing the list by absolute values reduces the ratio to below 0.80828 and fails the target. For the given list A_{95}+4A_{96}+A_{97}=−120750<0, so B actually takes negative values. This signed profile lies outside the class used for the earlier nonnegative scalar taper optimum.

## Separate check of the Fourier-positivity idea

The rank proof requires the autocorrelation B to be positive semidefinite. The following separate argument tests the stronger positivity condition on K(u)=B(u)−|u| |B(u)|. For the initially proposed continuous perturbation, it is nevertheless possible to prove positivity of the Fourier transform of K at every real frequency for sufficiently small perturbations.

Let f₀(x)=cos(πx/2) for |x|≤1 and zero elsewhere. For 0<b₁≤1/10 let g(x)=−1 for 1<|x|<1+b₁ and zero elsewhere. Put f_ε=f₀+εg, B_ε its autocorrelation and K_ε as above. Write Fourier transforms with phase exp(−iωu).

For ε=0, B₀≥0. On [−1,1], 1−|x−y| is the Gram kernel of the functions sign(x−r)/√2 indexed by r∈[−1,1]. It follows that

$$
\widehat K_0(\omega)
 =\tfrac12\int_{-1}^1\left|\int_{-1}^1 f_0(x)e^{-i\omega x}\operatorname{sign}(x-r)dx\right|^2dr>0.
$$

Indeed the inner integral cannot vanish identically, since its derivative for −1<r<1 is −2 f₀(r)exp(−iωr). The second distributional derivative of K₀ equals −2B₀(0)δ₀ plus an integrable function, as B₀ is continuously differentiable, with integrable second derivative and compact support. Thus ω² times its Fourier transform tends to 2B₀(0)>0 by integration by parts on the finitely many smooth pieces, or the Riemann–Lebesgue lemma. In particular inf_ω (1+ω²)hat K₀(ω)>0.

The distributional second derivatives B_ε'' converge to B₀'' in total variation of finite measures. Indeed they are convolutions of the first derivatives of f_ε and its reflection, all finite measures, converging in variation since g has bounded variation. Likewise B_ε and its first derivative converge uniformly and in L¹, respectively, with common compact support. For h_ε=max(0,−B_ε), its negative-support set {B_ε<0} avoids any fixed compact subset of (−2,2) for sufficiently small ε, as B₀ is positive there. On a component (a,b) of this open set, the right derivative of B_ε at a is nonpositive and the left derivative at b is nonnegative. The sum of the magnitudes of these endpoint derivatives is at most the variation of B_ε' on (a,b). Extending the negative part by zero therefore gives

$$
\Vert h_\varepsilon''\Vert_{\rm TV}
 \le2\thinspace|B_\varepsilon''|(\lbrace B_\varepsilon<0\rbrace)\longrightarrow0.
$$

For this piecewise analytic choice there are only finitely many intervals of negativity, since on each of finitely many pieces the convolution formula extends analytically to the endpoints. The limit uses that B₀'' is integrable and zero outside [−2,2]. The same conclusion for h_ε and h_ε' in L¹ follows from compact support. Thus

$$
K_\varepsilon-K_0=(1-|u|)(B_\varepsilon-B_0)-2|u| h_\varepsilon
$$

tends to zero in L¹ with second derivatives tending to zero in total variation, including the point mass at zero from differentiating |u|. Fourier transformation bounds the supremum of (1+ω²) times the absolute transform difference by the sum of those two errors. This proves strict positivity at all frequencies for small ε.

For ε↓0, B_ε(0)=1+O(ε²). The derivative of ∫(1−|u|)B_ε(u)du at zero is 8b₁²/π. Indeed the cross terms in the double integral over x,y have one point in [−1,1] and the other in the two tails, and ∫f₀=4/π. The right derivative of the subtraction 2∫|u| h_ε(u)du comes only from |u|≥2 by dominated convergence. At u=2+s for 0≤s≤b₁, the absolute value of the autocorrelation derivative is at most 2∫_0^{b₁−s} (πx/2)dx=(π/2)(b₁−s)². Hence the cost of the subtraction is at most 2π(2b₁³/3+b₁⁴/12), strictly smaller than 8b₁²/π. It follows that ∫K_ε/B_ε(0)>8/π² for sufficiently small positive ε. This separate perturbation proves a qualitative fact about the Fourier method. The numerical certificate above uses a different, fully rational profile and does not rely on any sign assertion for its K.
