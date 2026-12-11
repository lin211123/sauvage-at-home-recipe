#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe entry.

Writes one short DIY recipe that recreates the Dior Sauvage scent at
home from its public notes: Calabrian bergamot on top; Sichuan pepper,
lavender and star anise in the heart; ambroxan and vanilla at the base.
Includes measurable proportions, mixing order, maceration and dilution
steps with timings and final concentration, plus safety notes.
"""

import os

RECIPE = (
    "SAUVAGE AT HOME - inspired-by eau de toilette, 30 ml.\n"
    "\n"
    "Concentrate (6 ml): in a small amber glass bottle combine 12 drops "
    "Calabrian bergamot oil, 4 drops Sichuan pepper CO2 extract, 8 drops "
    "lavender oil, 3 drops star anise oil, 2 drops ambroxan (10% dilution) "
    "and 6 drops vanilla absolute (10% dilution). Add top notes first, "
    "heart next, base last, and swirl gently.\n"
    "\n"
    "Macerate: seal and rest the concentrate in a cool dark cupboard for "
    "14 days, swirling once a day so the base notes fully dissolve.\n"
    "\n"
    "Dilute: add 24 ml perfumer's alcohol (190 proof) to reach 20% "
    "fragrance concentration, eau de toilette strength. Rest 48 hours so "
    "the scent rounds out, then filter through a coffee filter if cloudy.\n"
    "\n"
    "Safety: patch-test one drop on your inner arm and wait 24 hours "
    "before wearing. Alcohol is highly flammable - blend away from flames "
    "in a ventilated room. Keep the bottle sealed, upright and out of "
    "sunlight; do not use on broken skin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
