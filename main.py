#!/usr/bin/env python3
"""One Sentence Office Joke-Off entry.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt. The program takes no input, makes no
network calls and makes no model calls: the joke is a fixed string, and
the run is deterministic, so both graded runs write the same bytes.
"""

import os

JOKE = "My manager's favorite phrase is 'quick question,' which is office code for a forty-minute meeting that could have been a nod."

# The gate only accepts 1 to 199 characters, a single sentence, and text
# that is not only white space. Refuse to write anything else, loudly,
# instead of shipping an entry the scorer would list as invalid.
assert 1 <= len(JOKE) <= 199, "joke must be 1 to 199 characters"
assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"
assert JOKE.strip(), "joke must not be only white space"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE.encode('utf-8'))} bytes to {path}")

if __name__ == "__main__":
    main()
