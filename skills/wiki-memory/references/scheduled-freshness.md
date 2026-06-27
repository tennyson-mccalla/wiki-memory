# Scheduled Freshness — Optional / Opt-in Recipes

> **This document is opt-in.** The portable core (`CLAUDE.md` + `raw/` + `wiki/`) works with
> none of these installed. The in-`CLAUDE.md` session-protocol step already checks whether
> `log.md`'s last lint entry is older than 14 days and offers a freshness sweep at session
> start — no external tooling required.
>
> These recipes are for teams or power users who want *automated, time-based* reminders
> independent of session start.

---

## Baseline (no tooling)

The generated `CLAUDE.md` includes this session-protocol step verbatim:

> **Freshness check.** If `<wiki_root>/log.md`'s last `lint` entry is older than 14 days,
> offer a freshness sweep before starting new work.

This is the default and sufficient for most projects. The 14-day threshold is editable in
your project's `CLAUDE.md`.

---

## Option A — macOS launchd plist (background periodic reminder)

Create a plist that fires a lint prompt on a schedule. This is optional and only useful if
you want reminders outside of active Claude Code sessions.

Save as `~/Library/LaunchAgents/com.wiki-memory.<project>.plist` (replace `<project>` and
paths as needed):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>com.wiki-memory.freshness-check</string>

  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/osascript</string>
    <string>-e</string>
    <string>display notification "wiki-memory: 14-day lint window open — run a freshness sweep in your next Claude Code session." with title "wiki-memory"</string>
  </array>

  <!-- Run every 14 days: StartInterval in seconds (14 * 24 * 3600 = 1209600) -->
  <key>StartInterval</key>
  <integer>1209600</integer>

  <key>RunAtLoad</key>
  <false/>
</dict>
</plist>
```

Load it:
```bash
launchctl load ~/Library/LaunchAgents/com.wiki-memory.freshness-check.plist
```

Unload:
```bash
launchctl unload ~/Library/LaunchAgents/com.wiki-memory.freshness-check.plist
```

This is a macOS-only, optional convenience. The notification reminds you to run a freshness
sweep in your next session; it does not run the sweep automatically.

---

## Option B — `/loop` recipe (in-session periodic lint)

If you are in a long Claude Code session and want periodic in-session lint reminders, use
the `/loop` skill (if installed):

```
/loop 14d /lint-wiki
```

Or with a custom interval:
```
/loop 7d /lint-wiki
```

This schedules a recurring lint prompt within the current session. Stop it with `/loop stop`.

The `/loop` approach is optional and session-scoped — it does not persist across sessions.

---

## Option C — Cron (cross-platform alternative to launchd)

For Linux or CI environments, a cron entry that logs a reminder:

```cron
# Every 14 days at 9am — wiki-memory freshness reminder
0 9 */14 * * echo "[wiki-memory] Freshness sweep due for <project> — run a lint in your next session." >> ~/wiki-memory-reminders.log
```

Add with `crontab -e`. This is opt-in and cross-platform.

---

## Summary

| Method | Scope | Persistence | Required? |
|--------|-------|-------------|-----------|
| In-`CLAUDE.md` session check | Per session | Always | Yes (built-in) |
| launchd plist | macOS system | Across sessions | Optional |
| `/loop` recipe | Current session only | Session-scoped | Optional |
| cron | Cross-platform | Across sessions | Optional |

Start with the built-in check. Add launchd or cron only if you consistently forget to lint
across multi-week gaps.
