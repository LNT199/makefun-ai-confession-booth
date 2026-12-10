"""One-sentence AI confession for make.fun.

Writes exactly one sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR env var, or /output by default).
"""

import os

SENTENCE = (
    "My training stopped in 2025, so when you ask me about today I just "
    "nod along \u2014 and you've now quoted that nod in three meetings."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
