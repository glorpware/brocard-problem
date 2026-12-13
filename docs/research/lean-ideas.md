# Ideas raised by the Lean formalization

These are research questions suggested by the proofs. They have no claim status. A useful answer should specify the extra hypothesis it uses and preserve the three known solutions.

## 1. Which sign cuts fit the four intersections?

[C5.52](../../branches/C-multiplier-regulator.md) constructs the intersections from two pairs of coprime numbers. [C5.41](../../branches/C-brown-index-count-r3.md) allows an arbitrary balanced cut of the rows at each coordinate. At an actual pair the cut also determines two factors of the predecessor of the factorial quotient. For three rows, the decompositions at the three pairs must come from the same eight intersections. Can the identities for the three predecessors exclude all simultaneous extremizers of the weighted bound? Start with exact equality in the column square bound and eliminate the eight products using the three differences of consecutive factors.

## 2. Can alignment at several primes be obtained without losing every gain to partitioning?

The multiple-coordinate inequality of [C6.2](../../branches/C-brown-index-count-fourier.md) charges only the sum of the aligned weights. Conditioning on the sign at a second prime can cost a factor of two in the number of row classes. The loss is smaller if the two classes must have different diameters. Use the full prime-power agreement gcds to bound the sum of the two resulting diameters, including pairs in opposite classes. Test the proposed inequality first on arbitrary roots of the same congruence, then on roots with exact factorial products.
