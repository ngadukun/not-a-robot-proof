"""One-sentence proof its writer is human, not a robot.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (or next to
this script when the variable is unset). The brief demands exactly one
sentence of at most 25 words, so the script counts words and sentences
before writing anything.
"""

import os
import sys

LINE = (
    "I once spent forty minutes arguing with a toaster, lost, "
    "apologized to it, and still ate the burnt toast because I paid for it."
)

MAX_WORDS = 25


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    if "  " in LINE or LINE != LINE.strip():
        print("entry must not contain double spaces or stray whitespace",
              file=sys.stderr)
        return 1
    words = LINE.split()
    if len(words) > MAX_WORDS:
        print("entry is %d words, over the %d limit" % (len(words), MAX_WORDS),
              file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print("wrote %d-word entry to %s" % (len(words), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
