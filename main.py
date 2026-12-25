# SPDX-License-Identifier: 0BSD
"""Write the Santal 33-inspired kitchen perfume recipe to /output/entry.txt.

Intent: sandalwood leads, cedar and papyrus dry it out, iris powders the
heart, and cardamom, violet and leather stay as 10% accents a beginner
can weigh on a 0.1g scale; grams sum to exactly 100.
"""

import os

ENTRY = """Santal 33 at the kitchen table: a beginner blend from its notes, not the original. Makes 100g, ~13% perfume.
Weigh on a 0.1g scale into an amber bottle, taring between additions:
84g perfumer's alcohol (95%)
6g sandalwood oil, the creamy lead
3g cedarwood oil, dry wood beneath
1.5g ambroxan
1.2g orris (iris) butter, powdery heart
0.8g papyrus (cypriol) oil
1.5g cardamom, 1g violet leaf, 1g leather accord, each 10% dilution (1 part oil : 9 alcohol; all three shout if neat)
Total: 84+6+3+1.5+1.2+0.8+1.5+1+1 = 100g.
Mix: alcohol first, then ambroxan and orris; stand bottle in warm, not hot, water 10 minutes, shaking till dissolved. Add sandalwood, cedarwood, papyrus, then cardamom, violet, leather last. Cap, shake 30 seconds.
Macerate 14 days cool and dark, shaking daily in week one. Cure 7 more days untouched; coffee-filter if cloudy, then bottle.
Patch test first: one spray inside the elbow, wait 24 hours; do not wear if red or itchy. Keep off eyes/broken skin, away from flame."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
