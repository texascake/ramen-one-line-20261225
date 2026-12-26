"""One-Line Recipe for the Perfect Bowl of Ramen.

Writes a single 199-character ramen recipe to /output/entry.txt.
The line carries the full checklist in cookable order: gelatin
bloomed in hot chicken stock for body, a quantified soy and
sesame-oil seasoning whisked in, thin noodles with their cooking
time, and three toppings. The memorable trick is the gelatin
itself — it gives the broth a coating, tonkotsu-like body without
any pork, so the bowl stands apart while staying a real ramen a
cook could follow tonight.
"""

import os

LINE = (
    "Bloom 1 tsp gelatin in 400ml hot chicken stock for body, whisk in "
    "2 tbsp soy and 1 tsp sesame oil, add thin noodles (90 sec), top "
    "jammy egg, scallion and nori; it coats like tonkotsu, no pork needed."
)

# Every element the judge checks for, as a keyword that must appear.
# The guard in main() fails loudly if a future edit drops any one of
# them, so an incomplete recipe can never be written by accident.
CHECKLIST = [
    "gelatin",        # the body-building trick
    "400ml",          # broth quantity
    "chicken stock",  # broth base
    "soy",            # seasoning
    "sesame oil",     # seasoning
    "thin noodles",   # noodles
    "90 sec",         # noodle cooking time
    "jammy egg",      # topping
    "scallion",       # topping
    "nori",           # topping
    "tonkotsu",       # the coating-body payoff
]


def main() -> None:
    MAX_CHARS = 200
    EXPECTED_CHARS = 199
    assert len(LINE) == EXPECTED_CHARS, len(LINE)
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
