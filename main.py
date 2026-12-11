import os

RECIPE = """Classic Fried Yeast Donuts (makes 12)

Dough: 250 g plain flour, 7 g instant yeast, 40 g caster sugar, 120 ml warm milk (40°C), 1 large egg, 30 g soft butter, 1 tsp vanilla extract, 1/2 tsp fine salt.

1. Stir the yeast and sugar into the warm milk; rest 5 minutes until foamy.
2. Mix in the flour, egg, vanilla and salt, then knead in the butter. Knead 8 minutes until smooth and elastic.
3. Cover and rise 1 hour in a warm place until doubled in size.
4. Roll the dough to 1 cm thick, cut 8 cm rings with a 2.5 cm hole, and rise 30 minutes until puffy.
5. Heat 5 cm of oil in a deep pan to 175°C. Fry 60-90 seconds per side until deep golden and cooked through. Drain on paper towels.
6. Glaze: whisk 100 g icing sugar, 2 tbsp milk and 1 tsp vanilla until smooth. Dip each warm donut, then let set 10 minutes before serving."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote /output/entry.txt: {len(RECIPE)} characters")
