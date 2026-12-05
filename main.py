"""One-Star Review, Written by the Cat: print the feline verdict."""

import os

REVIEW = (
    "One star: my human took my sunbeam, calls the keyboard work, "
    "and still expects rent in dead mice."
)


def publish_review() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    publish_review()
