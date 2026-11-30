"""High-Protein Ring: fluffy egg-white vanilla-bean donuts.

Writes the complete recipe for 1 kg of high-protein flour to
/output/entry.txt. Standard library only; no network, no secrets.
"""

import os

ENTRY = (
    "High-Protein Ring: fluffy egg-white vanilla-bean donuts. "
    "For 1 kg high-protein flour: 12 g instant yeast, 120 g caster sugar, "
    "15 g salt, 380 ml warm milk (35°C), 300 g egg whites, 100 g soft butter, "
    "1 vanilla bean, scraped. "
    "Mix flour, yeast, sugar and salt. Whisk milk, egg whites and vanilla seeds, "
    "pour in, mix to a shaggy dough, rest 10 minutes. "
    "Knead 12 minutes, add butter, knead 8 more minutes until smooth and stretchy. "
    "Cover and proof 60-75 minutes at 28°C until doubled. "
    "Roll 1.5 cm thick, cut 9 cm rings, proof 30-40 minutes until puffy. "
    "Fry at 170-175°C, 60-75 seconds a side, until deep golden; drain on a rack. "
    "Toppings: (1) vanilla glaze \u2014 150 g icing sugar, 3 tbsp milk, vanilla seeds; "
    "(2) cinnamon sugar \u2014 100 g sugar, 2 tsp cinnamon, tossed warm. "
    "Tips: keep oil at 170-175°C and fry 3 at a time, so they stay crisp, not greasy; "
    "proof until doubled and the poke test springs back slowly, so they rise fully; "
    "glaze while warm and cool on a rack, never stacked, so they stay soft."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
