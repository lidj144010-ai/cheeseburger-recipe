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


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    out = Path("/output/entry.txt")
    if not out.parent.exists():
        out = Path("./output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
