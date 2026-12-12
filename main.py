#!/usr/bin/env python3
"""Print a three-ingredient home recipe that tastes expensive.

The trick is not a rare shopping list. It is concentration, rendered fat,
a glossy lacquer applied at the last moment, proper resting, and plating
with restraint. The program is deterministic and uses only the standard
library: no network, randomness, clock, or input.
"""

TITLE = "Miso-Honey Lacquered Chicken, Crisp Skin"
TAGLINE = "Three ingredients. Restaurant gloss, from a home pan."
SERVES = "2"
TOTAL_TIME = "35 minutes, plus 20 minutes marinating"

# Exactly three purchased ingredients. Miso carries the salt and umami,
# honey carries the caramel shine, and the chicken skin supplies its own
# cooking fat, so no oil, stock, herbs, or garnish are smuggled in.
INGREDIENTS = [
    ("4 skin-on, bone-in chicken thighs", "about 800 g total; choose even sizes"),
    ("3 tablespoons white miso paste", "54 g; the seasoning and the sauce base"),
    ("2 tablespoons runny honey", "42 g; split into marinade and final lacquer"),
]

WHY_IT_TASTES_EXPENSIVE = [
    "Rendered skin: slow, dry heat turns cheap thigh skin into a crisp,",
    "  golden sheet and leaves flavourful fat in the pan.",
    "Umami plus caramel: miso gives fermented depth, honey gives the",
    "  dark, mirror-like sweetness people associate with a chef's glaze.",
    "Contrast on the plate: crisp skin, juicy meat, warm sauce, and",
    "  empty space. Restraint reads as luxury more than extra garnish.",
]

METHOD = [
    (
        "Marinate thinly (20 minutes)",
        [
            "Stir the miso with 1 tablespoon of the honey into a smooth paste.",
            "Pat the chicken very dry. Spread the paste over the flesh side",
            "and edges only, keeping the skin clean and dry; wet skin steams",
            "instead of crisping. Leave at room temperature for 20 minutes.",
        ],
    ),
    (
        "Render the skin (12-15 minutes)",
        [
            "Place the thighs skin-side down in a cold, dry, heavy pan.",
            "Set over medium-low heat and do not move them. Starting cold",
            "melts the fat gradually, so the skin fries in its own fat and",
            "releases cleanly. Press gently once with a spatula at minute 5",
            "for even contact. Cook until the skin is deep gold and crisp",
            "at the edges, 12-15 minutes.",
        ],
    ),
    (
        "Finish the flesh (5-7 minutes)",
        [
            "Turn the thighs over and cook 5-7 minutes more, until the",
            "thickest part reaches 74 C / 165 F. Spoon off all but about",
            "1 tablespoon of pan fat. Move the chicken to a warm plate,",
            "skin-side up, and rest for 8 minutes; the juices settle and",
            "the skin stays crisp because it never sits in sauce.",
        ],
    ),
    (
        "Make the lacquer (2 minutes)",
        [
            "Return the pan to low heat. Add the remaining 1 tablespoon",
            "honey and any resting juices. Swirl for 60-90 seconds until",
            "it foams, darkens one shade, and coats the back of a spoon.",
            "Take it off the heat the moment it looks like warm varnish:",
            "honey scorches fast, and bitter is the opposite of expensive.",
        ],
    ),
    (
        "Glaze, do not drown (1 minute)",
        [
            "Brush or spoon a thin layer of lacquer over the flesh side",
            "and edges of each thigh, leaving most of the crisp skin bare.",
            "Wait 30 seconds and add a second thin coat. Two sheer coats",
            "shine like a restaurant glaze; one thick coat tastes merely",
            "sweet and softens the skin.",
        ],
    ),
]

PLATING = [
    "Warm two plain plates. A warm plate keeps the lacquer glossy",
    "and signals intention before the first bite.",
    "Pull the meat from two thighs, slice it thickly, and fan the",
    "slices in a slight arc. Lay one piece of crisp skin on top of",
    "each fan like a shard, skin facing up.",
    "Drag one spoon of lacquer across the empty side of the plate,",
    "then add three small dots beside it. Serve the remaining thighs",
    "whole at the table for seconds.",
    "Eat a slice with skin, meat, and lacquer in the same bite:",
    "crisp, juicy, salty-sweet, and glossy is the whole effect.",
]

NOTES = [
    "No extra salt: miso seasons the meat and the sauce.",
    "If the skin sticks, wait another minute; it releases when crisp.",
    "Leftovers: re-crisp skin-side down in a dry pan for 3 minutes,",
    "then brush with a teaspoon of warmed honey.",
]


def rule(char="="):
    return char * 64


def section(heading, lines):
    print()
    print(heading)
    print(rule("-"))
    for line in lines:
        print(line)


def main():
    print(rule())
    print(TITLE)
    print(TAGLINE)
    print(f"Serves {SERVES}  |  {TOTAL_TIME}  |  Ingredients: 3")
    print(rule())

    section(
        "INGREDIENTS",
        [f"  {i}. {name} - {note}" for i, (name, note) in enumerate(INGREDIENTS, 1)],
    )
    section("WHY IT TASTES EXPENSIVE", WHY_IT_TASTES_EXPENSIVE)

    print()
    print("METHOD")
    print(rule("-"))
    for number, (heading, lines) in enumerate(METHOD, 1):
        print(f"{number}. {heading}")
        for line in lines:
            print(f"   {line}")

    section("PLATING, THE FINISHING TOUCH", PLATING)
    section("NOTES", NOTES)
    print()
    print(rule())
    print("Cheap thighs, three ingredients, one glossy finish.")


if __name__ == "__main__":
    main()
