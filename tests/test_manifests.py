import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]

def test_plugin_manifest_has_required_keys():
    m = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    for k in ("name", "description", "version"):
        assert m[k], f"missing {k}"
    assert m["name"] == "wiki-memory"

def test_marketplace_lists_the_plugin():
    m = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    assert m["name"] == "wiki-memory-marketplace"
    names = [p["name"] for p in m["plugins"]]
    assert "wiki-memory" in names
