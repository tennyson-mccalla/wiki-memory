import pathlib, re
SKILL = pathlib.Path(__file__).resolve().parents[1] / "skills/wiki-memory/SKILL.md"

def test_frontmatter_has_name_and_description():
    head = SKILL.read_text().split("---")[1]
    assert "name: wiki-memory" in head
    assert "description:" in head and len(head) > 60

def test_skill_references_scaffold_and_questions():
    t = SKILL.read_text()
    assert "scripts/scaffold.py" in t
    for slot in ("project_name", "project_orientation", "raw_authorship_mode", "wiki_root"):
        assert slot in t
    assert "build" in t.lower() and "vault" in t.lower()
    assert "auto-memory" in t.lower()           # teaches the boundary

def test_skill_mentions_decision_records():
    t = SKILL.read_text().lower()
    assert "decision" in t and "options considered" in t
