"""One-Line Office Joke Laugh-Off entry generator.

Writes a single-line office joke to entry.txt in MAKEFUN_OUTPUT_DIR.
Pure standard library only.
"""

import json
import os
import sys


JOKE = (
    "My manager asked why I billed 6 hours to 'staring at the spreadsheet.' "
    "I said the spreadsheet stared first. He promoted the spreadsheet."
)

MAX_CHARS = 200


def validate(text):
    """Return a list of problems with the entry text (empty means OK)."""
    problems = []
    if not text:
        problems.append("empty entry")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) > MAX_CHARS:
        problems.append("entry exceeds %d characters" % MAX_CHARS)
    return problems


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main(argv):
    problems = validate(JOKE)
    if problems:
        sys.stderr.write("invalid entry: " + "; ".join(problems) + "\n")
        return 1
    path = output_path()
    write_entry(path, JOKE)
    sys.stdout.write(json.dumps({"entry_path": path, "chars": len(JOKE)}) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
