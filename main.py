#!/usr/bin/env python3
"""Writes the Donut Duel entry (a black sesame brioche donut recipe) to
/output/entry.txt. Python 3.13, standard library only."""

import os

RECIPE = (
    "Black Sesame Brioche Donuts (12)\n"
    "Dough: 320g bread flour, 7g instant yeast, 40g sugar, 1 tsp salt, "
    "120ml warm milk (40\u00b0C), 1 egg, 40g soft butter, 2 tbsp toasted "
    "black sesame seeds, ground.\n"
    "Glaze: 100g powdered sugar, 2 tbsp black sesame paste, 2-3 tbsp milk, "
    "pinch of salt.\n"
    "Mix flour, yeast, sugar, salt, milk, egg and sesame; knead 8 min, add "
    "butter, knead 5 min more until smooth. Rise 1 hour until doubled. Roll "
    "1.5cm thick, cut 12 rings, rest 30 min until puffy. Fry at 175\u00b0C, "
    "1 min per side, until deep golden; drain 2 min. Whisk glaze until it "
    "ribbons, dip warm donuts, scatter sesame seeds."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
