"""A tiny deterministic excuse dispenser.

The dream bureaucracy in this entry runs on queue numbers and lunch
breaks, which is exactly why its one customer woke up late.
"""

import os

LINE = (
    "My dream gave me queue number 47 to wake up, but window 3 "
    "closed for lunch and stamped me back to sleep."
)


def main() -> None:
    text = LINE + "\n"
    target = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
