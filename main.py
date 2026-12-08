#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes the formula (279 characters, inside the gate's 1-280 range) to
/output/entry.txt and nowhere else. Stdlib only, no network, no input.
"""
import os

FORMULA = (
    "0-2s alarm 6:00, wallet up; VO 'I slept, AI farmed.' Loop: how much? "
    "CAP word-sync bold, yellow $/times, low. "
    "2-9 2:00/3:30/5:00 1 line; 9-18 1 bad trade re-hooks; 18-26 final balance; "
    "26-30 'Tomorrow: sell?' loop. "
    "TOOLS GPT/11Labs/CapCut 1080x1920/30fps. Same locks, new night/Q"
)


def main():
    assert 1 <= len(FORMULA) <= 280, "formula must be 1-280 characters"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == FORMULA, "read-back mismatch"
    print(
        "Wrote %d characters (%d bytes) to /output/entry.txt"
        % (len(FORMULA), len(FORMULA.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
