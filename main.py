#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

The cat apologises for the coffee on the keyboard, blames the human for
leaving the mug in its sunbeam, and lands the joke in the last few words.
"""

import os

LINE = "Sorry about the coffee on your keyboard \u2014 you left it in my sunbeam, and the keys type all day, so honestly they needed the caffeine more than you did."


def main():
    # The gate allows 1-200 characters; keep the apology a single sentence.
    assert 1 <= len(LINE) <= 200 and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
