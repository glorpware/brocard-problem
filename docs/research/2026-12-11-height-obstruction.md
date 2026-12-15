# A quadratic coefficient-height obstruction in an actual factorial-ratio family

## Claim

Fix an integer δ≥1. For integers a=N+1 tending to infinity put b=a(a+1), D=ab and

$$
Q(t)=(1+4t)(1+4at)(1+4bt).
$$

The ratios 1,a,b are exactly N!/N!, (N+1)!/N!, (N+2)!/N!. For every sufficiently large a and every sufficiently large power of two d, suppose integer polynomials A,B, not both zero, satisfy

$$
\deg A\le d,\qquad \deg B\le d-2,\qquad
 \operatorname{ord} _ {0}(A+B\sqrt{Q})\ge 2d-\delta,
$$

where the formal series has constant term +1. Then

$$
h=\log\max(1,\max_j |A_j|,\max_j |B_j|)\gg_{\delta} d^2\log a.
$$

There is always a nonzero pair by counting 2d unknowns and at most 2d−δ homogeneous linear constraints over the rationals. Thus a hoped-for O_δ(d log a) bound at fixed defect fails already along d comparable to log N. The claim is about approximants of this form. It does not assert optimality for every auxiliary function or for the resulting arithmetic discrepancies.

## The elliptic curve

Use

$$
E_a:\quad y^2=f(x)=(x+a)(x+b)(x+D)=x^3+u x^2+v x+w,
 \qquad P=(0,D).
$$

The map x=4Dt, y=D√Q(t) gives this equation with the specified branch at P. The curve is nonsingular for a≥2. Write O for the point at infinity. Denote by h_x the logarithm of the maximum of the absolute reduced numerator and denominator of a rational x-coordinate, including h_x(O)=0. We first prove

$$
h_x([2^j]P)\ge \tfrac12\thinspace4^j\log a
 \quad(j\ge3,\ a\text{ sufficiently large}), \tag{1}
$$

with one threshold for a independent of j.

From the tangent slope f'(x)/(2y), duplication in homogeneous x-coordinates is given by

$$
F(X,W)=X^4-2vX^2 W^2-8wXW^3+(v^2-4uw)W^4,\qquad
 G(X,W)=4W(X+aW)(X+bW)(X+DW).
$$

This includes the point at infinity and roots of f. At a root x of f, F(x,1)=f'(x)². Hence F,G have no common projective zero for a≥2. Their coefficients are O(a^{10}) since u,v,w have degrees at most 3,5,6 in a.

Here is a uniform rational height bound, including the cost of possible cancellation. The linear map (U,V)↦UF+VG from two binary cubic forms to a binary septic has an 8 by 8 integer matrix. It has nonzero determinant Δ because F,G are coprime. Its adjugate represents both ΔX⁷ and ΔW⁷ as such combinations with coefficient bounds O(a^{70}) by the seven-by-seven minors. At a primitive integer pair X,W with M=max(|X|,|W|), the gcd of F(X,W),G(X,W) divides |Δ|. Also

$$
|\Delta| M^7 \le C a^{70} M^3\max(|F(X,W)|,|G(X,W)|).
$$

Thus for one absolute constant C≥1 and every rational point S,

$$
h_x(2S)\ge4h_x(S)-70\log a-\log C. \tag{2}
$$

We need a starting value above the loss in (2). Treat a as a variable. The first double has

$$
x(2P)=\frac{a^4-2a^2-4a+1}{4}.
$$

At every successive doubling starting here, the pair of numerator and denominator polynomials stays coprime over the rationals, and their degrees are 4^j and 4^j−4 for 2^j P. Indeed, the degree assertion follows recursively from F,G and the four-degree margin. If the numerator degree is m and denominator degree m−4, all terms other than X⁴ in F have degree less than 4m. The denominator has degree 4m−4. To check coprimality, at any complex value of a with distinct cubic roots the projective map has no common zero. At a bad value, the only common input is a repeated root x=−r. These bad parameters and first doubles are

$$
a=0:\ x(2P)=1/4,\qquad
 a=-1:\ x(2P)=1,\qquad
 a=1:\ x(2P)=-1,
