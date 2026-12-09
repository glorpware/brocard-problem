"""Independent brute force regressions for the residue and depth certificates."""
import csv
import math
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
script = runpy.run_path(str(ROOT / "scripts/side/dyadic_gap_windows.py"))
all_window = script["all_window"]
odd_ceil_sqrt = script["odd_ceil_sqrt"]
row = script["row"]


class DyadicGapTests(unittest.TestCase):
    def test_odd_ceil_sqrt(self):
        for x in range(1, 10000):
            s = odd_ceil_sqrt(x)
            self.assertTrue(s % 2 and s*s >= x and (s == 1 or (s-2)**2 < x))

    def test_direct_divisors(self):
        # Third method: direct scan over D<=sqrt(H), no block products.
        # For n<=10 this enumerates every factorization of n!/4.
        for n in range(4, 11):
            h = math.factorial(n)//4
            _, e, _, primitive, all_t, _, _, _ = row(n)
            gaps = [(h//u-u, math.gcd(h//u, u)) for u in range(1, math.isqrt(h)+1)
                    if h % u == 0 and h//u > u]
            self.assertGreater(min(t for t, _ in gaps), all_t)
            self.assertGreater(min(t for t, g in gaps if g == 1), primitive)
            self.assertEqual((h & -h).bit_length()-1, e)

    def test_depth_against_exact_products(self):
        # Trial-divide the actual odd part; enumerate full blocks with exact integers.
        with (ROOT / "docs/computations/dyadic-block-depth.csv").open() as f:
            table = {int(x['n']): x for x in csv.DictReader(f)}
        for n in range(4, 41):
            h = math.factorial(n)//4
            e = (h & -h).bit_length()-1
            h >>= e
            ds = [1]
            for p in range(3, n+1, 2):
                b = 1
                while h % p == 0:
                    h //= p
                    b *= p
                if b > 1:
                    ds += [b*d for d in ds]
            self.assertEqual(h, 1)
            def depth(d):
                return max(((d-1)&(1-d)).bit_length()-1,
                           ((d+1)&(-d-1)).bit_length()-1)
            result = min(e, 64, max(map(depth, ds[1:])))
            self.assertEqual(result, int(table[n]['max_depth']))

    def test_empty_residue_set(self):
        # Sentinel semantics: for permitted targets an empty set is a certificate.
        e, h = 10, 3*(1<<10)
        cap = math.isqrt((1<<(e-1))-1)
        self.assertEqual(all_window(e, h, lambda k: (1<<(k-1))+1)[0], cap)


if __name__ == '__main__':
    unittest.main()
