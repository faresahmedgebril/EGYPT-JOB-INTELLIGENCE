# Egypt Job Intelligence

An AI-assisted job discovery, verification, ranking, and application-tracking workspace focused on entry-level opportunities in Egypt.

## Target tracks
- QA / Software Testing
- Cybersecurity
- AWS / Cloud
- Creative / Content / Video Editing

## Search priorities
1. Alexandria onsite
2. Remote roles explicitly open to applicants based in Egypt
3. Cairo onsite or hybrid
4. Other Egyptian locations when the opportunity is a strong match

## Freshness policy
The active pipeline contains jobs whose **original publication date** is within the last 12 calendar days. Reposts do not reset the age. Older jobs move to `archive/aged_out/`; closed roles move to `archive/closed/`; duplicates are recorded in `archive/duplicate_history/`. Never silently erase historical records.

## Agent responsibilities
| Agent | Responsibility | Owns |
|---|---|---|
| ChatGPT | Public social sources: Facebook, X and other public social posts | `agents/chatgpt-social/` |
| Claude | LinkedIn Jobs and public LinkedIn company/recruiter posts | `agents/claude-linkedin/` |
| Gemini | Deduplicate, verify, compare and rank all incoming opportunities | `MASTER_REPORT.md`, `active_jobs.csv`, `agents/gemini-ranking/` |
| Instinct | Tailored CV, cover letter, recruiter message and ATS review; application preparation | `agents/instinct-applications/`, `applications/` |

Each agent writes only to its assigned area. Gemini is the sole owner of the central report and active jobs CSV.

## Important privacy rule
This repository is PUBLIC. Never commit a CV, phone number, personal email, home address, identity document, private recruiter conversation, login credential, or other personal/private data. Keep CVs and tailored application documents in a private location/repository.

## Application approval
Instinct may prepare application materials, but **must not submit an application without explicit approval for that specific job and the final materials**. Approval to prepare is not approval to submit. Ask again before the actual submission.

## Daily workflow
1. ChatGPT and Claude collect fresh leads independently.
2. Gemini merges incoming leads, verifies original dates and application links, removes duplicates, scores fit, and updates the central report/CSV.
3. Instinct prepares application materials only for selected roles.
4. The user reviews materials and explicitly approves any submission.

See [Agent Rules](automation/AGENT_RULES.md) and [Schedule](automation/SCHEDULE.md).

> Automation is not active until recurring runs are separately configured in the agent platforms or an automation service.


## Ready-to-use AI agent prompts

The full prompts are stored in [`prompts/`](prompts/):
- [Master Orchestrator](prompts/00_ORCHESTRATOR_MASTER_PROMPT.md)
- [ChatGPT — Social Job Scout](prompts/01_CHATGPT_SOCIAL_PROMPT.md)
- [Claude — LinkedIn Job Scout](prompts/02_CLAUDE_LINKEDIN_PROMPT.md)
- [Gemini — Verification, Deduplication & Ranking](prompts/03_GEMINI_RANKING_PROMPT.md)
- [Instinct — Application Preparation](prompts/04_INSTINCT_APPLICATIONS_PROMPT.md)

These prompts define each agent's scope, source rules, 12-day freshness window, output paths, handoffs, privacy restrictions, and approval gates. They do **not** by themselves activate scheduled runs or connect the agents to one another; automation and tool access must be configured separately.
