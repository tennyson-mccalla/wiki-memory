import pathlib, re
ASSETS = pathlib.Path(__file__).resolve().parents[1] / "skills/wiki-memory/assets"
SLOTS = {"project_name", "project_orientation", "raw_authorship_mode", "wiki_root"}

def _slots(text):
    return set(re.findall(r"\{\{(\w+)\}\}", text))

def test_template_has_exactly_the_four_slots():
    t = (ASSETS / "CLAUDE.md.template").read_text()
    assert _slots(t) == SLOTS, _slots(t)

def test_template_is_project_agnostic():
    t = (ASSETS / "CLAUDE.md.template").read_text().lower()
    for forbidden in ("jobwatch", "paternoster", "greenhouse", "ashby", "lever"):
        assert forbidden not in t, forbidden

def test_template_carries_governance_and_boundary():
    t = (ASSETS / "CLAUDE.md.template").read_text()
    for marker in ("## Session protocol", "## Ownership", "Auto-memory", "grep", "## Operations", "14"):
        assert marker in t, marker

def test_authorship_paragraphs_exist_and_differ():
    b = (ASSETS / "authorship-build.md").read_text()
    v = (ASSETS / "authorship-vault.md").read_text()
    assert "may author" in b.lower() and "human-only" in v.lower()
    assert b.strip() and v.strip() and b != v

def test_starter_templates_have_headers_and_slots():
    idx = (ASSETS / "index.md.template").read_text()
    log = (ASSETS / "log.md.template").read_text()
    assert "# " in idx and "{{project_name}}" in idx
    for section in ("## Overviews", "## Concepts", "## Source Summaries", "## Analyses"):
        assert section in idx, section
    assert "{{today}}" in log and "{{project_name}}" in log
    assert "scaffold" in log.lower()

import importlib.util
def _load():
    p = pathlib.Path(__file__).resolve().parents[1] / "skills/wiki-memory/scripts/scaffold.py"
    spec = importlib.util.spec_from_file_location("scaffold", p)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

def test_scaffold_writes_tree_and_fills_all_slots(tmp_path):
    s = _load()
    s.scaffold(tmp_path, name="Acme", orientation="A test project.",
               mode="build", wiki_root="wiki", today="2026-06-27", assets_dir=ASSETS)
    claude = (tmp_path / "CLAUDE.md").read_text()
    assert "{{" not in claude                      # no unfilled slots
    assert "Acme" in claude and "A test project." in claude
    assert "may author" in claude.lower()          # Build authorship injected
    assert (tmp_path / "raw").is_dir()
    assert (tmp_path / "wiki/index.md").read_text().startswith("# Acme")
    log = (tmp_path / "wiki/log.md").read_text()
    assert "2026-06-27" in log and "{{" not in log

import pytest

def test_vault_mode_injects_human_only(tmp_path):
    s = _load()
    s.scaffold(tmp_path, name="V", orientation="x", mode="vault",
               wiki_root="wiki", today="2026-06-27", assets_dir=ASSETS)
    assert "human-only" in (tmp_path / "CLAUDE.md").read_text().lower()

def test_refuses_overwrite_without_force(tmp_path):
    s = _load()
    (tmp_path / "CLAUDE.md").write_text("PRECIOUS HAND-EDITED")
    with pytest.raises(FileExistsError):
        s.scaffold(tmp_path, name="X", orientation="x", mode="build",
                   wiki_root="wiki", today="2026-06-27", assets_dir=ASSETS)
    assert (tmp_path / "CLAUDE.md").read_text() == "PRECIOUS HAND-EDITED"

def test_force_backs_up_then_overwrites(tmp_path):
    s = _load()
    (tmp_path / "CLAUDE.md").write_text("PRECIOUS HAND-EDITED")
    w = s.scaffold(tmp_path, name="X", orientation="x", mode="build",
                   wiki_root="wiki", today="2026-06-27", assets_dir=ASSETS, force=True)
    assert pathlib.Path(w["backup"]).read_text() == "PRECIOUS HAND-EDITED"
    assert "PRECIOUS" not in (tmp_path / "CLAUDE.md").read_text()

def test_custom_wiki_root(tmp_path):
    s = _load()
    s.scaffold(tmp_path, name="R", orientation="x", mode="build",
               wiki_root="memory", today="2026-06-27", assets_dir=ASSETS)
    assert (tmp_path / "memory/index.md").exists()
    assert "memory" in (tmp_path / "CLAUDE.md").read_text()

def test_double_force_same_day_preserves_original(tmp_path):
    s = _load()
    (tmp_path / "CLAUDE.md").write_text("ORIGINAL PRECIOUS")
    w1 = s.scaffold(tmp_path, name="X", orientation="x", mode="build",
                    wiki_root="wiki", today="2026-06-27", assets_dir=ASSETS, force=True)
    w2 = s.scaffold(tmp_path, name="Y", orientation="y", mode="build",
                    wiki_root="wiki", today="2026-06-27", assets_dir=ASSETS, force=True)
    assert w1["backup"] != w2["backup"]                      # distinct backups
    backups = [pathlib.Path(w1["backup"]).read_text(), pathlib.Path(w2["backup"]).read_text()]
    assert "ORIGINAL PRECIOUS" in backups                    # original survives

def test_template_carries_decision_records():
    t = (ASSETS / "CLAUDE.md.template").read_text()
    for marker in ("decision", "## Decisions", "Options considered", "superseded",
                   "`decision`"):
        assert marker in t, marker

def test_index_template_has_decisions_section():
    idx = (ASSETS / "index.md.template").read_text()
    assert "## Decisions" in idx

def test_scaffolded_index_and_claude_carry_decisions(tmp_path):
    s = _load()
    s.scaffold(tmp_path, name="D", orientation="x", mode="vault",
               wiki_root="wiki", today="2026-09-09", assets_dir=ASSETS)
    assert "## Decisions" in (tmp_path / "wiki/index.md").read_text()
    claude = (tmp_path / "CLAUDE.md").read_text()
    assert "## Decisions" in claude and "Options considered" in claude
