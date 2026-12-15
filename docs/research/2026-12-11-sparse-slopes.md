# Exceptional primes in the second derivative estimate

Let $e_p=v_p(n!/4)$, $n\ge4$, and use all primes $p\le n$. Then

$$
\log\prod_{\substack{p\le n\cr p\mid e_p}}p\ll n^{3/13}\log n.                             \tag{1}
$$

This strengthens the bound on $R_1=\prod_{v_p(e_p)=1}p$ in [the quadratic contact calculation](2026-12-11-jet.md). Consequently for adjacent splits, with $\mu_2$ the minimum sup norm of a nonzero **linear** integral prime substitution preserving the gap through the quadratic term,

$$
\log\mu_2=\tfrac14\log(n!)+O(n^{3/13}\log n).
$$

We include the exponential sum details. All estimates are asymptotic and constants absolute. Put $P$ dyadic and count primes in $(P,2P]$. At $p>n^{1/5}/2$, Legendre's sum gives $e_p=n/(p-1)+O(1)$, by the bounded number of floors and the geometric tail. Hence a counted prime satisfies

$$
\Vert f(p)\Vert_{\mathbb R/\mathbb Z}\ll1/P,\qquad
 f(x)=n/(x(x-1)).
$$

The primes up to $2 n^{1/5}$ cost $O(n^{1/5}\log n)$ trivially. For $n^{1/5}\le P\le n^{2/5}$ we estimate the number of **integers** in the indicated near-integer strip. Write $F=n/P^2$. The absolute derivatives of $f$ of orders $1,2,3$ on $[P,4P]$ are comparable to $F/P^j$ at order $j$ and have constant signs, by $f(x)=n\int_0^1(x-u)^{-2}du$.

For $1\ll H\ll P$ integral an upper bound is

$$
\ll \frac PH +\frac1H\sum_{1\le h\le H}
       \left|\sum_{P<m\le2P}\mathrm e(hf(m))\right|,                    \tag{2}
$$

where $\mathrm e(t)=\exp(2\pi\mathrm i t)$. Indeed a constant times the Fejér kernel of degree $H-1$ divided by $H$ majorizes the indicator at distance $\le1/(2H)$, by the geometric series and $\sin(\pi u)\ge2u$ on $[0,1/2]$. Use a sufficiently small absolute multiple of the indicated choices for $H$ to cover the required width. If a prescribed $H$ is bounded, the trivial bound $O(P)$ suffices. For a phase with second derivative comparable in absolute value to $\lambda$ and of constant sign on this interval or a subinterval, use

$$
\left|\sum_m \mathrm e(g(m))\right|\ll P\sqrt\lambda+1/\sqrt\lambda .
$$

For $\lambda\ge1/16$ this is trivial up to constants. Otherwise remove the intervals with derivative within $\sqrt\lambda$ of an integer. There are $O(1+P\lambda)$ of them by monotonicity and each contains $O(1+1/\sqrt\lambda)$ integers. Each complementary interval costs $O(1/\sqrt\lambda)$ by summation by parts with the reciprocal of $\mathrm e(g(m+1)-g(m))-1$ as in §1 of [the moving parity proof](2026-12-11-doubled.md).

For $n^{4/13}\le P\le n^{2/5}$ take $H\asymp(P^2/F)^{1/3}$. Applying the second derivative bound to (2) gives

$$
\ll P/H+\sqrt{HF}+P/\sqrt{HF}\ll (n/P)^{1/3}.
$$

Here $P/\sqrt{HF}\ll(n/P)^{1/3}$ follows from $P^5\le n^2$.

For $n^{1/5}\le P<n^{4/13}$ put $D=F/P^3=n/P^5$ and take $H\asymp D^{-1/7}$. For a given $h$ use one differencing step with shift bound $U\asymp(hD)^{-1/3}$, taking $H\le D^{-1/7}$, with the trivial estimate if this is bounded, and rounding $U$ down, so $1\le U\le P$. Indeed $D\le1$ and $(hD)^{-1/3}\le P$ since $F\ge1$. For a positive shift $u\le U$ the second derivative of the phase difference has absolute value comparable to $uhD$ by integration. Cauchy–Schwarz on the average of $U$ shifted copies, using zero extension, and the second derivative estimate give the square of the sum at $h$ bounded by

$$
\ll P^2/U + P^2\sqrt{UhD} + P/\sqrt{UhD}.
$$

Thus the sum is $\ll P(hD)^{1/6}+\sqrt P(hD)^{-1/6}$. In (2) the result is

$$
\ll P D^{1/7}+\sqrt P D^{-1/7}
 = n^{1/7}P^{2/7}+n^{-1/7}P^{17/14}.
$$

At $P=n^{4/13}$ both terms are $O(n^{3/13})$. The powers of $P$ are strictly positive here and negative in the preceding range, so dyadic summation costs no extra logarithm.

For $P>n^{2/5}$ use that $e_p/p$ is a positive integer in $[1,O(n/P^2)]$. For each possible value, the preimage under $f$ of an interval of radius $O(1/P)$ has length $O(P^2/n)$ on the dyadic range. Thus each admits $O(1)$ choices for $p$ since the range is empty for $P>\sqrt{2n}$ by $e_p\le n/(p-1)$. The total is $O(n^{1/5})$. Multiplication by $\log n$ proves (1).

This is a deterministic statement at every factorial index. In the jet argument the information enters only through the lower estimate $\mu_2\ge\sqrt{b/(nR_1)}$. It does not force any additional substitution of small height.
