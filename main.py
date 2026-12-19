import os

ENTRY = """Two-pour 30 g spray: Maya's $118 Black Opium ran dry before her sister's wedding; this $9 batch rebuilds its public notes, not the brand formula.
Weigh: perfumer's alcohol 24.00 g; fragrance oils: vanilla 1.50 g, black coffee 1.20 g, jasmine 0.90 g, orange blossom 0.60 g, pear 0.60 g, patchouli 0.45 g, cedarwood 0.45 g, pink pepper 0.30 g (20% oils).
Pour 1: patchouli, cedarwood, vanilla and coffee into half the alcohol in a clean glass bottle; swirl 30 seconds. Pour 2: jasmine, orange blossom, pear, then pink pepper last so its sparkle survives; add remaining alcohol, swirl gently - hard shaking clouds the florals.
Cap, date-label, macerate 14 days in the dark: roll daily for 7 days, then leave alone; paper-sniff days 7 and 14, rest 48 hours before wearing. Coffee too loud? Next batch swap 0.15 g coffee for vanilla.
Patch-test one spray inside the elbow, wait 24 hours, stop if itching or redness; avoid eyes, broken skin, children and flame; obey each oil's IFRA skin limit."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
