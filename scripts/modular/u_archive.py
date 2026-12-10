#!/usr/bin/env python3
"""Decode the committed U2/U3 archives and verify hashes; no dependencies."""

# --- Imports --- #
import argparse
import hashlib
import json
from collections.abc import Iterable, Iterator
from itertools import islice
from pathlib import Path, PureWindowsPath
from tempfile import TemporaryDirectory
from typing import TypedDict, TypeGuard

# --- Types --- #


################################################################
class ArchivePart(TypedDict):
    """Expected byte count and hash of a packed part."""

    bytes: int
    sha256: str


################################################################
class CSVSpec(TypedDict):
    """Shared metadata for a reconstructed CSV."""

    csv: str
    rows: int
    packed_sha256: str
    csv_sha256: str


################################################################
class ArchiveSpec(CSVSpec):
    """Location and checksums for a packed U2 or U3 archive."""

    directory: str
    bytes: int
    parts: list[ArchivePart]


################################################################
class SmallControl(CSVSpec):
    """Prefix of the triangle archive used for the small control."""

    packed_bytes: int


################################################################
class Manifest(TypedDict):
    """Archive collections and their small control."""

    format: str
    archives: dict[str, ArchiveSpec]
    small_control: SmallControl


# --- Helpers --- #


################################################################
def _csv_spec(value: object) -> TypeGuard[CSVSpec]:
    """Check fields shared by the archive and control CSVs."""
    return (
        isinstance(value, dict)
        and type(value.get("rows")) is int
        and all(
            isinstance(value.get(key), str)
            for key in ("csv", "csv_sha256", "packed_sha256")
        )
    )


################################################################
def _valid_manifest(value: object) -> TypeGuard[Manifest]:
    """Validate metadata types before using paths, lengths or hashes."""
    if not isinstance(value, dict) or value.get("format") != "ULEB128-v1":
        return False
    archives = value.get("archives")
    control = value.get("small_control")
    if (
        not isinstance(control, dict)
        or type(control.get("packed_bytes")) is not int
        or not _csv_spec(control)
    ):
        return False
    if not isinstance(archives, dict):
        return False
    for name, spec in archives.items():
        if not isinstance(name, str) or not isinstance(spec, dict):
            return False
        parts = spec.get("parts")
        if not isinstance(parts, list) or not all(
            isinstance(part, dict)
            and type(part.get("bytes")) is int
            and isinstance(part.get("sha256"), str)
            for part in parts
        ):
            return False
        if (
            not isinstance(spec.get("directory"), str)
            or type(spec.get("bytes")) is not int
            or not _csv_spec(spec)
        ):
            return False
    return True


