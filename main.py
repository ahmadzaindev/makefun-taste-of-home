"""Taste of Home: One Line, One Trick.

Gate: entry.txt 1-200 chars. Judge: named dish plus one trick,
mouth-watering first, then humour, specific doable move, own-table voice.
"""

import os

LIMIT = 200

CANDIDATES = [
    "Home cooking tastes best when it is made with love and care.",
    "Mom's beef rendang: toast grated coconut to dark caramel, stir it in until the sauce turns glossy and clings to the beef — lift the lid early and you inherit the spoon.",
    "Grandma's chicken soup: simmer the bones until the broth turns golden, then squeeze lemon at the table — she said sadness hates citrus.",
    "Dad's fried rice: use yesterday's cold rice, fry until each grain crackles, and add kecap manis last so it glazes instead of steams.",
    "Mom's sambal: pound the chillies coarse, bloom them in hot coconut oil until the edges darken, and stop before it smells polite.",
]

# Dish + doable trick + sensory words + family turn at the end.
SENSORY = ["dark caramel", "glossy", "clings", "golden", "crackles", "glazes", "darken"]
TRICK = ["toast grated coconut", "simmer the bones", "cold rice", "pound the chillies"]
TWIST = ["inherit the spoon", "hates citrus", "instead of steams", "smells polite"]
BAD = ["made with love"]


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SENSORY)
    points += 6 * sum(w in low for w in TRICK)
    points += 8 * sum(low.rstrip(".").endswith(w) for w in TWIST)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert "rendang" in best and "coconut" in best, "gate: dish + trick named"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
