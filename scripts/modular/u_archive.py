#!/usr/bin/env python3
"""Decode the committed U2/U3 archives and verify hashes; no dependencies."""
import argparse
import hashlib
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def integers(data):
    """Canonical unsigned LEB128, bounded by 64 bits."""
    v = shift = 0
    for b in data:
        v |= (b & 127) << shift
        if b & 128:
            shift += 7
            require(shift < 64, 'oversize varint')
        else:
            require(v < 2**64 and (not shift or b != 0), 'noncanonical varint')
            yield v
            v = shift = 0
    require(shift == 0, 'truncated varint')


def records(values, width):
    it = iter(values)
    while True:
        first = next(it, None)
        if first is None:
            return
        rest = [next(it, None) for _ in range(width - 1)]
        require(None not in rest, 'incomplete record')
        yield [first, *rest]


def decode(kind, data):
    """Yield the original header and newline-terminated CSV rows."""
    if kind == 'million':
        yield 'n,p,r,side\n'
        for n, v in enumerate(integers(data), 4):
            if v == 0:
                yield f'{n},0,0,-\n'
            else:
                r, side = divmod(v, 2)
                require(1 <= r <= 256, 'radius')
                p = 2 * (n - r if side else n + r) + 1
                yield f'{n},{p},{r},{"U" if side else "L"}\n'
    elif kind == 'triangle':
        yield 'p,r,x,y,M,2S,c\n'
        p = 0
        for dp, r, x, y, M, S2, c in records(integers(data), 7):
            p += dp
            yield f'{p},{r},{x},{y},{M},{S2},{c}\n'
    elif kind == 'signblind':
        yield 'n,p,r,side\n'
        p = 0
        for dp, v in records(integers(data), 2):
            p += dp
            r, side = divmod(v, 2)
            require(1 <= r <= 64, 'radius')
            n = (p - 1) // 2 + (r if side else -r)
            yield f'{n},{p},{r},{"U" if side else "L"}\n'
    else:
        raise ValueError('unknown archive')


def load_archive(root, spec):
    chunks = []
    for i, part in enumerate(spec['parts']):
        path = root / spec['directory'] / f'part-{i:02d}.bin'
        chunk = path.read_bytes()
        require(len(chunk) == part['bytes'] and sha(chunk) == part['sha256'], f'chunk hash/size: {path}')
        chunks.append(chunk)
    data = b''.join(chunks)
    require(len(data) == spec['bytes'] and sha(data) == spec['packed_sha256'], 'packed hash/size')
    return data


def restore(root, out, manifest):
    out.mkdir(parents=True, exist_ok=True)
    result = {}
    for kind, spec in manifest['archives'].items():
        data = load_archive(root, spec)
        lines = list(decode(kind, data))
        require(len(lines) - 1 == spec['rows'], f'{kind} row count')
        content = ''.join(lines).encode('ascii')
        require(sha(content) == spec['csv_sha256'], f'{kind} CSV digest')
        (out / spec['csv']).write_bytes(content)
        result[kind] = {'rows': len(lines)-1, 'csv_sha256': sha(content), 'packed_bytes': len(data)}
        if kind == 'triangle':
            control = manifest['small_control']
            prefix = data[:control['packed_bytes']]
            require(sha(prefix) == control['packed_sha256'], 'small prefix packed hash')
            small_lines = list(decode('triangle', prefix))
            require(len(small_lines)-1 == control['rows'], 'small prefix row count')
            small = ''.join(small_lines).encode('ascii')
            require(sha(small) == control['csv_sha256'] and content.startswith(small), 'small prefix CSV hash')
            (out / control['csv']).write_bytes(small)
            result['small_control'] = {'rows': len(small_lines)-1, 'csv_sha256': sha(small), 'packed_bytes': len(prefix)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    manifest = json.loads((args.root / 'docs/data/u-final-archives.json').read_text())
    print(json.dumps(restore(args.root, args.out, manifest), indent=2))


if __name__ == '__main__':
    main()
