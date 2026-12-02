"""Create or verify a SHA-256 manifest for local evidence files."""

import argparse
import hashlib
import json
from pathlib import Path
import sys


def is_link(path):
    return path.is_symlink() or getattr(path, 'is_junction', lambda: False)()


def snapshot(root):
    if not root.is_dir() or is_link(root):
        raise ValueError('expected a regular evidence directory')
    files = {}
    for path in sorted(root.rglob('*')):
        if is_link(path):
            raise ValueError(f'linked evidence path: {path.relative_to(root).as_posix()}')
        if path.is_file():
            with path.open('rb') as source:
                files[path.relative_to(root).as_posix()] = hashlib.file_digest(source, 'sha256').hexdigest()
    return files


def changes(expected, current):
    if not isinstance(expected, dict) or any(
        not isinstance(value, str) or len(value) != 64 or any(char not in '0123456789abcdef' for char in value)
        for value in expected.values()
    ):
        raise ValueError('invalid manifest')
    return {
        'added': sorted(current.keys() - expected.keys()),
        'changed': sorted(key for key in expected.keys() & current.keys() if expected[key] != current[key]),
        'missing': sorted(expected.keys() - current.keys()),
    }


def unique_manifest_entries(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate manifest entry")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest='mode', required=True)
    modes.add_parser('snapshot').add_argument('root', type=Path)
    verify = modes.add_parser('verify')
    verify.add_argument('root', type=Path)
    verify.add_argument('--manifest', required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.mode == 'verify' and args.manifest.resolve().is_relative_to(args.root.resolve()):
            raise ValueError('keep the manifest outside the evidence directory')
        current = snapshot(args.root)
        if args.mode == 'snapshot':
            print(json.dumps(current, indent=2))
            return 0
        result = changes(json.loads(args.manifest.read_text(encoding='utf-8-sig'), object_pairs_hook=unique_manifest_entries), current)
        print(json.dumps(result, indent=2))
        return int(any(result.values()))
    except (OSError, ValueError) as error:
        print(f'evidence-integrity: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
