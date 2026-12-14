#!/usr/bin/env python3
"""Write an original inspired-by perfume recipe to /output/entry.txt."""
import os

TEXT = """Mademoiselle at Dawn - original inspired-by blend (not the commercial formula)

Makes 30 ml spray; need glass bottle, funnel, pipettes.
Base: 24 ml perfumer's alcohol (or 190-proof grain alcohol)
Top: 18 drops FCF bergamot, 14 drops sweet orange
Heart: 10 drops May rose, 8 drops jasmine, 4 drops cosmetic lychee fragrance oil
Base notes: 5 drops patchouli, 3 drops vetiver, 6 drops vanilla, 6 drops cosmetic white musk fragrance oil

1. Add alcohol.
2. Add base, heart, then top notes; swirl after each layer.
3. Cap, label, rest 7 days in the dark, shaking daily.
4. Blotter-test, then patch-test skin; wait a day before wearing.

Citrus sparkles, rose-jasmine-lychee blooms, patchouli-vetiver-vanilla-musk warms the trail. Keep from eyes, broken skin, children, flames; stop if irritated.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
