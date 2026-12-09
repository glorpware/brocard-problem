"""Third method for K4.4 and K4.17: integer enclosures of n!/b^k, with no logarithm.

    python3 -I scripts/gamma/k4_integer.py

For each base b the scan keeps the ratio rho = n!/b^k, with b^k <= n! < b^(k+1), as two
integers with lower <= rho * 2^256 <= upper. Multiplying by the next index is exact.
Dividing by b rounds the lower bound down and the upper bound up. The event "some power
b^j, j >= 0, lies within d * n! of n!" is rho <= 1/(1-d) or rho >= b/(1+d), and both
sides are decided by comparing integers. A step the enclosure cannot settle is
recomputed from the exact factorial and recorded.

The file imports nothing from the other K4 scripts and uses neither Decimal nor floating
point, so it shares no logarithm, interval code or oracle with them.

With the default arguments it scans 1 <= n <= 1000001 (under half a minute) and compares
its counts and stream digests with the two committed certificates. It exits with 1 when
anything differs.
"""

# --- Imports --- #
import argparse
import hashlib
import json
from collections.abc import Iterator
from dataclasses import dataclass
from math import factorial
from pathlib import Path
from typing import Literal

# --- Configuration --- #

# -- Problem (the certificates use the same bases, tolerances and bit order) -- #
BASES = (2, 3)
# Each tolerance d is numerator/denominator with 0 <= d < 1.
TOLERANCES = (
    (1, 10_000),
    (1, 1_000),
    (1, 100),
    (1, 20),
    (1, 10),
    (1, 4),
    (1, 2),
    (3, 4),
)
LAST_STARTING_INDEX = 1_000_000

# -- Arithmetic -- #
# One division widens an enclosure by at most one unit of 2^-256. The scan to 10^6 makes
# about 3 * 10^7 divisions, so the relative width stays below 2^-230.
SCALE_BITS = 256
SCALE = 1 << SCALE_BITS

# -- Event stream: one word per index, bit = 8 * base position + tolerance position -- #
WORD_BYTES = 2
BYTE_ORDER: Literal["little"] = "little"

# -- Paths -- #
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
COUNTS_CERTIFICATE = REPOSITORY_ROOT / "docs/data/k4-counts-1000000.json"
PAIRS_CERTIFICATE = REPOSITORY_ROOT / "docs/data/k4-pairs-1000000.json"

# -- Reasons recorded for an exact recomputation -- #
REASON_POWER = "ratio within the enclosure width of a power of the base"
REASON_ENDPOINT = "ratio within the enclosure width of a window endpoint"


# --- Types --- #


################################################################
class K4IntegerError(Exception):
    """Base class for the errors of this script."""


################################################################
class CertificateError(K4IntegerError):
    """A certificate file does not have the expected shape or problem definition."""


################################################################
@dataclass(frozen=True)
class Enclosure:
    """Integers with lower <= (n!/b^k) * SCALE <= upper, where b^k <= n! < b^(k+1)."""

    lower: int
    upper: int


################################################################
@dataclass(frozen=True)
class Window:
    """Integer thresholds of the event for one base and one tolerance d.

    The lower power b^k is within d * n! of n! exactly when rho * SCALE <= below, and
    the upper power b^(k+1) exactly when rho * SCALE >= above. When `always` is set the
    two windows overlap and the event holds for every n.
    """

    always: bool
    below: int
    above: int


################################################################
@dataclass(frozen=True)
class Recomputation:
    """One step that was decided from the exact factorial."""

    index: int
    base: int
    reason: str


################################################################
@dataclass(frozen=True)
class Horizon:
    """Totals for one horizon N.

    `marginal` and `joint` count events of the factorials 1!, ..., N!. `pair` counts
    the starting indices n <= N where the event holds at n! and at (n+1)!. The digests
    are SHA-256 of the mask streams up to N.
    """

    index: int
    marginal: tuple[int, ...]
    joint: tuple[int, ...]
    pair: tuple[int, ...]
    marginal_digest: str
    pair_digest: str


