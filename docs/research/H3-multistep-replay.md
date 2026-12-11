# Replaying the partitioned independent check

The [main reproduction commands](../../branches/H-multistep-even-products.md#reproduction)
use the independent verifier directly. The following optional driver records
how the final verification of the length 26 and 30 intervals was partitioned.
The original verifier supplies the arithmetic and report generation in both cases.
Save the Python block as `/tmp/parallel_verify.py` and run from the repository root
with a fresh output path.

```sh
uv run python /tmp/parallel_verify.py docs/data/h3-multistep-certificates.json \
  --block-size 1048573 --output /tmp/h3-verification-parallel.json
cmp /tmp/h3-verification-parallel.json docs/data/h3-multistep-verification.json
```

For an interval of length $N$ and block size $b$, the stride is
$b\lceil N/(8b)\rceil$. Every interior split is therefore a block
boundary. Each worker starts with the absolute phase of the interval.
The first and last endpoints and adjacency are asserted explicitly.
Keep the eight logical shards for reproducing the report. The pool runs at most four workers and returns lists in interval order.

```python
"""Run the unmodified verifier on contiguous shards, retaining its report format."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd() / "scripts/variants"))
import verify_multistep_even_products as audit

scan = audit.interval_survivors


def work(args):
    return scan(*args)


def split(start, stop, tables, block_size):
    if stop - start < 1000000000:
        return scan(start, stop, tables, block_size)
    stride = ((stop - start + 8 * block_size - 1) // (8 * block_size)) * block_size
    shards = [
        (a, min(stop, a + stride), tables, block_size)
        for a in range(start, stop, stride)
    ]
    assert shards[0][0] == start and shards[-1][1] == stop
    assert all(x[1] == y[0] for x, y in zip(shards, shards[1:]))
    answer = [x for part in pool.map(work, shards) for x in part]
    print(
        f"Verified [{start},{stop}) over {len(shards)} disjoint partitions", flush=True
    )
    return answer


if __name__ == "__main__":
    with ProcessPoolExecutor(
        max_workers=4, mp_context=__import__("multiprocessing").get_context("spawn")
    ) as pool:
        audit.interval_survivors = split
        sys.exit(audit.main())
```

## Final artifact identifiers

The following SHA-256 values identify the files used in the completed run.
The first review records a separate, earlier snapshot.

| File | SHA-256 |
| --- | --- |
| `docs/data/h3-multistep-certificates.json` | `fdf3281d7469984b5dd68fd0b168af2e62fb965fe28a9033d1bf3313fcc440e3` |
| `docs/data/h3-multistep-quadratic-certificates.json` | `5cf9bc47ba6882b4379b465d42152e5df6c13022dc6403c23e91ae2d93018e2d` |
| `docs/data/h3-multistep-quadratic-verification.json` | `546adabbcaf6b9aef1d00976b4d91a1bb52d14b7142142825380889b92ba788d` |
| `docs/data/h3-multistep-verification.json` | `ecee10fb268182c013149574220f6105a18908207ede8d3b6d50495667eeae95` |
| `scripts/variants/multistep_even_products.py` | `a0eae4d8e56b84ec1cd6d421c31ca67c7afbcad9cedff4e582615f01a9896c0b` |
| `scripts/variants/multistep_masks.cpp` | `c7cb42439d85c7bdeeb7fcb2f824877ea5605f36ba59189ef6d8977cee3c3ca0` |
| `scripts/variants/verify_multistep_even_products.py` | `daf4fe48e615be337666afa188adfb6fa86cf8a818a4d7b69f017f76016c2178` |