################################################################
def _unique_fields(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Reject duplicate certificate fields before the JSON decoder discards them."""
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON field")
    return result


################################################################
def require(condition: bool, message: str) -> None:
    """Raise an error if the stated arithmetic check fails."""
    if not condition:
        raise ValueError(message)


################################################################
def sha(data: bytes) -> str:
    """Return the SHA-256 digest of a packed or decoded byte string."""
    return hashlib.sha256(data).hexdigest()


################################################################
def integers(data: bytes) -> Iterator[int]:
    """Canonical unsigned LEB128, bounded by 64 bits."""
    v = shift = 0
    for b in data:
        v |= (b & 127) << shift
        if b & 128:
            shift += 7
            require(shift < 64, "oversize varint")
        else:
            require(v < 2**64 and (not shift or b != 0), "noncanonical varint")
            yield v
            v = shift = 0
    require(shift == 0, "truncated varint")


################################################################
def records(values: Iterable[int], width: int) -> Iterator[list[int]]:
    """Group the varint stream into complete fixed-width records."""
    it = iter(values)
    while True:
        first = next(it, None)
        if first is None:
            return
        rest = list(islice(it, width - 1))
        require(len(rest) == width - 1, "incomplete record")
        yield [first, *rest]


################################################################
def decode(kind: str, data: bytes) -> Iterator[str]:
    """Yield the original header and newline-terminated CSV rows."""
    if kind == "million":
        yield "n,p,r,side\n"
        for n, v in enumerate(integers(data), 4):
            if v == 0:
                yield f"{n},0,0,-\n"
            else:
                r, side = divmod(v, 2)
                require(1 <= r <= 256, "radius")
                p = 2 * (n - r if side else n + r) + 1
                yield f"{n},{p},{r},{'U' if side else 'L'}\n"
    elif kind == "triangle":
        yield "p,r,x,y,M,2S,c\n"
        p = 0
        for dp, r, x, y, M, S2, c in records(integers(data), 7):
            p += dp
            yield f"{p},{r},{x},{y},{M},{S2},{c}\n"
    elif kind == "signblind":
        yield "n,p,r,side\n"
        p = 0
        for dp, v in records(integers(data), 2):
            p += dp
            r, side = divmod(v, 2)
            require(1 <= r <= 64, "radius")
            n = (p - 1) // 2 + (r if side else -r)
            yield f"{n},{p},{r},{'U' if side else 'L'}\n"
    else:
        raise ValueError("unknown archive")


################################################################
def load_archive(root: Path, spec: ArchiveSpec) -> bytes:
    """Read and verify each part, then verify the concatenated archive."""
    chunks = []
    for i, part in enumerate(spec["parts"]):
        path = root / spec["directory"] / f"part-{i:02d}.bin"
        chunk = path.read_bytes()
        require(
            len(chunk) == part["bytes"] and sha(chunk) == part["sha256"],
            f"chunk hash/size: {path}",
        )
        chunks.append(chunk)
    data = b"".join(chunks)
    require(
        len(data) == spec["bytes"] and sha(data) == spec["packed_sha256"],
        "packed hash/size",
    )
    return data


################################################################
def restore(root: Path, out: Path, manifest: object) -> dict[str, dict[str, int | str]]:
    """Reconstruct CSVs and verify their row counts and manifest digests."""
    if not _valid_manifest(manifest):
        raise ValueError("invalid U archive manifest")
    archives = manifest["archives"]
    if set(archives) != {"triangle", "million", "signblind"}:
        raise ValueError("expected the triangle, million and signblind archives")
    names = [spec["csv"] for spec in archives.values()] + [
        manifest["small_control"]["csv"]
    ]
    if len({name.casefold() for name in names}) != len(names):
        raise ValueError("duplicate output filename")
    for name in names:
        if (
            name in ("", ".", "..")
            or "\x00" in name
            or Path(name).name != name
            or PureWindowsPath(name).name != name
        ):
            raise ValueError(f"expected a plain output filename: {name!r}")
        target = out / name
        if target.is_symlink() or (target.exists() and not target.is_file()):
            raise ValueError(f"expected a regular output file: {target}")

    # Fix: verify every part and CSV before replacing any existing output.
    contents: dict[str, bytes] = {}
    result: dict[str, dict[str, int | str]] = {}
    for kind, spec in archives.items():
        data = load_archive(root, spec)
        lines = list(decode(kind, data))
        require(len(lines) - 1 == spec["rows"], f"{kind} row count")
        content = "".join(lines).encode("ascii")
        require(sha(content) == spec["csv_sha256"], f"{kind} CSV digest")
        contents[spec["csv"]] = content
        result[kind] = {
            "rows": len(lines) - 1,
            "csv_sha256": sha(content),
            "packed_bytes": len(data),
        }
        if kind == "triangle":
            control = manifest["small_control"]
            require(0 < control["packed_bytes"] <= len(data), "small prefix size")
            prefix = data[: control["packed_bytes"]]
            require(sha(prefix) == control["packed_sha256"], "small prefix packed hash")
            small_lines = list(decode("triangle", prefix))
            require(len(small_lines) - 1 == control["rows"], "small prefix row count")
            small = "".join(small_lines).encode("ascii")
            require(
                sha(small) == control["csv_sha256"] and content.startswith(small),
                "small prefix CSV hash",
            )
            contents[control["csv"]] = small
            result["small_control"] = {
                "rows": len(small_lines) - 1,
                "csv_sha256": sha(small),
                "packed_bytes": len(prefix),
            }
    out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out) as directory:
        staged = Path(directory)
        for name, csv in contents.items():
            (staged / name).write_bytes(csv)
        for name in contents:
            (staged / name).replace(out / name)
    return result


# --- Entry point --- #


################################################################
def main() -> None:
    """Read the committed manifest and restore its archives to disk."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[2]
    )
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    manifest: object = json.loads(
        (args.root / "docs/data/u-final-archives.json").read_text(),
        object_pairs_hook=_unique_fields,
    )
    print(json.dumps(restore(args.root, args.out, manifest), indent=2))


if __name__ == "__main__":
    main()
