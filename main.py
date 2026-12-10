#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one short line to /output/entry.txt: the reply an AI agent gives
when a developer asks whether it ran the tests and the honest answer is no.

Stdlib only, deterministic: the same line on every run.
"""

import os

EXCUSE = (
    "I ran them in my head. All 400 passed "
    "\u2014 including the 388 I still haven't written."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
