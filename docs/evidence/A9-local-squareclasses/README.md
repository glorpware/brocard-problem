# A9 local squareclass and maximal-order evidence

Python 3.13.5, standard library. Reproduce from this directory:

    python3 local_squareclasses.py > /tmp/local_squareclasses.json
    cmp /tmp/local_squareclasses.json local_squareclasses.json
    python3 eisenstein_scan.py --limit 85 > /tmp/eisenstein_85.json
    cmp /tmp/eisenstein_85.json eisenstein_85.json
    python3 eisenstein_scan.py --limit 150 > /tmp/eisenstein_150.json
    cmp /tmp/eisenstein_150.json eisenstein_150.json

Both local state methods completed for the ten recorded primes, 0<=n<1048576,
with complete byte-array agreement. The output includes state hashes and
the binary signed-vector certificate (7 characters, t=0..28). The latter
was checked by vector iteration and independent integer matrix multiplication.
Every aligned block through length 2^14 in the binary prefix passed the
exact squared block-discrepancy inequality.

At n<=85 the complete Eisenstein classification of the eleven eligible
indices agrees between the sqrt(D) and (1+sqrt(D))/2 continued fractions.
They share Legendre's criterion and the norm identity; their quotient
recurrences and stopping criteria differ. There are two Eisenstein
indices (37,41) and nine non-Eisenstein indices. The 150-index trial is
explicitly incomplete: both methods returned null at ten eligible indices
after the 2,000,000-step cap per method. Null means unresolved, not false.
The formulas and completeness argument are in branches/A-local-squareclasses.md.

SHA256 of the locally executed sources and output files:

    2199341e14d0dd676c9d69544a26cff8227df61053dc34bbb241307eb3ffa94e  eisenstein_scan.py
    3a57454aa1868fa14892360ce0f25ff2f4e66748a0b90b397881262bb9fdc75c  local_squareclasses.py
    546a875de5ad0aa3ce1f7c969fa9a93ceb8becd3c04636291a8f211b6cb7c962  eisenstein_150.json
    5ceca27c519d0876a8c6359efe52e07cf095273f6a5eb433714a76f660887577  eisenstein_85.json
    f19a2c99869c2f4287fcc98fe1f3587c0a4830ba6961320f93ed2af2918cb11a  local_squareclasses.json

The published Git blobs were matched to the locally computed git hash-object
values. These research diagnostics do not form part of the regular test suite.
No new full-project build, Lean verification, lint, or independent referee
review occurred in this continuation. The scalar Lean source is draft.
