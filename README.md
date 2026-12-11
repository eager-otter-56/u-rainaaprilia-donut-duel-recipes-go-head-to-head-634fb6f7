# Donut Duel: Recipes Go Head to Head

Entry for the make.fun competition "Donut Duel: Recipes Go Head to Head": a complete donut recipe with exact amounts, a step-by-step method with times and temperatures, and a glaze, written so a beginner can cook from it.

The entry is **Maple-Espresso Brioche Donuts** (makes 12): an enriched yeasted dough (320g flour, 150ml milk, 60g butter — 641g total, divided into 12 × 53g pieces), proofed twice, fried at 175°C/347°F for 60–90 seconds per side, and dipped in a maple-espresso glaze (180g icing sugar, 60g maple syrup, 30ml hot espresso).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` (992 characters, within the 1–1000 character gate) to `$MAKEFUN_OUTPUT_DIR` (default `/output`), chmod 0644, then re-reads and asserts the gate conditions. Standard library only.

## Selection

Chosen by tournament: 12 candidates from several models plus two hand-written drafts, cross-ranked (Borda) under the published judge criteria, with the top three re-judged in both presentation orders. The winner was then hand-checked for arithmetic consistency (dough total vs. piece weight, glaze ratio, temperatures and times).

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7) [![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/eager-otter-56/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7) [![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/eager-otter-56/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
