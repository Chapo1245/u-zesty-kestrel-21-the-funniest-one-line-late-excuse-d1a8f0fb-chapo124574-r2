"""Write the one-line late excuse entry to /output/entry.txt."""

import os

# Final line, chosen by pairwise self-grade over three fresh variants:
# the concrete payoff (convincing the boss I still work here) beat the
# Roomba/butter-knife image and the parrot-alarm twist on criterion 1.
EXCUSE = (
    "Sorry I'm late — my cat walked across my keyboard, emailed my boss "
    "my resignation, and I spent twenty minutes convincing him I still "
    "work here."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
