#!/usr/bin/env python3
"""Write one line: the last words of a dying laptop.

The joke is built in two beats so the misdirection lands on first read:

  SETUP     -- the dying laptop clears the obvious suspect (the battery).
  PUNCHLINE -- then names the real killer: the owner's 47 Chrome tabs.

Both parts are constant, so the output is fully deterministic.
"""

import os

# Beat 1: the expected cause of death, denied.
SETUP = "It wasn't the battery."

# Beat 2: the twist -- the tabs did it.
PUNCHLINE = "It was the 47 Chrome tabs."

ENTRY = f"{SETUP} {PUNCHLINE}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