################################################################
@dataclass(frozen=True)
class ScanResult:
    """Everything a scan of the starting indices 1, ..., last_starting_index found."""

    last_starting_index: int
    horizons: dict[int, Horizon]
    # Digest of the marginal masks of the factorials 1!, ..., (last_starting_index+1)!.
    extended_marginal_digest: str
    recomputations: tuple[Recomputation, ...]


################################################################
@dataclass(frozen=True)
class CountsRecord:
    """One snapshot of the K4.4 certificate; both methods' digests are kept."""

    index: int
    marginal: tuple[int, ...]
    joint: tuple[int, ...]
    digests: tuple[str, str]


################################################################
@dataclass(frozen=True)
class PairsRecord:
    """One snapshot of the K4.17 certificate; both methods' digests are kept."""

    index: int
    pair: tuple[int, ...]
    digests: tuple[str, str]


################################################################
@dataclass(frozen=True)
class Certificates:
    """The parts of the two committed certificates that the scan can reproduce."""

    counts: tuple[CountsRecord, ...]
    pairs: tuple[PairsRecord, ...]
    last_starting_index: int
    extended_marginal_digests: tuple[str, str]


################################################################
class Tally:
    """Running counts and stream digests of the masks seen so far."""

    ############################################################
    def __init__(self) -> None:
        """Start with no index counted."""
        width = len(BASES) * len(TOLERANCES)
        self.marginal = [0] * width
        self.joint = [0] * len(TOLERANCES)
        self.pair = [0] * width
        self.marginal_hash = hashlib.sha256()
        self.pair_hash = hashlib.sha256()
        self.extended_hash = hashlib.sha256()

    ############################################################
    def add_marginal(self, mask: int) -> None:
        """Count the events of one factorial inside the horizon."""
        self.marginal_hash.update(mask.to_bytes(WORD_BYTES, BYTE_ORDER))
        for position in range(len(self.marginal)):
            self.marginal[position] += (mask >> position) & 1
        # The joint event needs the same tolerance in the first two bases.
        shifted = mask >> len(TOLERANCES)
        for position in range(len(self.joint)):
            self.joint[position] += (mask >> position) & (shifted >> position) & 1

    ############################################################
    def add_pair(self, mask: int) -> None:
        """Count the adjacent events of one starting index."""
        self.pair_hash.update(mask.to_bytes(WORD_BYTES, BYTE_ORDER))
        for position in range(len(self.pair)):
            self.pair[position] += (mask >> position) & 1

    ############################################################
    def add_extended(self, mask: int) -> None:
        """Hash the events of one factorial, including the one after the horizon."""
        self.extended_hash.update(mask.to_bytes(WORD_BYTES, BYTE_ORDER))

    ############################################################
    def horizon(self, index: int) -> Horizon:
        """Return the totals reached so far as the horizon `index`."""
        return Horizon(
            index=index,
            marginal=tuple(self.marginal),
            joint=tuple(self.joint),
            pair=tuple(self.pair),
            marginal_digest=self.marginal_hash.hexdigest(),
            pair_digest=self.pair_hash.hexdigest(),
        )


# --- Exact arithmetic on whole factorials (rare path and small cases) --- #


################################################################
def floor_power_exponent(value: int, base: int) -> int:
    """Return k with base^k <= value < base^(k+1), by integer bisection."""
    if value < 1 or base < 2:
        raise ValueError("need value >= 1 and base >= 2")
    # base^bit_length >= 2^bit_length > value, so the answer is below `high`.
    low = 0
    high = value.bit_length()
    while high - low > 1:
        middle = (low + high) // 2
        if base**middle <= value:
            low = middle
        else:
            high = middle
    return low


################################################################
# The type checker gives `int ** int` no integer type, because a negative exponent
# yields a float. The exponent here is never negative.
def integer_power(base: int, exponent: int) -> int:
    """Return base^exponent for an exponent >= 0."""
    if exponent < 0:
        raise ValueError("need an exponent >= 0")
    result: int = base**exponent
    return result


