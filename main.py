"""One Bowl Five Minutes entry: writes the recipe line to /output/entry.txt."""
import os

NAME = "Pizza Cottage Bowl"
PROTEIN = "38g protein, 4 min"
BASE = "microwave 200g cottage cheese+60g tomato sauce+40g mozzarella 90s"
TOP = "top 20g pepperoni+oregano+chili flakes"
CLOSE = "Bubbling, cheesy, pizza-night."


def entry_text():
    parts = [f"{NAME} ({PROTEIN}): {BASE}", TOP]
    return "; ".join(parts) + ". " + CLOSE


def main():
    text = entry_text().strip()
    assert 1 <= len(text) <= 180, len(text)
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
