#!/usr/bin/env python3
"""Scaffold a wiki-memory institutional-memory system into a project (stdlib only)."""
import argparse, re, shutil, sys
from datetime import date
from pathlib import Path

ASSETS_DEFAULT = Path(__file__).resolve().parent.parent / "assets"

def _render(template: str, values: dict) -> str:
    out = template
    for k, v in values.items():
        out = out.replace("{{" + k + "}}", v)
    return out

def _assert_filled(text: str, where: str) -> None:
    left = re.findall(r"\{\{(\w+)\}\}", text)
    if left:
        raise ValueError(f"unfilled slots in {where}: {sorted(set(left))}")

def scaffold(target, *, name, orientation, mode, wiki_root="wiki",
             today=None, assets_dir=ASSETS_DEFAULT, force=False) -> dict:
    if mode not in ("build", "vault"):
        raise ValueError(f"mode must be build|vault, got {mode!r}")
    today = today or date.today().isoformat()
    target, assets_dir = Path(target), Path(assets_dir)
    claude = target / "CLAUDE.md"
    if claude.exists() and not force:
        raise FileExistsError(f"{claude} exists; pass force=True to overwrite (a .bak is kept)")
    written = {}
    if claude.exists():               # force path: back up first
        bak = claude.with_name(f"CLAUDE.md.bak-{today}")
        n = 1
        while bak.exists():
            bak = claude.with_name(f"CLAUDE.md.bak-{today}-{n}")
            n += 1
        shutil.copy2(claude, bak); written["backup"] = str(bak)
    authorship = (assets_dir / f"authorship-{mode}.md").read_text().strip()
    rendered = _render((assets_dir / "CLAUDE.md.template").read_text(), {
        "project_name": name, "project_orientation": orientation,
        "raw_authorship_mode": authorship, "wiki_root": wiki_root,
    })
    _assert_filled(rendered, "CLAUDE.md")
    target.mkdir(parents=True, exist_ok=True)
    claude.write_text(rendered); written["CLAUDE.md"] = str(claude)
    (target / "raw").mkdir(exist_ok=True); written["raw"] = str(target / "raw")
    wiki = target / wiki_root; wiki.mkdir(parents=True, exist_ok=True)
    idx = _render((assets_dir / "index.md.template").read_text(), {"project_name": name})
    log = _render((assets_dir / "log.md.template").read_text(),
                  {"project_name": name, "today": today})
    _assert_filled(idx, "index.md"); _assert_filled(log, "log.md")
    (wiki / "index.md").write_text(idx); written["index.md"] = str(wiki / "index.md")
    (wiki / "log.md").write_text(log);   written["log.md"] = str(wiki / "log.md")
    return written

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Scaffold a wiki-memory system.")
    ap.add_argument("--target", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--orientation", required=True)
    ap.add_argument("--mode", choices=("build", "vault"), default="build")
    ap.add_argument("--wiki-root", default="wiki")
    ap.add_argument("--today", default=None)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    written = scaffold(a.target, name=a.name, orientation=a.orientation, mode=a.mode,
                       wiki_root=a.wiki_root, today=a.today, force=a.force)
    for k, v in written.items():
        print(f"{k}: {v}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
