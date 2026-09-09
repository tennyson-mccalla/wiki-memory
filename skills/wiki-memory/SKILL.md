---
name: wiki-memory
description: Scaffold a Karpathy-style institutional memory system into any project. Triggered by "set up institutional memory", "scaffold a wiki", "add a project brain", "wiki-memory", or any request to make an LLM remember decisions across cleared sessions.
---

# wiki-memory skill

Scaffold the proven institutional-memory operating model — a governing `CLAUDE.md`, an immutable
`raw/` archive, and an LLM-owned `wiki/` — into any project directory in under 2 minutes.

## When to use

Use this skill when starting a new project that should remember decisions, designs, and
discoveries across cleared sessions. Also use it to retrofit an existing project: the scaffolder
backs up any existing `CLAUDE.md` before overwriting.

The generated `CLAUDE.md` is self-contained. Once scaffolded, the operating model runs with no
dependency on this skill — the project brain is baked in.

## The boundary: Auto-memory vs. Wiki

Two memory layers serve different scopes:

- **Auto-memory** — user-level facts (preferences, work-auth, cross-project context) always
  loaded at session start. A pointer layer. Managed in `~/.claude/projects/…/memory/`.
- **Wiki** — this project's institutional memory. Grep-on-demand context loading; a RAG
  alternative built from reasoning + ripgrep. Lives in `{{wiki_root}}/` (default: `wiki/`).

Auto-memory tells the LLM *who* it works with. The wiki tells it *what this project knows*.
Never mix the two: personal data goes in auto-memory, project knowledge goes in the wiki.

## The 5 questions

Before running the scaffolder, collect answers to these five questions:

1. **Project name** (`project_name`) — short identifier used in file headers and the
   generated directory tree. Example: `"acme-agent"`.

2. **One-paragraph orientation** (`project_orientation`) — what is this project, what problem
   does it solve, who uses it, what is the current architecture phase? This paragraph appears
   verbatim in the generated `CLAUDE.md` so future sessions re-orient without re-reading code.

3. **Authorship mode** (`raw_authorship_mode`) — choose **build** (default) or **vault**:
   - **build** — the LLM *may author* `raw/` files (design docs, decision records, distilled
     outputs). Immutability is preserved: once written, a `raw/` file is never edited in place;
     supersede with a new dated file. Good for AI-first engineering projects.
   - **vault** — `raw/` is human-only. The LLM reads but never writes there. Good for personal
     research vaults or projects where human curation is the strict invariant.

4. **Wiki root** (`wiki_root`) — subdirectory name for the LLM-owned synthesis pages.
   Default: `wiki`. Override if your project already has a `wiki/` directory with other content
   (e.g., `memory`, `brain`, `notes`).

5. **Scheduled freshness** (optional) — do you want periodic automated lint reminders beyond
   the built-in 14-day session-protocol check? Default: no (the in-`CLAUDE.md` step is enough).
   If yes, see `references/scheduled-freshness.md` for launchd and `/loop` recipes.

## Run the scaffolder

With answers to the 5 questions in hand, run:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/wiki-memory/scripts/scaffold.py" \
  --target . \
  --name "<project_name>" \
  --orientation "<project_orientation paragraph>" \
  --mode <build|vault> \
  --wiki-root <wiki_root>
```

The scaffolder:
- Writes a rendered `CLAUDE.md` with all four slots filled: `project_name`,
  `project_orientation`, `raw_authorship_mode`, `wiki_root`.
- Creates `raw/` (empty, ready for sources).
- Creates `<wiki_root>/index.md` and `<wiki_root>/log.md` (seeded with headers and an
  initial scaffold entry).
- If a `CLAUDE.md` already exists and `--force` is not passed, it refuses with an error
  (precious-data safety). With `--force`, it copies the existing file to a timestamped
  `.bak` before overwriting — quote the backup path to the user.

## After scaffolding

The operating model is now live in the generated `CLAUDE.md`. From the first session forward:

1. Read `<wiki_root>/index.md` at session start (the map; never bulk-load).
2. Grep specific wiki pages on demand as questions arise.
3. File durable outputs to `raw/` then ingest into `<wiki_root>/`.
4. Never let decisions live only in chat. At decision time (two or more options offered,
   one chosen), write a `decision` page: context, options considered, decision, why. Add it
   under `## Decisions` in `index.md` and log a `decision` entry.
5. Check `<wiki_root>/log.md`'s last lint date — if older than 14 days, offer a freshness sweep.

Companion skills `handoff` and `pre-clear-sweep` (if installed) smooth the session-boundary
rituals: `handoff` files the session output; `pre-clear-sweep` runs a lint before context clears.
