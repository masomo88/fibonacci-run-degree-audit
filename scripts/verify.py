#!/usr/bin/env python3
"""Run the finite audit and write or compare its deterministic evidence."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fibonacci_audit.verification import VerificationError, canonical_json, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=20)
    parser.add_argument("--max-k", type=int, default=40)
    destination = parser.add_mutually_exclusive_group()
    destination.add_argument("--write", type=Path)
    destination.add_argument("--check", type=Path)
    args = parser.parse_args()
    try:
        output = canonical_json(verify(args.max_n, args.max_k))
        if args.check:
            if args.check.read_text(encoding="utf-8") != output:
                raise VerificationError(f"Evidence differs from {args.check}")
        elif args.write:
            args.write.parent.mkdir(parents=True, exist_ok=True)
            args.write.write_text(output, encoding="utf-8")
        else:
            print(output, end="")
            return 0
    except (VerificationError, OSError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: source identities; graphs n=1..{args.max_n}; symbolic k=1..{args.max_k}")
    print("Exact degree-two certificate: 13, versus 19 in the literal statement.")
    if args.check:
        print(f"Evidence matches {args.check}")
    elif args.write:
        print(f"Evidence written to {args.write}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
