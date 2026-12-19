#!/usr/bin/env python3
"""Pizza Opinions With The CEO - make.fun text micro entry."""
import argparse
import os
import sys

ENTRY = "I was stuck in an elevator with the CEO, and we got really deep into pizza opinions."


def resolve_output(args):
    if args.output:
        if args.output.endswith(".txt"):
            return args.output
        return os.path.join(args.output, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    parser = argparse.ArgumentParser(description="Write the entry text file.")
    parser.add_argument("--output", default=None, help="Output file (.txt) or directory.")
    args = parser.parse_args()

    # Validate gate: 1-150 chars, one sentence, <=20 words.
    if not (1 <= len(ENTRY) <= 150):
        print(f"Invalid entry length: {len(ENTRY)}", file=sys.stderr)
        return 1
    if len(ENTRY.split()) > 20:
        print("Invalid entry word count", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("Invalid entry: must be one sentence", file=sys.stderr)
        return 1

    path = resolve_output(args)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
