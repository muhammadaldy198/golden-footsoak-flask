# SPDX-License-Identifier: MIT
import os

# Golden Foot Soak: soak class. One 200g jar bottle:
# 190g epsom salt + 10g fragrance (5%, 200 drops).
RECIPE = (
    "Golden Foot Soak, a J'adore-inspired scented foot soak for "
    "one 200g jar bottle: put 190g epsom salt in a big bowl, "
    "then count over it 10g fragrance oils (5%, 200 drops) base "
    "first: musk 20, vanilla 20, cedar 10, blackberry 10; then "
    "heart: jasmine 20, lily-of-the-valley 10, tuberose 10, "
    "freesia 10, rose 20, orchid 10, plum 10, violet 10; then top "
    "last: pear 20, melon 10, magnolia 10, peach 10, mandarin 10, "
    "bergamot 10. Whisk until evenly damp, jar it. Rest cool and "
    "dark 7 days, shaking daily; sniff-test day 3, jasmine should "
    "bloom first. Stir 4 spoonfuls into warm water, soak feet 15 "
    "minutes, dab wrists too: pear sparkles, jasmine-rose blooms, "
    "musk-vanilla-cedar trails 6-8 hours on skin. Patch test a "
    "pinch rubbed on your inner forearm, wait 24 hours, skip "
    "broken skin, rinse if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
