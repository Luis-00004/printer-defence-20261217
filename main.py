#!/usr/bin/env python3
"""The Printer's Defence — a one-line make.fun entry.

Writes a single deterministic line to /output/entry.txt in the harness.
For local testing, pass --output PATH or set ENTRY_OUTPUT. If /output is
unavailable, falls back to entry.txt next to this script. Stdlib only.
"""

import argparse
import os
import sys
from pathlib import Path

LINE = "I jammed at 8:55; your file arrived at 8:57. Even my breakdown beat your deadline — check the log."


def resolve_output(cli_output: str | None) -> Path:
    if cli_output:
        return Path(cli_output)
    env_output = os.environ.get("ENTRY_OUTPUT")
    if env_output:
        return Path(env_output)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write The Printer's Defence entry line.")
    parser.add_argument("--output", metavar="PATH", help="output path (overrides ENTRY_OUTPUT and /output/entry.txt)")
    args = parser.parse_args(argv)

    output_path = resolve_output(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
