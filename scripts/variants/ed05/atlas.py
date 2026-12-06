"""Record all solutions for nonsquare integer shifts in [-5000, 5000]."""
from collections import Counter
from csv import writer
from math import isqrt
from pathlib import Path

from solve_shift import solve


def write_atlas(target):
    counts = Counter()
    triples = []
    with target.open('w', newline='') as stream:
        table = writer(stream)
        table.writerow(['offset', 'n', 'root'])
        for offset in range(-5000, 5001):
            if offset >= 0 and isqrt(offset)**2 == offset:
                continue
            _, _, solutions = solve(offset)
            counts[len(solutions)] += 1
            if len(solutions) >= 3:
                triples.append(offset)
            for index, root in solutions:
                table.writerow([offset, index, root])
    assert counts == {0: 9430, 1: 469, 2: 29, 3: 2}
    assert triples == [505, 2529]
    return counts


if __name__ == '__main__':
    print(sorted(write_atlas(Path(__file__).with_name('fixed_shift_atlas.csv')).items()))
