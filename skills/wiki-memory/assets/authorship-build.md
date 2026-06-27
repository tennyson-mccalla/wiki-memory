- **`raw/` — dual-sourced and immutable.** Holds both (a) human-curated external sources
  (articles, specs, transcripts) and (b) **AI-authored project artifacts** (design docs,
  decision records, distilled discussion outputs). The LLM **may author** `raw/` files.
  The invariant is **immutability, not authorship**:
  - Once a `raw/` file is written, it is a **frozen snapshot — never edited in place.**
  - A superseding decision creates a **new dated file** (`YYYY-MM-DD-<slug>.md`); the old one
    stays as the historical record.
  - The **living synthesis** — the current state of any topic — lives in the wiki directory,
    never in `raw/`.
  - Treat every existing `raw/` file as append-only/read-only. Never rewrite one.
