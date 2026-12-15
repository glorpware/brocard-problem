# Periods and degrees of the signed Frey curve

The [source manuscript](../docs/research/web-frey-archimedean-degree.md) and this
guide are AI-written. The original labels below point to the full proofs and
references. Independent review concerns the informal derivations with the stated
inputs. There is no Lean verification of these claims.

At a hypothetical $n!+1=m^2$ with $n\ge8$, $m>0$, set $F=n!$, $N=F/4$, $a=(m-1)/2$,
$b=a+1$. Choose the even $A$ among $a,-b$. The curve $E_A$ is $y^2=x(x-A)(x+1)$,
$Q=\prod_{p\le n}p$ and $R=Q^2$. The area $V$ uses the global minimal differential.
Write $f$ for the normalized weight-two newform,
$\mathcal L=L(1,\operatorname{Sym}^2 f)$ in unitary normalization and $\delta$ for
the smallest degree of a nonconstant rational map $X_0(Q)\to E_A$. The conductor and
discriminant calculation already appears in [E3.2](E-factorial-conductors.md).

AD13–14 assume that **every nontrivial zero of this symmetric-square function has
real part $1/2$**, separately for each curve under consideration. This is an extra
assumption. The project's standing hypotheses supply no such implication here. For
AD5 and AD11–12 the relevant version of Watkins is the
[author revision, p. 9](https://magma.maths.usyd.edu.au/~watkins/papers/degphi.pdf#page=9).
Source details and normalization checks are in manuscript §§3 and 9.

### E3.52 Minimal differential on the signed model (AD1)

**Plain statement:** The model (5) is minimal everywhere with $c_4=N+1$,
discriminant $F^2/4096$ and conductor $Q$. Its minimal differential is twice the raw
differential.

**Proof idea:** The even root is divisible by 32, so the change of variables at two
is integral on the new equation. Its $c_4$ is a unit at every discriminant prime,
giving multiplicative reduction. Transform the invariant differential in the same
coordinates.

### E3.53 Exact complex area (AD2)

**Plain statement:** Writing $K$ for the complete elliptic integral with modulus as
argument, $V=16K(1/\sqrt b)K(\sqrt{1-1/b})/b$ for both signed choices.

**Proof idea:** Take intersecting cycles around adjacent real branch cuts. Their
periods are a real and a purely imaginary complete integral. The other sign
preserves the raw area, and doubling the differential multiplies the area by four.

### E3.54 Explicit area bounds (AD3)

**Plain statement:** For $b\ge2$ the integral expression in AD2 lies between
$4\pi\log(16b)/b$ and that value times $(1-1/b)^{-3/2}$. For the stated factorial
models this yields $V\sim4\pi\log F/\sqrt F$.

**Proof idea:** Bound the small-modulus integral by its defining integrand. Use the
convergent expansion at the complementary modulus to bound the logarithmic factor.
Multiply and substitute the Brown value of $b$. The identification with minimal area
uses AD1.

### E3.55 The area identity for every parametrization (AD4)

**Plain statement:** Every map $\phi$ as above has a nonzero integral Manin
multiplier $c_\phi$ and satisfies
$\deg\phi\thinspace V=4\pi^2 c_\phi^2\Vert f\Vert^2=Q c_\phi^2\mathcal L/(2\pi)$.

**Proof idea:** Apply Manin integrality also to quotients with disconnected kernel.
Pull the minimal differential back to the modular curve and integrate. The
squarefree-level norm identity has no correction factors at squared primes.

### E3.56 An explicit lower bound for all degrees (AD5)

**Plain statement:** Every such degree is at least
$57Qb(1-1/b)^{3/2}/(16000\pi^2\log Q\log(16b))$.

**Proof idea:** The revised Watkins estimate applies at $R=Q^2\ge210^2$. Use it in
the area identity, retaining $c_\phi^2\ge1$. Divide by the upper area estimate.

### E3.57 Scale of the minimum modular degree (AD6)

**Plain statement:** Up to absolute positive constant factors, $\delta$ lies between
$Q\sqrt F/(\log F\log(2Q))$ and $Q\sqrt F\log(2Q)/\log F$.

**Proof idea:** Use the uniform logarithmic bounds for the symmetric-square value.
The optimal semistable quotient has unit Manin multiplier. Transfer its map by a
rational isogeny of bounded degree and compare the areas.

### E3.58 Faltings height with the area metric (AD7)

**Plain statement:** With squared norm $(i/2)\int\omega\wedge\bar\omega$, the stable
height is $-\tfrac12\log V$ and hence
$\tfrac14\log F-\tfrac12\log\log F-\tfrac12\log(4\pi)+o(1)$.

**Proof idea:** Semistability allows a global minimal differential to compute the
stable height. Its finite index contributes zero. Take the logarithm of the area
asymptotic.

### E3.59 Exact compensation under isogeny (AD8)

**Plain statement:** For a rational degree $d$ isogeny of semistable curves with
minimal differential multiplier $\alpha$, $\alpha^2 V(E)=dV(E')$ and the height
difference is $\tfrac12\log d-\log|\alpha|$. For the displayed degree-two quotient
of the signed model, $|\alpha|=1$.

**Proof idea:** The dual multipliers are integers with product $d$. Pullback of area
gives the equality and the logarithmic metric gives the height formula. For the
specific kernel differentiate (43) and include both minimal changes of variables.

### E3.60 Cusp strip and paired coefficients (AD9)

**Plain statement:** The squared norm is at least $e^{-4\pi/Q}/(4\pi)$. At every
good prime the two unweighted terms $a_p^2/p+a_{p^2}^2/p^2$ contribute at least
$3/4$ before the exponential weights in (53).

**Proof idea:** Above height $1/Q$ the width-one strip embeds modulo translations.
Integrate the Fourier series there and keep the first coefficient. For the pair
substitute the Hecke relation and complete the square.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.hecke_weighted_sum`](../lean/drafts/HeckePair.lean) — Also strip_separation and hecke_pair. The norm integral is not included.

### E3.61 Coefficients on the ramified support (AD10)

**Plain statement:** The Dirichlet coefficients $u_r$ of
$\zeta(s)L(s,\operatorname{Sym}^2 f)$ are nonnegative. They equal
$\sigma_{-1}(r)=\sum_{d\mid r}1/d$ whenever every prime of $r$ divides $Q$.

**Proof idea:** Rearrange the unfolded norm series into factors having nonnegative
coefficients. At multiplicative primes expand the two geometric series. Multiply
over prime powers, including the empty support.

### E3.62 A bound retaining the divisors of the squared conductor (AD11)

**Plain statement:** Put $\mathcal P(Q)=\sum_{r\mid Q^2}\sigma_{-1}(r)/r$. Then
$\mathcal L\ge\mathcal P(Q)/(60\log Q)$ and every degree satisfies (65).

**Proof idea:** Use the contour inequality (62) in Watkins’s proof. Retain the
positive contribution of every divisor of $Q^2$ and bound its exponential loss.
Absorb the contour error and apply the area identity.

### E3.63 All smooth terms improve the degree bound (AD12)

**Plain statement:** Along hypothetical unbounded Brown indices, every degree is at
least $(e^{\gamma-4/99}/2376+o(1))Q\sqrt F/n^2$, with $\gamma$ Euler’s constant.

**Proof idea:** Compute the mass and first logarithmic moment of all integers
supported on primes up to $n$. Remove the far tail by the moment bound and retain
the other terms in (62). Mertens’ product and the area estimate give the constant in
(75).

### E3.64 A short Euler product under symmetric-square GRH (AD13)

**Plain statement:** Assume the symmetric-square zero hypothesis above for the given
curve. Uniformly for $x\ge2$,
$\log\mathcal L=\sum_{p\le x}\log L_p(1)+O((\log R)/(\sqrt{x}\log x)+1/\log x)$,
with the local factors of (25).

**Proof idea:** Specialize the two explicit formulas of Lumley to the fixed gamma
parameters. Control the zero term, remove the logarithmic smoothing and bound the
omitted prime powers. The conductor in the error is $R$, including the factor at
two.

### E3.65 Fixed bounds under symmetric-square GRH (AD14)

**Plain statement:** Under that additional GRH for each member,
$\zeta(2)/2+o(1)\le\mathcal L\le8\zeta(2)+o(1)$ and
$\log\delta=\tfrac12\log F+\log Q-\log\log F+O(1)$.

**Proof idea:** Cut the product at the square of the relevant logarithmic conductor
scale. The forced multiplicative factors through $n$ approach $\zeta(2)$. Bound the
remaining local factors using the unitary parameters and Mertens’ product, then
transfer to the optimal quotient as in AD6.
