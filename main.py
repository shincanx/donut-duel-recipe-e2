import os

ENTRY = """Pandan Gula Melaka Bomboloni (12)
Dough: 300g bread flour, 40g sugar, 5g salt, 7g instant yeast, 150ml pandan milk (6 leaves blended in, strained, 35C), 1 egg, 40g butter.
Filling: 120g gula melaka, 120ml coconut milk, 1/4 tsp salt, 1 tsp cornflour + 1 tbsp water. Coat: 60g toasted coconut, 2 tbsp icing sugar.
1. Mix dough but butter; knead 5 min, add butter, knead 5 min till smooth/stretchy. Cover, rise 60 min, doubled.
2. Simmer filling 6-8 min till thick ribbons; add slurry, cook 1 min, cool—it must mound, not pour.
3. Shape 12x50g balls seam-down, floured tray; proof 30 min till puffy (dent springs back slowly).
4. Fry in 5cm oil at 170C, 3-4, 2 min/side; drain 2 min.
5. Poke a hole, pipe 15g filling till heavy, roll in coconut sugar. Warm: pillowy green crumb, molten smoky centre.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
