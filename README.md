<div align="center">

<img src="assets/egypt-job-intelligence-banner.svg" alt="Egypt Job Intelligence — Discover, Verify, Rank, Prepare" width="100%" />

<br/>

<a href="https://github.com/faresahmedgebril/EGYPT-JOB-INTELLIGENCE">
  <img src="https://img.shields.io/badge/MARKET-EGYPT-0EA5E9?style=for-the-badge&labelColor=0B1220" alt="Market: Egypt" />
</a>
<img src="https://img.shields.io/badge/CAREER_TRACKS-04-8B5CF6?style=for-the-badge&labelColor=0B1220" alt="Four career tracks" />
<img src="https://img.shields.io/badge/FRESHNESS-12_DAY_GATE-22C55E?style=for-the-badge&labelColor=0B1220" alt="12 day freshness rule" />
<img src="https://img.shields.io/badge/ACTIVE_AGENTS-03-F59E0B?style=for-the-badge&labelColor=0B1220" alt="Three active agents" />

### A smarter path from job discovery to a verified shortlist.

**An AI-assisted job intelligence workflow built to find realistic early-career opportunities across Egypt — then verify, rank, and prepare for them.**

[Explore the workflow](#-how-the-pipeline-works) · [Browse the four tracks](#-four-career-tracks) · [Read the agent prompts](#-agent-playbook) · [Review the rules](#-quality--trust-rules)

</div>

---

## ✦ What this project does

Egypt Job Intelligence is more than a job-links collection. It is a structured discovery and verification pipeline designed to reduce three common problems in entry-level job hunting:

- **Stale vacancies** presented as new because they were reposted.
- **Weak matches** that use the right job title but demand experience or qualifications beyond the candidate's level.
- **Unreliable listings** with unclear employers, missing application links, or uncertain hiring status.

The workflow searches multiple public sources, checks the original vacancy evidence, removes duplicates, applies a strict freshness gate, and produces a ranked shortlist with transparent reasons and risks.

## ◈ Four career tracks

The search covers four distinct paths. They are evaluated separately and honestly — keyword overlap alone is never treated as proof of fit.

| Track | Opportunity focus | Evidence positioning |
|---|---|---|
| 🧪 **QA / Software Testing** | Manual QA, functional and exploratory testing, test cases, bug reports, API testing, SQL, Selenium fundamentals | Strongest practical evidence |
| 🛡️ **Cybersecurity** | Junior security analyst, SOC trainee, vulnerability assessment, web security, junior penetration testing | Secondary practical track |
| ☁️ **Cloud / AWS** | Cloud support, cloud operations, AWS support, junior cloud engineering and administration | Developing track |
| 🎨 **Creative / Content** | Content creation, video-editing internships, social media content and creative assistance | Additional opportunity track |

### Location priority

1. **Alexandria** — onsite or hybrid.
2. **Egypt-eligible remote** — the vacancy must explicitly accept applicants living in Egypt.
3. **Cairo**, then other Egyptian locations when commuting or relocation is realistic.

---

## ⌁ How the pipeline works

The current workflow has **three active agents**. ChatGPT owns both discovery streams that were previously split between social search and LinkedIn search.

```mermaid
flowchart TD
    subgraph SOURCES["01 · DISCOVERY SOURCES"]
        LI["LinkedIn Jobs<br/>Employer & recruiter posts"]
        SO["Public social sources<br/>Facebook · X · Telegram · more"]
    end

    CHAT["02 · CHATGPT JOB SCOUT<br/>Combined Social + LinkedIn search<br/>One dated discovery report"]
    GEM["03 · GEMINI RANKING<br/>Verify · deduplicate · score"]
    MASTER[("MASTER_REPORT.md<br/>active_jobs.csv")]
    INST["04 · INSTINCT PREPARATION<br/>Tailored materials · ATS review"]
    USER["Candidate review<br/>Explicit approval for the exact role"]
    APPLY["Application submission<br/>Only after separate approval"]

    LI --> CHAT
    SO --> CHAT
    CHAT --> GEM
    GEM --> MASTER
    MASTER --> INST
    INST --> USER
    USER -->|"Approved final materials"| APPLY

    classDef sources fill:#10243A,stroke:#38BDF8,color:#E0F2FE,stroke-width:1.5px
    classDef discovery fill:#172554,stroke:#60A5FA,color:#EFF6FF,stroke-width:2px
    classDef ranking fill:#2E1065,stroke:#A78BFA,color:#F5F3FF,stroke-width:2px
    classDef records fill:#0F2D2A,stroke:#34D399,color:#D1FAE5,stroke-width:1.5px
    classDef prep fill:#3B260D,stroke:#F59E0B,color:#FFFBEB,stroke-width:1.5px
    classDef approval fill:#1E293B,stroke:#CBD5E1,color:#F8FAFC,stroke-width:1.5px

    class LI,SO sources
    class CHAT discovery
    class GEM ranking
    class MASTER records
    class INST prep
    class USER,APPLY approval
```

| Agent | Responsibility | Exclusive output ownership |
|---|---|---|
| **ChatGPT Job Scout** | Searches public social sources and LinkedIn; verifies original posts and vacancy pages; creates one combined report | `agents/chatgpt-social/` |
| **Gemini Ranking** | Re-checks, deduplicates, scores, ranks, and maintains the canonical active list | `MASTER_REPORT.md`, `active_jobs.csv`, `agents/gemini-ranking/` |
| **Instinct Applications** | Prepares role-specific CV content, cover letters, recruiter messages, and ATS reviews | `agents/instinct-applications/`, non-sensitive application metadata |

> **Legacy note:** Claude's former LinkedIn reports and prompt are retained for historical reference only. New LinkedIn discovery is owned by the combined ChatGPT Scout.

---

## ⏱ Quality & trust rules

### The 12-day freshness gate

A vacancy enters the confirmed active list only when its **original publication date** is verifiably within the rolling 12-day window for the actual run date in the Africa/Cairo timezone.

- A repost, share, crawl, or indexing date does **not** reset the vacancy's age.
- Unknown or conflicting original dates stay under **Unverified leads**.
- Older opportunities move to `archive/aged_out/`.
- Confirmed closed or expired opportunities move to `archive/closed/`.
- Duplicates are recorded in `archive/duplicate_history/`; useful source URLs are preserved.

### Every confirmed opportunity must answer

- Who is the employer, and what is the exact role?
- Where is the role based, and is the work mode genuinely remote, hybrid, or onsite?
- When was the vacancy originally published, and what is the evidence?
- Is the role still open, and where is the direct application page?
- What experience, education, and technical skills are required?
- Why is it a realistic match — and what are the gaps or concerns?

**No invented dates. No fabricated salaries. No assumed recruiter contacts. No generic careers page presented as a specific job link.**

---

## ▣ Repository map

```text
EGYPT-JOB-INTELLIGENCE/
├── README.md
├── MASTER_REPORT.md
├── active_jobs.csv
├── assets/
│   └── egypt-job-intelligence-banner.svg
├── prompts/
│   ├── 00_ORCHESTRATOR_MASTER_PROMPT.md
│   ├── 01_CHATGPT_SOCIAL_PROMPT.md
│   ├── 02_CLAUDE_LINKEDIN_PROMPT.md   # legacy reference
│   ├── 03_GEMINI_RANKING_PROMPT.md
│   └── 04_INSTINCT_APPLICATIONS_PROMPT.md
├── agents/
│   ├── chatgpt-social/daily/          # combined Social + LinkedIn reports
│   ├── claude-linkedin/               # historical reports only
│   ├── gemini-ranking/daily/
│   └── instinct-applications/daily/
├── applications/
├── archive/
└── automation/
```

---

## ↗ Agent playbook

Use these prompts in pipeline order. The repository's current master instructions take precedence over older or archived agent notes.

| Step | Playbook | Purpose |
|---|---|---|
| 01 | [Master Orchestrator](prompts/00_ORCHESTRATOR_MASTER_PROMPT.md) | Candidate fit, responsibilities, freshness, privacy, and handoffs |
| 02 | [ChatGPT Job Scout](prompts/01_CHATGPT_SOCIAL_PROMPT.md) | Combined public-social and LinkedIn discovery |
| 03 | [Gemini Ranking](prompts/03_GEMINI_RANKING_PROMPT.md) | Verification, deduplication, scoring, and canonical reporting |
| 04 | [Instinct Applications](prompts/04_INSTINCT_APPLICATIONS_PROMPT.md) | Application preparation and approval gates |

**Historical only:** [Former Claude LinkedIn prompt](prompts/02_CLAUDE_LINKEDIN_PROMPT.md).

### Daily operating sequence

1. ChatGPT reads the master and scout prompts, searches both source groups, and writes one combined dated report.
2. Gemini validates the report, deduplicates listings, applies the 12-day gate, and updates the canonical report and CSV.
3. Instinct prepares materials only for roles selected by the candidate.
4. The candidate reviews the final materials and separately approves any submission.

See [Agent Rules](automation/AGENT_RULES.md) and [Schedule](automation/SCHEDULE.md) for operational constraints. A schedule document describes intended timing; it does not itself activate an external recurring run.

---

## 🔐 Privacy & application consent

This repository is **public**. Never commit CVs, phone numbers, personal email addresses, home addresses, identity documents, private recruiter conversations, application answers containing personal data, API keys, passwords, or tokens.

Instinct may prepare materials, but preparation is not permission to submit. Submission requires explicit approval for the **specific job and final materials**, followed by a separate confirmation immediately before the action.

---

<div align="center">

**Built around evidence. Designed for better decisions.**

<sub>EGYPT JOB INTELLIGENCE · DISCOVER → VERIFY → RANK → PREPARE</sub>

</div>
