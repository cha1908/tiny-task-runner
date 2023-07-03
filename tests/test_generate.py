"""Smoke tests for SoloForge idea generation."""

from pathlib import Path
from tempfile import TemporaryDirectory

from solo_forge.catalog import load_catalog
from solo_forge.generate import generate_idea, plan_note


def test_catalog_contains_mixed_categories():
    catalog = load_catalog()
    categories = {entry.category for entry in catalog}
    assert "tooling" in categories
    assert "web3" in categories or "web2" in categories


def test_generate_idea_returns_header_and_body():
    idea, header, body = generate_idea()
    assert idea.title in header
    assert body.strip()


def test_plan_note_writes_to_custom_location():
    with TemporaryDirectory() as tempdir:
        temp_path = Path(tempdir) / "notes.md"
        from solo_forge import generate as generator_module

        previous_path = generator_module.NOTES_PATH
        generator_module.NOTES_PATH = temp_path
        try:
            plan_note("Test log entry", mood="experiment")
            contents = temp_path.read_text()
            assert "Test log entry" in contents
            assert "experiment" in contents
        finally:
            generator_module.NOTES_PATH = previous_path
