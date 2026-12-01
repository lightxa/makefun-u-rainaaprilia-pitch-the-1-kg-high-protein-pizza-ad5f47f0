"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt, exactly as the competition harness requires.

The pitch is a fixed, deterministic text: no input, no network, no
randomness, pure standard library. It makes the case in plain words:
what goes in the pizza, how a whole kilo still lands a high protein
count, and why it is worth baking tonight.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The pitch, built in two parts so each half is written and reviewed
# on its own. Part one sets up the recipe: the dough, the toppings,
# and the counted protein total that carries the whole kilo.
PART_ONE = (
    "A kilo of pizza that eats like a cheat meal and counts like a "
    "gym meal. The dough is just flour and Greek yogurt, rolled thin; "
    "on top go 250 grams of chicken breast, 200 grams of mozzarella "
    "and a smear of tomato sauce, and the whole kilo lands near "
    "150 grams of protein. "
)

# Part two sells the eating and keeps it practical: real crust,
# real cheese pull, one tray, one home oven, twenty minutes, and
# ingredients any corner shop sells. No protein powder, no weird
# flour, nothing a first-time cook cannot follow.
PART_TWO = (
    "The crust still crisps at the edges, the cheese still pulls in "
    "strings, and the chicken still tastes like dinner, not a "
    "supplement. One tray, one home oven, twenty minutes, nothing "
    "you cannot buy at the corner shop. Slice it in four, share it, "
    "and let the last slice prove a kilo of pizza can work as hard "
    "as you do."
)

ENTRY_TEXT = PART_ONE + PART_TWO


def main() -> None:
    """Write the pitch to /output/entry.txt as UTF-8 text."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
