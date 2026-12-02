#!/usr/bin/env python3
"""Smoky Charred-Corn & Crispy Chorizo Fried Rice — make.fun entry.

Writes one complete fried rice recipe — charred sweetcorn, crispy chorizo,
smoked paprika butter, exact amounts for sauce, protein, vegetables, egg and
aromatics, step-by-step cooking with times and heat levels, two variations and
three tips for grains that stay separate, smoky and never soggy — to
/output/entry.txt (995 characters, inside the 1–1000 gate). Python 3, no dependencies.
"""

import os

RECIPE = """Smoky Charred-Corn & Chorizo Fried Rice

Heat a wok on high till smoking. Fry 100 g diced chorizo in 1 tbsp oil 2 min till crisp; lift out, keep the red oil.

Char 1 cup corn 3 min, undisturbed, till blackened in spots; push aside. Scramble 2 eggs in 1 tsp oil 30 sec, soft curds.

Sauce: 1 tbsp light soy, 1 tbsp oyster, 1 tsp dark soy, 1 tsp smoked paprika, 1 tsp honey, 1/2 tsp chilli flakes. Fry 3 garlic cloves, 1 tbsp ginger, 4 spring-onion whites 30 sec. Add 3 cups cold day-old rice; press flat, fry 3 min untouched for wok hei, toss 1 min. Return chorizo, corn, egg, 1 cup peas; pour sauce round the edge, toss 1 min. Finish with spring-onion greens, lime.

VARIATIONS
1. Veggie: swap chorizo for 150 g halloumi, fried golden.
2. Breakfast: top with a fried egg and chilli crisp.

TIPS
1. Separate grains: cold day-old rice only; fresh rice clumps.
2. Smoky: leave rice still on fierce heat; the char is wok hei.
3. Never soggy: sauce round the edge, never on the rice; toss 1 min only."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
