#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry program.

Writes one complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas, every amount also in grams)
to /output/entry.txt. Deterministic and offline: the same text is
produced on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# --- Recipe text, part 1: title, oven, ingredients, first method steps ---
PART1 = (
    "ONE-POUND BANANA CAKE\n"
    "Heat oven to 350F (175C). Grease and line a 9x5-in (23x13-cm) loaf pan.\n"
    "You need 1 lb (454 g) each: plain flour, soft butter, caster sugar, "
    "eggs (about 5), very ripe bananas (about 4, skins black).\n"
    "1. Cream butter and sugar 3 minutes until pale and fluffy.\n"
    "2. Beat in eggs one at a time, then stir in mashed bananas and 1 tsp vanilla.\n"
)

# --- Recipe text, part 2: remaining steps, variations, fail-proof tips ---
PART2 = (
    "3. Fold in flour, 1 tsp baking powder, 1/2 tsp salt - stop when no dry streaks show.\n"
    "4. Pour into the pan and bake 55-65 minutes until a skewer comes out clean.\n"
    "Cool 10 minutes in the pan, then turn out: golden crust, buttery crumb, deep banana in every bite.\n"
    "VARIATIONS: (1) Chocolate chip - add 100 g dark chocolate chips. "
    "(2) Spiced walnut - add 1 tsp cinnamon and 80 g walnuts.\n"
    "TIPS: (1) Moist crumb - use bananas almost black; underripe fruit dries the cake. "
    "(2) Even rise - cream fully; keep the oven shut until 45 minutes. "
    "(3) Banana flavour - mash with a fork, leaving lumps, so banana pockets survive.\n"
)


def build_entry():
    """Return the full recipe text."""
    return PART1 + PART2


def main():
    text = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
