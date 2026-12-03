"""make.fun entry: u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6

Writes one recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: no network, no randomness, no clock.
"""

import os
from pathlib import Path

RECIPE = """Fridge-Raid Oat Fritters with Garlic Yogurt Dip

Serves 1 hungry student - 10 minutes - about 25 g protein

Ingredients
2 eggs
50 g rolled oats
80 g frozen peas and sweetcorn
100 g plain yogurt
1 small garlic clove, crushed
1 tbsp oil
1/4 tsp salt, 1/4 tsp black pepper, pinch of chilli flakes

Method
1. Heat a non-stick pan on medium. Tip in the frozen veg and stir 2 minutes, until the water steams off and the peas look bright. Tip into a bowl.
2. Beat the eggs into that bowl with the salt, pepper and chilli, stir in the oats, and leave 2 minutes so they swell and bind.
3. Stir the yogurt with the garlic and a pinch of salt.
4. Add the oil to the pan. Drop 4 flat spoonfuls of the mix, press each to 1 cm thick, and fry 3 minutes until deep golden underneath. Flip, press again, fry 2 minutes more.
5. Eat straight from the pan while the edges are crisp, dipping as you go.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
