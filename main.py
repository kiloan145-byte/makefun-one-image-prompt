"""One Image Prompt That Always Works.

Writes a two-line text to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt: a reusable image-generation prompt of at most 140
characters, then the one concrete visual detail it forces. The whole
entry also stays within 140 characters. Standard library only.
"""

import os

PROMPT = (
    "[subject], 35mm snapshot at eye level, low daylight, "
    "plain background, one small scuff catching light"
)
DETAIL = "one small scuff catching light"
ENTRY = PROMPT + "\n" + DETAIL


def main() -> None:
    assert len(PROMPT) <= 140 and len(ENTRY) <= 140
    assert ENTRY.count("\n") == 1 and ENTRY.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
