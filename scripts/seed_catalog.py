"""Helper to inspect and extend the SoloForge catalog."""

import json
from pathlib import Path
from random import choice

CATALOG_PATH = Path(__file__).resolve().parent.parent / "solo_forge" / "data" / "idea_catalog.json"


def load_catalog():
    with CATALOG_PATH.open("r", encoding="utf-8") as hand:
        return json.load(hand)


def preview():
    catalog = load_catalog()
    categories = {item["category"] for item in catalog}
    print(f"Loaded {len(catalog)} entries across {len(categories)} categories.")
    print("Sample idea:")
    sample = choice(catalog)
    print(f" - {sample['title']} ({sample['category']})")
    print(f"   {sample['description']}")


def propose_new(title, category, description):
    print("Add the following entry to the catalog manually:")
    snippet = {
        "title": title,
        "category": category,
        "description": description,
    }
    print(json.dumps(snippet, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    preview()
    propose_new(
        "Loose Orbit Logs",
        "tooling",
        "Archive spontaneous project notes and nudge the next focus slot."
    )
