"""Generate SoloForge ideas from a lightweight catalog."""

import argparse
from dataclasses import dataclass
from random import choice
from textwrap import dedent


@dataclass
class SoloIdea:
    title: str
    category: str
    description: str


IDEA_CATALOG = [
    SoloIdea(
        title="SoloForge time capsule",
        category="tooling",
        description="Build a CLI that saves snippets of idea drafts so they stay discoverable later."
    ),
    SoloIdea(
        title="Signal Drift bot",
        category="web3",
        description="Monitor on-chain memos and surface the most playful stories for a micro-blog."
    ),
]


def choose_idea(category=None):
    if category:
        filtered = [idea for idea in IDEA_CATALOG if idea.category == category]
        return choice(filtered) if filtered else choice(IDEA_CATALOG)
    return choice(IDEA_CATALOG)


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
