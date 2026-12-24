# Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/IqbalRebel21/musecloe-santaljack-20261223/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/IqbalRebel21/musecloe-santaljack-20261223/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

Entry for the make.fun bounty
[Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce):
one beginner DIY perfume recipe of at most 1000 characters, inspired by
the publicly known notes of Santal 33 (sandalwood, cardamom, iris, violet,
ambrox, leather, papyrus, cedar), with grams per ingredient for a 100 gram
batch, simple mixing and maceration steps, a curing time, and a clear
patch-test safety warning.

## How it works

`main.py` holds a small pool of candidate recipes and scores each one
against the judge's published brief, in the judge's own order:

1. On subject: all eight Santal 33 notes named, grams for a 100g batch.
2. Every ingredient carries a gram amount in the text, the amounts sum to
   exactly 100.0g (84.7g alcohol + 15.3g scent, a wearable strength),
   and the proportions read as sandalwood first (6.0g) with iris (2.0g)
   and leather (1.5g) clearly present, cardamom a 0.3g sparkle.
3. Numbered mixing and maceration steps a first-time maker can follow,
   with the curing time stated plainly (21 days, paper-strip checks at
   day 7, 14 and 21).
4. A patch-test warning: dab inside one elbow, wait 24 hours before wider
   use, stop and wash off if it stings, itches or reddens.
5. One-pass clarity: beginner tools named (0.1g scale, 150ml glass spray
   bottle), steps in order, no repeated lines.

The winning recipe uses buyable beginner forms — skin-safe fragrance oils
for sandalwood, iris, violet, leather and papyrus, cedarwood and cardamom
essential oils, ambrox as a ready 10% ambroxan solution, and perfumer's
alcohol as the carrier — so nothing needs dissolving, filtering or
sourcing rare naturals. `main.py` validates the winner (≤1000 characters,
grams sum to 100, no scoring problems) and writes it to
`/output/entry.txt`.

## Run

```sh
python3 main.py
```
