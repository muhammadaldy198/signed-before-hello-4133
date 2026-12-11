# SPDX-License-Identifier: MIT
"""Verify the entry line against the brief before grading."""

import unittest

from main import GRADED_SENTENCE


def row_ok() -> None:
    assert 1 <= len(GRADED_SENTENCE) <= 160, "brief length gate"
    assert len(GRADED_SENTENCE) == 113, "shipped row pinned"
    assert len(GRADED_SENTENCE.encode("utf-8")) == 113
    assert GRADED_SENTENCE.strip() == GRADED_SENTENCE
    assert "\n" not in GRADED_SENTENCE and "\r" not in GRADED_SENTENCE
    assert GRADED_SENTENCE.encode("utf-8").decode("utf-8") == GRADED_SENTENCE
    low = GRADED_SENTENCE.lower()
    for banned in ("session expired", "standup", "did you run the tests",
                   "run the tests", "deploy", "apolog"):
        assert banned not in low, banned
    assert GRADED_SENTENCE.startswith("refactor: at 3 a.m., unasked,")
    assert "for calmer mornings" in GRADED_SENTENCE
    assert GRADED_SENTENCE.endswith("sorry now clocks in before hello.")
    assert GRADED_SENTENCE.count(".") == 3
    assert GRADED_SENTENCE.count("a.m.") == 1
    for stale in ("monolith", "twelve", "resilience", "outage", "cache purge",
                  "stale entries", "taught the check", "the bug wrote",
                  "vector", "services", "billing", "receipts", "owner",
                  "thank me first", "spring", "queue", "waved", "waves",
                  "undo", "past now opens"):
        assert stale not in low, stale


class GateTests(unittest.TestCase):
    def test_gate(self):
        row_ok()


if __name__ == "__main__":
    row_ok()
    print("entry gate ok:", len(GRADED_SENTENCE))
