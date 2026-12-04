"""Fridge Raid Breakfast: The Crispy Oatcake Melt.

Writes one complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The recipe is
a fixed string: same input, same output, no network, no randomness.
"""

import os

RECIPE = """The Crispy Oatcake Melt
Serves 1, 10 minutes, one pan.

Ingredients:
- 40g oats
- 1 egg
- 100ml milk
- 30g cheddar, grated
- 80g frozen spinach
- 1 tsp butter or oil
- Salt, pepper, chilli flakes

Steps:
1. Beat the egg with the milk, then stir in the oats and a pinch of salt. Leave 1 minute to thicken.
2. Melt the butter in a small pan over medium heat. Pour in the oat mix and spread it flat.
3. Cook 3 minutes until the edges set. Scatter the spinach and cheddar over one half.
4. Fold in half, press gently, and cook 2 more minutes until the cheese melts and the outside is crisp. If it breaks, call it a scramble, it still tastes the same.
5. Slide onto a plate, season with pepper and chilli flakes, and eat hot.

About 23g protein per serving.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
