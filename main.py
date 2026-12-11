"""Entry program: writes the one-line recipe to /output/entry.txt."""

import os

INGREDIENTS = ("Eggs", "day-old rice", "frozen peas")
PAN_STEP = "leave the rice alone in a hot pan 4 minutes until the edges crackle gold"
FINISH_STEP = "then fold in just-set eggs and peas off the heat"


def build_line():
    head = ", ".join(INGREDIENTS)
    return f"{head}: {PAN_STEP}, {FINISH_STEP}."


def main():
    line = build_line()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry length {len(line)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
