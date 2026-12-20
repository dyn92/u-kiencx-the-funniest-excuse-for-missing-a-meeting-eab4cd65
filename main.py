#!/usr/bin/env python3
"""Funniest excuse for missing a meeting: one sentence, at most 20 words.

The employee was over-prepared: rehearsed in the shower, applauded by
the shampoo, and somehow forgot the actual meeting. Gate: 1-150 chars.
"""
import os

ENTRY = (
    "Sorry — I rehearsed my update in the shower, got a standing ovation "
    "from the shampoo, and forgot the actual meeting."
)


def main():
    # Gate guard: one sentence, 20 words, 116 of 150 characters.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 150 and ENTRY.strip()
    assert len(ENTRY.replace("—", " ").split()) <= 20
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
