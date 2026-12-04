"""The Excuse You Blurt Out After Wiping Production -- make.fun entry.

Writes one line (140 characters or fewer) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same bytes on every run, stdlib only.
"""

import os

ENTRY = "I typed DROP TABLE users; in staging. Staging was pointed at production."

# The line works as a first-second blurt: a plain confession in the first
# sentence, then the second sentence quietly moves the blame from the
# developer to the environment that was mislabelled all along. The joke
# needs the concrete detail (DROP TABLE users, staging) to land, so the
# text is kept verbatim -- never paraphrased, never re-cased.
assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-character gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
