import os

ENTRY = """Lemon-Vanilla Pillow Donuts (12)
Dough: 400g bread flour, 40g sugar, 6g instant yeast, 5g fine salt, 1/4 tsp nutmeg, zest of 1 lemon, 200g whole milk at 40°C/104°F, 1 egg (50g), 2 tsp vanilla, 40g soft unsalted butter; ~1L neutral oil to fry.
1. Whisk dry ingredients and zest. Add milk, egg, vanilla; mix shaggy, rest 10 min. Knead in butter gradually, then 8-10 min till smooth and elastic (thin windowpane), tacky not sticky.
2. Cover; rise 60-75 min at ~24°C till doubled. Roll 1.5cm thick on flour; cut 8cm rings, 3cm holes (re-roll scraps once). On floured parchment squares, cover, proof 30-40 min till puffy; fingertip dent springs back slowly.
3. Heat 5cm oil to 175°C/350°F. Lower 3 in on parchment, pull paper out; fry 60-90 sec/side till deep golden with pale ring, holding oil at 170-180°C. Drain on rack 2 min.
Glaze: whisk 150g icing sugar, 20g milk, 15g lemon juice, 10g honey, 1g salt, 1 tsp zest till thick-pourable. Dip warm tops, drip off excess, set 10 min. Eat within 4 hours."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
