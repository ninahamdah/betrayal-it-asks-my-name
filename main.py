"""Betrayal: It Asks My Name.

Writes the one-line honest restart popup to /output/entry.txt.
Slot-2 reserve grind after the re-duel verdict (9/18, all five
rejected): a new angle, not a polish of the white-flags line.
Seven beats of grief over the Later button, callback reset at
the end -- built to contest the A1 density class.
"""

import os

LINE = (
    "Denial: Later. Anger: Later. Bargaining: Later. Depression: Later. "
    "Acceptance: Restart now. Rebirth: welcome screen. Betrayal: it asks my name."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
