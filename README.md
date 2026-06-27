# wiki-memory

A Claude Code plugin that scaffolds the Karpathy-style institutional memory system —
a governing `CLAUDE.md`, an immutable `raw/` archive, and an LLM-owned `wiki/` — into any
project directory in under 2 minutes.

## The boundary: Auto-memory vs. Wiki

Before you install, understand the two memory layers:

- **Auto-memory** — user-level facts (preferences, identity, cross-project context) always
  loaded at session start. A pointer layer into the wiki index. Lives in
  `~/.claude/projects/…/memory/`. Managed separately from any project wiki.
- **Wiki** — this project's institutional memory. Grep-on-demand context; a RAG alternative
  built from reasoning + ripgrep + on-demand loading. Never bulk-loaded; the LLM greps it
  as questions arise.

Auto-memory tells the LLM *who* it works with. The wiki tells it *what this project knows*.
Never put personal data in the wiki; never put project knowledge in auto-memory.

## Install

### Tier 1 — Clean install via Claude Code plugin system

In a Claude Code session:

```
/plugin marketplace add ~/wiki-memory
/plugin install wiki-memory@wiki-memory-marketplace
```

Then invoke the skill by asking: *"Set up institutional memory for this project"* or
*"Scaffold a wiki for this project"* — the skill walks you through 5 questions and runs the
scaffolder automatically.

For a remote install once the repo is public on GitHub:

```
/plugin marketplace add https://github.com/tennyson-mccalla/wiki-memory
/plugin install wiki-memory@wiki-memory-marketplace
```

### Tier 2 — Zero-infrastructure fallback (paste + fill)

No plugin system required. You can set up the memory system entirely by hand:

1. **Copy** `skills/wiki-memory/assets/CLAUDE.md.template` into your project root as `CLAUDE.md`.
2. **Fill** the four slots by hand:
   - `{{project_name}}` — your project's short name
   - `{{project_orientation}}` — one paragraph describing what the project is
   - `{{raw_authorship_mode}}` — paste the content of either `authorship-build.md`
     (LLM may author `raw/`) or `authorship-vault.md` (human-only `raw/`)
   - `{{wiki_root}}` — the wiki subdirectory name (default: `wiki`)
3. **Create** `raw/` (empty directory) and `wiki/index.md` + `wiki/log.md` (copy from the
   `.template` files in `assets/`, fill `{{project_name}}` and `{{today}}`).

That's it. The operating model is fully self-contained in the generated `CLAUDE.md`.

## Build mode vs. Vault mode

| Mode | `raw/` authorship | Best for |
|------|-------------------|---------|
| **build** (default) | LLM may author `raw/` files | AI-first engineering projects |
| **vault** | Human-only; LLM only reads | Personal research vaults, strict curation |

## Scheduled freshness (optional)

The generated `CLAUDE.md` includes a built-in 14-day freshness check in the session protocol —
no external tooling needed. If you want automated periodic lint reminders, see
[`skills/wiki-memory/references/scheduled-freshness.md`](skills/wiki-memory/references/scheduled-freshness.md)
for optional launchd and `/loop` recipes.

## License

MIT — see `plugin.json` for details.
