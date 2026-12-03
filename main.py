"""Midnight Toast Recipe Contest entry.

Writes the winning toast recipe line to /output/entry.txt.
"""

import os

ENTRY = "The 2AM Soy-Butter Toast \u2014 Thick white bread, salted butter, soy sauce, a pinch of sugar, spring onion. Melt the butter, splash in soy and sugar until it bubbles and smells like a ramen shop at 2am, fry the bread in it, both sides gold. Scatter spring onion. Three minutes, tastes like a chef made it after closing."


def main():
    # Gate: the entry must stay within the contest's 1-600 char limit.
    assert 1 <= len(ENTRY) <= 600
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
