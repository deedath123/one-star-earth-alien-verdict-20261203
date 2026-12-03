"""One-Star Earth: An Alien's Verdict -- entry program.

Writes exactly one text (a two-sentence one-star review of planet Earth
filed by a disappointed alien tourist) to /output/entry.txt.
Python 3.13 standard library only; deterministic output.
"""

import os

ENTRY = (
    "The hotel charged extra for breathable air, and the only transport was a "
    "metal box that queued for two hours to move six miles. One star; I have "
    "reviewed 400 worlds, and this is the first that made me miss the void."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