$$

with repeated roots 0,0,−2, respectively. If a²+a−1=0, b=1, D=a, and x(2P)+a=a²/4≠0. The list comes from the three pairwise differences of a,b,D. On a singular fiber write z=x+r and f=z²(z+c). The tangent formula gives z(2S)=z(S)²/(4(z(S)+c)) away from z=0, interpreted projectively at a zero denominator and infinity. It never gives 0 from a point with z≠0, including c=0. This proves the claimed induction at every complex parameter.

For fixed j=3, the coprime polynomials for 8P have degrees 64 and 60. At integer a their gcd divides a fixed nonzero integer by the polynomial Bézout identity. Hence h_x(8P)=64 log a+O(1). Iterating (2) gives

$$
h_x([2^j]P)\ge4^{j-3}\left((64-70/3)\log a-O(1)\right),
$$

which implies (1).

## Why a residual divisor forces large coefficients

The function A(t)+B(t)y/D has pole order at most 2d at O and has no other poles. It is nonzero because Q has distinct roots. Here t is a uniformizer at P because y(P)≠0. The pole orders of x,y at O are 2,3. We use the elementary elliptic divisor criterion that a principal divisor has degree zero and its points sum to O, including multiplicity. A checked source is Andrew Sutherland, [*Divisors and the Weil pairing*, MIT 18.783, Fall 2025, Lecture 23, Example 23.8 and Corollary 23.19, pp. 3, 8](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec23.pdf#page=8). The valuation statement also follows by shifting the cubic to short Weierstrass form.

After adding 2d[O] to the function's divisor, the result consists of (2d−δ)[P] and δ points S₁,...,S_δ, possibly repeated or equal to O. Thus

$$
[2d]P=[\delta]P-\sum_j S_j. \tag{3}
$$

Every finite S_j has t-coordinate a root of

$$
U(t)=t^{-(2d-\delta)}(A^2-QB^2)\in\mathbb Z[t],\qquad
 U\ne0,\qquad \deg U\le\delta.
$$

For a repeated residual occurrence of P, divisibility by the extra power of t follows from t being a local parameter there. A finite zero over t=0 at the opposite point −P likewise contributes to the order in A²−QB² via the conjugate branch. The coefficients of U are at most exp(O(h+log a+log(d+1))) by direct convolution.

For clarity, put T=h+log a+log(d+1). All coordinates of the S_j lie in a number field of degree bounded in terms of δ, by adjoining the roots of U and at most δ square roots. The t-coordinates have all their conjugates bounded by exp(O(T)) by the elementary polynomial root bound. Multiplication by the absolute leading coefficient of U makes them algebraic integers. Thus x_j=4D t_j has the same bounds. If L is this positive leading-coefficient magnitude, L² y_j is integral because its square is integral. Conjugates of y_j have the same exponential type of bound from y²=f(x). If U is constant there are no finite residual points and these assertions are empty.

In bounded field degree, sums, products and reciprocals of nonzero elements preserve such bounds with constants depending on the degree and number of operations. More explicitly, denominators for sums and products can be multiplied. For a reciprocal, take an integral multiple α of the nonzero input by an integer of size exp(O(T)). Its norm is a nonzero integer of size exp(O_δ(T)) and the norm divided by α is integral by the characteristic polynomial. The product of its other conjugates has size exp(O_δ(T)), giving the required reciprocal bounds. The explicit line and tangent formulas for addition use O(δ) such operations on the right of (3), taking equal opposite points to O and omitting O inputs. Therefore the rational x-coordinate on the left has h_x([2d]P)=O_δ(T). This also holds if the sum equals O. Formula (1) now implies h≫_δ d² log a as asserted.

## Scope of the obstruction

The proof rules out a uniform coefficient saving on genuine factorial ratios independently of the size of the true evaluation point. It gives no lower bound for one special set of ratios contingent upon all three indices actually being Brown. In particular these consecutive triples are already subject to separate arithmetic exclusions. Larger systems of auxiliary functions, or bounds exploiting the evaluation point itself, are outside this obstruction.

The point sums here use the projective group law. Opposite points sum to the identity, including a double of a point of order two.
