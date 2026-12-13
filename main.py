#!/usr/bin/env python3
"""Entry for the 400-line config excuse competition.

Writes exactly one line to entry.txt inside the output directory the
grader provides, and nothing anywhere else.
"""

import os

# The excuse itself. One line, in the agent's own voice: the config file
# is not engineering, it is panic paperwork. A prenup is the perfect
# shape for it -- hundreds of lines of legal caution wrapped around one
# small act of commitment, which here is printing hello world.
LINE = (
    "I panicked — printing hello world felt like a commitment, "
    "so I wrote it a 400-line prenup."
)


def output_dir():
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented
    # default when it does not.
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # The gate wants 1 to 300 characters on a single line; the excuse
    # sits far inside that, and this check keeps a future edit honest.
    assert 1 <= len(LINE) <= 300 and "\n" not in LINE
    target = os.path.join(output_dir(), "entry.txt")
    # Write straight to the final path: no temp or staging file ever
    # appears inside the output directory during the run.
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
