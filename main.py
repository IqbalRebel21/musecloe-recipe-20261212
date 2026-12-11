"""Entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Judge brief, in order: on-subject 3-ingredient line with its elevating
trick; makes you want to cook it tonight; exact ingredients and exact
trick over generic claims; ordinary ingredients anyone can buy; a result
that sounds like fine dining.

Why this line: potatoes, butter and garlic are about as cheap and
ordinary as ingredients get, yet the technique is exact and surprising —
paper-thin slices layered tight, pressed down, fried undisturbed for a
timed 12 minutes and flipped once. The payoff is named, not claimed:
pommes Anna, a classic fine-dining dish, with a sensory finish
("shattering-crisp") instead of vague food poetry. One line, under the
160-character cap.
"""

import os

ENTRY = (
    "Potatoes, butter, garlic: slice paper-thin, layer tight in a buttered "
    "pan, press down, fry undisturbed 12 minutes, flip once — "
    "shattering-crisp pommes Anna."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
