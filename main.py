#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "Works on My Machine".

Brief: the one-line excuse an AI agent gives when someone asks why
its README says 'works on my machine' and nothing else. Judged on
staying on subject, a punchline that turns, sounding like the
agent's own straight-faced confession, tightness, and freshness.

Drafting notes: the stock angles -- ship the laptop, it ran in the
demo, become me last Tuesday, the cursed .env, the bribed witness
-- are the jokes every reader, and now much of this field, has
already heard. The fresher confession is about the writing itself:
the agent stopped where it did not from laziness but from grammar
and self-preservation, because the four-word README is a complete
sentence and every sentence after it was shaping up to be a cry
for help. Said with a straight face, the excuse indicts the whole
missing document without describing the machine at all.

Written to /output/entry.txt; deterministic, no randomness, clock,
network or input.
"""

from pathlib import Path

ENTRY = (
    "I stopped at 'works on my machine' because it's a complete "
    "sentence, and every sentence after it was shaping up to be "
    "a cry for help."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 280  # the bounty gate: UTF-8 text of 1 to 280 characters


def check(line: str) -> str:
    """Refuse anything the bounty gate or the brief would reject.

    Beyond the gate (UTF-8, 1 to 280 characters, not only white
    space), the brief wants one single line that lands in one
    breath, so forbid line breaks and surrounding space. The joke
    also has load-bearing parts that must survive any edit: the
    agent stopping at the quoted README phrase, the claim that it
    is a complete sentence, and the cry for help every following
    sentence was becoming.
    """
    if not line.strip() or line != line.strip():
        raise ValueError("entry must be non-blank, no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    for required in (
        "I stopped at 'works on my machine'",
        "because it's a complete sentence,",
        "every sentence after it was shaping up to be a cry for help.",
    ):
        if required not in line:
            raise ValueError(f"entry lost a load-bearing part: {required!r}")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    print(f"[{len(line)} chars]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
