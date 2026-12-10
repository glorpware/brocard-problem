"""Small independent exact tests for the lifetime frontier."""

# --- Imports --- #
import sys
from math import factorial
from pathlib import Path

# --- Configuration --- #
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "models"))
try:
    import root_lifetime_frontier as frontier
finally:
    sys.path.pop(0)


# --- Tests --- #


################################################################
def test_minimum_methods_against_direct_enumeration() -> None:
    """Both minima must omit zero and include all wrapping cases."""
    for s in range(4, 10):
        m = factorial(s) // 4
        expected = next(x for x in range(1, m) if x * (x + 1) % m == 0)
        assert frontier.min_sum(s, 1 << 20) == expected
        assert frontier.min_mixed(s, 1 << 20) == expected


################################################################
def test_strict_window_against_direct_paths() -> None:
    """Strict windows retain nonsolution paths even at genuine solution targets."""
    rows = frontier.target_rows(frontier.minima_through(20, 1 << 20))
    for row in rows:
        n, h = row["target"], row["anchor"]
        if h > 9:
            break
        target, anchor = factorial(n) // 4, factorial(h) // 4
        delays = []
        for x in range(1, anchor):
            value = x * (x + 1)
            if value < target and value % anchor == 0:
                delays.append(
                    next(
                        s - h
                        for s in range(h + 1, n + 1)
                        if value % (factorial(s) // 4) != 0
                    )
                )
        assert row["max_death_delay"] == max(delays, default=0)
    assert [row["max_death_delay"] for row in rows[:4]] == [0, 1, 1, 0]


################################################################
def test_six_step_witness() -> None:
    """Check the new witness directly, without a CRT search."""
    x = int(
        "149899579635516785660959814391482400426474853652380710296299287980979827"
        "237412989531361802911361014921918596492165897904562740768754651653454747"
        "05214025344699516666064013875893380022607743740081787109375"
    )

    ################################################################
    def m(n: int) -> int:
        return factorial(n) // 4

    assert m(121) ** 2 < m(213) <= m(122) ** 2
    value = x * (x + 1)
    assert 0 < x < m(122)
    assert m(212) < value < m(213)
    assert value % m(127) == 0
    assert value % m(128) != 0
    assert (value // m(127)) % 128 == 34
