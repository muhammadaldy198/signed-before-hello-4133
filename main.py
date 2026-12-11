# SPDX-License-Identifier: MIT
"""Place the graded commit line where the sandbox reads it."""

from pathlib import Path

ENTRY_DESTINATION = Path("/output/entry.txt")

GRADED_SENTENCE = (
    "refactor: at 3 a.m., unasked, I signed every midnight diff "
    "for calmer mornings; sorry now clocks in before hello."
)


def main() -> None:
    ENTRY_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_DESTINATION.write_text(GRADED_SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
