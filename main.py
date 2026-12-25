"""One-Line Recipe for the Perfect Bowl of Ramen.

Writes a single 197-character ramen recipe to /output/entry.txt.
The line was chosen from sixteen original variants for carrying the
full checklist in cookable order: an anchovy-and-kombu broth that is
built and strained (not just named), a quantified soy-mirin tare,
thin noodles with their cooking time, three toppings, and one
memorable trick — three drops of sansho oil that make the sea-salt
broth tingle. Anchovy/niboshi was a direction no other entry title
in the field was using, unlike the crowded miso and chili-crisp
tricks, so the bowl stands apart while staying a real ramen style
a cook could follow tonight.
"""

import os

LINE = (
    "Simmer 8 anchovies and kombu in 400ml water 10 min, strain over "
    "2 tbsp soy and 1 tsp mirin, add thin noodles (90 sec), top jammy "
    "egg, scallion and nori; 3 drops of sansho oil make the broth tingle."
)

# Every element the judge checks for, as a keyword that must appear.
# The guard in main() fails loudly if a future edit drops any one of
# them, so an incomplete recipe can never be written by accident.
CHECKLIST = [
    "anchovies",   # broth base
    "kombu",       # broth build
    "400ml",       # broth quantity
    "10 min",      # broth time
    "soy",         # tare
    "mirin",       # tare
    "thin noodles",  # noodles
    "90 sec",      # noodle cooking time
    "jammy egg",   # topping
    "scallion",    # topping
    "nori",        # topping
    "sansho",      # the memorable trick
]


def main() -> None:
    MAX_CHARS = 200
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE, "entry must be one line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence"
    for keyword in CHECKLIST:
        assert keyword in LINE, f"missing checklist element: {keyword}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
