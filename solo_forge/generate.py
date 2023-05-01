"""Generate SoloForge ideas from a lightweight catalog."""

import argparse
from random import choice
from textwrap import dedent

from .catalog import IdeaEntry, load_catalog


def choose_idea(category=None):
    catalog = load_catalog()
    if category:
        filtered = [idea for idea in catalog if idea.category == category]
        return choice(filtered) if filtered else choice(catalog)
    return choice(catalog)


def generate_idea(category=None, tone=None):
    idea = choose_idea(category)
    header = f"[{idea.category}] {idea.title}"
    body = dedent(idea.description)
    if tone:
        body += f"\n\nTone hint: {tone}"
    return header, body


def plan_note():
    return "No notes yet"


def main():
    parser = argparse.ArgumentParser(description="Print a SoloForge idea prompt.")
    parser.add_argument("-c", "--category", help="Restrict the idea to a catalog category.")
    parser.add_argument("-t", "--tone", help="Add a tone hint to the description.")
    args = parser.parse_args()

    header, body = generate_idea(category=args.category, tone=args.tone)
    print(header)
    print(body)


if __name__ == "__main__":
    main()
