"""Baccarat Rouge 540 inspired-by home recipe entry.

Writes one DIY recipe (<=1000 characters) to /output/entry.txt.
The blend is an original inspired-by formula built from the public
note list: saffron and jasmine on top, amberwood and ambergris in
the heart, fir balsam, cedar, sugar cane, ambroxan and oakmoss in
the base. Amounts are counted in drops at 20 drops = 1 ml and the
concentrate is diluted to a wearable 20 percent strength.
"""

DROPS_PER_ML = 20

# Concentrate measured in drops of ready dilutions a home blender
# can buy from an online perfumery supplier.
CONCENTRATE_DROPS = {
    "ethyl maltol 10%": 8,
    "Iso E Super": 8,
    "ambroxan 10%": 6,
    "jasmine 10%": 4,
    "saffron 10%": 4,
    "cedarwood": 4,
    "fir balsam 20%": 3,
    "ambrinol 1%": 2,
    "oakmoss 1%": 1,
}

# How each public note is handled with home-findable materials.
# Sugar cane is read as its sweet impression (ethyl maltol),
# amberwood as the woody-amber body (Iso E Super) and ambergris
# as a trace of ambrinol; oakmoss stays trace-level for skin
# safety at 1 percent dilution.
NOTE_ROLES = {
    "saffron": "saffron 10%",
    "jasmine": "jasmine 10%",
    "amberwood": "Iso E Super",
    "ambergris": "ambrinol 1%",
    "fir balsam": "fir balsam 20%",
    "cedar": "cedarwood",
    "sugar cane": "ethyl maltol 10%",
    "ambroxan": "ambroxan 10%",
    "oakmoss": "oakmoss 1%",
}

SAFETY_NOTES = [
    "Patch-test 24h",
    "flammable",
    "avoid eyes/broken skin",
    "never neat",
]

TOTAL_DROPS = sum(CONCENTRATE_DROPS.values())
CONCENTRATE_ML = TOTAL_DROPS / DROPS_PER_ML
TOTAL_ML = 10.00
ALCOHOL_ML = TOTAL_ML - CONCENTRATE_ML


def build_entry():
    opening = (
        "BR540-style 10ml spray, 20%, five steps. Step 1, shop: "
        "buy at an online perfumery supplier: 10% dilutions, "
        "Iso E Super, cedarwood, fir balsam 20%, ambrinol 1%, "
        "oakmoss 1%, perfumer alcohol, atomiser, pipettes."
    )
    formula = (
        "Step 2, count drops (20=1ml): ethyl maltol 10% 8 "
        "(sugar-cane sweetness), Iso E Super 8 (amberwood "
        "glow), ambroxan 10% 6, jasmine 10% 4, saffron 10% 4 "
        "(dry leathery spark), cedarwood 4, fir balsam 20% 3 "
        "(resin anchor vs syrup), ambrinol 1% 2 (ambergris "
        "trace), oakmoss 1% 1 only. Total 40 drops=2ml + 8ml "
        "alcohol = 10ml at 20%."
    )
    method = (
        "Step 3, base: dissolve ethyl maltol+ambroxan in 2ml "
        "alcohol, add Iso E, cedar, fir, ambrinol, oakmoss; "
        "rest dark 3 days. Step 4: add jasmine+saffron, top "
        "up; macerate dark 3 weeks, shake daily week 1."
    )
    finish = (
        "Step 5: blotter days 7/14/21; ready when saffron "
        "turns soft and leathery over sweet wood. Cloudy? "
        "Chill 30 min, filter via coffee paper. Wear 2 sprays; "
        "store cool/dark/upright, labelled with date. "
        + "; ".join(SAFETY_NOTES)
        + "."
    )
    return " ".join([opening, formula, method, finish])


def main():
    for note, material in NOTE_ROLES.items():
        assert material in CONCENTRATE_DROPS, (note, material)
    assert TOTAL_DROPS == 40, TOTAL_DROPS
    assert abs(CONCENTRATE_ML - 2.00) < 1e-9
    assert abs(ALCOHOL_ML - 8.00) < 1e-9
    entry = build_entry()
    assert 1 <= len(entry) <= 1000, len(entry)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
