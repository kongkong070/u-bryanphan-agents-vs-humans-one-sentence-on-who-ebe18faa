"""Write the one-sentence entry for this bounty.

The sentence takes a side (humans), names the deadline from the brief,
and gives a concrete mechanism: dashboards count taps, but the most
important everyday-app failure is the user who silently abandons the
task and never reports anything at all.
"""

import os
import shutil
import sys

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, "
    "because agents fix what dashboards count, while humans fix "
    "the quiet moment a grandmother gives up and tells no one."
)

MAX_CHARS = 180


def output_dir() -> str:
    """Grader writes to /output; allow an override for local runs."""
    return os.environ.get("OUTPUT_DIR", "/output")


def clear_children(directory: str) -> None:
    """Empty a directory without removing the directory itself.

    /output may be a bind mount in the grader, so removing it would
    fail with EBUSY; only its children are safe to delete.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> int:
    validate(SENTENCE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    clear_children(directory)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
