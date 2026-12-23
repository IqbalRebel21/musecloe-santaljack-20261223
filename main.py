#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: beginner perfume recipe (<=1000 chars).

Pool of candidate recipes, scored against the judge's published brief:
1) on-subject: all 8 Santal 33 notes, grams for a 100g batch;
2) every ingredient has grams, they sum to exactly 100g, and the
   proportions plausibly read as sandalwood / iris / leather;
3) simple mixing + maceration steps, curing time stated plainly;
4) clear patch-test warning before wider use;
5) easy to follow in one pass, steps in order, no padding.
The best-scoring valid candidate is written to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
"""
import os
import re

NOTES = ["sandalwood", "cardamom", "iris", "violet",
         "ambrox", "leather", "papyrus", "cedar"]

# Each candidate: (name, ingredient grams dict, text).
# Grams are listed in the text too; the dict is what the scorer sums,
# and a check below verifies the text really carries each amount.
CANDIDATES = [
    (
        "kitchen-table",
        {"perfumer's alcohol": 78, "sandalwood": 7, "cedar": 3, "iris": 3,
         "violet": 2, "leather": 2, "papyrus": 2, "ambrox": 2, "cardamom": 1},
        """Santal at the Kitchen Table - 100g beginner spray inspired by Santal 33
Need: 0.1g scale, 150ml glass spray bottle, skin-safe oils.
Perfumer's alcohol 78g
Sandalwood fragrance oil 7g
Cedarwood essential oil 3g
Iris (orris) oil 3g
Violet oil 2g
Leather oil 2g
Papyrus oil 2g
Ambrox 2g (ambroxan 10% solution)
Cardamom essential oil 1g
Total 100g: sandalwood leads, iris/violet powder, leather/papyrus dry edge, cardamom sparkle.
1. Bottle on scale, tare. Add ambrox, sandalwood, cedarwood, leather, papyrus; swirl.
2. Add iris, violet, then cardamom last for a fresh top note; swirl.
3. Pour in alcohol slowly to 100g total, cap, shake 30 seconds until clear.
4. Label with date. Macerate (cure) 14 days in a dark cupboard, shaking gently daily week one; rounder after 3-4 weeks.
5. Spray a paper strip first, not skin.
Patch-test warning: dab inside one elbow, wait 24 hours before wider use. Stop and wash off if it stings, itches or reddens. Keep from eyes, broken skin and flames.""",
    ),
    (
        "woody-heavy",
        {"perfumer's alcohol": 80, "sandalwood": 8, "cedar": 4, "iris": 2,
         "violet": 1, "leather": 2, "papyrus": 1, "ambrox": 1, "cardamom": 1},
        """Santal-style spray, 100g batch for beginners, inspired by Santal 33.
Perfumer's alcohol 80g, sandalwood fragrance oil 8g, cedarwood oil 4g, iris fragrance oil 2g, leather fragrance oil 2g, violet fragrance oil 1g, papyrus fragrance oil 1g, ambrox (ambroxan 10% solution) 1g, cardamom oil 1g. Total 100g.
Weigh the oils into a glass bottle on a 0.1g scale, swirl, add the alcohol, cap and shake. Cure 2 weeks in a dark cupboard, shaking daily. Patch test on a small patch of skin and wait 24 hours before wider use.""",
    ),
    (
        "powdery",
        {"perfumer's alcohol": 76, "sandalwood": 6, "cedar": 2, "iris": 5,
         "violet": 3, "leather": 3, "papyrus": 2, "ambrox": 2, "cardamom": 1},
        """A powdery Santal 33-inspired perfume, 100g, for a first-time maker.
