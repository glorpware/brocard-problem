"""Certify nearest-power counts using outward integer interval arithmetic."""
from bisect import bisect_right
import argparse
import csv
from math import factorial, log, log1p
from pathlib import Path

SCALE = 1 << 144
BASES = (2, 3)
LEVELS = ((1, 100), (1, 20), (1, 10), (1, 5), (1, 4), (1, 3), (2, 5), (1, 2))
CHECKPOINTS = (1000, 10000, 100000, 1000000)
HEADER = ('indices', 'numerator', 'denominator', 'base2', 'base3', 'both', 'either',
          'limit_base2', 'limit_base3', 'limit_both', 'limit_either')


def law(b, d):
    return min(1.0, (log1p(d) - log1p(-d)) / log(b))


class Mantissa:
    """lo/SCALE <= n! / base**exponent <= hi/SCALE and 1 <= true ratio < base."""
    def __init__(self, base, limit):
        self.base = base
        self.lo = self.hi = SCALE
        self.exponent = 0
        self.powers = [1]
        while self.powers[-1] <= base * limit:
            self.powers.append(self.powers[-1] * base)

    def multiply(self, n):
        lo, hi = self.lo * n, self.hi * n
        j = bisect_right(self.powers, lo // SCALE) - 1
        if hi >= self.powers[j + 1] * SCALE:
            # Resolve a rare ambiguous exponent with exact integers.
            full = factorial(n)
            while full >= self.base ** (self.exponent + j + 1):
                j += 1
            self.exponent += j
            denom = self.base ** self.exponent
            self.lo, rem = divmod(full * SCALE, denom)
            self.hi = self.lo + int(rem != 0)
            return
        factor = self.powers[j]
        self.exponent += j
        self.lo = lo // factor
        self.hi = (hi + factor - 1) // factor

    def flags(self, n):
        result = []
        for a, c in LEVELS:
            low_edge = c * SCALE
            high_edge = self.base * c * SCALE
            if (c - a) * self.hi <= low_edge or (c + a) * self.lo >= high_edge:
                hit = True
            elif (c - a) * self.lo > low_edge and (c + a) * self.hi < high_edge:
                hit = False
            else:
                full = factorial(n)
                lower = self.base ** self.exponent
                hit = c * min(full - lower, self.base * lower - full) <= a * full
            result.append(hit)
        return result


def collect(limit):
    states = [Mantissa(b, limit) for b in BASES]
    counts = [[0, 0, 0] for _ in LEVELS]
    rows = []
    small_factorial, small_powers = 1, [1, 1]
    for n in range(1, limit + 1):
        flags = []
        if n <= 2000:
            small_factorial *= n
        for i, state in enumerate(states):
            state.multiply(n)
            current = state.flags(n)
            if n <= 2000:
                b = state.base
                while b * small_powers[i] <= small_factorial:
                    small_powers[i] *= b
                low = small_powers[i]
                gap = min(small_factorial - low, low * b - small_factorial)
                assert current == [c * gap <= a * small_factorial for a, c in LEVELS]
            flags.append(current)
        for bucket, u, v in zip(counts, *flags):
            bucket[0] += u
            bucket[1] += v
            bucket[2] += u and v
        if n in CHECKPOINTS or n == limit:
            for (a,c), (u,v,w) in zip(LEVELS, counts):
                f, g = (law(b, a / c) for b in BASES)
                rows.append((n,a,c,u,v,w,u+v-w,*(f'{x:.9f}' for x in (f,g,f*g,f+g-f*g))))
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=1000000)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('limit must be positive')
    rows = [HEADER, *collect(args.limit)]
    data = Path(__file__).with_name('fixed_base_counts.csv')
    if args.write:
        with data.open('w', newline='') as handle:
            csv.writer(handle).writerows(rows)
    elif args.limit == 1000000:
        with data.open(newline='') as handle:
            assert list(csv.reader(handle)) == [list(map(str, row)) for row in rows]
    for row in rows:
        if str(row[0]) in ('indices', str(args.limit)) and (row[1:3] == (1,10) or row == HEADER):
            print(*row, sep=',')
