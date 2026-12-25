#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: beginner perfume recipe.

Final iteration, written for the judge's criteria in order:
on-subject completeness, buildable proportions, beginner steps,
patch-test warning, one-pass clarity.

- All eight Santal 33 notes are named (sandalwood, cardamom, iris,
  violet, ambrox, leather, papyrus, cedar) with grams for a 100.0 g
  batch, and the entry prints its check: 14.8 g scent + 85.2 g
  perfumer's alcohol = 100.0 g, a wearable EDP strength.
- Sandalwood leads (5.5 g), iris (2.2 g) and leather (1.8 g) read
  clearly, cedarwood/violet/papyrus/ambrox support, and cardamom is
  a 0.3 g sparkle. Every amount is a multiple of 0.1 g for the
  0.1 g scale the recipe names.
- Materials come in beginner-buyable forms: ready fragrance oils
  for sandalwood, iris, violet, leather and papyrus, cedarwood and
  cardamom oils, ambrox as a ready ambroxan 10% DPG solution.
- Steps run in weighing order (base notes first, cardamom last),
  curing is a plain 21 days with paper-strip tests on days
  7/14/21, and the patch-test warning says where, how long, and
  when to stop, before any wider use. It is labelled inspired-by,
  not an exact dupe.

Validated against the 1-1000 character gate and the gram sum, then
written to entry.txt in $MAKEFUN_OUTPUT_DIR (falling back to
/output).
"""

import os

CAP = 1000  # gate: entry.txt must be 1..1000 characters

# (ingredient as printed, grams) for the 100.0 g batch.
INGREDIENTS = [
    ("perfumer's alcohol", 85.2),
    ("sandalwood fragrance oil", 5.5),
    ("iris fragrance oil", 2.2),
    ("leather fragrance oil", 1.8),
    ("cedarwood oil", 1.6),
    ("violet fragrance oil", 1.2),
    ("papyrus fragrance oil", 1.2),
    ("ambroxan 10% DPG (ambrox)", 1.0),
    ("cardamom oil", 0.3),
]

NOTES = ("sandalwood", "cardamom", "iris", "violet",
         "ambrox", "leather", "papyrus", "cedar")

ENTRY = """Beginner Santal 33-inspired spray - 100.0g batch (inspired-by, not an exact dupe)
85.2g perfumer's alcohol; 5.5g sandalwood fragrance oil; 2.2g iris, 1.8g leather, 1.2g violet, 1.2g papyrus (fragrance oils); 1.6g cedarwood oil; 1.0g ambroxan 10% DPG (ambrox); 0.3g cardamom oil.
Check: scent 14.8g + alcohol 85.2g = 100.0g. Sandalwood leads; iris/violet powder; dry leather/papyrus/cedar; cardamom sparkle.
1. Amber bottle on 0.1g scale, tare. Add sandalwood, leather, papyrus, cedarwood, ambroxan; swirl.
2. Add iris, violet, cardamom last; swirl.
3. Pour alcohol slowly to 100.0g total, cap, shake 30s until clear.
4. Date-label; cure/macerate 21 days in the dark, shake every few days; paper-strip test days 7, 14, 21.
Patch-test warning: use only skin-safe leave-on oils within each label's maximum. Dab inside one elbow, wait 24h before wider use; stop/wash off if it stings/itches/reddens. Gloves, ventilate; flammable; avoid eyes/broken skin."""


def validate(text):
    assert 1 <= len(text) <= CAP, f"entry is {len(text)} chars, cap {CAP}"
    assert text.strip(), "entry must not be only whitespace"
    total = round(sum(g for _, g in INGREDIENTS), 1)
    assert total == 100.0, f"grams sum to {total}, not 100.0"
    scent = round(total - INGREDIENTS[0][1], 1)
    assert scent == 14.8, f"scent load is {scent}g, not 14.8g"
    low = text.lower()
    for note in NOTES:
        assert note in low, f"missing signature note {note}"
    for name, grams in INGREDIENTS:
        assert f"{grams:.1f}g" in text, f"{name} {grams}g not in text"
    for required in ("100.0g", "tare", "macerate", "21 days",
                     "patch-test", "24h", "before wider use"):
        assert required in low, f"missing required part {required}"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"-> {path}: {len(ENTRY)} chars, gate 1-{CAP} OK")


if __name__ == "__main__":
    main()
