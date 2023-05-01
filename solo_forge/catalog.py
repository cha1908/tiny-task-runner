"""Catalog helpers for SoloForge ideas."""

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import json


@dataclass(frozen=True)
class IdeaEntry:
    title: str
    category: str
    description: str


def _catalog_path():
    return Path(__file__).resolve().parent / "data" / "idea_catalog.json"


@lru_cache(maxsize=1)
def load_catalog():
    path = _catalog_path()
    with path.open("r", encoding="utf-8") as stream:
        raw = json.load(stream)
    return [IdeaEntry(**entry) for entry in raw]
