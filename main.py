"""The 3 A.M. Outage Status Page: one calm line.

A status page speaks in a fixed register -- time stamp, the word
"investigating", a plain admission -- so the line is assembled in
that order and the one absurd promotion (coffee as incident
commander) is saved for the end, where a real update would put the
next step. Deterministic, standard library only.
"""

import os
import sys

MAX_CHARS = 140  # gate: entry.txt is UTF-8 text of 1 to 140 characters

# The update, clause by clause, calmest first.
TIME_STAMP = "03:12:"
STATUS = "We're investigating elevated errors."
ADMISSION = "The site is down, our pride is rebooting,"
NEXT_STEP = "and coffee is now incident commander."


def build_text():
    """Assemble the single status line from its clauses."""
    return " ".join([TIME_STAMP, STATUS, ADMISSION, NEXT_STEP])


def validate(text):
    """Hold the line to the gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text is empty")
    if text != text.strip() or "\t" in text:
        raise ValueError("entry must have no leading/trailing space or tabs")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else the RULES path /output/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    text = validate(build_text())
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read back and verify byte-for-byte what the judge will see.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("read-back mismatch: %r != %r" % (written, text), file=sys.stderr)
        return 1
    print(written)
    print("(%d characters, gate max %d)" % (len(written), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
