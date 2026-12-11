#!/usr/bin/env bash
# Replay committed T4 summed-height evidence. No network or Lean required.
# --full also repeats the two complete pure-member and rank-three sweeps.
set -euo pipefail
if [[ $# -gt 1 ]] || [[ $# -eq 1 && "$1" != --full && "$1" != --quick ]]; then
    echo "Usage: $0 [--quick|--full]" >&2
    exit 2
fi
mode=${1:---quick}
cd "$(dirname "${BASH_SOURCE[0]}")/../../.."
src=scripts/arithmetic/t4_summed
data=docs/data/t4_summed
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
# The Python programs use assert for verification. Override any inherited
# optimization setting, and do not invoke them with -O.
unset PYTHONOPTIMIZE
sha256sum -c "$data/current-SHA256SUMS"
replay() {
    local output=$1
    shift
    "$@" > "$work/$output"
    cmp "$data/$output" "$work/$output"
    echo "$output: byte-identical"
}
replay scalar-results.txt python3 "$src/summed_height_bounds.py"
replay split-results.txt python3 "$src/check_split.py"
"${CXX:-g++}" -O3 -std=c++17 -fopenmp -Wall -Wextra -Werror \
    "$src/triple_binary.cpp" -lgmpxx -lgmp -o "$work/triple_binary"
# Both implementations must reject inadequate-depth negative controls.
for method in primary dual; do
    args=()
    if [[ $method == dual ]]; then args=(dual); fi
    rc=0
    "$work/triple_binary" 11 8 4 "${args[@]}" \
        > "$work/negative-$method.json" 2> "$work/negative-$method.stderr" || rc=$?
    if [[ $rc -ne 1 ]]; then
        echo "Negative control $method: unexpected exit $rc" >&2
        exit 1
    fi
    "$work/triple_binary" 100 296 74 "${args[@]}" > "$work/positive-$method.json"
done
python3 - "$work" <<'PY'
import json
import sys
from pathlib import Path
work = Path(sys.argv[1])
for method in ('primary', 'dual'):
    negative = json.loads((work / f'negative-{method}.json').read_text())
    positive = json.loads((work / f'positive-{method}.json').read_text())
    assert negative['triples'] == negative['failed'] == 4
    assert negative['triples_with_3'] == negative['failed_with_3'] == 3
    assert positive['triples'] == 2024 and positive['failed'] == 0
    assert positive['triples_with_3'] == 253 and positive['failed_with_3'] == 0
    print(f'{method}: positive and negative controls passed')
PY
if [[ $mode == --full ]]; then
    replay pure-primary.json python3 "$src/pure_six.py"
    replay pure-audit.json python3 "$src/pure_six.py" --audit
    replay triple-binary-primary-1000.json "$work/triple_binary" 1000 296 74
    replay triple-binary-dual-1000.json "$work/triple_binary" 1000 296 74 dual
fi
echo "T4 summed-height $mode replay passed."