################################################################
def exact_enclosure(n: int, base: int) -> Enclosure:
    """Return the tightest enclosure of n!/base^k, from the exact factorial."""
    value = factorial(n)
    power = integer_power(base, floor_power_exponent(value, base))
    scaled = value * SCALE
    return Enclosure(scaled // power, -(-scaled // power))


################################################################
def exact_event(n: int, base: int, numerator: int, denominator: int) -> bool:
    """Decide the event at n from the exact factorial and its two nearest powers."""
    value = factorial(n)
    power = integer_power(base, floor_power_exponent(value, base))
    near_lower = denominator * (value - power) <= numerator * value
    near_upper = denominator * (base * power - value) <= numerator * value
    return near_lower or near_upper


# --- Enclosures --- #


################################################################
def make_window(base: int, numerator: int, denominator: int) -> Window:
    """Return the integer thresholds for the tolerance numerator/denominator."""
    if not 0 <= numerator < denominator:
        raise ValueError("need a tolerance in [0, 1)")
    # (1+d)/(1-d) >= b: the windows of consecutive powers cover every ratio.
    always = denominator + numerator >= base * (denominator - numerator)
    # floor(SCALE/(1-d)): an integer is <= SCALE/(1-d) exactly when it is <= this.
    below = denominator * SCALE // (denominator - numerator)
    # ceil(b*SCALE/(1+d)): an integer is >= b*SCALE/(1+d) exactly when it is >= this.
    above = -(-base * denominator * SCALE // (denominator + numerator))
    return Window(always, below, above)


################################################################
def advance(enclosure: Enclosure, n: int, base: int) -> Enclosure | None:
    """Multiply the ratio by n and renormalize it into [1, base).

    Returns None when the product cannot be placed: its enclosure contains a power of
    the base, so the new exponent k is not determined.
    """
    limit = base * SCALE
    lower = enclosure.lower * n
    upper = enclosure.upper * n
    while lower >= limit:
        lower //= base
        upper = -(-upper // base)
    if upper >= limit:
        return None
    return Enclosure(lower, upper)


################################################################
def decide(enclosure: Enclosure, window: Window) -> bool | None:
    """Return whether the event holds, or None when the enclosure cannot settle it."""
    if window.always:
        return True
    if enclosure.upper <= window.below or enclosure.lower >= window.above:
        return True
    if enclosure.lower > window.below and enclosure.upper < window.above:
        return False
    return None


################################################################
# `recomputations` is an output list: every exact recomputation is appended to it, so
# the caller can report how often the enclosures were not enough.
def enclosures(
    base: int, last_index: int, recomputations: list[Recomputation]
) -> Iterator[Enclosure]:
    """Yield the enclosure of n!/base^k for n = 1, ..., last_index."""
    # 0! = 1 = base^0, so the ratio starts at exactly one.
    current = Enclosure(SCALE, SCALE)
    for n in range(1, last_index + 1):
        advanced = advance(current, n, base)
        if advanced is None:
            recomputations.append(Recomputation(n, base, REASON_POWER))
            advanced = exact_enclosure(n, base)
        current = advanced
        yield current


################################################################
def event(
    n: int,
    base: int,
    numerator: int,
    denominator: int,
    recomputations: list[Recomputation],
) -> bool:
    """Decide the event at one index for any base >= 2 and rational tolerance."""
    if n < 1:
        raise ValueError("the sampling convention is n >= 1")
    window = make_window(base, numerator, denominator)
    current = Enclosure(SCALE, SCALE)
    for enclosure in enclosures(base, n, recomputations):
        current = enclosure
    decision = decide(current, window)
    if decision is None:
        recomputations.append(Recomputation(n, base, REASON_ENDPOINT))
        return exact_event(n, base, numerator, denominator)
    return decision


################################################################
def base_mask(
    n: int,
    base: int,
    enclosure: Enclosure,
    windows: list[Window],
    recomputations: list[Recomputation],
) -> int:
    """Return the events of one base at n as bits, in the order of TOLERANCES."""
    mask = 0
    for position, window in enumerate(windows):
        decision = decide(enclosure, window)
        if decision is None:
            recomputations.append(Recomputation(n, base, REASON_ENDPOINT))
            numerator, denominator = TOLERANCES[position]
            decision = exact_event(n, base, numerator, denominator)
        if decision:
            mask |= 1 << position
    return mask


################################################################
def event_masks(last_index: int, recomputations: list[Recomputation]) -> Iterator[int]:
    """Yield the event mask of n! for n = 1, ..., last_index."""
    windows: list[list[Window]] = []
    streams: list[Iterator[Enclosure]] = []
    for base in BASES:
        base_windows = [make_window(base, num, den) for num, den in TOLERANCES]
        windows.append(base_windows)
        streams.append(enclosures(base, last_index, recomputations))
    for n in range(1, last_index + 1):
        mask = 0
        for position, base in enumerate(BASES):
            bits = base_mask(
                n, base, next(streams[position]), windows[position], recomputations
            )
            mask |= bits << (position * len(TOLERANCES))
        yield mask


# --- Scan --- #


################################################################
def scan(last_starting_index: int, horizons: frozenset[int]) -> ScanResult:
    """Count marginal, joint and adjacent events and keep the requested horizons.

    The scan evaluates one factorial beyond the last starting index, because the pair
    that starts at N needs (N+1)!.
    """
    if last_starting_index < 1:
        raise ValueError("need at least one starting index")
    tally = Tally()
    reached: dict[int, Horizon] = {}
    recomputations: list[Recomputation] = []
    previous = 0
    masks = event_masks(last_starting_index + 1, recomputations)
    for n, mask in enumerate(masks, start=1):
        if n > 1:
            # Order matters: the horizon n-1 is closed before n! is counted.
            tally.add_pair(previous & mask)
            if n - 1 in horizons:
                reached[n - 1] = tally.horizon(n - 1)
        if n <= last_starting_index:
            tally.add_marginal(mask)
        tally.add_extended(mask)
        previous = mask
    return ScanResult(
        last_starting_index=last_starting_index,
        horizons=reached,
        extended_marginal_digest=tally.extended_hash.hexdigest(),
        recomputations=tuple(recomputations),
    )


# --- Certificates --- #


################################################################
def member(container: object, key: str) -> object:
    """Return container[key], or raise when the JSON value has another shape."""
    if not isinstance(container, dict) or key not in container:
        raise CertificateError(f"missing field {key!r}")
    value: object = container[key]
    return value


################################################################
def as_integer(value: object) -> int:
    """Return a JSON integer (a boolean is rejected)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise CertificateError(f"expected an integer, found {value!r}")
    return value


################################################################
def as_text(value: object) -> str:
    """Return a JSON string."""
    if not isinstance(value, str):
        raise CertificateError(f"expected a string, found {value!r}")
    return value


################################################################
def as_list(value: object) -> list[object]:
    """Return a JSON array."""
    if not isinstance(value, list):
        raise CertificateError(f"expected a list, found {value!r}")
    return value


################################################################
def as_counts(value: object) -> tuple[int, ...]:
    """Return one count per tolerance."""
    counts = tuple(as_integer(item) for item in as_list(value))
    if len(counts) != len(TOLERANCES):
        raise CertificateError(f"expected {len(TOLERANCES)} counts, found {counts!r}")
    return counts


################################################################
def read_json(path: Path) -> object:
    """Read one certificate and check that it states this script's problem."""
    try:
        document: object = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise CertificateError(f"cannot read {path}: {error}") from error
    bases = tuple(as_integer(item) for item in as_list(member(document, "bases")))
    tolerances = tuple(
        as_text(item) for item in as_list(member(document, "tolerances"))
    )
    if bases != BASES:
        raise CertificateError(f"{path}: other bases than {BASES}")
    if tolerances != tuple(f"{num}/{den}" for num, den in TOLERANCES):
        raise CertificateError(f"{path}: other tolerances than this script's")
    return document


################################################################
def counts_records(document: object) -> tuple[CountsRecord, ...]:
    """Return the snapshots of the K4.4 certificate."""
    records = []
    for snapshot in as_list(member(document, "snapshots")):
        counts = member(snapshot, "counts")
        marginal = as_counts(member(counts, "base_2")) + as_counts(
            member(counts, "base_3")
        )
        digests = (
            as_text(member(snapshot, "cumulative_sha256")),
            as_text(member(snapshot, "stirling_sha256")),
        )
        records.append(
            CountsRecord(
                index=as_integer(member(snapshot, "n")),
                marginal=marginal,
                joint=as_counts(member(counts, "joint_2_3")),
                digests=digests,
            )
        )
    return tuple(records)


################################################################
def pairs_records(document: object) -> tuple[PairsRecord, ...]:
    """Return the snapshots of the K4.17 certificate."""
    records = []
    for snapshot in as_list(member(document, "snapshots")):
        counts = member(snapshot, "counts")
        pair = as_counts(member(counts, "base_2")) + as_counts(member(counts, "base_3"))
        digests = (
            as_text(member(snapshot, "cumulative_pair_sha256")),
            as_text(member(snapshot, "stirling_pair_sha256")),
        )
        records.append(
            PairsRecord(
                index=as_integer(member(snapshot, "last_starting_index")),
                pair=pair,
                digests=digests,
            )
        )
    return tuple(records)


################################################################
def load_certificates(counts_path: Path, pairs_path: Path) -> Certificates:
    """Parse both certificate files into typed records."""
    counts_document = read_json(counts_path)
    pairs_document = read_json(pairs_path)
    extended = member(pairs_document, "marginal_stream_sha256")
    last = member(member(pairs_document, "starting_indices"), "last")
    return Certificates(
        counts=counts_records(counts_document),
        pairs=pairs_records(pairs_document),
        last_starting_index=as_integer(last),
        extended_marginal_digests=(
            as_text(member(extended, "cumulative")),
            as_text(member(extended, "stirling")),
        ),
    )


################################################################
def certificate_horizons(certificates: Certificates, limit: int) -> frozenset[int]:
    """Return the certificate horizons that a scan up to `limit` can reproduce."""
    indices = [record.index for record in certificates.counts]
    indices.extend(record.index for record in certificates.pairs)
    return frozenset(index for index in indices if index <= limit)


################################################################
def differences(result: ScanResult, certificates: Certificates) -> list[str]:
    """Return one message per certificate value that the scan does not reproduce.

    Only horizons inside the scanned range are compared. The digest of the extended
    marginal stream is compared when the scan covers the certificate's whole range.
    """
    found: list[str] = []
    limit = result.last_starting_index
    for record in certificates.counts:
        if record.index > limit:
            continue
        horizon = result.horizons.get(record.index)
        if horizon is None:
            found.append(f"horizon {record.index} was not scanned")
            continue
        if (horizon.marginal, horizon.joint) != (record.marginal, record.joint):
            found.append(f"counts differ at n <= {record.index}")
        if record.digests != (horizon.marginal_digest, horizon.marginal_digest):
            found.append(f"marginal stream differs at n <= {record.index}")
    for pair_record in certificates.pairs:
        if pair_record.index > limit:
            continue
        horizon = result.horizons.get(pair_record.index)
        if horizon is None:
            found.append(f"horizon {pair_record.index} was not scanned")
            continue
        if horizon.pair != pair_record.pair:
            found.append(f"pair counts differ at n <= {pair_record.index}")
        if pair_record.digests != (horizon.pair_digest, horizon.pair_digest):
            found.append(f"pair stream differs at n <= {pair_record.index}")
    if limit == certificates.last_starting_index:
        digest = result.extended_marginal_digest
        if certificates.extended_marginal_digests != (digest, digest):
            found.append(f"extended marginal stream differs at n <= {limit + 1}")
    return found


# --- Entry point --- #


################################################################
def main() -> int:
    """Scan, compare with the certificates, print the outcome, return the exit code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=LAST_STARTING_INDEX)
    parser.add_argument("--counts", type=Path, default=COUNTS_CERTIFICATE)
    parser.add_argument("--pairs", type=Path, default=PAIRS_CERTIFICATE)
    arguments = parser.parse_args()
    certificates = load_certificates(arguments.counts, arguments.pairs)
    horizons = certificate_horizons(certificates, arguments.through)
    result = scan(arguments.through, horizons)
    found = differences(result, certificates)
    print(f"starting indices 1..{result.last_starting_index}")
    print(f"certificate horizons compared: {len(result.horizons)}")
    print(f"exact recomputations: {len(result.recomputations)}")
    for recomputation in result.recomputations:
        print(f"  n={recomputation.index} base={recomputation.base}")
    print(f"extended marginal stream SHA-256: {result.extended_marginal_digest}")
    for message in found:
        print(f"DIFFERENCE: {message}")
    if found:
        return 1
    print("every compared count and stream digest equals the certificates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
