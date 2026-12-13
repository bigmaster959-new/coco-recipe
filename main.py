"""The Coco Mademoiselle Copycat Perfume Recipe.

Writes one short, original, inspired-by home perfume recipe to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Design notes, from drafting against the public note pyramid:
- The gate allows only 800 characters, so every line has to earn its
  place: exact drops for a beginner, no shopping essay, no filler.
- Citrus must sparkle first, so orange and bergamot get the largest
  share; rose and jasmine carry the heart; patchouli, vetiver,
  vanilla and white musk stay small so the dry-down is warm and clean
  rather than heavy or muddy.
- Lychee and white musk have no true essential oil, so the recipe
  honestly calls for cosmetic fragrance oils for those two notes.
- Bergamot can be phototoxic, so the recipe specifies FCF
  (furanocoumarin-free) bergamot and still asks for a patch test.
"""

import os
import sys

RECIPE = """Morning in Paris (inspired-by) - 10 ml eau de parfum (~20% oils)

Need: 10 ml glass spray bottle, 8 ml perfumer's alcohol (or 190-proof vodka), dropper, 40 drops oils:

Top: 10 drops Sicilian orange, 8 bergamot FCF.
Heart: 5 May rose, 4 jasmine, 3 lychee fragrance oil.
Base: 2 patchouli, 2 vetiver, 2 vanilla, 4 white-musk fragrance oil.

1. Add base oils first, then heart, then top.
2. Add alcohol, cap, shake gently 30 seconds.
3. Rest 2 weeks dark, shaking every few days; citrus softens, rose blooms. Cloudy? Chill overnight, coffee-filter.
4. Spray a wrist: bright citrus, rose-jasmine-lychee glow, clean patchouli-vetiver-vanilla-musk. Too sharp? +2 musk, rest 3 days.

Safety: patch-test; stop if irritated. Avoid broken skin, eyes, flames, sun on sprayed skin."""

MAX_CHARS = 800
REQUIRED_NOTES = (
    "orange", "bergamot", "rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white-musk",
)


def check(text):
    """Validate the recipe against the competition gate and brief."""
    if not text.strip():
        raise ValueError("recipe must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "recipe is %d characters, limit is %d" % (len(text), MAX_CHARS)
        )
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError("recipe is missing notes: %s" % ", ".join(missing))
    text.encode("utf-8")


def destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    check(RECIPE)
    out_path = destination()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    os.chmod(out_path, 0o644)
    with open(out_path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != RECIPE:
        raise ValueError("saved recipe does not match the intended recipe")
    check(saved)
    print("wrote %s (%d characters, UTF-8)" % (out_path, len(saved)))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as error:
        print("validation failed: %s" % error, file=sys.stderr)
        sys.exit(1)
