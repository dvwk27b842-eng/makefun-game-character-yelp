#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play — entry.

Writes exactly one line, 167 characters, to /output/entry.txt: a
one-star Yelp-style review written by the game's hero about the player
who controls him — respawned into the same boss fight 47 times, his
tragic backstory cutscene skipped, then rage-quit, yet still
contractually the Chosen One. Also prints the line.
"""
import os

LINE = (
    "One star: he respawned me into the same boss fight 47 times, "
    "skipped my tragic backstory cutscene, then rage-quit — yet "
    "somehow I'm still contractually the Chosen One."
)

assert "\n" not in LINE and len(LINE) <= 199  # one line, within the limit


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
