"""It Works on My Machine: One Line Excuse entry for make.fun."""

import os

# The entry line: 133 characters, limit 200.
# Verified locally: entry.txt matches LINE exactly, no trailing newline.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "It works on my machine — but at 3 a.m. prod read the env var I never committed, because the demo laptop still has my .env from March."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
