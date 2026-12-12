"""Verify the PRO manuscripts and optionally extract sources without running them."""

# --- Imports --- #
import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "docs/data/pro-replays-1212.json"
# The ledger is a reviewed list of relative paths, arguments and raw hashes.
LEDGER_HASH = "82f9a1965c749b02fb05be776ab7c51ad3c6d6c4503541a3bc5eb24dde02e965"
BLOCK = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)
COUNTS = (16, 7, 8, 7, 5, 6, 4, 4, 9, 6)
PYTHON_RUNS = 71


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Replay:
    """Verified source bytes and the expected hashes of the replay outputs."""

    sources: dict[str, bytes]
    outputs: dict[str, str]
    commands: tuple[str, ...]


# --- Checks --- #


################################################################
def check_hash(content: bytes, expected: str, name: str) -> None:
    """Identify a changed document, source or manifest by name."""
    if hashlib.sha256(content).hexdigest() != expected:
        raise ValueError(f"{name} SHA-256 mismatch")


################################################################
def load_replay(root: Path = ROOT, ledger: Path = LEDGER) -> Replay:
    """Match the blocks by report and ordinal, ignoring shell and Lean fragments."""
    raw = ledger.read_bytes()
    check_hash(raw, LEDGER_HASH, ledger.name)
    # Pin before reading any paths. This input is an immutable repository fixture.
    index = json.loads(raw)
    sources: dict[str, bytes] = {}
    outputs: dict[str, str] = index["other_outputs"]
    commands: list[str] = []
    for expected, report in zip(COUNTS, index["reports"], strict=True):
        path = root / "docs/research" / report["report"]
        blocks = BLOCK.findall(path.read_text(encoding="utf-8"))
        active = [b for language, b in blocks if language in ("python", "cpp")]
        if len(active) != expected:
            raise ValueError(f"{path.name} expected {expected} programs")
        for code, program in zip(active, report["programs"], strict=True):
            name = program["path"]
            data = code.encode()
            check_hash(data, program["integrated"], name)
            if name in sources:
                raise ValueError(f"duplicate source {name}")
            sources[name] = data
            for run in program.get("runs", []):
                log = run["output"]
                if log in outputs:
                    raise ValueError(f"duplicate output {log}")
                outputs[log] = run["sha256"]
                # The reviewed arguments contain only plain words and relative paths.
                words = ["python3", "-I", "-B", name, *run["arguments"], ">", log]
                commands.append(" ".join(words))
    if len(commands) != PYTHON_RUNS:
        raise ValueError("incomplete replay command list")
    return Replay(sources, outputs, tuple(commands))


################################################################
def extract(replay: Replay, target: Path) -> None:
    """Use a fresh directory only, after validating even the final source."""
    target.mkdir(mode=0o700)
    for name, content in replay.sources.items():
        path = target / name
        path.parent.mkdir(exist_ok=True)
        with path.open("xb") as stream:
            stream.write(content)


################################################################
def verify_outputs(replay: Replay, folder: Path) -> None:
    """Compare exact raw output, including the interpreter banner in PRO-09."""
    for name, expected in replay.outputs.items():
        check_hash((folder / name).read_bytes(), expected, name)


# --- Entry point --- #


################################################################
def main() -> None:
    """Report source integrity, display replay commands or compare captured logs."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--extract", type=Path, help="write only into a new directory")
    mode.add_argument(
        "--commands", action="store_true", help="print the Python commands"
    )
    mode.add_argument("--outputs", type=Path, help="verify logs and certificates")
    options = parser.parse_args()
    replay = load_replay()
    if options.commands:
        print(*replay.commands, sep="\n")
        return
    if options.extract is not None:
        extract(replay, options.extract)
    if options.outputs is not None:
        verify_outputs(replay, options.outputs)
        print("verified output hashes", len(replay.outputs))
    print("verified sources", len(replay.sources), "Python runs", len(replay.commands))


if __name__ == "__main__":
    main()
