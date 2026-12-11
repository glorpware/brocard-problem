"""Search fixed product lengths for small Laurent tail domains."""

# --- Imports --- #
import concurrent.futures
import json
import sys
import time
from pathlib import Path

from laurent_fast import opt_lll, setup

# --- Configuration --- #
ROOT = Path(__file__).parent


# --- Helpers --- #


################################################################
def search(k: int) -> None:
    """Search candidate cutoffs and degrees for a fixed even length."""
    if (ROOT / f"choice_{k}.json").exists():
        return
    W, t, la = setup(k, 64)
    if k <= 50:
        A = 10**6
    elif k <= 80:
        A = 10**7
    elif k <= 108:
        A = 10**8
    else:
        A = 10**9
    exponent = len(str(abs(la[1].numerator))) - len(str(la[1].denominator))
    d0 = max(2, int(exponent / (len(str(A)) - 1)))
    for A1 in [A, A * 10]:
        for d in range(max(2, d0 - 2), min(d0 + 13, 30)):
            start = time.monotonic()
            try:
                os = opt_lll(W, t, la, k, A1, d, rows=d + 1)
            except Exception as e:
                print("ERROR TRIAL", k, A1, d, str(e)[:120], flush=True)
                continue
            if not os:
                continue
            o = os[0]
            print(
                "trial",
                k,
                A1,
                d,
                o["count"],
                round(time.monotonic() - start, 2),
                flush=True,
            )
            if o["count"] <= A1 // 5:
                data = {"k": k, "A": A1, "q": o["q"]}
                print("PICK", k, A1, d, "count", o["count"], flush=True)
                (ROOT / f"choice_{k}.json").write_text(json.dumps(data) + "\n")
                return
    raise RuntimeError(f"No acceptable choice for {k}")


# --- Entry point --- #
if __name__ == "__main__":
    ks = list(map(int, sys.argv[1:]))
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:
        fs = {pool.submit(search, k): k for k in ks}
        for f in concurrent.futures.as_completed(fs):
            try:
                f.result()
            except Exception as e:
                print("ERROR", fs[f], repr(e), flush=True)
