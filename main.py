"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe (995 characters, within
the 1-1000 gate) to /output/entry.txt. The recipe is built on one pound
each of flour, butter, sugar, eggs and very ripe bananas, every amount
repeated in grams, with ordered mixing and baking steps (times and
temperatures, pan, doneness signs), two variation ideas and three
fail-proof tips covering a moist crumb, an even rise and a banana flavour
that comes through — plus a short delicious description a first-time
baker can picture. Deterministic and offline: no input, no network, no
randomness — the same 995 bytes every run.
"""

import os

# The entry text: exactly 995 characters, 995 bytes (plain ASCII).
TEXT = (
    "ONE POUND, ONE PERFECT BANANA CAKE\n"
    "Golden and caramel-scented, tender crumb, crackled sugar top.\n"
    "\n"
    "YOU NEED: 1 lb (454 g) flour; 1 lb (454 g) soft butter; "
    "1 lb (454 g) caster sugar; 1 lb (454 g) eggs, 8, beaten; "
    "1 lb (454 g) very ripe bananas, 4, mashed; 2 tsp baking powder; "
    "1 tsp vanilla; pinch of salt.\n"
    "\n"
    "METHOD\n"
    "1. Heat oven to 170 C (325 F). Butter and line a 23 cm (9 in) round tin.\n"
    "2. Beat butter and sugar 5 min until pale and fluffy.\n"
    "3. Add eggs gradually, then vanilla and banana.\n"
    "4. Fold in flour, baking powder and salt until just mixed.\n"
    "5. Bake 60-70 min until a skewer comes out clean. "
    "Cool 10 min in the tin, then on a rack.\n"
    "\n"
    "VARIATIONS\n"
    "- Chocolate swirl: fold in 100 g dark chocolate chips.\n"
    "- Spiced walnut: add 1 tsp cinnamon and 100 g chopped walnuts.\n"
    "\n"
    "TIPS\n"
    "- Moist crumb: use black-skinned bananas; underripe fruit bakes dry.\n"
    "- Even rise: beat butter and sugar the full 5 min; trapped air lifts it.\n"
    "- Banana flavour: mash bananas until almost liquid; "
    "riper fruit, louder flavour."
)

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main() -> None:
    """Write the entry text exactly, with no trailing newline."""
    text = TEXT
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (e.g. dev machine): same bytes.
        os.makedirs(os.path.dirname(LOCAL_FALLBACK), exist_ok=True)
        path = LOCAL_FALLBACK
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
