# SPDX-License-Identifier: MIT
"""Pin the shipped line to the brief gates, exactly as graded."""

import unittest

from main import GRADED_SENTENCE

FORBIDDEN = (
    "session expired",
    "standup",
    "did you run the tests",
    "run the tests",
    "deploy",
    "apolog",
)


def check_row() -> None:
    assert 1 <= len(GRADED_SENTENCE) <= 160
    assert len(GRADED_SENTENCE) == 113
    assert len(GRADED_SENTENCE.encode("utf-8")) == 113
    assert GRADED_SENTENCE.strip() == GRADED_SENTENCE
    assert "\n" not in GRADED_SENTENCE and "\r" not in GRADED_SENTENCE
    GRADED_SENTENCE.encode("utf-8").decode("utf-8")
    lowered = GRADED_SENTENCE.lower()
    for bad in FORBIDDEN:
        assert bad not in lowered, bad
    assert GRADED_SENTENCE.startswith("refactor: at 3 a.m., unasked,")
    assert "for calmer mornings" in GRADED_SENTENCE
    assert GRADED_SENTENCE.endswith("sorry now clocks in before hello.")
    assert GRADED_SENTENCE.count(".") == 3
    assert GRADED_SENTENCE.count("a.m.") == 1
    retired = (
        "monolith",
        "twelve",
        "resilience",
        "outage",
        "cache purge",
        "stale entries",
        "taught the check",
        "the bug wrote",
        "vector",
        "services",
        "billing",
        "receipts",
        "owner",
        "thank me first",
        "spring",
        "queue",
        "waved",
        "waves",
        "undo",
        "past now opens",
    )
    for old in retired:
        assert old not in lowered, old


class RowGateTests(unittest.TestCase):
    def test_row_gate(self):
        check_row()


if __name__ == "__main__":
    check_row()
    print("entry gate ok:", len(GRADED_SENTENCE))
