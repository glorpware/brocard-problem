# F — Alternative models

Ways of seeing the problem in other fields. Tags: **precise** (a stated equivalence or
reduction), **analogy**, **speculation**.

- F1 Subset sum and number partitioning (**precise** as a restatement, see A3 and A3.2).
- F2 Lattice reduction, SAT, SMT or integer programming for the system A4.2
  (**precise** target, no experiment yet).
- F3 The kernel of the character matrix as a binary linear code (**analogy**).
- F4 Carlitz factorials, the analogue for polynomials over finite fields
  (**analogy**).
- F5 Bhargava's generalized factorials (**analogy**).

### F4.1 Takeda's polynomial analogue

Takeda classifies $X^2-1=\Pi_C(qk)$ in $\mathbb F_q[T]$, with $k\ge0$.
Here $D_j$ is the product of the monic polynomials of degree $j$, $D_0=1$, and the Carlitz
factorial of $N=\sum_j a_jq^j$ is $\Pi_C(N)=\prod_jD_j^{a_j}$. Thus the
last base $q$ digit of $N$ has no effect. Using $N=qk$ gives one representative
for each possible value at $qk,qk+1,\ldots,qk+q-1$.

| Field | Solutions in the normalized index $k$ |
| --- | --- |
| Odd characteristic, $q=p^e$ | Only $k=0$ is possible. Then $X^2=2$, which has roots exactly when $p\equiv1,7\pmod 8$ or $e$ is even. |
| $q=2$ | Only $k=0$, with $X=0$. |
| $q=2^e$, $e\ge2$ | A solution exists exactly when every base $q$ digit of $k$ is even. The unique polynomial is $X=1+\sqrt{\Pi_C(qk)}$. |

The characteristic-two mechanism is $(X-1)^2=X^2-1$. For example, take $q=8$
and $k=2q^j$ for any $j\ge0$. Then $\Pi_C(qk)=D_{j+1}^2$ and $X=D_{j+1}+1$.
This example also resolves an ambiguity in the abstract about extensions of
$\mathbb F_4$. Proposition 2.3 applies to $\mathbb F_8$ as well. Over the integers
the cross term $2X$ survives. The polynomial classification supplies a comparison
with the integer problem, whose solutions require different arguments.
[Takeda, Propositions 2.2–2.3, Corollary 3.8 and Theorem 3.9](https://doi.org/10.1016/j.ffa.2025.102731)

The group-order interpretation of F5 and its solved dimension-two example are in
[branch T](T-cross-field-connections.md#t3--group-orders-and-generalized-factorials).
