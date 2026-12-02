"""Midnight Ember Toast - make.fun entry.

Writes the recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib, no network, no absolute paths.
One slice of bread, four pantry ingredients, three minutes.
"""

import os

RECIPE = """Midnight Ember Toast

One slice of white bread. Four pantry friends: a knob of salted butter, a teaspoon of honey, a pinch of chilli flakes, a pinch of cinnamon.

Melt the butter in a pan over medium heat until it foams, about 30 seconds. Lay the bread in and fry 90 seconds a side until deep gold, shatteringly crisp at the edges, soft in the middle. Drizzle the honey over the hot slice so it melts into the butter. Shower with chilli flakes and cinnamon.

Bite in: buttery crunch, warm honey, a slow chilli glow, cinnamon like a bakery at midnight. Sweet, salty, spicy - three minutes, one pan."""


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
