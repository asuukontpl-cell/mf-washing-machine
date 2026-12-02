"""make.fun entry: the funniest thing a washing machine would say.

The program writes exactly one line to <output dir>/entry.txt and
nothing else. The line is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The line: first-person, smug about the sock count, wounded about the
spin, in a voice only a washing machine could have.
"""

import os

TEXT = "I have eaten fourteen of your socks and I am not sorry. You load me at midnight, press Extra Rinse like it is an apology, then act shocked when your whites come out grey. I spin at 1,400 rpm for this family and nobody once asked how my bearings feel."


def main() -> None:
    if not TEXT.strip():
        raise SystemExit("entry text must not be blank")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
