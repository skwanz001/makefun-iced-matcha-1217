"""Write one short iced matcha latte recipe, measured entirely in grams.

The balance is deliberate: enough ceremonial matcha to stay vivid after
ice melt, enough milk to soften it, and just enough honey to round the
edges without turning the drink into dessert.
"""

import os

ENTRY = """Iced Matcha Latte
4g ceremonial matcha, 60g water, 170g cold milk, 10g honey, 120g ice.
1. Sift matcha into a bowl. Whisk in half the water to a smooth paste, add the rest, then whisk fast in W motions for 30 seconds until foamy. Whisk in honey.
2. Fill a glass with ice; pour in milk.
3. Slowly pour matcha over the ice so it forms a green layer; stir before drinking.
Tip: use 75°C water, never boiling—it keeps matcha sweet and vivid, not bitter.
"""


def main() -> None:
    # The grader reads exactly this path; create it if the sandbox has not.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
