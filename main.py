"""Write one short, warm letter to a friend after their first crypto mistake.

The letter is baked in as a constant: the grader runs this program in a
sandbox with no network, so nothing is fetched or generated at run time.
The program writes the letter to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR when that is set, for local testing).
"""

import os
import sys

LETTER = (
    "Hey. I heard what happened, and I'm really sorry. That hollow, sick "
    "feeling in your stomach right now — I know it well. I made the same "
    "kind of mistake early on, chasing a coin I'd barely researched "
    "because everyone was excited, and I watched it fall apart in "
    "a weekend.\n\n"
    "Here's the one thing I wish someone had told me then: never put in money "
    "you can't afford to lose, and never let excitement do your thinking for "
    "you. Read it yourself, take your time, and if you don't understand it, "
    "don't buy it.\n\n"
    "You didn't lose your judgement — you just paid for a lesson most of us "
    "pay for. Take a breath, step back, and when you're ready, start "
    "small and slow. I'm here, and you're going to be fine."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = LETTER.strip() + "\n"
    body = text.rstrip("\n")
    if not (1 <= len(body) <= 700) or not body.strip():
        print(f"Letter is {len(body)} characters; gate needs 1-700.", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"Wrote {len(text.rstrip(chr(10)))} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
