import os

ENTRY = """Black Coffee First, 30.0g, 20% fragrance. Coffee:vanilla 3:2, bitterness first.
Weigh on 0.1g scale, base first: coffee CO2 1.8g (6%), vanilla absolute 1.2g (4%), cedarwood 0.7g, patchouli 0.4g. Heart: jasmine absolute 0.7g, orange blossom 0.5g. Top: pear accord 0.5g, pink pepper 0.2g. Fragrance 6.0g.
1) Warm absolutes in lukewarm water till pourable; swirl base 2 min till dissolved, add heart, then top.
2) Rest concentrate 48h dark, 18-22C. Add perfumer's alcohol 96% 24.0g in halves, shake 1 min each. Total exactly 30.0g (~30ml).
3) Macerate dark 14 days: shake daily days 1-7, then every 3 days; cure 7 days untouched. Strip-test day 7/14/21: black coffee first, florals behind, dry cedar-patchouli shadow.
4) Patch-test 1 spray inside elbow, wait 48h; stop if red/itchy. Flammable: no flame, eyes, broken skin, children. Label date/grams.
Fix next batch: too sweet, coffee 2.0g/vanilla 1.0g; harsh, cedar 0.5g, +7 days; flat, pear 0.6g/pink pepper 0.1g. Deep gourmand, never a cafe."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.count("\n") >= 1 and "coffee CO2 1.8g" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