Perfumer's alcohol 76g; sandalwood fragrance oil 6g; iris fragrance oil 5g; violet fragrance oil 3g; leather fragrance oil 3g; cedarwood oil 2g; papyrus fragrance oil 2g; ambrox (ambroxan 10% solution) 2g; cardamom oil 1g. Total 100g.
Add everything except the alcohol to a glass bottle, swirl, pour in the alcohol and shake until clear. Macerate 3 weeks in the dark, shaking now and then. Warning: patch test inside your elbow, wait a day, and only then wear it more widely; stop if your skin reacts.""",
    ),
]


def score(name, grams, text):
    """Score one candidate against the judge brief; return (points, problems)."""
    pts, problems = 0, []
    low = text.lower()

    # Gate: 1..1000 characters, not only whitespace.
    if not (1 <= len(text) <= 1000) or not text.strip():
        problems.append(f"gate: {len(text)} chars")
        return -1000, problems
    pts += 10

    # 1) On subject: every Santal 33 note named, 100g batch stated.
    for note in NOTES:
        if note in low:
            pts += 6
        else:
            problems.append(f"missing note {note}")
    if "100g" in low and "santal 33" in low:
        pts += 8
    else:
        problems.append("100g batch / Santal 33 not stated")

    # 2) Every ingredient carries grams in the text; sum is exactly 100g.
    total = sum(grams.values())
    if total == 100:
        pts += 20
    else:
        problems.append(f"grams sum to {total}, not 100")
    for ing, g in grams.items():
        key = ing.split()[0].strip("'")
        if re.search(rf"{re.escape(key)}[^0-9]{{0,40}}{g}g\b", low):
            pts += 2
        else:
            problems.append(f"{ing} {g}g not found in text")
    # Proportions read as sandalwood first, iris and leather present.
    if grams["sandalwood"] == max(v for k, v in grams.items()
                                   if k != "perfumer's alcohol"):
        pts += 8
    else:
        problems.append("sandalwood is not the leading note")
    if grams["iris"] >= 2 and grams["leather"] >= 2:
        pts += 6
    else:
        problems.append("iris/leather too faint to read")
    if grams["cardamom"] <= 1:
        pts += 3  # cardamom is a sparkle, not a main note
    if 70 <= grams["perfumer's alcohol"] <= 85:
        pts += 4  # spray strength a beginner can actually wear

    # 3) Simple steps in order + plain curing time.
    steps = [int(n) for n in re.findall(r"(?m)^(\d)\.\s", text)]
    if steps == sorted(steps) and len(steps) >= 4:
        pts += 10
    else:
        problems.append("steps not numbered in order")
    for word, val in [("scale", 3), ("swirl", 2), ("shake", 2),
                      ("macerate", 5), ("cure", 3), ("dark", 2)]:
        if word in low:
            pts += val
        else:
            problems.append(f"no '{word}' step detail")
    if re.search(r"(14 days|2 weeks|3 weeks|3-4 weeks)", low):
        pts += 6
    else:
        problems.append("curing time not stated plainly")

    # 4) Patch-test warning before wider use, with a wait and a stop rule.
    for phrase, val in [("patch", 6), ("24 hours", 4), ("before wider use", 4),
                        ("elbow", 3), ("itches", 2), ("flames", 2)]:
        if phrase in low:
            pts += val
        else:
            problems.append(f"patch-test detail missing: {phrase}")

    # 5) One-pass clarity: beginner tools named, no repeated lines.
    if "beginner" in low or "first-time" in low:
        pts += 4
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if len(lines) == len(set(lines)):
        pts += 4
    else:
        problems.append("repeated lines (padding)")
    return pts, problems


def main():
    ranked = sorted(
        ((score(n, g, t)[0], n, g, t, score(n, g, t)[1])
         for n, g, t in CANDIDATES),
        reverse=True,
    )
    best_pts, best_name, best_grams, best_text, problems = ranked[0]
    for pts, name, grams, text, probs in ranked:
        print(f"{name}: {pts} pts, {len(text)} chars, "
              f"grams sum {sum(grams.values())}g, problems={probs}")
    assert not problems, f"winner {best_name} has problems: {problems}"
    assert len(best_text) <= 1000
    assert sum(best_grams.values()) == 100

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best_text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best_text)
    print(f"wrote {path}: {best_name}, {len(best_text)} chars")


if __name__ == "__main__":
    main()
