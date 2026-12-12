# Period bounds for a single solution

**Precise statements and proofs.** See [Period and support, §1](../docs/research/2026-12-12-period-and-support.md)
and [A6.99–102](A-pro-coefficients.md). Take $F=n!=Ds^2$ with
$D$ squarefree and $m+\sqrt F=\eta^h$ where $\eta>1$ generates
the totally positive units in the maximal order. We use the ordinary
simple continued fraction of $\sqrt D$. No equality between the
period unit and the maximal-order generator is needed.

### A6.108 A period inequality from the gaps between large partial quotients

**Plain statement:** For a solution at $n\ge7$ the period $\ell$ of $\sqrt D$ is even and $4F<16^{ht}(n2^{n+1})^{h(\ell+E)/2}$ with $t\le\ell/2+1$ and $E\le\max(3,(\ell+8)/9+4/\ell)$.

**Proof idea:** Multiply the reduced complete quotients over one period to obtain a unit $\Lambda$ of norm $(-1)^\ell$. Negative norm is impossible and $\eta\le\Lambda$. Reflection shows that the largest numerator $a=\lfloor\sqrt D\rfloor$ can occur on adjacent steps at most twice. Let $t$ count its occurrences. Charge each gap to its two boundary denominators. Their combined product is $(D-a^2)^t$. For long gaps use the internal divisibility in (3a) to cancel the repeated cost of the large numerator. The resulting $\Lambda^2<16^t(2\sqrt D)^{\ell+E}$ gives the claim since $D$ divides the top radicand.

### A6.109 Period floors for a new index

**Plain statement:** For any new Brown index the minimum periods forced by P4 for $h=1,2$ respectively are 28 and 14. With P2.1 the lower bounds become 52 and 26. Along any unbounded sequence tending to infinity one has $\ell\ge (9/(10\log2)-o(1))\log n$.

**Proof idea:** The two searches put $n$ above $10^5$ and $10^9$ respectively. At the last excluded even lengths, A6.108 bounds $h(\ell+E)/2$ by $15,15$ and $28.27,28$ respectively. The remaining factors cost less than $n/100$ in base-two logarithms, contradicting $n!>(4n/11)^n$. For the limiting conclusion use $E\le\ell/9+O(1)$ and the eventual $h\le2$. The numerical rows apply to the stated exponents without any effective threshold for that last deduction.
