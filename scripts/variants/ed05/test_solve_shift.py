"""Independent tests for the exact fixed-offset solver. Run this file directly."""
import json
import subprocess
import sys
import unittest
from collections import defaultdict
from math import isqrt
from pathlib import Path

from solve_shift import factorial_index_bound, solve


class FixedShiftTests(unittest.TestCase):
    def test_examples(self):
        cases = {
            505: [(4, 23), (5, 25), (6, 35)],
            -44: [(6, 26)],
            180: [(6, 30)],
            -144: [(6, 24)],
            -1: [(1, 0), (2, 1)],
            -2: [(2, 0), (3, 2)],
            -720: [(6, 0)],
        }
        for a, expected in cases.items():
            self.assertEqual(solve(a)[2], expected)
            self.assertEqual(solve(a, 0)[2], expected)
        for a in [0, 1, 4, 100, (10**100+1)**2]:
            with self.assertRaisesRegex(ValueError, "nonsquare"):
                solve(a)

    def test_range_and_shortcut(self):
        self.assertEqual(factorial_index_bound(-44), 6)
        self.assertEqual(factorial_index_bound(180), 6)
        self.assertEqual(factorial_index_bound(505), 10)
        self.assertEqual(factorial_index_bound(3), 5)
        self.assertEqual(solve(-1, 0)[:2], (5, None))
        self.assertEqual(solve(-1)[:2], (2, 3))
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            solve(-1, -1)

    def test_exhaustive_independent_squares(self):
        # Index first, walk the square lattice by consecutive odd differences.
        # n>=100 cannot contribute in this offset range by the signed bounds.
        radius = 5000
        expected = defaultdict(list)
        f = 1
        for n in range(1, 100):
            f *= n
            x = isqrt(max(0, f-radius))
            delta = x*x-f
            while delta <= radius:
                if delta >= -radius:
                    expected[delta].append((n, x))
                delta += 2*x+1
                x += 1
        for a in range(-radius, radius+1):
            if a >= 0 and isqrt(a)**2 == a:
                continue
            self.assertEqual(solve(a)[2], expected[a], a)
            self.assertEqual(solve(a, 0)[2], expected[a], a)

    def test_command_line(self):
        script = Path(__file__).with_name("solve_shift.py")
        out = subprocess.run([sys.executable, str(script), "-44"], capture_output=True,
                             text=True, check=True)
        self.assertEqual(json.loads(out.stdout)["solutions"], [{"n": 6, "x": 26}])
        rejected = subprocess.run([sys.executable, str(script), "1"], capture_output=True, text=True)
        self.assertEqual(rejected.returncode, 2)
        self.assertIn("nonnegative squares are excluded", rejected.stderr)


if __name__ == "__main__":
    unittest.main()
