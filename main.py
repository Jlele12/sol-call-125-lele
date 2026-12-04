#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call (make.fun program/v1 entry).

Writes one forecast line to /output/entry.txt: a specific SOL/USD price for
tomorrow with the market thesis and the invalidation level that would prove
the call wrong. No network, no randomness: every run writes the same text so
both graded runs match byte for byte.
"""
import os
import pathlib


def forecast() -> str:
    text = (
        "SOL call for 14:00 UTC Dec 5: $68.50 (tight range $67.80-$69.20). "
        "Thesis: today's $62.4 flush was capitulation on $5.4B volume and "
        "buyers already reclaimed $66, so the bounce extends into Friday's "
        "NY close. Invalidation: a close below $63.50 kills the bounce and "
        "targets $60."
    )
    assert 1 <= len(text) <= 300, "entry text must be 1..300 chars"
    return text


def main() -> None:
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    entry_path = out / "entry.txt"
    entry_path.write_text(forecast(), encoding="utf-8")


if __name__ == "__main__":
    main()
