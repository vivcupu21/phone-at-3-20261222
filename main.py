"""Your Phone at 3%: write the one-line entry to the output directory."""

import os

LINE = "I'm at 3% and spending my last breath autocorrecting 'ducking' — you're ducking welcome."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    stored = os.path.join(here, "entry.txt")
    target = os.path.join(out_dir, "entry.txt")
    text = LINE
    if os.path.exists(stored):
        with open(stored, encoding="utf-8") as fh:
            candidate = fh.read().strip()
        if 1 <= len(candidate) <= 140:
            text = candidate
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
