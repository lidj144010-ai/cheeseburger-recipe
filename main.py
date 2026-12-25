"""make.fun bounty entry: One-Line Cheeseburger Recipe.

Writes one line (at most 160 characters) to /output/entry.txt:
the best McDonald's-style cheeseburger recipe.
"""

from pathlib import Path

ENTRY = (
    "Toasted sesame bun, paper-thin beef patty seared hard, "
    "American cheese melted on top, pickles, diced onion, "
    "ketchup and mustard \u2014 salty, tangy, classic."
)

# The judge's first criterion: the line must name a bun, a patty and cheese.
# Fail loudly here instead of submitting a line that loses on that point.
REQUIRED_WORDS = ("bun", "patty", "cheese")


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    lowered = text.lower()
    missing = [w for w in REQUIRED_WORDS if w not in lowered]
    if missing:
        raise ValueError(f"entry must name a bun, a patty and cheese; missing: {missing}")
    out = Path("/output/entry.txt")
    if not out.parent.exists():
        out = Path("./output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} characters "
          f"({len(text.encode('utf-8'))} bytes) to {out}")


if __name__ == "__main__":
    main()
