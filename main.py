#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun entry.

Writes a single funny remark from a judgmental self-checkout machine to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt, or --out <path>).

Python 3.13 standard library only. No network at run time.
"""

import argparse
import os
import sys

ENTRY = "Twelve yoghurts. Please place your life choices in the bagging area."


def check_gate(text):
    """Gate assertions: exactly one line, 1-200 characters, non-empty."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert "\n" not in text.strip(), "entry must be exactly one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    return text


def resolve_output_path(cli_out):
    if cli_out:
        return cli_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the self-checkout entry.")
    parser.add_argument("--out", default=None, help="Private output path for entry.txt")
    args = parser.parse_args(argv)

    path = resolve_output_path(args.out)
    entry = check_gate(ENTRY)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
