"""Late Again: Funniest One-Line Excuse.

Prints a single one-line excuse for being late. The judges run this
program and compare its output text, so the printed line must stay
exactly as written below.
"""

# The excuse is kept as two fragments -- the setup and the punchline --
# and joined with a single space when printed.
SETUP = (
    "My train was delayed by a man loudly explaining crypto "
    "to the entire carriage;"
)
PUNCHLINE = "the driver refused to move until he finished."

EXCUSE = f"{SETUP} {PUNCHLINE}"


def main() -> None:
    print(EXCUSE)


if __name__ == "__main__":
    main()
