[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/lio01831/kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/lio01831/kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

Entry program for the make.fun bounty "Kitchen Perfumery: An
Inspired-by La Vie Est Belle Recipe". One short DIY perfume recipe
built only from the fragrance's public notes, every ingredient in
grams summing to 30.0 g, with mixing and maceration steps and a
patch-test safety note. An original inspired-by blend, not the
proprietary formula.

## What it does

`main.py` writes the recipe to `entry.txt` in the output directory.
No network, no randomness, no timestamps.

## How to run

```bash
python3 main.py
```

Requirements: **Python 3, standard library only**.

Output: `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Determinism

Fully deterministic: two runs produce byte-identical files,
including from a read-only copy run as an unprivileged user.
