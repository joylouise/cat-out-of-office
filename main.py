"""Cat's Out-of-Office (make.fun entry).

Writes exactly one line (132 of max 200 characters) to /output/entry.txt.
Deterministic, standard library only, no network. Inbox zero, achieved.
"""
import os

LINE = "Thank you for your email. My human is on vacation, so I sat on your message, knocked the rest off the desk, and declared inbox zero."


def main():
    assert 1 <= len(LINE) <= 200, "gate: 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
