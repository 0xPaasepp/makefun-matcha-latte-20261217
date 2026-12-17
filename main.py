"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt."""

import os

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold whole milk, 10g sugar, 100g ice.
1. Sift matcha into a bowl. Stir sugar into the water at 75°C until dissolved.
2. Pour over matcha and whisk in a fast M shape for 30 seconds, until smooth, frothy and lump-free.
3. Put ice in a glass, pour in milk, then pour matcha slowly over the ice so it layers on top.
4. Stir once and drink.
Tip: 75°C, never boiling—hotter water turns ceremonial matcha bitter.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
