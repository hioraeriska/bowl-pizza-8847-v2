import os
from pathlib import Path


DISH = "Pizza Cottage Bowl"
MACRO_NOTE = "(38g protein, 4 min)"
BASE = "microwave 200g cottage cheese+60g tomato sauce+40g mozzarella 90s"
FINISH = "top 20g pepperoni+oregano+chili flakes"
CLOSING = "Bubbling, cheesy, pizza-night."


def compose_recipe() -> str:
    headline = f"{DISH} {MACRO_NOTE}:"
    body = f"{BASE}; {FINISH}."
    return f"{headline} {body} {CLOSING}"


def guard_single_line(text: str, ceiling: int = 180) -> str:
    """Return text unchanged only when it fits the one-line entry slot."""
    if not 1 <= len(text) <= ceiling:
        raise ValueError("recipe length outside the allowed range")
    if "\n" in text or "\r" in text:
        raise ValueError("recipe must stay on one line")
    return text


def main() -> None:
    recipe = guard_single_line(compose_recipe())

    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(recipe + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
