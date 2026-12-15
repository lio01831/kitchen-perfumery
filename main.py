#!/usr/bin/env python3
"""Kitchen Perfumery: La Vie Est Belle-inspired recipe -- make.fun entry.

Pure Python 3 standard library only (os). No network, no randomness,
no timestamps: two runs produce byte-identical output.

Run:  python3 main.py
Out:  /output/entry.txt  (MAKEFUN_OUTPUT_DIR/entry.txt)

One short DIY perfume recipe (<=800 characters) inspired only by the
public notes of La Vie Est Belle -- blackcurrant/pear top, iris/
jasmine/orange-blossom heart, praline/vanilla/patchouli/tonka base.
Every ingredient in grams, amounts summing to a mixable 30 g blend,
simple mixing + maceration steps, one patch-test safety note last.
An original inspired-by blend, not the proprietary formula.
"""

import os

RECIPE = (
    "Sweet Life, Kitchen Version (30 g spray, inspired by the public "
    "notes of La Vie Est Belle)\n"
    "Base: vanilla absolute 3.0 g, tonka bean absolute 1.5 g, "
    "patchouli oil 1.0 g, praline accord 2.0 g.\n"
    "Heart: iris butter 1.5 g, jasmine absolute 1.0 g, orange "
    "blossom absolute 0.5 g.\n"
    "Top: blackcurrant bud absolute 0.5 g, pear accord 1.0 g.\n"
    "Carrier: perfumer's alcohol 18.0 g. Total 30.0 g.\n"
    "Steps: 1) Weigh base into a clean glass bottle, swirl until "
    "dissolved. 2) Add heart, then top, swirling 30 seconds each. "
    "3) Add alcohol, cap, shake gently. 4) Macerate in a cool dark "
    "cupboard 14 days, shaking once daily; rest 2 more days, then "
    "decant into a spray bottle, leaving any sediment behind.\n"
    "Safety: patch-test one spray on your inner elbow and wait 24 "
    "hours before wearing; stop if it itches or reddens."
)

# The sealed scorer refuses entries outside 1-800 characters.
assert 1 <= len(RECIPE) <= 800, "recipe must be 1-800 chars, got %d" % len(RECIPE)
# Ingredient grams must sum to the stated 30.0 g total.
assert 3.0 + 1.5 + 1.0 + 2.0 + 1.5 + 1.0 + 0.5 + 0.5 + 1.0 + 18.0 == 30.0


def main():
    # Write only to the grader's output directory, never beside this
    # file: the repository is read-only on the grading machine.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(RECIPE)
    print("wrote %s (%d characters)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
