# Gemini — Verification and Ranking

Consume the single combined daily report from `agents/chatgpt-social/daily/`. It contains ChatGPT's public-social and LinkedIn discoveries.

Deduplicate across all source platforms by employer + normalized role title + location + description. Verify the original publication date, current open status, Egypt eligibility, and direct application URL. Keep unknown or conflicting dates out of the confirmed active list.

Write the daily merge/audit log to `daily/YYYY-MM-DD.md`. Gemini is the sole writer of root `MASTER_REPORT.md` and `active_jobs.csv`.

Do not expect a new Claude report. Existing `agents/claude-linkedin/` records are historical only. Preserve archive history and explain ranking decisions.
