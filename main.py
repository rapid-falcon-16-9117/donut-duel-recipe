"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein (bread)
flour to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS \u2014 pillowy crumb, crisp gold crust, never greasy. Makes 24.
DOUGH: 1000 g bread flour, 12 g instant yeast, 100 g sugar, 2 eggs (100 g), 450 ml warm milk (38\u00b0C), 80 g butter, 18 g salt. 55% hydration.
1. Mix flour and milk; rest 30 min (autolyse). Add yeast, sugar, eggs, salt; knead 10 min. If dough fights back, rest 10 min, then knead 5 min with butter (windowpane).
2. Cover; rise 60-90 min at 26\u00b0C until doubled.
3. Roll 1.5 cm; cut 24 rings. Rise 30-40 min until puffy \u2014 poke: dent springs back slowly.
4. Fry at 175\u00b0C, 75 seconds a side, 3-4 at a time, until deep gold; drain on a rack.
TOPPINGS: (1) Vanilla-bean glaze: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm. (2) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon; toss in butter, then sugar.
TIPS: (1) Hold 175\u00b0C oil: hotter browns outside raw inside; cooler soaks grease. (2) Don't over-proof: puffy, not wobbly, or they collapse and drink oil. (3) Cool on a rack: paper traps steam, soggy bottoms."""


def main() -> None:
    # Gate self-check (competition.yaml): entry.txt must be UTF-8 text
    # of 1 to 1000 characters, not only white space.
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"RECIPE is {len(RECIPE)} characters; gate needs 1-1000")
    if not RECIPE.strip():
        raise SystemExit("RECIPE is only white space; gate needs real text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise SystemExit("entry.txt does not match RECIPE after writing")
    print(f"Wrote {path} ({len(RECIPE)} characters, gate OK)")


if __name__ == "__main__":
    main()
