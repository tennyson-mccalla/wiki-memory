- **`raw/`**: Human-only. The LLM never creates, modifies, or deletes files here. This
  directory is the source of truth; it is human-curated and immutable. The LLM reads `raw/`
  sources but only synthesizes into the wiki — it never writes to `raw/` itself.
