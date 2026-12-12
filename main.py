import os

RECIPE = """Brown-Butter Brioche Donuts (12) - I stake my name on these
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 2g nutmeg, 240g warm milk (38C/100F), 2 eggs (100g), 80g soft butter.
Whisk dry; add milk/eggs, knead 5 min. Add butter in 3 additions; knead 8-10 min to a glossy, elastic windowpane. Rise covered 60-75 min at 24C/75F till doubled; chill 30 min.
Roll 12mm thick. Cut 8cm rounds, 3cm holes; reroll scraps once. On parchment squares, proof 30-40 min till puffy; a fingertip dent springs back slowly.
Heat 1.5L neutral oil to 175C/350F, hold 170-180C. Fry 3 at a time, 60-75 sec/side, deep golden, pale equator ring. Drain on rack 2 min.
Glaze: brown 60g butter till nutty; whisk hot into 250g sifted icing sugar, 45g warm milk, 5g vanilla, 2g salt, 2g lemon zest, till it ribbons. Dip warm tops once only, set 10 min.
Pro tip: fry one hole first; browning under 45 sec means cool the oil. Cold dough, steady oil, warm glaze: crisp shell, cloud centre. Eat within 2 hours."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
