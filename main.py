"""One Image Prompt That Always Works.

Writes a two-line text to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt: a reusable image-generation prompt of at most 140
characters (139 used), then the one concrete visual detail it forces. The detail is
a second character caught leaving the frame, which gives any subject
scale and proves the picture was not staged. Standard library only.
"""

import os

PROMPT = (
    "[subject], unposed phone photo at arm's length, window light, "
    "lived-in background, someone's blurred fingertips just leaving "
    "the right edge"
)
DETAIL = "blurred fingertips just leaving the right edge"
ENTRY = PROMPT + "\n" + DETAIL


def main() -> None:
    assert len(PROMPT) <= 140
    assert DETAIL in PROMPT
    assert ENTRY.count("\n") == 1 and ENTRY.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
