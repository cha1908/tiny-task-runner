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
    return idea, header, body


NOTES_PATH = Path(__file__).resolve().parent / "workflow" / "notes.md"
IDEA_BOARD_PATH = Path(__file__).resolve().parent / "workflow" / "idea_board.md"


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


def log_idea(idea, tone=None):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    tone_line = f" _Tone hint_: {tone}" if tone else ""
    entry = (
        f"## {timestamp} - {idea.title}\n"
        f"*Category:* {idea.category}{tone_line}\n"
        f"{idea.description}\n\n"
    )
    IDEA_BOARD_PATH.parent.mkdir(parents=True, exist_ok=True)
    with IDEA_BOARD_PATH.open("a", encoding="utf-8") as stream:
        stream.write(entry)
    return IDEA_BOARD_PATH


def main():
    parser = argparse.ArgumentParser(description="Print a SoloForge idea prompt.")
    parser.add_argument("-c", "--category", help="Restrict the idea to a catalog category.")
    parser.add_argument("-t", "--tone", help="Add a tone hint to the description.")
    parser.add_argument("-n", "--note", help="Attach a short note to today's idea.")
    parser.add_argument("-m", "--mood", help="Mood tag for the note.", default="reflecting")
    parser.add_argument("-s", "--save", action="store_true", help="Save the current idea to the board.")
    args = parser.parse_args()

    idea, header, body = generate_idea(category=args.category, tone=args.tone)
    print(header)
    print(body)
    if args.note:
        path = plan_note(args.note, mood=args.mood)
        print(f"Logged note in {path}")
    if args.save:
        board_path = log_idea(idea, tone=args.tone)
        print(f"Appended idea to {board_path}")


if __name__ == "__main__":
    main()
