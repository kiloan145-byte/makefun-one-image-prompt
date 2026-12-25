"""One Image Prompt That Always Works.

Writes a two-line text to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt: a reusable image-generation prompt of at most 140
characters (132 used), then the one concrete visual detail it forces. The
detail is the photographer's shadow reaching toward the subject but
stopping short: a human relationship and a contradiction in one frame,
reusable for any subject. Standard library only.
"""

import os

PROMPT = (
    "[subject], late window light through dust, the photographer's "
    "shadow reaching toward it across worn floorboards, stopping just short"
)
DETAIL = "shadow reaching toward it across worn floorboards, stopping just short"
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
