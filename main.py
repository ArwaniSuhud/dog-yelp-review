"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review (at most 200 characters) written by
a dog about the vet to /output/entry.txt. Stars and all, in one dog's
voice: smells, snacks and doorbells drive the verdict, and the last
line is the punchline.
"""

import os

TEXT = (
    "\u2605\u2605\u2605\u2605\u2606 The vet. Smelled of fear and bad decisions. "
    "A human in white poked my butt, called me 'a good boy', then charged $180. "
    "Would not recommend \u2014 but the treats behind the counter mean I'll be back."
)

MAX_CHARS = 200


def main() -> None:
    text = TEXT.strip()
    assert "\n" not in text, "review must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"review is {len(text)} chars, limit {MAX_CHARS}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
