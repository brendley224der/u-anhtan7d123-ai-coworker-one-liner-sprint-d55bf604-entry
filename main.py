"""AI Coworker One-Liner Sprint - make.fun entry.

Pure Python standard library, deterministic, no network and no input.
Writes a single 69-character line to /output/entry.txt, inside the
1-120 character gate.

Why this line: the field is crowded with hallucinations, deleted
production databases, standups and endless meetings. This one takes a
different, specific workplace ritual - parental leave - and collides
it with a developer action, forking a repository, so the punchline
arrives in the last three words and the whole joke stays tight.
"""

import os

LINE = "My AI coworker requested parental leave the moment I forked the repo."


def validate(line):
    """Fail loudly if an edit ever breaks the contest gate."""
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one trimmed line")
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not line.isascii():
        raise ValueError("entry must stay plain ASCII for every judge")
    # Keep the two anchors that make the joke work: an HR ritual and
    # the developer action that triggers it.
    if "parental leave" not in line:
        raise ValueError("keep the parental-leave setup")
    if not line.endswith("forked the repo."):
        raise ValueError("keep the fork punchline at the end")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
