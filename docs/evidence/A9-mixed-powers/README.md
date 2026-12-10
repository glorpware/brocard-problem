# A9 mixed-power continuation evidence

Python 3.13.5, standard library only. From this directory run:

    python3 mixed_power_checks.py
    python3 mixed_scan.py > /tmp/mixed_scan.json
    cmp /tmp/mixed_scan.json mixed_scan.json

Recorded stdout from exact scalar checks:

    q>=8 margins PASS
    q=7 margin 529/500000
    q>=4,k=4 margins PASS
    degree 3 margin > 40070 /1000000
    degree 6 margin > 4348 /1000000
    degree 8 margin > 44955 /1000000
    degree 9 margin > 156994 /1000000
    doubled q=6 margin 547/115500
    PASS

The scalar script independently checks the band sums by direct summation and
harmonic telescoping. It does not verify the analytic assembly. Both
enumerations agree on all 27 indices from 4 to 30, using different
factorial factorizations, residual/cofactor enumeration and root algorithms.
Each returns 23 tuples with a>=2. The separate pure-power list has three
entries (a=1 would give arbitrary q). Result SHA256:
72329e539f01bcdfbc76dac5c791934e2d3e15fc6c00efa7d23324359fb0fb7d.

Tested file SHA256:
- mixed_power_checks.py: 52a3494eb17760c5fefcfb4bec0d96dccc0ff602b6df188ab4ccfec8a371adf1
- mixed_scan.py: 1652139b9d848927a7df9ee3a7acf6d1ba1e25d48876e9784a5c236f580ab225
- mixed_scan.json: ba06984919b2c01ec20a4251f58e79268d89683cb97794ab985b0b1de6aea721

No Lean build, full project tests/lint or independent hostile-referee
review in this continuation. These standalone research scripts are retained
as computation evidence and are not integrated into the routine test suite.
