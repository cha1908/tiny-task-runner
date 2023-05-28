"""Generate SoloForge ideas from a lightweight catalog."""

import argparse
from datetime import datetime
from pathlib import Path
from random import choice
from textwrap import dedent

from .catalog import load_catalog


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


NOTES_PATH = Path(__file__).resolve().parent / "workflow" / "notes.md"


def plan_note(note, mood="reflecting"):
    clean = note.strip()
    if not clean:
        clean = "Logged a quick checkpoint."
    timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    entry = f"## {timestamp} [{mood}]\n{clean}\n\n"
    NOTES_PATH.parent.mkdir(parents=True, exist_ok=True)
    with NOTES_PATH.open("a", encoding="utf-8") as stream:
        stream.write(entry)
    return NOTES_PATH


def main():
    parser = argparse.ArgumentParser(description="Print a SoloForge idea prompt.")
    parser.add_argument("-c", "--category", help="Restrict the idea to a catalog category.")
    parser.add_argument("-t", "--tone", help="Add a tone hint to the description.")
    parser.add_argument("-n", "--note", help="Attach a short note to today's idea.")
    parser.add_argument("-m", "--mood", help="Mood tag for the note.", default="reflecting")
    args = parser.parse_args()

    header, body = generate_idea(category=args.category, tone=args.tone)
    print(header)
    print(body)
    if args.note:
        path = plan_note(args.note, mood=args.mood)
        print(f"Logged note in {path}")


if __name__ == "__main__":
    main()
