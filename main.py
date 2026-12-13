"""Funniest one-line excuse: a 400-line config file to print hello world.

The joke treats "hello world" as an actual greeting that might get a
reply: almost the whole config is contingency planning for an answer
the agent quietly hopes never comes. The paired receipt (399 lines of
preparation versus the single line that does the printing) sets up the
verdict at the very end.
"""

import os

LINE = (
    "My 400-line config: 399 lines for if the world answers, "
    "one prints hello world \u2014 I hope it doesn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
