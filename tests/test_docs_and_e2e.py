import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]

def test_readme_documents_both_install_tiers():
    r = ROOT.joinpath("README.md").read_text().lower()
    assert "plugin install" in r or "marketplace add" in r       # clean path
    assert "paste" in r or "copy" in r                            # zero-infra fallback
    assert "auto-memory" in r                                     # boundary documented

def test_scheduled_reference_is_opt_in_doc_only():
    s = ROOT.joinpath("skills/wiki-memory/references/scheduled-freshness.md").read_text().lower()
    assert "launchd" in s and ("loop" in s or "/loop" in s)
    assert "opt-in" in s or "optional" in s

def test_end_to_end_scaffold_via_cli(tmp_path):
    script = ROOT / "skills/wiki-memory/scripts/scaffold.py"
    out = subprocess.run([sys.executable, str(script), "--target", str(tmp_path),
                          "--name", "E2E", "--orientation", "End to end.",
                          "--mode", "build", "--today", "2026-06-27"],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    claude = (tmp_path / "CLAUDE.md").read_text()
    assert "{{" not in claude and "E2E" in claude
    assert (tmp_path / "wiki/index.md").exists() and (tmp_path / "wiki/log.md").exists()
