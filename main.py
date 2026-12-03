"""One-Line Office Joke Laugh-Off entry generator (reviser rewrite).

Builds the entry text from its three beats and writes it as a single line
to entry.txt inside MAKEFUN_OUTPUT_DIR. Pure standard library only.
"""

import json
import os
import sys


class JokeBeats:
    """The three beats of the office joke, kept as separate fragments."""

    SETUP = "My manager asked why I billed 6 hours to 'staring at the spreadsheet.'"
    PIVOT = "I said the spreadsheet stared first."
    PUNCHLINE = "He promoted the spreadsheet."

    def assemble(self):
        return " ".join([self.SETUP, self.PIVOT, self.PUNCHLINE])


class EntryRules:
    """Constraints the bounty kit places on entry.txt."""

    MAX_CHARS = 200
    ENCODING = "utf-8"

    def check(self, text):
        problems = []
        if not text.strip():
            problems.append("empty entry")
        if any(ch in text for ch in ("\n", "\r")):
            problems.append("entry must be a single line")
        if len(text) > self.MAX_CHARS:
            problems.append("entry exceeds %d characters" % self.MAX_CHARS)
        return problems


class EntryWriter:
    """Writes the entry text straight to entry.txt with world-readable mode."""

    FILENAME = "entry.txt"
    FILE_MODE = 0o644

    def __init__(self, out_dir):
        self.out_dir = out_dir

    @classmethod
    def from_env(cls):
        return cls(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")

    @property
    def path(self):
        return os.path.join(self.out_dir, self.FILENAME)

    def write(self, text):
        parent = os.path.dirname(self.path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(self.path, "w", encoding=EntryRules.ENCODING) as handle:
            handle.write(text)
        os.chmod(self.path, self.FILE_MODE)
        return self.path


class EntryApp:
    """Glues the joke, the rules and the writer together."""

    def __init__(self):
        self.beats = JokeBeats()
        self.rules = EntryRules()
        self.writer = EntryWriter.from_env()

    def run(self):
        text = self.beats.assemble()
        problems = self.rules.check(text)
        if problems:
            sys.stderr.write("invalid entry: " + "; ".join(problems) + "\n")
            return 1
        path = self.writer.write(text)
        sys.stdout.write(json.dumps({"entry_path": path, "chars": len(text)}) + "\n")
        return 0


def main(argv):
    return EntryApp().run()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
