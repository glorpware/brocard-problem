# Exploratory multiplier discovery

These files preserve the original research search implementation, not
a trusted verifier or a production API. GMP floating-point Gram–Schmidt
and integer row operations generate candidate multipliers; exact rational
bounds and the two replay methods separately certify selected candidates.

Compile in a disposable copy of this directory:

    g++ -O3 -std=c++17 lll_fast.cpp -lgmpxx -lgmp -o lll_fast
    python search_fast.py 46 50 54

For a specific cutoff/degree, use the setup and opt_lll functions in
laurent_fast.py (rows=d+1). The shorter length-46 certificate was selected
at A=32378 with degree 24. Search paths and rounding can produce different
valid multipliers; the committed nine input files contain the actual
ones used and do not require rediscovery. Earlier slower trial scripts
and temporary products are not part of the replay. See the exact
certificate report before interpreting any search output.
