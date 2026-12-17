"""Midnight pantry rescue recipe card: writes the card to /output/entry.txt."""

import os

CARD = """2AM PEANUT-CHILI NOODLES - 8 min, 1 pan, no chopping, serves 1
Sauce ratio 6:3:2:1 = peanut:soy:acid:sweet.
Need: 100g spaghetti or instant noodles; 2 tbsp peanut butter;
1 tbsp soy sauce; 2 tsp rice vinegar or lemon juice; 1 tsp sugar
or honey; 1-2 tsp chili crisp/flakes; 1/2 tsp garlic powder;
80g frozen peas; salt.
1. Boil noodles in well-salted water, packet time minus 1 min.
   Peas in for the last 60 seconds.
2. Meanwhile whisk everything else in your eating bowl.
   Stiff paste? Correct. Do not add water yet.
3. Scoop out 120ml (1/2 cup) noodle water, then drain.
4. Noodles and peas into the bowl + 60ml (4 tbsp) noodle water.
   Toss hard 30 seconds; splash in more until glossy, not soupy.
5. Taste: vinegar if flat, chili if sleepy. Eat now.
Pro tip: never fix thick sauce with oil. Starchy noodle water is
the emulsifier - a spoon at a time, keep tossing, and in 30
seconds paste turns to silk."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
print(f"{len(CARD)} chars")
